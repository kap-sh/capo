"""The transfer manager's multipart upload and download against RustFS (free) and AWS (paid).

Directories go up, are copied and come back down, a failed object leaving the others be.

Files go up for real in parts of the smallest size S3 accepts, then come back
by byte range and by part. The large file is checked by digest and never read
into memory whole, which the manager must not do either. ``ry`` generates the
sync twins.
"""

from __future__ import annotations

import base64
import hashlib
import json
import os
import tracemalloc
import zlib
from pathlib import Path
from typing import Any, Literal

import pytest
from capo_s3 import (
    AsyncS3Client,
    AsyncTransferManager,
    DownloadCheckpoint,
    DownloadRequest,
    S3Client,
    TransferConfig,
    TransferManager,
    Transferred,
    UploadCheckpoint,
)
from capo_s3.errors import NotFound, ServiceError
from capo_s3.types.checksum_algorithm import ChecksumAlgorithm

from tests.conftest import needs_threads

MiB = 1024 * 1024
PART = 5 * MiB  # smallest part S3 accepts before the last one
LARGE = 64 * MiB + 17  # 13 parts, the last one ragged
DOWNLOAD_TYPES: list[Literal["range", "part"]] = ["range", "part"]


def random_file(path: Path, size: int) -> Path:
    """``size`` random bytes, written a MiB at a time."""
    with path.open("wb") as f:
        for start in range(0, size, MiB):
            f.write(os.urandom(min(MiB, size - start)))
    return path


def sha256_of(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as f:
        while chunk := f.read(MiB):
            digest.update(chunk)
    return digest.hexdigest()


def composite_checksum(algorithm: str, data: bytes) -> str | None:
    """What S3 reports for ``data`` uploaded in ``PART`` sized parts: the digest of
    the part digests, then the part count.

    ``None`` for CRC64NVME, which is a digest of the whole object and has no
    stdlib implementation; S3 alone validates it.
    """
    if algorithm == "CRC32":
        digests = [zlib.crc32(data[i : i + PART]).to_bytes(4, "big") for i in range(0, len(data), PART)]
        combined = zlib.crc32(b"".join(digests)).to_bytes(4, "big")
    elif algorithm == "SHA256":
        digests = [hashlib.sha256(data[i : i + PART]).digest() for i in range(0, len(data), PART)]
        combined = hashlib.sha256(b"".join(digests)).digest()
    else:
        return None
    return f"{base64.b64encode(combined).decode()}-{len(digests)}"


def digests(root: Path) -> dict[str, str]:
    """The digest of every file under ``root``, by its path below it."""
    return {str(path.relative_to(root)): sha256_of(path) for path in sorted(root.rglob("*")) if path.is_file()}


def flaky(monkeypatch: pytest.MonkeyPatch, client: object, operation: str, fail_on: set[int]) -> list[dict[str, Any]]:
    """Make the ``fail_on`` calls of ``client.operation``, counted from 1, raise
    ``ConnectionError`` as a dropped connection would.

    Returns the keyword arguments of every call that went through to S3. The wrapper
    hands back whatever the real method returns, so one works for both clients.
    """
    real = getattr(client, operation)
    passed: list[dict[str, Any]] = []
    attempts = 0

    def call(*args: Any, **kwargs: Any) -> Any:
        nonlocal attempts
        attempts += 1
        if attempts in fail_on:
            raise ConnectionError(f"{operation} #{attempts} lost")
        passed.append(kwargs)
        return real(*args, **kwargs)

    monkeypatch.setattr(client, operation, call)
    return passed


@pytest.fixture(scope="module")
def large_file(tmp_path_factory: pytest.TempPathFactory) -> Path:
    return random_file(tmp_path_factory.mktemp("transfer") / "large.bin", LARGE)


@pytest.fixture
def transfer_manager(s3: S3Client) -> TransferManager:
    return TransferManager(
        s3, target_part_size_bytes=PART, multipart_upload_threshold_bytes=PART, multipart_download_type="range"
    )


@pytest.fixture
def async_transfer_manager(async_s3: AsyncS3Client) -> AsyncTransferManager:
    return AsyncTransferManager(
        async_s3, target_part_size_bytes=PART, multipart_upload_threshold_bytes=PART, multipart_download_type="range"
    )


class TestAsyncTransferManager:  # unasync: generate
    @needs_threads
    async def test_large_file_round_trips_without_being_held_in_memory(
        self, async_transfer_manager: AsyncTransferManager, bucket: str, large_file: Path, tmp_path: Path
    ):
        tracemalloc.start()
        try:
            # one part at a time, as every part in flight is in memory
            out = await async_transfer_manager.upload(
                large_file,
                bucket,
                "large.bin",
                transfer_config_overrides={"max_concurrency": 1},
            )
            for download_type in DOWNLOAD_TYPES:
                await async_transfer_manager.download(
                    bucket,
                    "large.bin",
                    tmp_path / download_type,
                    transfer_config_overrides={"multipart_download_type": download_type, "max_concurrency": 1},
                )
            peak = tracemalloc.get_traced_memory()[1]
        finally:
            tracemalloc.stop()

        assert out["e_tag"].endswith('-13"'), "not a 13-part multipart upload"
        for download_type in DOWNLOAD_TYPES:
            assert (tmp_path / download_type).stat().st_size == LARGE
            assert sha256_of(tmp_path / download_type) == sha256_of(large_file)
        assert peak < 4 * PART, f"{peak / MiB:.1f} MiB allocated for a {LARGE / MiB:.0f} MiB file"

    @pytest.mark.parametrize(
        ("size", "parts"),
        [
            pytest.param(PART - 1, None, id="below-threshold"),
            pytest.param(PART, [PART], id="exactly-one-part"),
            pytest.param(PART + 1, [PART, 1], id="one-byte-last-part"),
        ],
    )
    @needs_threads
    async def test_part_boundaries(
        self,
        async_transfer_manager: AsyncTransferManager,
        bucket: str,
        tmp_path: Path,
        size: int,
        parts: list[int] | None,
    ):
        source = random_file(tmp_path / "source", size)
        # one part at a time, as the order of the events is checked
        overrides: TransferConfig = {"max_concurrency": 1}
        async with async_transfer_manager.upload_iter(
            source,
            bucket,
            "boundary.bin",
            transfer_config_overrides=overrides,
        ) as upload:
            events = [event async for event in upload]

        assert upload.output is not None
        if parts is None:
            # a single put_object: no upload to complete and a plain MD5 ETag
            assert upload.upload_id is None
            assert "-" not in upload.output["e_tag"]
            assert events == [Transferred(size, size, size)]
        else:
            assert upload.output["e_tag"].endswith(f'-{len(parts)}"')
            sent = [sum(parts[: i + 1]) for i in range(len(parts))]
            assert events == [Transferred(part, done, size) for part, done in zip(parts, sent)]

        for download_type in DOWNLOAD_TYPES:
            await async_transfer_manager.download(
                bucket,
                "boundary.bin",
                tmp_path / download_type,
                transfer_config_overrides={"multipart_download_type": download_type},
            )
            assert (tmp_path / download_type).read_bytes() == source.read_bytes()

    @pytest.mark.parametrize("download_type", DOWNLOAD_TYPES)
    @needs_threads
    async def test_download_iter_yields_the_object_in_order(
        self,
        async_transfer_manager: AsyncTransferManager,
        bucket: str,
        tmp_path: Path,
        download_type: Literal["range", "part"],
    ):
        data = random_file(tmp_path / "source", 2 * PART + 17).read_bytes()
        await async_transfer_manager.upload(tmp_path / "source", bucket, "ordered.bin")

        # 3 MiB ranges cut across the 5 MiB parts the object was stored in
        events = [
            event
            async for event in async_transfer_manager.download_iter(
                bucket,
                "ordered.bin",
                transfer_config_overrides={"multipart_download_type": download_type, "target_part_size_bytes": 3 * MiB},
            )
        ]

        assert b"".join(event.data for event in events) == data
        offset = 0
        for event in events:
            assert (event.offset, event.total_bytes) == (offset, len(data))
            offset += len(event.data)
            assert event.transferred_bytes == offset

    @pytest.mark.parametrize("algorithm", ["CRC32", "SHA256", "CRC64NVME"])
    @needs_threads
    async def test_multipart_upload_with_checksum(
        self,
        async_transfer_manager: AsyncTransferManager,
        bucket: str,
        tmp_path: Path,
        algorithm: ChecksumAlgorithm,
    ):
        source = random_file(tmp_path / "source", PART + 1)
        data = source.read_bytes()

        # S3 refuses to complete the upload unless every part's checksum comes back with it
        out = await async_transfer_manager.upload(source, bucket, "checksum.bin", checksum_algorithm=algorithm)

        field = {"CRC32": "checksum_crc32", "SHA256": "checksum_sha256", "CRC64NVME": "checksum_crc64_nvme"}[algorithm]
        assert out.get(field)
        if composite_checksum(algorithm, data) is not None:
            assert out.get(field) == composite_checksum(algorithm, data)
        # a range or a part carries no checksum of the whole object for the client to verify
        for download_type in DOWNLOAD_TYPES:
            await async_transfer_manager.download(
                bucket,
                "checksum.bin",
                tmp_path / download_type,
                checksum_mode="ENABLED",
                transfer_config_overrides={"multipart_download_type": download_type},
            )
            assert (tmp_path / download_type).read_bytes() == data

    @pytest.mark.parametrize("download_type", DOWNLOAD_TYPES)
    @needs_threads
    async def test_empty_file(
        self,
        async_transfer_manager: AsyncTransferManager,
        bucket: str,
        tmp_path: Path,
        download_type: Literal["range", "part"],
    ):
        source = random_file(tmp_path / "source", 0)
        await async_transfer_manager.upload(source, bucket, "empty.bin")
        await async_transfer_manager.download(
            bucket,
            "empty.bin",
            tmp_path / "destination",
            transfer_config_overrides={"multipart_download_type": download_type},
        )
        assert (tmp_path / "destination").read_bytes() == b""

    @needs_threads
    async def test_failed_upload_is_aborted(
        self, async_s3: AsyncS3Client, async_transfer_manager: AsyncTransferManager, bucket: str, tmp_path: Path
    ):
        source = random_file(tmp_path / "source", PART + 1)
        with pytest.raises(RuntimeError, match="lost"):
            async with async_transfer_manager.upload_iter(source, bucket, "failed.bin") as upload:
                async for _ in upload:
                    raise RuntimeError("lost after the first part")

        assert upload.upload_id is not None
        assert upload.output is None
        # no parts left behind to be billed for, and no object
        assert (await async_s3.list_multipart_uploads(bucket)).get("uploads", []) == []
        with pytest.raises(NotFound):
            await async_s3.head_object(bucket, "failed.bin")

    @needs_threads
    async def test_upload_left_early_is_aborted(
        self, async_s3: AsyncS3Client, async_transfer_manager: AsyncTransferManager, bucket: str, tmp_path: Path
    ):
        source = random_file(tmp_path / "source", PART + 1)
        async with async_transfer_manager.upload_iter(source, bucket, "partial.bin") as upload:
            async for _ in upload:
                break

        assert upload.output is None
        assert (await async_s3.list_multipart_uploads(bucket)).get("uploads", []) == []
        with pytest.raises(NotFound):
            await async_s3.head_object(bucket, "partial.bin")

    @pytest.mark.parametrize("download_type", DOWNLOAD_TYPES)
    @needs_threads
    async def test_object_replaced_mid_download_raises(
        self,
        async_s3: AsyncS3Client,
        async_transfer_manager: AsyncTransferManager,
        bucket: str,
        tmp_path: Path,
        download_type: Literal["range", "part"],
    ):
        source = random_file(tmp_path / "source", PART + 1)
        await async_transfer_manager.upload(source, bucket, "replaced.bin")

        # the second request is pinned to the first one's ETag, so the two versions are never stitched together
        with pytest.raises(ServiceError) as info:
            async for event in async_transfer_manager.download_iter(
                bucket, "replaced.bin", transfer_config_overrides={"multipart_download_type": download_type}
            ):
                if event.offset == 0:
                    await async_s3.put_object(bucket, "replaced.bin", body=b"x" * (PART + 1))
        assert info.value.code == "PreconditionFailed"

    @needs_threads
    async def test_failed_upload_resumes_from_its_checkpoint_alone(
        self,
        async_s3: AsyncS3Client,
        bucket: str,
        tmp_path: Path,
    ):
        # one part at a time, as the test checks which parts the resume sends
        manager = AsyncTransferManager(
            async_s3,
            target_part_size_bytes=PART,
            multipart_upload_threshold_bytes=PART,
            multipart_download_type="range",
            max_concurrency=1,
        )
        source = random_file(tmp_path / "source", 2 * PART + 1)
        checkpoint: UploadCheckpoint = {}
        upload = manager.upload_iter(
            source, bucket, "resumed.bin", content_type="video/mp4", metadata={"owner": "kar"}, checkpoint=checkpoint
        )
        with pytest.raises(RuntimeError, match="lost"):
            async with upload:
                async for _ in upload:
                    raise RuntimeError("lost after the first part")
        # the multipart upload stays open, and the checkpoint survives a JSON file
        uploads = (await async_s3.list_multipart_uploads(bucket)).get("uploads", [])
        assert [u.get("upload_id") for u in uploads] == [checkpoint.get("upload_id")]
        resumed: UploadCheckpoint = json.loads(json.dumps(checkpoint))

        # nothing but the checkpoint
        async with manager.resume_upload_iter(resumed) as upload:
            sent = [event.transferred_bytes async for event in upload]
        assert upload.output is not None

        # part 1 is not sent again
        assert sent == [2 * PART, 2 * PART + 1]
        assert upload.output["e_tag"].endswith('-3"'), "not the 3-part multipart upload"
        assert resumed == {}
        assert (await async_s3.list_multipart_uploads(bucket)).get("uploads", []) == []
        head = await async_s3.head_object(bucket, "resumed.bin")
        assert (head.get("content_type"), head.get("metadata")) == ("video/mp4", {"owner": "kar"})
        await manager.download(bucket, "resumed.bin", tmp_path / "destination")
        assert sha256_of(tmp_path / "destination") == sha256_of(source)

    @pytest.mark.parametrize("download_type", DOWNLOAD_TYPES)
    @needs_threads
    async def test_paused_download_resumes_from_its_checkpoint_alone(
        self,
        async_transfer_manager: AsyncTransferManager,
        bucket: str,
        tmp_path: Path,
        download_type: Literal["range", "part"],
    ):
        source = random_file(tmp_path / "source", 2 * PART + 1)
        await async_transfer_manager.upload(source, bucket, "paused.bin")
        destination = tmp_path / "destination"
        overrides: TransferConfig = {"multipart_download_type": download_type}
        checkpoint: DownloadCheckpoint = {}
        with destination.open("wb") as f:
            async for event in async_transfer_manager.download_iter(
                bucket, "paused.bin", transfer_config_overrides=overrides, checkpoint=checkpoint
            ):
                if event.offset >= PART:
                    break  # part 1 is written, part 2 has started
                f.seek(event.offset)
                f.write(event.data)
        assert (checkpoint.get("completed_parts"), checkpoint.get("transferred_bytes")) == ([1], PART)

        resumed: DownloadCheckpoint = json.loads(json.dumps(checkpoint))
        offsets = []
        with destination.open("r+b") as f:
            async for event in async_transfer_manager.resume_download_iter(resumed):
                offsets.append(event.offset)
                f.seek(event.offset)
                f.write(event.data)
        assert min(offsets) == PART, "part 1 was fetched again"
        assert resumed == {}
        assert sha256_of(destination) == sha256_of(source)

    @needs_threads
    async def test_upload_failing_again_on_resume_resumes_again(
        self,
        async_s3: AsyncS3Client,
        bucket: str,
        tmp_path: Path,
        monkeypatch: pytest.MonkeyPatch,
    ):
        # one part at a time, here and below, as the test picks the parts that fail
        manager = AsyncTransferManager(
            async_s3,
            target_part_size_bytes=PART,
            multipart_upload_threshold_bytes=PART,
            multipart_download_type="range",
            max_concurrency=1,
        )
        monkeypatch.chdir(tmp_path)
        source = random_file(Path("source"), 3 * PART + 1)  # relative: the checkpoint keeps it absolute
        sent = flaky(monkeypatch, async_s3, "upload_part", fail_on={2, 4})
        checkpoint: UploadCheckpoint = {}
        with pytest.raises(ConnectionError):
            await manager.upload(
                source,
                bucket,
                "twice.bin",
                content_type="text/plain",
                checkpoint=checkpoint,
            )
        resumed: UploadCheckpoint = json.loads(json.dumps(checkpoint))
        with pytest.raises(ConnectionError):
            await manager.resume_upload(resumed)

        # another process, in another directory and set up with other sizes: the checkpoint decides
        resumed = json.loads(json.dumps(resumed))
        (tmp_path / "elsewhere").mkdir()
        monkeypatch.chdir(tmp_path / "elsewhere")
        other = AsyncTransferManager(
            async_s3,
            target_part_size_bytes=2 * PART,
            multipart_upload_threshold_bytes=8 * PART,
            multipart_download_type="part",
            max_concurrency=1,
        )
        out = await other.resume_upload(resumed)

        assert [call["part_number"] for call in sent] == [1, 2, 3, 4], "a part went up twice"
        assert out["e_tag"].endswith('-4"')
        assert resumed == {}
        assert (await async_s3.list_multipart_uploads(bucket)).get("uploads", []) == []
        assert (await async_s3.head_object(bucket, "twice.bin")).get("content_type") == "text/plain"
        await other.download(bucket, "twice.bin", tmp_path / "destination")
        assert sha256_of(tmp_path / "destination") == sha256_of(tmp_path / "source")

    @needs_threads
    async def test_upload_failing_before_its_multipart_upload_exists_resumes_from_its_arguments(
        self,
        async_s3: AsyncS3Client,
        async_transfer_manager: AsyncTransferManager,
        bucket: str,
        tmp_path: Path,
        monkeypatch: pytest.MonkeyPatch,
    ):
        source = random_file(tmp_path / "source", PART + 1)
        flaky(monkeypatch, async_s3, "create_multipart_upload", fail_on={1})
        checkpoint: UploadCheckpoint = {}
        with pytest.raises(ConnectionError):
            await async_transfer_manager.upload(
                source,
                bucket,
                "unstarted.bin",
                content_type="video/mp4",
                metadata={"owner": "kar"},
                checkpoint=checkpoint,
            )
        assert "upload_id" not in checkpoint
        assert (await async_s3.list_multipart_uploads(bucket)).get("uploads", []) == []

        resumed: UploadCheckpoint = json.loads(json.dumps(checkpoint))
        out = await async_transfer_manager.resume_upload(resumed)
        assert out["e_tag"].endswith('-2"')
        assert resumed == {}
        head = await async_s3.head_object(bucket, "unstarted.bin")
        assert (head.get("content_type"), head.get("metadata")) == ("video/mp4", {"owner": "kar"})

    @needs_threads
    async def test_upload_in_one_request_resumes_and_empties_its_checkpoint(
        self,
        async_s3: AsyncS3Client,
        async_transfer_manager: AsyncTransferManager,
        bucket: str,
        tmp_path: Path,
        monkeypatch: pytest.MonkeyPatch,
    ):
        source = random_file(tmp_path / "source", PART - 1)
        flaky(monkeypatch, async_s3, "put_object", fail_on={1})
        checkpoint: UploadCheckpoint = {}
        with pytest.raises(ConnectionError):
            await async_transfer_manager.upload(
                source,
                bucket,
                "small.bin",
                content_type="text/plain",
                checkpoint=checkpoint,
            )

        resumed: UploadCheckpoint = json.loads(json.dumps(checkpoint))
        out = await async_transfer_manager.resume_upload(resumed)
        assert "-" not in out["e_tag"], "not a single put_object"
        assert resumed == {}, "a resume would upload the file again"
        assert (await async_s3.head_object(bucket, "small.bin")).get("content_type") == "text/plain"
        await async_transfer_manager.download(bucket, "small.bin", tmp_path / "destination")
        assert (tmp_path / "destination").read_bytes() == source.read_bytes()

    @pytest.mark.parametrize("new_size", [2 * PART + 1, PART - 1], ids=["same-size", "now-one-request"])
    @needs_threads
    async def test_resumed_upload_of_a_changed_source_starts_over(
        self,
        async_s3: AsyncS3Client,
        async_transfer_manager: AsyncTransferManager,
        bucket: str,
        tmp_path: Path,
        new_size: int,
    ):
        source = random_file(tmp_path / "source", 2 * PART + 1)
        checkpoint: UploadCheckpoint = {}
        upload = async_transfer_manager.upload_iter(
            source, bucket, "changed.bin", content_type="video/mp4", checkpoint=checkpoint
        )
        async with upload:
            async for _ in upload:
                break
        # new bytes; at the same size only the modification time tells
        random_file(source, new_size)

        resumed: UploadCheckpoint = json.loads(json.dumps(checkpoint))
        await async_transfer_manager.resume_upload(resumed)
        assert resumed == {}
        assert (await async_s3.list_multipart_uploads(bucket)).get("uploads", []) == [], "the stale upload is open"
        assert (await async_s3.head_object(bucket, "changed.bin")).get("content_type") == "video/mp4"
        await async_transfer_manager.download(bucket, "changed.bin", tmp_path / "destination")
        assert sha256_of(tmp_path / "destination") == sha256_of(source)

    @needs_threads
    async def test_changed_source_whose_restart_fails_too_can_still_be_aborted(
        self,
        async_s3: AsyncS3Client,
        async_transfer_manager: AsyncTransferManager,
        bucket: str,
        tmp_path: Path,
        monkeypatch: pytest.MonkeyPatch,
    ):
        source = random_file(tmp_path / "source", 2 * PART + 1)
        checkpoint: UploadCheckpoint = {}
        upload = async_transfer_manager.upload_iter(source, bucket, "restarted.bin", checkpoint=checkpoint)
        async with upload:
            async for _ in upload:
                break
        stale = checkpoint.get("upload_id")
        random_file(source, 2 * PART + 1)
        flaky(monkeypatch, async_s3, "upload_part", fail_on={1})

        resumed: UploadCheckpoint = json.loads(json.dumps(checkpoint))
        with pytest.raises(ConnectionError):
            await async_transfer_manager.resume_upload(resumed)
        # the stale upload is gone and the restart's is kept, with the arguments to finish it
        uploads = (await async_s3.list_multipart_uploads(bucket)).get("uploads", [])
        assert [u.get("upload_id") for u in uploads] == [resumed.get("upload_id")]
        assert resumed.get("upload_id") != stale

    @pytest.mark.parametrize("algorithm", ["CRC32", "SHA256"])
    @needs_threads
    async def test_resumed_upload_hands_back_the_checksums_of_the_parts_sent_before(
        self,
        async_s3: AsyncS3Client,
        async_transfer_manager: AsyncTransferManager,
        bucket: str,
        tmp_path: Path,
        monkeypatch: pytest.MonkeyPatch,
        algorithm: ChecksumAlgorithm,
    ):
        source = random_file(tmp_path / "source", 2 * PART + 1)
        flaky(monkeypatch, async_s3, "upload_part", fail_on={2})
        checkpoint: UploadCheckpoint = {}
        with pytest.raises(ConnectionError):
            await async_transfer_manager.upload(
                source,
                bucket,
                "checksum.bin",
                checksum_algorithm=algorithm,
                checkpoint=checkpoint,
            )

        # S3 refuses to complete the upload unless part 1's checksum, kept in the checkpoint, comes back too
        out = await async_transfer_manager.resume_upload(json.loads(json.dumps(checkpoint)))
        field = {"CRC32": "checksum_crc32", "SHA256": "checksum_sha256"}[algorithm]
        assert out.get(field) == composite_checksum(algorithm, source.read_bytes())

    @needs_threads
    async def test_resume_of_an_upload_s3_no_longer_has_is_refused(
        self, async_s3: AsyncS3Client, async_transfer_manager: AsyncTransferManager, bucket: str, tmp_path: Path
    ):
        source = random_file(tmp_path / "source", 2 * PART + 1)
        checkpoint: UploadCheckpoint = {}
        upload = async_transfer_manager.upload_iter(source, bucket, "expired.bin", checkpoint=checkpoint)
        async with upload:
            async for _ in upload:
                break
        # as a lifecycle rule that aborts incomplete multipart uploads would
        await async_s3.abort_multipart_upload(bucket, "expired.bin", upload_id=checkpoint["upload_id"])

        with pytest.raises(ServiceError) as info:
            await async_transfer_manager.resume_upload(checkpoint)
        assert info.value.code == "NoSuchUpload"

    @pytest.mark.parametrize("fail_on", [1, 2], ids=["before-the-size-is-known", "after-part-1"])
    @pytest.mark.parametrize("download_type", DOWNLOAD_TYPES)
    @needs_threads
    async def test_failed_download_resumes_into_the_same_file(
        self,
        async_s3: AsyncS3Client,
        async_transfer_manager: AsyncTransferManager,
        bucket: str,
        tmp_path: Path,
        monkeypatch: pytest.MonkeyPatch,
        download_type: Literal["range", "part"],
        fail_on: int,
    ):
        source = random_file(tmp_path / "source", 2 * PART + 1)
        await async_transfer_manager.upload(source, bucket, "flaky.bin")
        fetched = flaky(monkeypatch, async_s3, "get_object", fail_on={fail_on})
        monkeypatch.chdir(tmp_path)
        checkpoint: DownloadCheckpoint = {}
        # one part at a time, here and below, as the order of the requests is checked
        with pytest.raises(ConnectionError):
            await async_transfer_manager.download(
                bucket,
                "flaky.bin",
                "destination",  # relative: the checkpoint keeps it absolute
                transfer_config_overrides={"multipart_download_type": download_type, "max_concurrency": 1},
                checkpoint=checkpoint,
            )
        assert len(fetched) == fail_on - 1

        # another process, in another directory and set up for the other mode: the checkpoint decides
        resumed: DownloadCheckpoint = json.loads(json.dumps(checkpoint))
        (tmp_path / "elsewhere").mkdir()
        monkeypatch.chdir(tmp_path / "elsewhere")
        other = AsyncTransferManager(
            async_s3,
            target_part_size_bytes=2 * PART,
            multipart_upload_threshold_bytes=PART,
            multipart_download_type="part" if download_type == "range" else "range",
            max_concurrency=1,
        )
        await other.resume_download(resumed)

        # parts 1 to 3 of 5 MiB, each fetched once, in the mode the download started in
        if download_type == "range":
            asked = [call.get("range") for call in fetched]
            assert asked == [f"bytes={start}-{start + PART - 1}" for start in (0, PART, 2 * PART)]
        else:
            assert [call.get("part_number") for call in fetched] == [1, 2, 3]
        assert resumed == {}
        assert sha256_of(tmp_path / "destination") == sha256_of(source)
        assert not (tmp_path / "elsewhere" / "destination").exists()

    @pytest.mark.parametrize("download_type", DOWNLOAD_TYPES)
    @needs_threads
    async def test_resumed_download_of_a_replaced_object_is_refused(
        self,
        async_s3: AsyncS3Client,
        async_transfer_manager: AsyncTransferManager,
        bucket: str,
        tmp_path: Path,
        download_type: Literal["range", "part"],
    ):
        source = random_file(tmp_path / "source", 2 * PART + 1)
        await async_transfer_manager.upload(source, bucket, "replaced.bin")
        checkpoint: DownloadCheckpoint = {}
        async for event in async_transfer_manager.download_iter(
            bucket,
            "replaced.bin",
            transfer_config_overrides={"multipart_download_type": download_type},
            checkpoint=checkpoint,
        ):
            if event.offset >= PART:
                break  # part 1 is taken, part 2 has started
        await async_s3.put_object(bucket, "replaced.bin", body=b"x" * (2 * PART + 1))

        # the resume is pinned to the first version's ETag, so the two are never stitched together
        with pytest.raises(ServiceError) as info:
            async for _ in async_transfer_manager.resume_download_iter(json.loads(json.dumps(checkpoint))):
                pass
        assert info.value.code == "PreconditionFailed"

    @needs_threads
    async def test_directory_round_trips_through_upload_and_download(
        self, async_s3: AsyncS3Client, async_transfer_manager: AsyncTransferManager, bucket: str, tmp_path: Path
    ):
        source = tmp_path / "source"
        (source / "photos" / "2026").mkdir(parents=True)
        random_file(source / "notes.txt", 10)
        random_file(source / "photos" / "cat.jpg", PART + 1)  # goes up in parts
        random_file(source / "photos" / "2026" / "dog.jpg", 1)

        assert await async_transfer_manager.upload_directory(source, bucket, prefix="backup") == []
        restored = tmp_path / "restored"
        assert await async_transfer_manager.download_directory(bucket, restored, prefix="backup/") == []

        listed = await async_s3.list_objects_v2(bucket)
        assert sorted(item.get("key") for item in listed.get("contents", [])) == [
            "backup/notes.txt",
            "backup/photos/2026/dog.jpg",
            "backup/photos/cat.jpg",
        ]
        assert digests(restored) == digests(source)

    @needs_threads
    async def test_directory_download_carries_on_past_a_failed_object(
        self, async_s3: AsyncS3Client, async_transfer_manager: AsyncTransferManager, bucket: str, tmp_path: Path
    ):
        for key in ("a.txt", "b.txt", "c.txt"):
            await async_s3.put_object(bucket, key, body=key.encode())

        def stale(request: DownloadRequest) -> DownloadRequest:
            if request["key"] == "b.txt":
                request["if_match"] = '"stale"'
            return request

        out = tmp_path / "out"
        failed = await async_transfer_manager.download_directory(bucket, out, transform=stale)

        assert [failure.request["key"] for failure in failed] == ["b.txt"]
        assert isinstance(failed[0].error, ServiceError)
        assert failed[0].error.code == "PreconditionFailed"
        # the failed file is not left behind half written
        assert sorted(path.name for path in out.iterdir()) == ["a.txt", "c.txt"]

    @needs_threads
    async def test_directory_iter_hands_out_transfers_with_their_own_events(
        self, async_transfer_manager: AsyncTransferManager, bucket: str, tmp_path: Path
    ):
        source = tmp_path / "source"
        source.mkdir()
        random_file(source / "big.bin", PART + 1)
        random_file(source / "small.bin", 10)

        sent: dict[str, list[int]] = {}
        # one part at a time, as the order of the events is checked
        overrides: TransferConfig = {"max_concurrency": 1}
        async for upload in async_transfer_manager.upload_directory_iter(
            source,
            bucket,
            transfer_config_overrides=overrides,
        ):
            async with upload:
                sent[upload.request["key"]] = [event.transferred_bytes async for event in upload]
        received: dict[str, int] = {}
        async for download in async_transfer_manager.download_directory_iter(bucket, tmp_path / "out"):
            async with download:
                received[download.request["key"]] = [event.transferred_bytes async for event in download][-1]

        assert sent == {"big.bin": [PART, PART + 1], "small.bin": [10]}
        assert received == {"big.bin": PART + 1, "small.bin": 10}
        assert digests(tmp_path / "out") == digests(source)

    @pytest.mark.parametrize("max_concurrency", [1, 4])
    @needs_threads
    async def test_multipart_object_round_trips_at_any_concurrency(
        self,
        async_s3: AsyncS3Client,
        bucket: str,
        tmp_path: Path,
        max_concurrency: int,
    ):
        manager = AsyncTransferManager(
            async_s3,
            target_part_size_bytes=PART,
            multipart_upload_threshold_bytes=PART,
            max_concurrency=max_concurrency,
        )
        source = random_file(tmp_path / "source", 3 * PART + 17)
        out = await manager.upload(source, bucket, "parts.bin")
        assert out["e_tag"].endswith('-4"'), "not a 4-part multipart upload"

        # in part mode RustFS doesn't say how many parts there are, unlike AWS
        for download_type in DOWNLOAD_TYPES:
            await manager.download(
                bucket,
                "parts.bin",
                tmp_path / download_type,
                transfer_config_overrides={"multipart_download_type": download_type},
            )
            assert sha256_of(tmp_path / download_type) == sha256_of(source)

    @pytest.mark.parametrize("download_type", DOWNLOAD_TYPES)
    @needs_threads
    async def test_entered_download_iter_gives_every_chunk_with_its_offset(
        self,
        async_s3: AsyncS3Client,
        bucket: str,
        tmp_path: Path,
        download_type: Literal["range", "part"],
    ):
        manager = AsyncTransferManager(
            async_s3,
            target_part_size_bytes=PART,
            multipart_upload_threshold_bytes=PART,
            multipart_download_type=download_type,
            max_concurrency=4,
        )
        source = random_file(tmp_path / "source", 3 * PART + 17)
        await manager.upload(source, bucket, "entered.bin")

        received: dict[int, bytes] = {}
        async with manager.download_iter(bucket, "entered.bin") as events:
            async for event in events:
                assert event.offset not in received
                received[event.offset] = event.data
                assert event.transferred_bytes == sum(len(data) for data in received.values())

        # the chunks come in any order
        assert b"".join(received[offset] for offset in sorted(received)) == source.read_bytes()

    @needs_threads
    async def test_directory_of_more_multipart_files_than_requests_at_once_round_trips(
        self,
        async_s3: AsyncS3Client,
        bucket: str,
        tmp_path: Path,
    ):
        manager = AsyncTransferManager(
            async_s3,
            target_part_size_bytes=PART,
            multipart_upload_threshold_bytes=PART,
            multipart_download_type="range",
            max_concurrency=2,
        )
        source = tmp_path / "source"
        source.mkdir()
        for i in range(5):
            random_file(source / f"{i}.bin", PART + 1 + i)

        assert await manager.upload_directory(source, bucket) == []
        assert await manager.download_directory(bucket, tmp_path / "restored") == []
        assert digests(tmp_path / "restored") == digests(source)


class TestTransferManager:  # unasync: generated
    @needs_threads
    def test_large_file_round_trips_without_being_held_in_memory(
        self, transfer_manager: TransferManager, bucket: str, large_file: Path, tmp_path: Path
    ):
        tracemalloc.start()
        try:
            # one part at a time, as every part in flight is in memory
            out = transfer_manager.upload(
                large_file,
                bucket,
                "large.bin",
                transfer_config_overrides={"max_concurrency": 1},
            )
            for download_type in DOWNLOAD_TYPES:
                transfer_manager.download(
                    bucket,
                    "large.bin",
                    tmp_path / download_type,
                    transfer_config_overrides={"multipart_download_type": download_type, "max_concurrency": 1},
                )
            peak = tracemalloc.get_traced_memory()[1]
        finally:
            tracemalloc.stop()

        assert out["e_tag"].endswith('-13"'), "not a 13-part multipart upload"
        for download_type in DOWNLOAD_TYPES:
            assert (tmp_path / download_type).stat().st_size == LARGE
            assert sha256_of(tmp_path / download_type) == sha256_of(large_file)
        assert peak < 4 * PART, f"{peak / MiB:.1f} MiB allocated for a {LARGE / MiB:.0f} MiB file"

    @pytest.mark.parametrize(
        ("size", "parts"),
        [
            pytest.param(PART - 1, None, id="below-threshold"),
            pytest.param(PART, [PART], id="exactly-one-part"),
            pytest.param(PART + 1, [PART, 1], id="one-byte-last-part"),
        ],
    )
    @needs_threads
    def test_part_boundaries(
        self,
        transfer_manager: TransferManager,
        bucket: str,
        tmp_path: Path,
        size: int,
        parts: list[int] | None,
    ):
        source = random_file(tmp_path / "source", size)
        # one part at a time, as the order of the events is checked
        overrides: TransferConfig = {"max_concurrency": 1}
        with transfer_manager.upload_iter(
            source,
            bucket,
            "boundary.bin",
            transfer_config_overrides=overrides,
        ) as upload:
            events = [event for event in upload]

        assert upload.output is not None
        if parts is None:
            # a single put_object: no upload to complete and a plain MD5 ETag
            assert upload.upload_id is None
            assert "-" not in upload.output["e_tag"]
            assert events == [Transferred(size, size, size)]
        else:
            assert upload.output["e_tag"].endswith(f'-{len(parts)}"')
            sent = [sum(parts[: i + 1]) for i in range(len(parts))]
            assert events == [Transferred(part, done, size) for part, done in zip(parts, sent)]

        for download_type in DOWNLOAD_TYPES:
            transfer_manager.download(
                bucket,
                "boundary.bin",
                tmp_path / download_type,
                transfer_config_overrides={"multipart_download_type": download_type},
            )
            assert (tmp_path / download_type).read_bytes() == source.read_bytes()

    @pytest.mark.parametrize("download_type", DOWNLOAD_TYPES)
    @needs_threads
    def test_download_iter_yields_the_object_in_order(
        self,
        transfer_manager: TransferManager,
        bucket: str,
        tmp_path: Path,
        download_type: Literal["range", "part"],
    ):
        data = random_file(tmp_path / "source", 2 * PART + 17).read_bytes()
        transfer_manager.upload(tmp_path / "source", bucket, "ordered.bin")

        # 3 MiB ranges cut across the 5 MiB parts the object was stored in
        events = [
            event
            for event in transfer_manager.download_iter(
                bucket,
                "ordered.bin",
                transfer_config_overrides={"multipart_download_type": download_type, "target_part_size_bytes": 3 * MiB},
            )
        ]

        assert b"".join(event.data for event in events) == data
        offset = 0
        for event in events:
            assert (event.offset, event.total_bytes) == (offset, len(data))
            offset += len(event.data)
            assert event.transferred_bytes == offset

    @pytest.mark.parametrize("algorithm", ["CRC32", "SHA256", "CRC64NVME"])
    @needs_threads
    def test_multipart_upload_with_checksum(
        self,
        transfer_manager: TransferManager,
        bucket: str,
        tmp_path: Path,
        algorithm: ChecksumAlgorithm,
    ):
        source = random_file(tmp_path / "source", PART + 1)
        data = source.read_bytes()

        # S3 refuses to complete the upload unless every part's checksum comes back with it
        out = transfer_manager.upload(source, bucket, "checksum.bin", checksum_algorithm=algorithm)

        field = {"CRC32": "checksum_crc32", "SHA256": "checksum_sha256", "CRC64NVME": "checksum_crc64_nvme"}[algorithm]
        assert out.get(field)
        if composite_checksum(algorithm, data) is not None:
            assert out.get(field) == composite_checksum(algorithm, data)
        # a range or a part carries no checksum of the whole object for the client to verify
        for download_type in DOWNLOAD_TYPES:
            transfer_manager.download(
                bucket,
                "checksum.bin",
                tmp_path / download_type,
                checksum_mode="ENABLED",
                transfer_config_overrides={"multipart_download_type": download_type},
            )
            assert (tmp_path / download_type).read_bytes() == data

    @pytest.mark.parametrize("download_type", DOWNLOAD_TYPES)
    @needs_threads
    def test_empty_file(
        self,
        transfer_manager: TransferManager,
        bucket: str,
        tmp_path: Path,
        download_type: Literal["range", "part"],
    ):
        source = random_file(tmp_path / "source", 0)
        transfer_manager.upload(source, bucket, "empty.bin")
        transfer_manager.download(
            bucket,
            "empty.bin",
            tmp_path / "destination",
            transfer_config_overrides={"multipart_download_type": download_type},
        )
        assert (tmp_path / "destination").read_bytes() == b""

    @needs_threads
    def test_failed_upload_is_aborted(
        self, s3: S3Client, transfer_manager: TransferManager, bucket: str, tmp_path: Path
    ):
        source = random_file(tmp_path / "source", PART + 1)
        with pytest.raises(RuntimeError, match="lost"):
            with transfer_manager.upload_iter(source, bucket, "failed.bin") as upload:
                for _ in upload:
                    raise RuntimeError("lost after the first part")

        assert upload.upload_id is not None
        assert upload.output is None
        # no parts left behind to be billed for, and no object
        assert (s3.list_multipart_uploads(bucket)).get("uploads", []) == []
        with pytest.raises(NotFound):
            s3.head_object(bucket, "failed.bin")

    @needs_threads
    def test_upload_left_early_is_aborted(
        self, s3: S3Client, transfer_manager: TransferManager, bucket: str, tmp_path: Path
    ):
        source = random_file(tmp_path / "source", PART + 1)
        with transfer_manager.upload_iter(source, bucket, "partial.bin") as upload:
            for _ in upload:
                break

        assert upload.output is None
        assert (s3.list_multipart_uploads(bucket)).get("uploads", []) == []
        with pytest.raises(NotFound):
            s3.head_object(bucket, "partial.bin")

    @pytest.mark.parametrize("download_type", DOWNLOAD_TYPES)
    @needs_threads
    def test_object_replaced_mid_download_raises(
        self,
        s3: S3Client,
        transfer_manager: TransferManager,
        bucket: str,
        tmp_path: Path,
        download_type: Literal["range", "part"],
    ):
        source = random_file(tmp_path / "source", PART + 1)
        transfer_manager.upload(source, bucket, "replaced.bin")

        # the second request is pinned to the first one's ETag, so the two versions are never stitched together
        with pytest.raises(ServiceError) as info:
            for event in transfer_manager.download_iter(
                bucket, "replaced.bin", transfer_config_overrides={"multipart_download_type": download_type}
            ):
                if event.offset == 0:
                    s3.put_object(bucket, "replaced.bin", body=b"x" * (PART + 1))
        assert info.value.code == "PreconditionFailed"

    @needs_threads
    def test_failed_upload_resumes_from_its_checkpoint_alone(
        self,
        s3: S3Client,
        bucket: str,
        tmp_path: Path,
    ):
        # one part at a time, as the test checks which parts the resume sends
        manager = TransferManager(
            s3,
            target_part_size_bytes=PART,
            multipart_upload_threshold_bytes=PART,
            multipart_download_type="range",
            max_concurrency=1,
        )
        source = random_file(tmp_path / "source", 2 * PART + 1)
        checkpoint: UploadCheckpoint = {}
        upload = manager.upload_iter(
            source, bucket, "resumed.bin", content_type="video/mp4", metadata={"owner": "kar"}, checkpoint=checkpoint
        )
        with pytest.raises(RuntimeError, match="lost"):
            with upload:
                for _ in upload:
                    raise RuntimeError("lost after the first part")
        # the multipart upload stays open, and the checkpoint survives a JSON file
        uploads = (s3.list_multipart_uploads(bucket)).get("uploads", [])
        assert [u.get("upload_id") for u in uploads] == [checkpoint.get("upload_id")]
        resumed: UploadCheckpoint = json.loads(json.dumps(checkpoint))

        # nothing but the checkpoint
        with manager.resume_upload_iter(resumed) as upload:
            sent = [event.transferred_bytes for event in upload]
        assert upload.output is not None

        # part 1 is not sent again
        assert sent == [2 * PART, 2 * PART + 1]
        assert upload.output["e_tag"].endswith('-3"'), "not the 3-part multipart upload"
        assert resumed == {}
        assert (s3.list_multipart_uploads(bucket)).get("uploads", []) == []
        head = s3.head_object(bucket, "resumed.bin")
        assert (head.get("content_type"), head.get("metadata")) == ("video/mp4", {"owner": "kar"})
        manager.download(bucket, "resumed.bin", tmp_path / "destination")
        assert sha256_of(tmp_path / "destination") == sha256_of(source)

    @pytest.mark.parametrize("download_type", DOWNLOAD_TYPES)
    @needs_threads
    def test_paused_download_resumes_from_its_checkpoint_alone(
        self,
        transfer_manager: TransferManager,
        bucket: str,
        tmp_path: Path,
        download_type: Literal["range", "part"],
    ):
        source = random_file(tmp_path / "source", 2 * PART + 1)
        transfer_manager.upload(source, bucket, "paused.bin")
        destination = tmp_path / "destination"
        overrides: TransferConfig = {"multipart_download_type": download_type}
        checkpoint: DownloadCheckpoint = {}
        with destination.open("wb") as f:
            for event in transfer_manager.download_iter(
                bucket, "paused.bin", transfer_config_overrides=overrides, checkpoint=checkpoint
            ):
                if event.offset >= PART:
                    break  # part 1 is written, part 2 has started
                f.seek(event.offset)
                f.write(event.data)
        assert (checkpoint.get("completed_parts"), checkpoint.get("transferred_bytes")) == ([1], PART)

        resumed: DownloadCheckpoint = json.loads(json.dumps(checkpoint))
        offsets = []
        with destination.open("r+b") as f:
            for event in transfer_manager.resume_download_iter(resumed):
                offsets.append(event.offset)
                f.seek(event.offset)
                f.write(event.data)
        assert min(offsets) == PART, "part 1 was fetched again"
        assert resumed == {}
        assert sha256_of(destination) == sha256_of(source)

    @needs_threads
    def test_upload_failing_again_on_resume_resumes_again(
        self,
        s3: S3Client,
        bucket: str,
        tmp_path: Path,
        monkeypatch: pytest.MonkeyPatch,
    ):
        # one part at a time, here and below, as the test picks the parts that fail
        manager = TransferManager(
            s3,
            target_part_size_bytes=PART,
            multipart_upload_threshold_bytes=PART,
            multipart_download_type="range",
            max_concurrency=1,
        )
        monkeypatch.chdir(tmp_path)
        source = random_file(Path("source"), 3 * PART + 1)  # relative: the checkpoint keeps it absolute
        sent = flaky(monkeypatch, s3, "upload_part", fail_on={2, 4})
        checkpoint: UploadCheckpoint = {}
        with pytest.raises(ConnectionError):
            manager.upload(
                source,
                bucket,
                "twice.bin",
                content_type="text/plain",
                checkpoint=checkpoint,
            )
        resumed: UploadCheckpoint = json.loads(json.dumps(checkpoint))
        with pytest.raises(ConnectionError):
            manager.resume_upload(resumed)

        # another process, in another directory and set up with other sizes: the checkpoint decides
        resumed = json.loads(json.dumps(resumed))
        (tmp_path / "elsewhere").mkdir()
        monkeypatch.chdir(tmp_path / "elsewhere")
        other = TransferManager(
            s3,
            target_part_size_bytes=2 * PART,
            multipart_upload_threshold_bytes=8 * PART,
            multipart_download_type="part",
            max_concurrency=1,
        )
        out = other.resume_upload(resumed)

        assert [call["part_number"] for call in sent] == [1, 2, 3, 4], "a part went up twice"
        assert out["e_tag"].endswith('-4"')
        assert resumed == {}
        assert (s3.list_multipart_uploads(bucket)).get("uploads", []) == []
        assert (s3.head_object(bucket, "twice.bin")).get("content_type") == "text/plain"
        other.download(bucket, "twice.bin", tmp_path / "destination")
        assert sha256_of(tmp_path / "destination") == sha256_of(tmp_path / "source")

    @needs_threads
    def test_upload_failing_before_its_multipart_upload_exists_resumes_from_its_arguments(
        self,
        s3: S3Client,
        transfer_manager: TransferManager,
        bucket: str,
        tmp_path: Path,
        monkeypatch: pytest.MonkeyPatch,
    ):
        source = random_file(tmp_path / "source", PART + 1)
        flaky(monkeypatch, s3, "create_multipart_upload", fail_on={1})
        checkpoint: UploadCheckpoint = {}
        with pytest.raises(ConnectionError):
            transfer_manager.upload(
                source,
                bucket,
                "unstarted.bin",
                content_type="video/mp4",
                metadata={"owner": "kar"},
                checkpoint=checkpoint,
            )
        assert "upload_id" not in checkpoint
        assert (s3.list_multipart_uploads(bucket)).get("uploads", []) == []

        resumed: UploadCheckpoint = json.loads(json.dumps(checkpoint))
        out = transfer_manager.resume_upload(resumed)
        assert out["e_tag"].endswith('-2"')
        assert resumed == {}
        head = s3.head_object(bucket, "unstarted.bin")
        assert (head.get("content_type"), head.get("metadata")) == ("video/mp4", {"owner": "kar"})

    @needs_threads
    def test_upload_in_one_request_resumes_and_empties_its_checkpoint(
        self,
        s3: S3Client,
        transfer_manager: TransferManager,
        bucket: str,
        tmp_path: Path,
        monkeypatch: pytest.MonkeyPatch,
    ):
        source = random_file(tmp_path / "source", PART - 1)
        flaky(monkeypatch, s3, "put_object", fail_on={1})
        checkpoint: UploadCheckpoint = {}
        with pytest.raises(ConnectionError):
            transfer_manager.upload(
                source,
                bucket,
                "small.bin",
                content_type="text/plain",
                checkpoint=checkpoint,
            )

        resumed: UploadCheckpoint = json.loads(json.dumps(checkpoint))
        out = transfer_manager.resume_upload(resumed)
        assert "-" not in out["e_tag"], "not a single put_object"
        assert resumed == {}, "a resume would upload the file again"
        assert (s3.head_object(bucket, "small.bin")).get("content_type") == "text/plain"
        transfer_manager.download(bucket, "small.bin", tmp_path / "destination")
        assert (tmp_path / "destination").read_bytes() == source.read_bytes()

    @pytest.mark.parametrize("new_size", [2 * PART + 1, PART - 1], ids=["same-size", "now-one-request"])
    @needs_threads
    def test_resumed_upload_of_a_changed_source_starts_over(
        self,
        s3: S3Client,
        transfer_manager: TransferManager,
        bucket: str,
        tmp_path: Path,
        new_size: int,
    ):
        source = random_file(tmp_path / "source", 2 * PART + 1)
        checkpoint: UploadCheckpoint = {}
        upload = transfer_manager.upload_iter(
            source, bucket, "changed.bin", content_type="video/mp4", checkpoint=checkpoint
        )
        with upload:
            for _ in upload:
                break
        # new bytes; at the same size only the modification time tells
        random_file(source, new_size)

        resumed: UploadCheckpoint = json.loads(json.dumps(checkpoint))
        transfer_manager.resume_upload(resumed)
        assert resumed == {}
        assert (s3.list_multipart_uploads(bucket)).get("uploads", []) == [], "the stale upload is open"
        assert (s3.head_object(bucket, "changed.bin")).get("content_type") == "video/mp4"
        transfer_manager.download(bucket, "changed.bin", tmp_path / "destination")
        assert sha256_of(tmp_path / "destination") == sha256_of(source)

    @needs_threads
    def test_changed_source_whose_restart_fails_too_can_still_be_aborted(
        self,
        s3: S3Client,
        transfer_manager: TransferManager,
        bucket: str,
        tmp_path: Path,
        monkeypatch: pytest.MonkeyPatch,
    ):
        source = random_file(tmp_path / "source", 2 * PART + 1)
        checkpoint: UploadCheckpoint = {}
        upload = transfer_manager.upload_iter(source, bucket, "restarted.bin", checkpoint=checkpoint)
        with upload:
            for _ in upload:
                break
        stale = checkpoint.get("upload_id")
        random_file(source, 2 * PART + 1)
        flaky(monkeypatch, s3, "upload_part", fail_on={1})

        resumed: UploadCheckpoint = json.loads(json.dumps(checkpoint))
        with pytest.raises(ConnectionError):
            transfer_manager.resume_upload(resumed)
        # the stale upload is gone and the restart's is kept, with the arguments to finish it
        uploads = (s3.list_multipart_uploads(bucket)).get("uploads", [])
        assert [u.get("upload_id") for u in uploads] == [resumed.get("upload_id")]
        assert resumed.get("upload_id") != stale

    @pytest.mark.parametrize("algorithm", ["CRC32", "SHA256"])
    @needs_threads
    def test_resumed_upload_hands_back_the_checksums_of_the_parts_sent_before(
        self,
        s3: S3Client,
        transfer_manager: TransferManager,
        bucket: str,
        tmp_path: Path,
        monkeypatch: pytest.MonkeyPatch,
        algorithm: ChecksumAlgorithm,
    ):
        source = random_file(tmp_path / "source", 2 * PART + 1)
        flaky(monkeypatch, s3, "upload_part", fail_on={2})
        checkpoint: UploadCheckpoint = {}
        with pytest.raises(ConnectionError):
            transfer_manager.upload(
                source,
                bucket,
                "checksum.bin",
                checksum_algorithm=algorithm,
                checkpoint=checkpoint,
            )

        # S3 refuses to complete the upload unless part 1's checksum, kept in the checkpoint, comes back too
        out = transfer_manager.resume_upload(json.loads(json.dumps(checkpoint)))
        field = {"CRC32": "checksum_crc32", "SHA256": "checksum_sha256"}[algorithm]
        assert out.get(field) == composite_checksum(algorithm, source.read_bytes())

    @needs_threads
    def test_resume_of_an_upload_s3_no_longer_has_is_refused(
        self, s3: S3Client, transfer_manager: TransferManager, bucket: str, tmp_path: Path
    ):
        source = random_file(tmp_path / "source", 2 * PART + 1)
        checkpoint: UploadCheckpoint = {}
        upload = transfer_manager.upload_iter(source, bucket, "expired.bin", checkpoint=checkpoint)
        with upload:
            for _ in upload:
                break
        # as a lifecycle rule that aborts incomplete multipart uploads would
        s3.abort_multipart_upload(bucket, "expired.bin", upload_id=checkpoint["upload_id"])

        with pytest.raises(ServiceError) as info:
            transfer_manager.resume_upload(checkpoint)
        assert info.value.code == "NoSuchUpload"

    @pytest.mark.parametrize("fail_on", [1, 2], ids=["before-the-size-is-known", "after-part-1"])
    @pytest.mark.parametrize("download_type", DOWNLOAD_TYPES)
    @needs_threads
    def test_failed_download_resumes_into_the_same_file(
        self,
        s3: S3Client,
        transfer_manager: TransferManager,
        bucket: str,
        tmp_path: Path,
        monkeypatch: pytest.MonkeyPatch,
        download_type: Literal["range", "part"],
        fail_on: int,
    ):
        source = random_file(tmp_path / "source", 2 * PART + 1)
        transfer_manager.upload(source, bucket, "flaky.bin")
        fetched = flaky(monkeypatch, s3, "get_object", fail_on={fail_on})
        monkeypatch.chdir(tmp_path)
        checkpoint: DownloadCheckpoint = {}
        # one part at a time, here and below, as the order of the requests is checked
        with pytest.raises(ConnectionError):
            transfer_manager.download(
                bucket,
                "flaky.bin",
                "destination",  # relative: the checkpoint keeps it absolute
                transfer_config_overrides={"multipart_download_type": download_type, "max_concurrency": 1},
                checkpoint=checkpoint,
            )
        assert len(fetched) == fail_on - 1

        # another process, in another directory and set up for the other mode: the checkpoint decides
        resumed: DownloadCheckpoint = json.loads(json.dumps(checkpoint))
        (tmp_path / "elsewhere").mkdir()
        monkeypatch.chdir(tmp_path / "elsewhere")
        other = TransferManager(
            s3,
            target_part_size_bytes=2 * PART,
            multipart_upload_threshold_bytes=PART,
            multipart_download_type="part" if download_type == "range" else "range",
            max_concurrency=1,
        )
        other.resume_download(resumed)

        # parts 1 to 3 of 5 MiB, each fetched once, in the mode the download started in
        if download_type == "range":
            asked = [call.get("range") for call in fetched]
            assert asked == [f"bytes={start}-{start + PART - 1}" for start in (0, PART, 2 * PART)]
        else:
            assert [call.get("part_number") for call in fetched] == [1, 2, 3]
        assert resumed == {}
        assert sha256_of(tmp_path / "destination") == sha256_of(source)
        assert not (tmp_path / "elsewhere" / "destination").exists()

    @pytest.mark.parametrize("download_type", DOWNLOAD_TYPES)
    @needs_threads
    def test_resumed_download_of_a_replaced_object_is_refused(
        self,
        s3: S3Client,
        transfer_manager: TransferManager,
        bucket: str,
        tmp_path: Path,
        download_type: Literal["range", "part"],
    ):
        source = random_file(tmp_path / "source", 2 * PART + 1)
        transfer_manager.upload(source, bucket, "replaced.bin")
        checkpoint: DownloadCheckpoint = {}
        for event in transfer_manager.download_iter(
            bucket,
            "replaced.bin",
            transfer_config_overrides={"multipart_download_type": download_type},
            checkpoint=checkpoint,
        ):
            if event.offset >= PART:
                break  # part 1 is taken, part 2 has started
        s3.put_object(bucket, "replaced.bin", body=b"x" * (2 * PART + 1))

        # the resume is pinned to the first version's ETag, so the two are never stitched together
        with pytest.raises(ServiceError) as info:
            for _ in transfer_manager.resume_download_iter(json.loads(json.dumps(checkpoint))):
                pass
        assert info.value.code == "PreconditionFailed"

    @needs_threads
    def test_directory_round_trips_through_upload_and_download(
        self, s3: S3Client, transfer_manager: TransferManager, bucket: str, tmp_path: Path
    ):
        source = tmp_path / "source"
        (source / "photos" / "2026").mkdir(parents=True)
        random_file(source / "notes.txt", 10)
        random_file(source / "photos" / "cat.jpg", PART + 1)  # goes up in parts
        random_file(source / "photos" / "2026" / "dog.jpg", 1)

        assert transfer_manager.upload_directory(source, bucket, prefix="backup") == []
        restored = tmp_path / "restored"
        assert transfer_manager.download_directory(bucket, restored, prefix="backup/") == []

        listed = s3.list_objects_v2(bucket)
        assert sorted(item.get("key") for item in listed.get("contents", [])) == [
            "backup/notes.txt",
            "backup/photos/2026/dog.jpg",
            "backup/photos/cat.jpg",
        ]
        assert digests(restored) == digests(source)

    @needs_threads
    def test_directory_download_carries_on_past_a_failed_object(
        self, s3: S3Client, transfer_manager: TransferManager, bucket: str, tmp_path: Path
    ):
        for key in ("a.txt", "b.txt", "c.txt"):
            s3.put_object(bucket, key, body=key.encode())

        def stale(request: DownloadRequest) -> DownloadRequest:
            if request["key"] == "b.txt":
                request["if_match"] = '"stale"'
            return request

        out = tmp_path / "out"
        failed = transfer_manager.download_directory(bucket, out, transform=stale)

        assert [failure.request["key"] for failure in failed] == ["b.txt"]
        assert isinstance(failed[0].error, ServiceError)
        assert failed[0].error.code == "PreconditionFailed"
        # the failed file is not left behind half written
        assert sorted(path.name for path in out.iterdir()) == ["a.txt", "c.txt"]

    @needs_threads
    def test_directory_iter_hands_out_transfers_with_their_own_events(
        self, transfer_manager: TransferManager, bucket: str, tmp_path: Path
    ):
        source = tmp_path / "source"
        source.mkdir()
        random_file(source / "big.bin", PART + 1)
        random_file(source / "small.bin", 10)

        sent: dict[str, list[int]] = {}
        # one part at a time, as the order of the events is checked
        overrides: TransferConfig = {"max_concurrency": 1}
        for upload in transfer_manager.upload_directory_iter(
            source,
            bucket,
            transfer_config_overrides=overrides,
        ):
            with upload:
                sent[upload.request["key"]] = [event.transferred_bytes for event in upload]
        received: dict[str, int] = {}
        for download in transfer_manager.download_directory_iter(bucket, tmp_path / "out"):
            with download:
                received[download.request["key"]] = [event.transferred_bytes for event in download][-1]

        assert sent == {"big.bin": [PART, PART + 1], "small.bin": [10]}
        assert received == {"big.bin": PART + 1, "small.bin": 10}
        assert digests(tmp_path / "out") == digests(source)

    @pytest.mark.parametrize("max_concurrency", [1, 4])
    @needs_threads
    def test_multipart_object_round_trips_at_any_concurrency(
        self,
        s3: S3Client,
        bucket: str,
        tmp_path: Path,
        max_concurrency: int,
    ):
        manager = TransferManager(
            s3,
            target_part_size_bytes=PART,
            multipart_upload_threshold_bytes=PART,
            max_concurrency=max_concurrency,
        )
        source = random_file(tmp_path / "source", 3 * PART + 17)
        out = manager.upload(source, bucket, "parts.bin")
        assert out["e_tag"].endswith('-4"'), "not a 4-part multipart upload"

        # in part mode RustFS doesn't say how many parts there are, unlike AWS
        for download_type in DOWNLOAD_TYPES:
            manager.download(
                bucket,
                "parts.bin",
                tmp_path / download_type,
                transfer_config_overrides={"multipart_download_type": download_type},
            )
            assert sha256_of(tmp_path / download_type) == sha256_of(source)

    @pytest.mark.parametrize("download_type", DOWNLOAD_TYPES)
    @needs_threads
    def test_entered_download_iter_gives_every_chunk_with_its_offset(
        self,
        s3: S3Client,
        bucket: str,
        tmp_path: Path,
        download_type: Literal["range", "part"],
    ):
        manager = TransferManager(
            s3,
            target_part_size_bytes=PART,
            multipart_upload_threshold_bytes=PART,
            multipart_download_type=download_type,
            max_concurrency=4,
        )
        source = random_file(tmp_path / "source", 3 * PART + 17)
        manager.upload(source, bucket, "entered.bin")

        received: dict[int, bytes] = {}
        with manager.download_iter(bucket, "entered.bin") as events:
            for event in events:
                assert event.offset not in received
                received[event.offset] = event.data
                assert event.transferred_bytes == sum(len(data) for data in received.values())

        # the chunks come in any order
        assert b"".join(received[offset] for offset in sorted(received)) == source.read_bytes()

    @needs_threads
    def test_directory_of_more_multipart_files_than_requests_at_once_round_trips(
        self,
        s3: S3Client,
        bucket: str,
        tmp_path: Path,
    ):
        manager = TransferManager(
            s3,
            target_part_size_bytes=PART,
            multipart_upload_threshold_bytes=PART,
            multipart_download_type="range",
            max_concurrency=2,
        )
        source = tmp_path / "source"
        source.mkdir()
        for i in range(5):
            random_file(source / f"{i}.bin", PART + 1 + i)

        assert manager.upload_directory(source, bucket) == []
        assert manager.download_directory(bucket, tmp_path / "restored") == []
        assert digests(tmp_path / "restored") == digests(source)
