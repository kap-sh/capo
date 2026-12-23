"""Multipart upload, download and copy. Generated from Smithy shape ``com.amazonaws.s3#AmazonS3``."""

from __future__ import annotations

import datetime
import os
import queue
import re
import secrets
import stat as stat_mode
import sys
import threading
from collections import deque
from collections.abc import (
    AsyncGenerator,
    AsyncIterator,
    Callable,
    Generator,
    Iterable,
    Iterator,
)
from concurrent.futures import Future, wait
from contextlib import (
    AbstractAsyncContextManager,
    aclosing,
    asynccontextmanager,
    closing,
    contextmanager,
    nullcontext,
)
from contextvars import copy_context
from dataclasses import dataclass, field
from functools import partial
from itertools import count, takewhile
from pathlib import Path
from types import TracebackType
from typing import TYPE_CHECKING, Any, BinaryIO, Literal, Optional, TypeVar
from urllib.parse import quote, urlencode

import anyio
from typing_extensions import Required, TypedDict

from capo_s3.errors import SourceFileChangedError, TransferError

if TYPE_CHECKING:
    from anyio.abc import TaskGroup
    from anyio.streams.memory import MemoryObjectReceiveStream, MemoryObjectSendStream

    import capo_s3.types.account_id
    import capo_s3.types.bucket_key_enabled
    import capo_s3.types.bucket_name
    import capo_s3.types.cache_control
    import capo_s3.types.checksum_algorithm
    import capo_s3.types.checksum_mode
    import capo_s3.types.complete_multipart_upload_output
    import capo_s3.types.completed_part
    import capo_s3.types.content_disposition
    import capo_s3.types.content_encoding
    import capo_s3.types.content_language
    import capo_s3.types.content_type
    import capo_s3.types.copy_object_output
    import capo_s3.types.copy_source_if_match
    import capo_s3.types.copy_source_if_modified_since
    import capo_s3.types.copy_source_if_none_match
    import capo_s3.types.copy_source_if_unmodified_since
    import capo_s3.types.copy_source_sse_customer_algorithm
    import capo_s3.types.copy_source_sse_customer_key
    import capo_s3.types.copy_source_sse_customer_key_md5
    import capo_s3.types.expires
    import capo_s3.types.grant_full_control
    import capo_s3.types.grant_read
    import capo_s3.types.grant_read_acp
    import capo_s3.types.grant_write_acp
    import capo_s3.types.if_match
    import capo_s3.types.if_modified_since
    import capo_s3.types.if_none_match
    import capo_s3.types.if_unmodified_since
    import capo_s3.types.metadata
    import capo_s3.types.metadata_directive
    import capo_s3.types.object
    import capo_s3.types.object_canned_acl
    import capo_s3.types.object_key
    import capo_s3.types.object_lock_event_hold
    import capo_s3.types.object_lock_event_hold_duration_days
    import capo_s3.types.object_lock_event_hold_duration_years
    import capo_s3.types.object_lock_legal_hold_status
    import capo_s3.types.object_lock_mode
    import capo_s3.types.object_lock_retain_until_date
    import capo_s3.types.object_version_id
    import capo_s3.types.put_object_output
    import capo_s3.types.request_payer
    import capo_s3.types.response_cache_control
    import capo_s3.types.response_content_disposition
    import capo_s3.types.response_content_encoding
    import capo_s3.types.response_content_language
    import capo_s3.types.response_content_type
    import capo_s3.types.response_expires
    import capo_s3.types.server_side_encryption
    import capo_s3.types.sse_customer_algorithm
    import capo_s3.types.sse_customer_key
    import capo_s3.types.sse_customer_key_md5
    import capo_s3.types.ssekms_encryption_context
    import capo_s3.types.ssekms_key_id
    import capo_s3.types.storage_class
    import capo_s3.types.tagging_directive
    import capo_s3.types.tagging_header
    import capo_s3.types.website_redirect_location
    from capo_s3._services.async_s3 import AsyncS3Client, AsyncS3ClientConfig
    from capo_s3._services.s3 import S3Client, S3ClientConfig


@dataclass(frozen=True, slots=True)
class Transferred:
    """Some bytes made it to S3."""

    bytes: int  # sent since the previous event
    transferred_bytes: int  # sent so far
    total_bytes: int


@dataclass(frozen=True, slots=True)
class Downloaded:
    """Some bytes arrived from S3."""

    data: bytes
    offset: int  # where `data` starts in the object
    transferred_bytes: int  # received so far, including `data`
    total_bytes: int


class TransferConfig(TypedDict, total=False, closed=True):
    """Settings that replace the manager's for one call, as ``transfer_config_overrides``: each key means what the transfer manager's argument of the same name does. ``max_concurrency`` caps how many of the manager's requests the call may use at once, and can't raise the manager's total."""

    target_part_size_bytes: int
    multipart_upload_threshold_bytes: int
    multipart_download_type: Literal["part", "range"]
    max_concurrency: int


class UploadCheckpointRequest(TypedDict, total=False, closed=True):
    """The arguments an upload was started with, as its checkpoint keeps them."""

    source: Required[str]
    bucket: Required[capo_s3.types.bucket_name.BucketName]
    key: Required[capo_s3.types.object_key.ObjectKey]
    acl: Optional[capo_s3.types.object_canned_acl.ObjectCannedACL]
    cache_control: Optional[capo_s3.types.cache_control.CacheControl]
    content_disposition: Optional[capo_s3.types.content_disposition.ContentDisposition]
    content_encoding: Optional[capo_s3.types.content_encoding.ContentEncoding]
    content_language: Optional[capo_s3.types.content_language.ContentLanguage]
    content_type: Optional[capo_s3.types.content_type.ContentType]
    checksum_algorithm: Optional[capo_s3.types.checksum_algorithm.ChecksumAlgorithm]
    expires: Optional[capo_s3.types.expires.Expires]
    if_match: Optional[capo_s3.types.if_match.IfMatch]
    if_none_match: Optional[capo_s3.types.if_none_match.IfNoneMatch]
    grant_full_control: Optional[capo_s3.types.grant_full_control.GrantFullControl]
    grant_read: Optional[capo_s3.types.grant_read.GrantRead]
    grant_read_acp: Optional[capo_s3.types.grant_read_acp.GrantReadACP]
    grant_write_acp: Optional[capo_s3.types.grant_write_acp.GrantWriteACP]
    metadata: Optional[capo_s3.types.metadata.Metadata]
    server_side_encryption: Optional[
        capo_s3.types.server_side_encryption.ServerSideEncryption
    ]
    storage_class: Optional[capo_s3.types.storage_class.StorageClass]
    website_redirect_location: Optional[
        capo_s3.types.website_redirect_location.WebsiteRedirectLocation
    ]
    sse_customer_algorithm: Optional[
        capo_s3.types.sse_customer_algorithm.SSECustomerAlgorithm
    ]
    sse_customer_key_md5: Optional[capo_s3.types.sse_customer_key_md5.SSECustomerKeyMD5]
    ssekms_key_id: Optional[capo_s3.types.ssekms_key_id.SSEKMSKeyId]
    ssekms_encryption_context: Optional[
        capo_s3.types.ssekms_encryption_context.SSEKMSEncryptionContext
    ]
    bucket_key_enabled: Optional[capo_s3.types.bucket_key_enabled.BucketKeyEnabled]
    request_payer: Optional[capo_s3.types.request_payer.RequestPayer]
    tagging: Optional[capo_s3.types.tagging_header.TaggingHeader]
    object_lock_mode: Optional[capo_s3.types.object_lock_mode.ObjectLockMode]
    object_lock_retain_until_date: Optional[str]  # ISO 8601
    object_lock_legal_hold_status: Optional[
        capo_s3.types.object_lock_legal_hold_status.ObjectLockLegalHoldStatus
    ]
    object_lock_event_hold: Optional[
        capo_s3.types.object_lock_event_hold.ObjectLockEventHold
    ]
    object_lock_event_hold_duration_days: Optional[
        capo_s3.types.object_lock_event_hold_duration_days.ObjectLockEventHoldDurationDays
    ]
    object_lock_event_hold_duration_years: Optional[
        capo_s3.types.object_lock_event_hold_duration_years.ObjectLockEventHoldDurationYears
    ]
    expected_bucket_owner: Optional[capo_s3.types.account_id.AccountId]


class DownloadCheckpointRequest(TypedDict, total=False, closed=True):
    """The arguments a download was started with, as its checkpoint keeps them."""

    bucket: Required[capo_s3.types.bucket_name.BucketName]
    key: Required[capo_s3.types.object_key.ObjectKey]
    if_match: Optional[capo_s3.types.if_match.IfMatch]
    if_modified_since: Optional[str]  # ISO 8601
    if_none_match: Optional[capo_s3.types.if_none_match.IfNoneMatch]
    if_unmodified_since: Optional[str]  # ISO 8601
    response_cache_control: Optional[
        capo_s3.types.response_cache_control.ResponseCacheControl
    ]
    response_content_disposition: Optional[
        capo_s3.types.response_content_disposition.ResponseContentDisposition
    ]
    response_content_encoding: Optional[
        capo_s3.types.response_content_encoding.ResponseContentEncoding
    ]
    response_content_language: Optional[
        capo_s3.types.response_content_language.ResponseContentLanguage
    ]
    response_content_type: Optional[
        capo_s3.types.response_content_type.ResponseContentType
    ]
    response_expires: Optional[str]  # ISO 8601
    version_id: Optional[capo_s3.types.object_version_id.ObjectVersionId]
    sse_customer_algorithm: Optional[
        capo_s3.types.sse_customer_algorithm.SSECustomerAlgorithm
    ]
    sse_customer_key_md5: Optional[capo_s3.types.sse_customer_key_md5.SSECustomerKeyMD5]
    request_payer: Optional[capo_s3.types.request_payer.RequestPayer]
    expected_bucket_owner: Optional[capo_s3.types.account_id.AccountId]
    checksum_mode: Optional[capo_s3.types.checksum_mode.ChecksumMode]


class UploadCheckpoint(TypedDict, total=False, closed=True):
    """Where an upload stands, for ``resume_upload`` to pick it up.

    Pass an empty one to ``upload``: it records the upload's arguments, then
    its parts as they reach S3. A checkpoint means you will resume, so an upload
    that fails or is left early keeps its multipart upload open: S3 keeps, and
    bills for, the parts until ``resume_upload`` completes it or the client's
    ``abort_multipart_upload`` gives up its ``upload_id``. A bucket lifecycle rule
    that aborts incomplete multipart uploads catches the ones a crash leaves
    behind. The SSE-C key is not kept, so pass it to the resume again. It holds
    plain values, so it can be saved as JSON.
    Completing the upload empties it.
    """

    request: UploadCheckpointRequest
    multipart_threshold: int
    upload_id: str
    part_size: int
    # the source as its parts were read; a change starts the upload over
    source_size: int
    source_inode: int
    source_modified_ns: int
    # the parts S3 has, in no particular order
    parts: list[capo_s3.types.completed_part.CompletedPart]


class DownloadCheckpoint(TypedDict, total=False, closed=True):
    """Where a download stands, for ``resume_download`` to pick it up.

    Pass an empty one to ``download``: it records the download's arguments and
    file, then its parts as they arrive. File downloads keep a temporary
    sibling of the destination while there are completed parts to reuse.
    Resume trusts what that file holds of the completed parts, and starts over if
    another file took its place or it is too short for them.
    An iterator checkpoint has no file and resumes with ``resume_download_iter``.
    If S3 rejects the saved ETag, the object changed: delete ``temporary_file``
    and start over with an empty checkpoint. Both managers accept the same JSON
    checkpoint. Supply any SSE-C key again on resume.
    Completing the download empties it.
    """

    request: DownloadCheckpointRequest
    destination: str  # set by download, not by download_iter
    temporary_file: str
    file_inode: int
    file_size: int  # at the last write, or longer by now
    file_mode: int  # final mode, while the temporary stays private
    e_tag: str
    total_bytes: int
    download_type: Literal["part", "range"]
    part_size: int
    parts_count: int  # in part mode, if S3 sent it
    # part numbers, or in range mode the byte ranges of part_size, counted from 1,
    # in no particular order
    completed_parts: list[int]
    transferred_bytes: int  # the bytes of completed_parts


class UploadRequest(TypedDict, total=False, closed=True):
    """The arguments of one upload: those of ``upload``."""

    source: Required[Path]
    bucket: Required[capo_s3.types.bucket_name.BucketName]
    key: Required[capo_s3.types.object_key.ObjectKey]
    acl: Optional[capo_s3.types.object_canned_acl.ObjectCannedACL]
    cache_control: Optional[capo_s3.types.cache_control.CacheControl]
    content_disposition: Optional[capo_s3.types.content_disposition.ContentDisposition]
    content_encoding: Optional[capo_s3.types.content_encoding.ContentEncoding]
    content_language: Optional[capo_s3.types.content_language.ContentLanguage]
    content_type: Optional[capo_s3.types.content_type.ContentType]
    checksum_algorithm: Optional[capo_s3.types.checksum_algorithm.ChecksumAlgorithm]
    expires: Optional[capo_s3.types.expires.Expires]
    if_match: Optional[capo_s3.types.if_match.IfMatch]
    if_none_match: Optional[capo_s3.types.if_none_match.IfNoneMatch]
    grant_full_control: Optional[capo_s3.types.grant_full_control.GrantFullControl]
    grant_read: Optional[capo_s3.types.grant_read.GrantRead]
    grant_read_acp: Optional[capo_s3.types.grant_read_acp.GrantReadACP]
    grant_write_acp: Optional[capo_s3.types.grant_write_acp.GrantWriteACP]
    metadata: Optional[capo_s3.types.metadata.Metadata]
    server_side_encryption: Optional[
        capo_s3.types.server_side_encryption.ServerSideEncryption
    ]
    storage_class: Optional[capo_s3.types.storage_class.StorageClass]
    website_redirect_location: Optional[
        capo_s3.types.website_redirect_location.WebsiteRedirectLocation
    ]
    sse_customer_algorithm: Optional[
        capo_s3.types.sse_customer_algorithm.SSECustomerAlgorithm
    ]
    sse_customer_key: Optional[capo_s3.types.sse_customer_key.SSECustomerKey]
    sse_customer_key_md5: Optional[capo_s3.types.sse_customer_key_md5.SSECustomerKeyMD5]
    ssekms_key_id: Optional[capo_s3.types.ssekms_key_id.SSEKMSKeyId]
    ssekms_encryption_context: Optional[
        capo_s3.types.ssekms_encryption_context.SSEKMSEncryptionContext
    ]
    bucket_key_enabled: Optional[capo_s3.types.bucket_key_enabled.BucketKeyEnabled]
    request_payer: Optional[capo_s3.types.request_payer.RequestPayer]
    tagging: Optional[capo_s3.types.tagging_header.TaggingHeader]
    object_lock_mode: Optional[capo_s3.types.object_lock_mode.ObjectLockMode]
    object_lock_retain_until_date: Optional[
        capo_s3.types.object_lock_retain_until_date.ObjectLockRetainUntilDate
    ]
    object_lock_legal_hold_status: Optional[
        capo_s3.types.object_lock_legal_hold_status.ObjectLockLegalHoldStatus
    ]
    object_lock_event_hold: Optional[
        capo_s3.types.object_lock_event_hold.ObjectLockEventHold
    ]
    object_lock_event_hold_duration_days: Optional[
        capo_s3.types.object_lock_event_hold_duration_days.ObjectLockEventHoldDurationDays
    ]
    object_lock_event_hold_duration_years: Optional[
        capo_s3.types.object_lock_event_hold_duration_years.ObjectLockEventHoldDurationYears
    ]
    expected_bucket_owner: Optional[capo_s3.types.account_id.AccountId]


class DownloadRequest(TypedDict, total=False, closed=True):
    """The arguments of one download into a file: those of ``download``."""

    bucket: Required[capo_s3.types.bucket_name.BucketName]
    key: Required[capo_s3.types.object_key.ObjectKey]
    destination: Required[Path]
    if_match: Optional[capo_s3.types.if_match.IfMatch]
    if_modified_since: Optional[capo_s3.types.if_modified_since.IfModifiedSince]
    if_none_match: Optional[capo_s3.types.if_none_match.IfNoneMatch]
    if_unmodified_since: Optional[capo_s3.types.if_unmodified_since.IfUnmodifiedSince]
    response_cache_control: Optional[
        capo_s3.types.response_cache_control.ResponseCacheControl
    ]
    response_content_disposition: Optional[
        capo_s3.types.response_content_disposition.ResponseContentDisposition
    ]
    response_content_encoding: Optional[
        capo_s3.types.response_content_encoding.ResponseContentEncoding
    ]
    response_content_language: Optional[
        capo_s3.types.response_content_language.ResponseContentLanguage
    ]
    response_content_type: Optional[
        capo_s3.types.response_content_type.ResponseContentType
    ]
    response_expires: Optional[capo_s3.types.response_expires.ResponseExpires]
    version_id: Optional[capo_s3.types.object_version_id.ObjectVersionId]
    sse_customer_algorithm: Optional[
        capo_s3.types.sse_customer_algorithm.SSECustomerAlgorithm
    ]
    sse_customer_key: Optional[capo_s3.types.sse_customer_key.SSECustomerKey]
    sse_customer_key_md5: Optional[capo_s3.types.sse_customer_key_md5.SSECustomerKeyMD5]
    request_payer: Optional[capo_s3.types.request_payer.RequestPayer]
    expected_bucket_owner: Optional[capo_s3.types.account_id.AccountId]
    checksum_mode: Optional[capo_s3.types.checksum_mode.ChecksumMode]


@dataclass(frozen=True, slots=True)
class FileUploadFailed:
    """A file that did not upload."""

    request: UploadRequest = field(repr=False)  # may contain SSE-C keys
    error: Exception


@dataclass(frozen=True, slots=True)
class FileDownloadFailed:
    """An object that did not download."""

    request: DownloadRequest = field(repr=False)  # may contain SSE-C keys
    error: Exception


_MAX_PARTS = 10_000
_MAX_COPY_OBJECT_BYTES = 5 * 1024**3  # a larger object only copies in parts


def _copy_source(bucket: str, key: str, version_id: str | None) -> str:
    # through an access point, the source is the ARN of the object
    separator = "/object/" if bucket.startswith("arn:") else "/"
    source = quote(f"{bucket}{separator}{key}")
    return source if version_id is None else f"{source}?versionId={quote(version_id)}"


def _saved_time(value: datetime.datetime | None) -> str | None:
    """A timestamp as a checkpoint keeps it: ISO 8601, which JSON holds."""
    return None if value is None else value.isoformat()


def _restored_time(value: str | None) -> datetime.datetime | None:
    return None if value is None else datetime.datetime.fromisoformat(value)


def _files(
    directory: Path, follow_symbolic_links: bool, max_depth: int | None
) -> Iterator[Path]:
    for child in sorted(directory.iterdir(), key=lambda child: child.name):
        if not follow_symbolic_links and child.is_symlink():
            continue
        if child.is_dir():
            if max_depth is None or max_depth > 1:
                yield from _files(
                    child,
                    follow_symbolic_links,
                    None if max_depth is None else max_depth - 1,
                )
        elif child.is_file():
            yield child


async def _async_files(
    directory: anyio.Path, follow_symbolic_links: bool, max_depth: int | None
) -> AsyncIterator[Path]:
    for child in sorted(
        [child async for child in directory.iterdir()], key=lambda child: child.name
    ):
        if not follow_symbolic_links and await child.is_symlink():
            continue
        if await child.is_dir():
            if max_depth is None or max_depth > 1:
                async with _async_closing(
                    _async_files(
                        child,
                        follow_symbolic_links,
                        None if max_depth is None else max_depth - 1,
                    )
                ) as paths:
                    async for path in paths:
                        yield path
        elif await child.is_file():
            yield Path(child)


_MIN_PART_SIZE = 5 * 1024**2
_MAX_PART_SIZE = 5 * 1024**3
_MAX_PUT_OBJECT_BYTES = 5 * 1024**3


def _multipart_size(total: int, target: int) -> int:
    size = max(_MIN_PART_SIZE, target, -(-total // _MAX_PARTS))
    if size > _MAX_PART_SIZE:
        raise TransferError("Object exceeds the S3 multipart upload size limit")
    return size


def _is_invalid_range(error: Exception) -> bool:
    response = getattr(error, "response", None)
    status = getattr(response, "status", None)
    if status is None:
        status = getattr(response, "status_code", None)
    return getattr(error, "code", None) == "InvalidRange" or status == 416


def _download_bounds(
    content_range: str | None, content_length: int | None
) -> tuple[int, int, int]:
    """Where a response starts in the object, its length, and the size of the object."""
    if content_range is None:
        # the whole object in one response
        assert content_length is not None
        return 0, content_length, content_length
    bounds, total = content_range.removeprefix("bytes ").split("/")
    first, last = bounds.split("-")
    return int(first), int(last) + 1 - int(first), int(total)


@dataclass(frozen=True, slots=True)
class _PartEnd:
    """What the job of a part hands over after the part's last chunk."""

    number: int
    length: int


def _directory_parent(root: Path, destination: Path) -> tuple[Path, int | None]:
    """Validate the transformed path and pin its parent on platforms with openat."""
    try:
        relative = destination.relative_to(root)
    except ValueError:
        raise TransferError(f"{destination} is outside {root}") from None
    if not relative.parts or ".." in relative.parts:
        raise TransferError(f"{destination} is outside {root}")

    root = root.resolve()
    root.mkdir(parents=True, exist_ok=True)
    parent = root
    if os.open in os.supports_dir_fd and hasattr(os, "O_NOFOLLOW"):
        flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
        fd = os.open(root, flags)
        try:
            for name in relative.parts[:-1]:
                try:
                    os.mkdir(name, dir_fd=fd)
                except FileExistsError:
                    pass
                child = os.open(name, flags, dir_fd=fd)
                os.close(fd)
                fd = child
                parent /= name
            return parent, fd
        except BaseException:
            os.close(fd)
            raise

    # Check each component before creating descendants, including junctions.
    for name in relative.parts[:-1]:
        parent /= name
        if parent.is_symlink() or parent.resolve() != parent:
            raise TransferError(f"Unsafe download directory: {parent}")
        parent.mkdir(exist_ok=True)
    return parent, None


def _partial_path(state: DownloadCheckpoint) -> Path:
    """Only a generated sibling can be resumed or removed by a checkpoint."""
    if "destination" not in state:
        raise ValueError("Missing destination in download checkpoint")
    destination = Path(state["destination"])
    candidate = Path(state["temporary_file"])
    if (
        not candidate.is_absolute()
        or candidate.parent != destination.parent
        or candidate == destination
        or not re.fullmatch(r"\.capo-[0-9a-f]{32}\.part", candidate.name)
    ):
        raise ValueError("Invalid temporary path in download checkpoint")
    return candidate


def _destination_fd(path: Path) -> int | None:
    """Recognize explicitly requested POSIX streams before resolving links."""
    if os.name != "posix":
        return None
    name = str(path)
    if name == "/dev/stdout":
        return 1
    if name == "/dev/stderr":
        return 2
    match = re.fullmatch(r"/(?:dev|proc/self)/fd/([0-9]+)", name)
    return int(match[1]) if match else None


class _StagedFile:
    """Stage regular files for atomic replacement. Explicit special sinks stream directly."""

    def __init__(
        self,
        destination: Path,
        root: Path | None,
        checkpoint: DownloadCheckpoint | None,
    ):
        self.destination = destination
        self.root = root
        self.checkpoint = checkpoint
        self.parent_fd: int | None = None
        self.final_mode: int | None = None
        self.direct = False
        self.fd: int | None = None
        self.temporary: Path
        self.snapshot: os.stat_result

    def _location(self, path: Path) -> Path:
        return path if self.parent_fd is None else Path(path.name)

    def _stat(self, path: Path) -> os.stat_result:
        return os.stat(
            self._location(path), dir_fd=self.parent_fd, follow_symlinks=False
        )

    def _record(self) -> None:
        assert self.fd is not None
        self.snapshot = info = os.fstat(self.fd)
        if self.checkpoint is not None:
            self.checkpoint.update(
                temporary_file=str(self.temporary),
                file_inode=info.st_ino,
                file_size=info.st_size,
            )

    def _resume(self, state: DownloadCheckpoint) -> bool:
        if "temporary_file" not in state:
            return False
        candidate = _partial_path(state)
        try:
            info = self._stat(candidate)
        except FileNotFoundError:
            return False
        if (
            not stat_mode.S_ISREG(info.st_mode)
            or info.st_nlink != 1
            or info.st_ino != state.get("file_inode")
        ):
            return False
        flags = os.O_RDWR | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_BINARY", 0)
        self.fd = os.open(candidate, flags)
        opened = os.fstat(self.fd)
        if not os.path.samestat(info, opened) or opened.st_nlink != 1:
            raise TransferError("Temporary file changed while resuming")
        self.temporary = candidate
        if self.final_mode is None:
            self.final_mode = state.get("file_mode", 0o600) & 0o777
        # The parts come in any order, so only the size it had tells whether the file lost its end.
        return opened.st_size >= state.get("file_size", 0)

    def _open_sink(self, info: os.stat_result, descriptor: int | None = None) -> None:
        """Only explicit descriptors and special files may bypass staging."""
        if self.root is not None:
            raise TransferError(f"Expected a regular destination: {self.destination}")
        if stat_mode.S_ISDIR(info.st_mode):
            raise IsADirectoryError(str(self.destination))
        if self.checkpoint is not None:
            if "temporary_file" in self.checkpoint:
                raise ValueError("Cannot resume a regular file into a special file")
            self.checkpoint["completed_parts"] = []
            self.checkpoint["transferred_bytes"] = 0
        self.direct = True
        if descriptor is not None:
            # Share the caller's offset and leave their descriptor open. A pipe
            # has no usable pathname, even when exposed as a symlink in /dev.
            self.fd = os.dup(descriptor)
        else:
            flags = (
                os.O_WRONLY | getattr(os, "O_BINARY", 0) | getattr(os, "O_NOFOLLOW", 0)
            )
            self.fd = os.open(self.destination, flags)
        if not os.path.samestat(info, os.fstat(self.fd)):
            raise TransferError("Destination changed during open")

    def _create(self) -> None:
        self.temporary = self.destination.with_name(
            f".capo-{secrets.token_hex(16)}.part"
        )
        # Let the OS apply the current umask, without changing process-wide
        # state. Save the effective mode, then restrict the empty file before
        # writing data. Existing destinations keep their original mode.
        self.fd = os.open(
            self._location(self.temporary),
            os.O_CREAT | os.O_EXCL | os.O_RDWR | getattr(os, "O_BINARY", 0),
            0o666 if self.final_mode is None else 0o600,
            dir_fd=self.parent_fd,
        )
        self.snapshot = os.fstat(self.fd)
        if self.final_mode is None:
            self.final_mode = self.snapshot.st_mode & 0o777
        try:
            if hasattr(os, "fchmod") and self.snapshot.st_mode & 0o777 != 0o600:
                os.fchmod(self.fd, 0o600)
            self._record()
        except BaseException:
            self._discard()
            raise
        if self.checkpoint is not None:
            self.checkpoint["file_mode"] = self.final_mode

    def open(self) -> None:
        try:
            descriptor = None
            if self.root is not None:
                # A transform may return a path relative to the working directory.
                if not self.destination.is_absolute():
                    self.destination = Path(os.path.abspath(self.destination))
                parent, self.parent_fd = _directory_parent(self.root, self.destination)
                self.destination = parent / self.destination.name
            else:
                descriptor = _destination_fd(self.destination)
                if descriptor is None:
                    # Replace the referent of an ordinary symlink, leaving the link intact.
                    self.destination = self.destination.resolve()
            state = self.checkpoint
            if state is not None:
                destination = str(self.destination)
                if state.get("destination", destination) != destination:
                    raise ValueError("Checkpoint belongs to another destination")
                state["destination"] = destination
            if descriptor is not None:
                self._open_sink(os.fstat(descriptor), descriptor)
                return
            try:
                existing = self._stat(self.destination)
            except FileNotFoundError:
                pass
            else:
                if not stat_mode.S_ISREG(existing.st_mode):
                    self._open_sink(existing)
                    return
                self.final_mode = existing.st_mode & 0o777

            if state is not None and not self._resume(state):
                # Preserve the remote ETag when restarting locally.
                state["completed_parts"] = []
                state["transferred_bytes"] = 0
            if self.fd is None:
                self._create()
            else:
                self._record()
        except BaseException:
            self._close()
            raise

    def write(self, event: Downloaded) -> None:
        assert self.fd is not None
        if not self.direct:
            os.lseek(self.fd, event.offset, os.SEEK_SET)
        data = memoryview(event.data)
        while data:
            written = os.write(self.fd, data)
            if not written:
                raise TransferError("Short write to download file")
            data = data[written:]
        if self.checkpoint is not None and not self.direct:
            self._record()

    def _discard(self) -> None:
        try:
            if os.path.samestat(self.snapshot, self._stat(self.temporary)):
                os.unlink(self._location(self.temporary), dir_fd=self.parent_fd)
        except FileNotFoundError:
            pass

    def _close(self) -> None:
        try:
            if self.fd is not None:
                fd, self.fd = self.fd, None
                os.close(fd)
        finally:
            if self.parent_fd is not None:
                fd, self.parent_fd = self.parent_fd, None
                os.close(fd)

    def finish(self, commit: bool, expected_size: int) -> None:
        assert self.fd is not None
        if self.direct:
            self._close()
            return
        published = False
        mode_fd = None
        try:
            if commit and self.final_mode is not None and hasattr(os, "fchmod"):
                if self.checkpoint is not None and self.final_mode != 0o600:
                    # If publication fails, restore privacy on this exact inode.
                    mode_fd = os.dup(self.fd)
                os.fchmod(self.fd, self.final_mode)
            fd, self.fd = self.fd, None
            os.close(fd)
            if commit:
                info = self._stat(self.temporary)
                if (
                    not os.path.samestat(self.snapshot, info)
                    or info.st_nlink != 1
                    or info.st_size != expected_size
                    or (
                        self.checkpoint is not None
                        and info.st_mtime_ns != self.snapshot.st_mtime_ns
                    )
                ):
                    raise TransferError("Download file changed before commit")
                if self.root is not None:
                    parent = self.destination.parent
                    if parent.resolve() != parent or (
                        self.parent_fd is not None
                        and not os.path.samestat(
                            parent.stat(), os.fstat(self.parent_fd)
                        )
                    ):
                        raise TransferError(
                            "Download directory changed during transfer"
                        )
                os.replace(
                    self._location(self.temporary),
                    self._location(self.destination),
                    src_dir_fd=self.parent_fd,
                    dst_dir_fd=self.parent_fd,
                )
                published = True
                if self.checkpoint is not None:
                    self.checkpoint.clear()
        finally:
            try:
                if mode_fd is not None:
                    try:
                        if not published:
                            os.fchmod(mode_fd, 0o600)
                    finally:
                        os.close(mode_fd)
                if not published and (
                    self.checkpoint is None
                    or not self.checkpoint.get("completed_parts")
                ):
                    self._discard()
                    if self.checkpoint is not None:
                        self.checkpoint.pop("temporary_file", None)
                        self.checkpoint.pop("file_inode", None)
                        self.checkpoint.pop("file_mode", None)
            finally:
                self._close()


_T = TypeVar("_T")


@dataclass(frozen=True, slots=True)
class _JobEnd:
    """What a job hands over last, with the error if it failed."""

    error: BaseException | None


@contextmanager
def _closing(items: Iterator[_T]) -> Iterator[Iterator[_T]]:
    """Closes ``items`` as the block is left, if it is a generator."""
    try:
        yield items
    finally:
        close = getattr(items, "close", None)
        if close is not None:
            close()


@asynccontextmanager
async def _async_closing(items: AsyncIterator[_T]) -> AsyncIterator[AsyncIterator[_T]]:
    """Closes ``items`` as the block is left, if it is a generator."""
    try:
        yield items
    finally:
        close = getattr(items, "aclose", None)
        if close is not None:
            await close()


class _Pool:
    """At most ``limit`` daemon threads, each of which ends when no work is left.

    Work runs in a copy of the context it was submitted in, as a task does."""

    def __init__(self, limit: int):
        self._limit = limit
        self._lock = threading.Lock()
        self._work: deque[tuple[Future[None], Callable[[], None]]] = deque()
        self._threads = 0

    def submit(self, fn: Callable[[], None]) -> Future[None]:
        future: Future[None] = Future()
        with self._lock:
            if self._threads < self._limit:
                threading.Thread(target=self._run, daemon=True).start()
                self._threads += 1
            self._work.append((future, partial(copy_context().run, fn)))
        return future

    def _run(self) -> None:
        while True:
            with self._lock:
                if not self._work:
                    self._threads -= 1
                    return
                future, fn = self._work.popleft()
            if not future.set_running_or_notify_cancel():
                continue
            try:
                fn()
            except BaseException as exc:
                future.set_exception(exc)
            else:
                future.set_result(None)


class _Budget:
    """The S3 requests a manager may have in flight at once, and its threads."""

    def __init__(self, limit: int):
        self.limit = limit
        self._slots = threading.BoundedSemaphore(limit)
        # The first runs the parts, the second the files of a directory, which wait for the parts.
        self.pool, self.files = _Pool(limit), _Pool(limit)

    def slot(self) -> threading.BoundedSemaphore:
        """Hold it, with ``with``, for as long as one request runs."""
        return self._slots


class _Workers:
    """Runs up to ``limit`` jobs at once, on the pool's threads. Leaving the block waits for them.

    With ``wait_for_room`` a job keeps its thread until the caller is ready for its event, so that
    events that carry data don't pile up. Without it the events of the running jobs may all wait.
    """

    def __init__(self, limit: int, pool: _Pool, *, wait_for_room: bool = True):
        self._limit = limit
        self._pool = pool
        self._wait_for_room = wait_for_room
        self._running = 0
        self._events: Generator[Any, None, None] | None = None
        self._handed: queue.SimpleQueue[Any] = queue.SimpleQueue()
        # Room for one event in the queue. The end of a job needs none, so it never blocks a thread.
        self._room = threading.Semaphore(1)
        self._lock = threading.Lock()
        self._stopped = threading.Event()
        self._failures: list[BaseException] = []
        self._futures: list[Future[None]] = []

    def __enter__(self) -> _Workers:
        return self

    @property
    def stopped(self) -> bool:
        """Whether a job failed or the block was left."""
        return self._stopped.is_set()

    def run(
        self, jobs: Iterator[Callable[[], Iterator[_T]]]
    ) -> Generator[_T, None, None]:
        """The events of the jobs, in the order they come. Call it once."""
        events = self._events = self._iterate(jobs)
        return events

    def _iterate(
        self, jobs: Iterator[Callable[[], Iterator[_T]]]
    ) -> Generator[_T, None, None]:
        if self._limit <= 1:
            for job in jobs:
                if self.stopped:
                    break
                yield from job()
            return
        while True:
            while (
                not self.stopped
                and self._running < self._limit
                and (job := next(jobs, None)) is not None
            ):
                with self._lock:
                    self._futures = [
                        future for future in self._futures if not future.done()
                    ]
                    self._futures.append(self._pool.submit(partial(self._work, job)))
                self._running += 1
            if not self._running:
                break
            item = self._handed.get()
            if isinstance(item, _JobEnd):
                self._running -= 1
                if item.error is not None:
                    raise item.error
            else:
                self._room.release()
                yield item

    def _work(self, job: Callable[[], Iterator[_T]]) -> None:
        try:
            if not self.stopped:
                events = job()
                try:
                    for event in events:
                        if self._wait_for_room:
                            self._room.acquire()
                        if self.stopped:
                            break
                        self._handed.put(event)
                finally:
                    close = getattr(events, "close", None)
                    if close is not None:
                        close()
        except BaseException as exc:
            # In this order: what the other jobs fail with once stopped comes later.
            self._failures.append(exc)
            self._stopped.set()
        self._handed.put(_JobEnd(self._failures[0] if self._failures else None))

    def __exit__(self, *_: object) -> None:
        # At interpreter exit the threads are frozen, and there is nothing to wait for.
        if not sys.is_finalizing():
            self._stopped.set()
            # Each job waits for room at most once more.
            self._room.release(max(self._limit, 1))
            with self._lock:
                futures = self._futures
            started: list[Future[None]] = []
            for future in futures:
                if future.cancel():
                    # A step in another thread counts the jobs that end.
                    self._handed.put(_JobEnd(None))
                else:
                    started.append(future)
            # A thread can't be interrupted: wait for the jobs that have started.
            wait(started)
        if self._events is not None:
            try:
                self._events.close()
            except ValueError as error:
                # A step still runs in another thread, and ends by itself.
                if str(error) != "generator already executing":
                    raise


def _abort_incomplete(
    client: S3Client,
    bucket: str,
    key: str,
    upload_id: str,
    config_overrides: S3ClientConfig | None,
    request_payer: capo_s3.types.request_payer.RequestPayer | None,
    expected_bucket_owner: capo_s3.types.account_id.AccountId | None,
    primary: BaseException | None,
) -> None:
    try:
        client.abort_multipart_upload(
            bucket=bucket,
            key=key,
            upload_id=upload_id,
            config_overrides=config_overrides,
            request_payer=request_payer,
            expected_bucket_owner=expected_bucket_owner,
        )
    except Exception as cleanup:
        if primary is None:
            raise
        if hasattr(primary, "add_note"):
            primary.add_note(
                f"AbortMultipartUpload also failed ({type(cleanup).__name__})"
            )


class Upload:
    """Entering creates the upload, iterating sends the bytes, exiting completes or aborts it."""

    def __init__(
        self,
        client: S3Client,
        *,
        path: Path,
        bucket: capo_s3.types.bucket_name.BucketName,
        key: capo_s3.types.object_key.ObjectKey,
        part_size: int,
        multipart_threshold: int,
        config_overrides: Optional[S3ClientConfig] = None,
        acl: Optional[capo_s3.types.object_canned_acl.ObjectCannedACL] = None,
        cache_control: Optional[capo_s3.types.cache_control.CacheControl] = None,
        content_disposition: Optional[
            capo_s3.types.content_disposition.ContentDisposition
        ] = None,
        content_encoding: Optional[
            capo_s3.types.content_encoding.ContentEncoding
        ] = None,
        content_language: Optional[
            capo_s3.types.content_language.ContentLanguage
        ] = None,
        content_type: Optional[capo_s3.types.content_type.ContentType] = None,
        checksum_algorithm: Optional[
            capo_s3.types.checksum_algorithm.ChecksumAlgorithm
        ] = None,
        expires: Optional[capo_s3.types.expires.Expires] = None,
        if_match: Optional[capo_s3.types.if_match.IfMatch] = None,
        if_none_match: Optional[capo_s3.types.if_none_match.IfNoneMatch] = None,
        grant_full_control: Optional[
            capo_s3.types.grant_full_control.GrantFullControl
        ] = None,
        grant_read: Optional[capo_s3.types.grant_read.GrantRead] = None,
        grant_read_acp: Optional[capo_s3.types.grant_read_acp.GrantReadACP] = None,
        grant_write_acp: Optional[capo_s3.types.grant_write_acp.GrantWriteACP] = None,
        metadata: Optional[capo_s3.types.metadata.Metadata] = None,
        server_side_encryption: Optional[
            capo_s3.types.server_side_encryption.ServerSideEncryption
        ] = None,
        storage_class: Optional[capo_s3.types.storage_class.StorageClass] = None,
        website_redirect_location: Optional[
            capo_s3.types.website_redirect_location.WebsiteRedirectLocation
        ] = None,
        sse_customer_algorithm: Optional[
            capo_s3.types.sse_customer_algorithm.SSECustomerAlgorithm
        ] = None,
        sse_customer_key: Optional[
            capo_s3.types.sse_customer_key.SSECustomerKey
        ] = None,
        sse_customer_key_md5: Optional[
            capo_s3.types.sse_customer_key_md5.SSECustomerKeyMD5
        ] = None,
        ssekms_key_id: Optional[capo_s3.types.ssekms_key_id.SSEKMSKeyId] = None,
        ssekms_encryption_context: Optional[
            capo_s3.types.ssekms_encryption_context.SSEKMSEncryptionContext
        ] = None,
        bucket_key_enabled: Optional[
            capo_s3.types.bucket_key_enabled.BucketKeyEnabled
        ] = None,
        request_payer: Optional[capo_s3.types.request_payer.RequestPayer] = None,
        tagging: Optional[capo_s3.types.tagging_header.TaggingHeader] = None,
        object_lock_mode: Optional[
            capo_s3.types.object_lock_mode.ObjectLockMode
        ] = None,
        object_lock_retain_until_date: Optional[
            capo_s3.types.object_lock_retain_until_date.ObjectLockRetainUntilDate
        ] = None,
        object_lock_legal_hold_status: Optional[
            capo_s3.types.object_lock_legal_hold_status.ObjectLockLegalHoldStatus
        ] = None,
        object_lock_event_hold: Optional[
            capo_s3.types.object_lock_event_hold.ObjectLockEventHold
        ] = None,
        object_lock_event_hold_duration_days: Optional[
            capo_s3.types.object_lock_event_hold_duration_days.ObjectLockEventHoldDurationDays
        ] = None,
        object_lock_event_hold_duration_years: Optional[
            capo_s3.types.object_lock_event_hold_duration_years.ObjectLockEventHoldDurationYears
        ] = None,
        expected_bucket_owner: Optional[capo_s3.types.account_id.AccountId] = None,
        checkpoint: Optional[UploadCheckpoint] = None,
        budget: _Budget,
        concurrency: int,
    ):
        self._budget = budget
        self._concurrency = concurrency
        self._workers: _Workers  # new ones on each enter
        self._source_stat: os.stat_result
        self._active = False
        self._requested_part_size = part_size
        self._file: BinaryIO | None = None
        self._client = client
        self._path = path
        self._bucket = bucket
        self._key = key
        self._part_size = part_size
        self._multipart_threshold = multipart_threshold
        self._config_overrides = config_overrides
        self._acl = acl
        self._cache_control = cache_control
        self._content_disposition = content_disposition
        self._content_encoding = content_encoding
        self._content_language = content_language
        self._content_type = content_type
        self._checksum_algorithm = checksum_algorithm
        self._expires = expires
        self._if_match = if_match
        self._if_none_match = if_none_match
        self._grant_full_control = grant_full_control
        self._grant_read = grant_read
        self._grant_read_acp = grant_read_acp
        self._grant_write_acp = grant_write_acp
        self._metadata = metadata
        self._server_side_encryption = server_side_encryption
        self._storage_class = storage_class
        self._website_redirect_location = website_redirect_location
        self._sse_customer_algorithm = sse_customer_algorithm
        self._sse_customer_key = sse_customer_key
        self._sse_customer_key_md5 = sse_customer_key_md5
        self._ssekms_key_id = ssekms_key_id
        self._ssekms_encryption_context = ssekms_encryption_context
        self._bucket_key_enabled = bucket_key_enabled
        self._request_payer = request_payer
        self._tagging = tagging
        self._object_lock_mode = object_lock_mode
        self._object_lock_retain_until_date = object_lock_retain_until_date
        self._object_lock_legal_hold_status = object_lock_legal_hold_status
        self._object_lock_event_hold = object_lock_event_hold
        self._object_lock_event_hold_duration_days = (
            object_lock_event_hold_duration_days
        )
        self._object_lock_event_hold_duration_years = (
            object_lock_event_hold_duration_years
        )
        self._expected_bucket_owner = expected_bucket_owner
        # what the upload was asked for, as upload_directory hands it on
        self.request: UploadRequest = {
            "source": Path(path),
            "bucket": bucket,
            "key": key,
            "acl": acl,
            "cache_control": cache_control,
            "content_disposition": content_disposition,
            "content_encoding": content_encoding,
            "content_language": content_language,
            "content_type": content_type,
            "checksum_algorithm": checksum_algorithm,
            "expires": expires,
            "if_match": if_match,
            "if_none_match": if_none_match,
            "grant_full_control": grant_full_control,
            "grant_read": grant_read,
            "grant_read_acp": grant_read_acp,
            "grant_write_acp": grant_write_acp,
            "metadata": metadata,
            "server_side_encryption": server_side_encryption,
            "storage_class": storage_class,
            "website_redirect_location": website_redirect_location,
            "sse_customer_algorithm": sse_customer_algorithm,
            "sse_customer_key": sse_customer_key,
            "sse_customer_key_md5": sse_customer_key_md5,
            "ssekms_key_id": ssekms_key_id,
            "ssekms_encryption_context": ssekms_encryption_context,
            "bucket_key_enabled": bucket_key_enabled,
            "request_payer": request_payer,
            "tagging": tagging,
            "object_lock_mode": object_lock_mode,
            "object_lock_retain_until_date": object_lock_retain_until_date,
            "object_lock_legal_hold_status": object_lock_legal_hold_status,
            "object_lock_event_hold": object_lock_event_hold,
            "object_lock_event_hold_duration_days": object_lock_event_hold_duration_days,
            "object_lock_event_hold_duration_years": object_lock_event_hold_duration_years,
            "expected_bucket_owner": expected_bucket_owner,
        }
        self.total_bytes: int  # set on enter
        self._checkpoint: UploadCheckpoint = {} if checkpoint is None else checkpoint
        # a caller with a checkpoint means to resume, so a failure keeps the upload open
        self._resumable = checkpoint is not None
        # recorded before any request, so even an upload that fails at once can be resumed
        self._checkpoint_request: UploadCheckpointRequest = {
            "source": os.path.abspath(path),
            "bucket": bucket,
            "key": key,
            "acl": acl,
            "cache_control": cache_control,
            "content_disposition": content_disposition,
            "content_encoding": content_encoding,
            "content_language": content_language,
            "content_type": content_type,
            "checksum_algorithm": checksum_algorithm,
            "expires": expires,
            "if_match": if_match,
            "if_none_match": if_none_match,
            "grant_full_control": grant_full_control,
            "grant_read": grant_read,
            "grant_read_acp": grant_read_acp,
            "grant_write_acp": grant_write_acp,
            "metadata": metadata,
            "server_side_encryption": server_side_encryption,
            "storage_class": storage_class,
            "website_redirect_location": website_redirect_location,
            "sse_customer_algorithm": sse_customer_algorithm,
            "sse_customer_key_md5": sse_customer_key_md5,
            "ssekms_key_id": ssekms_key_id,
            "ssekms_encryption_context": ssekms_encryption_context,
            "bucket_key_enabled": bucket_key_enabled,
            "request_payer": request_payer,
            "tagging": tagging,
            "object_lock_mode": object_lock_mode,
            "object_lock_retain_until_date": _saved_time(object_lock_retain_until_date),
            "object_lock_legal_hold_status": object_lock_legal_hold_status,
            "object_lock_event_hold": object_lock_event_hold,
            "object_lock_event_hold_duration_days": object_lock_event_hold_duration_days,
            "object_lock_event_hold_duration_years": object_lock_event_hold_duration_years,
            "expected_bucket_owner": expected_bucket_owner,
        }
        self._checkpoint["request"] = self._checkpoint_request
        self._checkpoint["multipart_threshold"] = multipart_threshold
        self._parts: list[capo_s3.types.completed_part.CompletedPart] = []
        self._all_parts_sent = False
        self.upload_id: str | None = None  # stays None for a single put_object
        # set once the upload is complete
        self.output: (
            capo_s3.types.put_object_output.PutObjectOutput
            | capo_s3.types.complete_multipart_upload_output.CompleteMultipartUploadOutput
            | None
        ) = None

    def _check_source(self, current: os.stat_result) -> None:
        initial = self._source_stat
        if (
            not os.path.samestat(initial, current)
            or current.st_size != initial.st_size
            or current.st_mtime_ns != initial.st_mtime_ns
        ):
            raise SourceFileChangedError(f"Source changed during upload: {self._path}")

    def __enter__(self) -> Upload:
        if self._active:
            raise RuntimeError("This upload is already open")
        # A new attempt may only reuse parts from an unfinished caller checkpoint.
        self._parts = []
        self._all_parts_sent = False
        self._part_size = self._requested_part_size
        self.upload_id = None
        self.output = None
        if not self._resumable:
            self._checkpoint.clear()
        self._checkpoint["request"] = self._checkpoint_request
        self._checkpoint["multipart_threshold"] = self._multipart_threshold
        stat = self._source_stat = self._path.stat()
        self.total_bytes = stat.st_size
        checkpoint = self._checkpoint
        if "upload_id" in checkpoint:
            self.upload_id = checkpoint["upload_id"]
            if (
                not self.total_bytes
                or checkpoint.get("source_size") != stat.st_size
                or checkpoint.get("source_modified_ns") != stat.st_mtime_ns
                or checkpoint.get("source_inode") != stat.st_ino
            ):
                # the file changed since its parts were sent, so they are of no use;
                # the saved request stays, for the restart to be resumed or aborted
                try:
                    with self._budget.slot():
                        self._client.abort_multipart_upload(
                            bucket=self._bucket,
                            key=self._key,
                            upload_id=self.upload_id,
                            config_overrides=self._config_overrides,
                            request_payer=self._request_payer,
                            expected_bucket_owner=self._expected_bucket_owner,
                        )
                except Exception:
                    # As in Java: the old upload may be gone already.
                    pass
                self.upload_id = None
                checkpoint.pop("upload_id", None)
                checkpoint.pop("part_size", None)
                checkpoint.pop("source_size", None)
                checkpoint.pop("source_modified_ns", None)
                checkpoint.pop("source_inode", None)
                checkpoint.pop("parts", None)
            else:
                # the parts already sent fix the part size
                self._part_size = checkpoint["part_size"]
                if self.total_bytes > self._part_size * _MAX_PARTS or (
                    self.total_bytes > self._part_size
                    and self._part_size < _MIN_PART_SIZE
                ):
                    raise ValueError("Invalid part size in upload checkpoint")
                self._parts = checkpoint.setdefault("parts", [])
        if (
            self.upload_id is None
            and self.total_bytes
            and (
                self.total_bytes >= self._multipart_threshold
                or self.total_bytes > _MAX_PUT_OBJECT_BYTES
            )
        ):
            self._part_size = _multipart_size(self.total_bytes, self._part_size)
            with self._budget.slot():
                created = self._client.create_multipart_upload(
                    bucket=self._bucket,
                    key=self._key,
                    config_overrides=self._config_overrides,
                    acl=self._acl,
                    cache_control=self._cache_control,
                    content_disposition=self._content_disposition,
                    content_encoding=self._content_encoding,
                    content_language=self._content_language,
                    content_type=self._content_type,
                    checksum_algorithm=self._checksum_algorithm,
                    expires=self._expires,
                    grant_full_control=self._grant_full_control,
                    grant_read=self._grant_read,
                    grant_read_acp=self._grant_read_acp,
                    grant_write_acp=self._grant_write_acp,
                    metadata=self._metadata,
                    server_side_encryption=self._server_side_encryption,
                    storage_class=self._storage_class,
                    website_redirect_location=self._website_redirect_location,
                    sse_customer_algorithm=self._sse_customer_algorithm,
                    sse_customer_key=self._sse_customer_key,
                    sse_customer_key_md5=self._sse_customer_key_md5,
                    ssekms_key_id=self._ssekms_key_id,
                    ssekms_encryption_context=self._ssekms_encryption_context,
                    bucket_key_enabled=self._bucket_key_enabled,
                    request_payer=self._request_payer,
                    tagging=self._tagging,
                    object_lock_mode=self._object_lock_mode,
                    object_lock_retain_until_date=self._object_lock_retain_until_date,
                    object_lock_legal_hold_status=self._object_lock_legal_hold_status,
                    object_lock_event_hold=self._object_lock_event_hold,
                    object_lock_event_hold_duration_days=self._object_lock_event_hold_duration_days,
                    object_lock_event_hold_duration_years=self._object_lock_event_hold_duration_years,
                    expected_bucket_owner=self._expected_bucket_owner,
                )
            assert "upload_id" in created
            self.upload_id = created["upload_id"]
            checkpoint.update(
                {
                    "upload_id": self.upload_id,
                    "part_size": self._part_size,
                    "source_size": stat.st_size,
                    "source_modified_ns": stat.st_mtime_ns,
                    "source_inode": stat.st_ino,
                    "parts": self._parts,
                }
            )
        # Last, so that a transfer that could not be entered leaves no workers behind.
        self._workers = _Workers(
            self._concurrency, self._budget.pool, wait_for_room=False
        ).__enter__()
        self._active = True
        return self

    def __iter__(self) -> Iterator[Transferred]:
        if not self._active:
            raise RuntimeError("Enter the upload first")
        if self._file is not None:
            raise RuntimeError("This upload is already being iterated")
        # The context manager owns the handle, even when the caller keeps a
        # reference to a suspended iterator after leaving the context.
        self._file = f = self._path.open("rb")
        self._check_source(os.fstat(f.fileno()))
        if self.upload_id is None:
            with self._budget.slot():
                body = f.read(self.total_bytes)
                if len(body) != self.total_bytes:
                    raise SourceFileChangedError(f"Short read from {self._path}")
                self._check_source(self._path.stat())
                self.output = self._client.put_object(
                    bucket=self._bucket,
                    key=self._key,
                    body=body,
                    content_length=self.total_bytes,
                    config_overrides=self._config_overrides,
                    acl=self._acl,
                    cache_control=self._cache_control,
                    content_disposition=self._content_disposition,
                    content_encoding=self._content_encoding,
                    content_language=self._content_language,
                    content_type=self._content_type,
                    checksum_algorithm=self._checksum_algorithm,
                    expires=self._expires,
                    if_match=self._if_match,
                    if_none_match=self._if_none_match,
                    grant_full_control=self._grant_full_control,
                    grant_read=self._grant_read,
                    grant_read_acp=self._grant_read_acp,
                    grant_write_acp=self._grant_write_acp,
                    metadata=self._metadata,
                    server_side_encryption=self._server_side_encryption,
                    storage_class=self._storage_class,
                    website_redirect_location=self._website_redirect_location,
                    sse_customer_algorithm=self._sse_customer_algorithm,
                    sse_customer_key=self._sse_customer_key,
                    sse_customer_key_md5=self._sse_customer_key_md5,
                    ssekms_key_id=self._ssekms_key_id,
                    ssekms_encryption_context=self._ssekms_encryption_context,
                    bucket_key_enabled=self._bucket_key_enabled,
                    request_payer=self._request_payer,
                    tagging=self._tagging,
                    object_lock_mode=self._object_lock_mode,
                    object_lock_retain_until_date=self._object_lock_retain_until_date,
                    object_lock_legal_hold_status=self._object_lock_legal_hold_status,
                    object_lock_event_hold=self._object_lock_event_hold,
                    object_lock_event_hold_duration_days=self._object_lock_event_hold_duration_days,
                    object_lock_event_hold_duration_years=self._object_lock_event_hold_duration_years,
                    expected_bucket_owner=self._expected_bucket_owner,
                )
            self._checkpoint.clear()
            yield Transferred(self.total_bytes, self.total_bytes, self.total_bytes)
            return

        numbers = range(1, -(-self.total_bytes // self._part_size) + 1)
        # a resumed upload skips the parts S3 already has, and counts them as sent
        sent = {part.get("part_number") for part in self._parts}
        transferred = sum(
            min(self._part_size, self.total_bytes - (n - 1) * self._part_size)
            for n in numbers
            if n in sent
        )
        # The parts share one open file, and so one position in it.
        reading = threading.Lock()
        jobs = (
            partial(self._send_part, f, reading, n) for n in numbers if n not in sent
        )
        for length in self._workers.run(jobs):
            transferred += length
            yield Transferred(length, transferred, self.total_bytes)
        # The workers end early once they are stopped, and a suspended iterator from an
        # earlier attempt cannot finish a later one.
        if self._file is f and transferred == self.total_bytes:
            self._all_parts_sent = True

    def _send_part(
        self, f: BinaryIO, reading: threading.Lock, number: int
    ) -> Iterator[int]:
        """Send one part and yield its length."""
        assert self.upload_id is not None
        offset = (number - 1) * self._part_size
        expected = min(self._part_size, self.total_bytes - offset)
        with self._budget.slot():
            with reading:
                f.seek(offset)
                chunk = f.read(expected)
            if len(chunk) != expected:
                raise SourceFileChangedError(
                    f"Short read from {self._path} at {offset}"
                )
            if self._workers.stopped:
                return
            out = self._client.upload_part(
                bucket=self._bucket,
                key=self._key,
                part_number=number,
                upload_id=self.upload_id,
                body=chunk,
                content_length=len(chunk),
                config_overrides=self._config_overrides,
                checksum_algorithm=self._checksum_algorithm,
                sse_customer_algorithm=self._sse_customer_algorithm,
                sse_customer_key=self._sse_customer_key,
                sse_customer_key_md5=self._sse_customer_key_md5,
                request_payer=self._request_payer,
                expected_bucket_owner=self._expected_bucket_owner,
            )
            assert "e_tag" in out
            part: capo_s3.types.completed_part.CompletedPart = {
                "part_number": number,
                "e_tag": out["e_tag"],
            }
            if self._checksum_algorithm is not None:
                # the upload declared this algorithm, so S3 wants each part's checksum back
                if "checksum_crc32" in out:
                    part["checksum_crc32"] = out["checksum_crc32"]
                if "checksum_crc32_c" in out:
                    part["checksum_crc32_c"] = out["checksum_crc32_c"]
                if "checksum_crc64_nvme" in out:
                    part["checksum_crc64_nvme"] = out["checksum_crc64_nvme"]
                if "checksum_sha1" in out:
                    part["checksum_sha1"] = out["checksum_sha1"]
                if "checksum_sha256" in out:
                    part["checksum_sha256"] = out["checksum_sha256"]
                if "checksum_sha512" in out:
                    part["checksum_sha512"] = out["checksum_sha512"]
                if "checksum_md5" in out:
                    part["checksum_md5"] = out["checksum_md5"]
                if "checksum_xxhash64" in out:
                    part["checksum_xxhash64"] = out["checksum_xxhash64"]
                if "checksum_xxhash3" in out:
                    part["checksum_xxhash3"] = out["checksum_xxhash3"]
                if "checksum_xxhash128" in out:
                    part["checksum_xxhash128"] = out["checksum_xxhash128"]
            self._parts.append(part)
            del chunk  # the event may wait for the caller long after the slot is free
        yield expected

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        completed = False
        try:
            # First, so that no part is still read or sent below.
            try:
                self._workers.__exit__(exc_type, exc, traceback)
            finally:
                if self._file is not None:
                    self._file.close()
            if self.upload_id is None:
                return
            if exc_type is None and self._all_parts_sent:
                self._check_source(self._path.stat())
                with self._budget.slot():
                    self.output = self._client.complete_multipart_upload(
                        bucket=self._bucket,
                        key=self._key,
                        upload_id=self.upload_id,
                        mpu_object_size=self.total_bytes,
                        multipart_upload={
                            "parts": sorted(
                                self._parts, key=lambda part: part.get("part_number", 0)
                            )
                        },
                        config_overrides=self._config_overrides,
                        if_match=self._if_match,
                        if_none_match=self._if_none_match,
                        sse_customer_algorithm=self._sse_customer_algorithm,
                        sse_customer_key=self._sse_customer_key,
                        sse_customer_key_md5=self._sse_customer_key_md5,
                        request_payer=self._request_payer,
                        expected_bucket_owner=self._expected_bucket_owner,
                    )
                self._checkpoint.clear()
                completed = True
        except BaseException as error:
            exc = error
            raise
        finally:
            self._file = None
            self._active = False
            if self.upload_id is not None and not completed and not self._resumable:
                _abort_incomplete(
                    self._client,
                    self._bucket,
                    self._key,
                    self.upload_id,
                    self._config_overrides,
                    self._request_payer,
                    self._expected_bucket_owner,
                    exc,
                )


class Copy:
    """Entering reads the source and creates the upload, iterating copies the bytes, exiting
    completes or aborts it.

    Metadata and tags are copied by default. Use the corresponding ``REPLACE``
    directive to override them. Multipart copies require permission to read
    source tags unless replaced. Annotations are not copied in multipart mode.
    """

    def __init__(
        self,
        client: S3Client,
        *,
        source_bucket: capo_s3.types.bucket_name.BucketName,
        source_key: capo_s3.types.object_key.ObjectKey,
        bucket: capo_s3.types.bucket_name.BucketName,
        key: capo_s3.types.object_key.ObjectKey,
        part_size: int,
        multipart_threshold: int,
        source_version_id: Optional[
            capo_s3.types.object_version_id.ObjectVersionId
        ] = None,
        config_overrides: Optional[S3ClientConfig] = None,
        acl: Optional[capo_s3.types.object_canned_acl.ObjectCannedACL] = None,
        cache_control: Optional[capo_s3.types.cache_control.CacheControl] = None,
        checksum_algorithm: Optional[
            capo_s3.types.checksum_algorithm.ChecksumAlgorithm
        ] = None,
        content_disposition: Optional[
            capo_s3.types.content_disposition.ContentDisposition
        ] = None,
        content_encoding: Optional[
            capo_s3.types.content_encoding.ContentEncoding
        ] = None,
        content_language: Optional[
            capo_s3.types.content_language.ContentLanguage
        ] = None,
        content_type: Optional[capo_s3.types.content_type.ContentType] = None,
        copy_source_if_match: Optional[
            capo_s3.types.copy_source_if_match.CopySourceIfMatch
        ] = None,
        copy_source_if_modified_since: Optional[
            capo_s3.types.copy_source_if_modified_since.CopySourceIfModifiedSince
        ] = None,
        copy_source_if_none_match: Optional[
            capo_s3.types.copy_source_if_none_match.CopySourceIfNoneMatch
        ] = None,
        copy_source_if_unmodified_since: Optional[
            capo_s3.types.copy_source_if_unmodified_since.CopySourceIfUnmodifiedSince
        ] = None,
        expires: Optional[capo_s3.types.expires.Expires] = None,
        grant_full_control: Optional[
            capo_s3.types.grant_full_control.GrantFullControl
        ] = None,
        grant_read: Optional[capo_s3.types.grant_read.GrantRead] = None,
        grant_read_acp: Optional[capo_s3.types.grant_read_acp.GrantReadACP] = None,
        grant_write_acp: Optional[capo_s3.types.grant_write_acp.GrantWriteACP] = None,
        if_match: Optional[capo_s3.types.if_match.IfMatch] = None,
        if_none_match: Optional[capo_s3.types.if_none_match.IfNoneMatch] = None,
        metadata: Optional[capo_s3.types.metadata.Metadata] = None,
        metadata_directive: Optional[
            capo_s3.types.metadata_directive.MetadataDirective
        ] = None,
        tagging_directive: Optional[
            capo_s3.types.tagging_directive.TaggingDirective
        ] = None,
        server_side_encryption: Optional[
            capo_s3.types.server_side_encryption.ServerSideEncryption
        ] = None,
        storage_class: Optional[capo_s3.types.storage_class.StorageClass] = None,
        website_redirect_location: Optional[
            capo_s3.types.website_redirect_location.WebsiteRedirectLocation
        ] = None,
        sse_customer_algorithm: Optional[
            capo_s3.types.sse_customer_algorithm.SSECustomerAlgorithm
        ] = None,
        sse_customer_key: Optional[
            capo_s3.types.sse_customer_key.SSECustomerKey
        ] = None,
        sse_customer_key_md5: Optional[
            capo_s3.types.sse_customer_key_md5.SSECustomerKeyMD5
        ] = None,
        ssekms_key_id: Optional[capo_s3.types.ssekms_key_id.SSEKMSKeyId] = None,
        ssekms_encryption_context: Optional[
            capo_s3.types.ssekms_encryption_context.SSEKMSEncryptionContext
        ] = None,
        bucket_key_enabled: Optional[
            capo_s3.types.bucket_key_enabled.BucketKeyEnabled
        ] = None,
        copy_source_sse_customer_algorithm: Optional[
            capo_s3.types.copy_source_sse_customer_algorithm.CopySourceSSECustomerAlgorithm
        ] = None,
        copy_source_sse_customer_key: Optional[
            capo_s3.types.copy_source_sse_customer_key.CopySourceSSECustomerKey
        ] = None,
        copy_source_sse_customer_key_md5: Optional[
            capo_s3.types.copy_source_sse_customer_key_md5.CopySourceSSECustomerKeyMD5
        ] = None,
        request_payer: Optional[capo_s3.types.request_payer.RequestPayer] = None,
        tagging: Optional[capo_s3.types.tagging_header.TaggingHeader] = None,
        object_lock_mode: Optional[
            capo_s3.types.object_lock_mode.ObjectLockMode
        ] = None,
        object_lock_retain_until_date: Optional[
            capo_s3.types.object_lock_retain_until_date.ObjectLockRetainUntilDate
        ] = None,
        object_lock_legal_hold_status: Optional[
            capo_s3.types.object_lock_legal_hold_status.ObjectLockLegalHoldStatus
        ] = None,
        object_lock_event_hold: Optional[
            capo_s3.types.object_lock_event_hold.ObjectLockEventHold
        ] = None,
        object_lock_event_hold_duration_days: Optional[
            capo_s3.types.object_lock_event_hold_duration_days.ObjectLockEventHoldDurationDays
        ] = None,
        object_lock_event_hold_duration_years: Optional[
            capo_s3.types.object_lock_event_hold_duration_years.ObjectLockEventHoldDurationYears
        ] = None,
        expected_bucket_owner: Optional[capo_s3.types.account_id.AccountId] = None,
        expected_source_bucket_owner: Optional[
            capo_s3.types.account_id.AccountId
        ] = None,
        budget: _Budget,
        concurrency: int,
    ):
        self._budget = budget
        self._concurrency = concurrency
        self._workers: _Workers  # new ones on each enter
        self._active = False
        self._iterating: _Workers | None = None  # the workers of the iteration
        self._client = client
        self._source_bucket = source_bucket
        self._source_key = source_key
        self._bucket = bucket
        self._key = key
        self._part_size = part_size
        self._multipart_threshold = multipart_threshold
        self._source_version_id = source_version_id
        self._config_overrides = config_overrides
        self._acl = acl
        self._cache_control = cache_control
        self._checksum_algorithm = checksum_algorithm
        self._content_disposition = content_disposition
        self._content_encoding = content_encoding
        self._content_language = content_language
        self._content_type = content_type
        self._copy_source_if_match = copy_source_if_match
        self._copy_source_if_modified_since = copy_source_if_modified_since
        self._copy_source_if_none_match = copy_source_if_none_match
        self._copy_source_if_unmodified_since = copy_source_if_unmodified_since
        self._expires = expires
        self._grant_full_control = grant_full_control
        self._grant_read = grant_read
        self._grant_read_acp = grant_read_acp
        self._grant_write_acp = grant_write_acp
        self._if_match = if_match
        self._if_none_match = if_none_match
        self._metadata = metadata
        self._metadata_directive = metadata_directive
        self._tagging_directive = tagging_directive
        self._server_side_encryption = server_side_encryption
        self._storage_class = storage_class
        self._website_redirect_location = website_redirect_location
        self._sse_customer_algorithm = sse_customer_algorithm
        self._sse_customer_key = sse_customer_key
        self._sse_customer_key_md5 = sse_customer_key_md5
        self._ssekms_key_id = ssekms_key_id
        self._ssekms_encryption_context = ssekms_encryption_context
        self._bucket_key_enabled = bucket_key_enabled
        self._copy_source_sse_customer_algorithm = copy_source_sse_customer_algorithm
        self._copy_source_sse_customer_key = copy_source_sse_customer_key
        self._copy_source_sse_customer_key_md5 = copy_source_sse_customer_key_md5
        self._request_payer = request_payer
        self._tagging = tagging
        self._object_lock_mode = object_lock_mode
        self._object_lock_retain_until_date = object_lock_retain_until_date
        self._object_lock_legal_hold_status = object_lock_legal_hold_status
        self._object_lock_event_hold = object_lock_event_hold
        self._object_lock_event_hold_duration_days = (
            object_lock_event_hold_duration_days
        )
        self._object_lock_event_hold_duration_years = (
            object_lock_event_hold_duration_years
        )
        self._expected_bucket_owner = expected_bucket_owner
        self._expected_source_bucket_owner = expected_source_bucket_owner
        self._copy_source = _copy_source(source_bucket, source_key, source_version_id)
        self._e_tag: str | None = None
        self.total_bytes: int  # set on enter
        self._parts: list[capo_s3.types.completed_part.CompletedPart] = []
        self._all_parts_sent = False
        self.upload_id: str | None = None  # stays None for a single copy_object
        # set once the copy is complete
        self.output: (
            capo_s3.types.copy_object_output.CopyObjectOutput
            | capo_s3.types.complete_multipart_upload_output.CompleteMultipartUploadOutput
            | None
        ) = None

    def __enter__(self) -> Copy:
        if self._active:
            raise RuntimeError("This copy is already open")
        # A copy entered again starts over: the parts it has belong to the last attempt.
        self._parts = []
        self._all_parts_sent = False
        self.upload_id = None
        self.output = None
        with self._budget.slot():
            head = self._client.head_object(
                bucket=self._source_bucket,
                key=self._source_key,
                version_id=self._source_version_id,
                config_overrides=self._config_overrides,
                if_match=self._copy_source_if_match,
                if_modified_since=self._copy_source_if_modified_since,
                if_none_match=self._copy_source_if_none_match,
                if_unmodified_since=self._copy_source_if_unmodified_since,
                sse_customer_algorithm=self._copy_source_sse_customer_algorithm,
                sse_customer_key=self._copy_source_sse_customer_key,
                sse_customer_key_md5=self._copy_source_sse_customer_key_md5,
                request_payer=self._request_payer,
                expected_bucket_owner=self._expected_source_bucket_owner,
            )
        assert "content_length" in head
        self.total_bytes = head["content_length"]
        self._e_tag = head.get("e_tag")
        # As in Java, an object that fits in one part is not worth a multipart upload.
        if self.total_bytes > max(self._part_size, _MIN_PART_SIZE) and (
            self.total_bytes >= self._multipart_threshold
            or self.total_bytes > _MAX_COPY_OBJECT_BYTES
        ):
            self._part_size = _multipart_size(self.total_bytes, self._part_size)

            # CopyObject copies these by itself, a multipart upload starts without them
            if self._metadata_directive != "REPLACE":
                self._cache_control = head.get("cache_control")
                self._content_disposition = head.get("content_disposition")
                self._content_encoding = head.get("content_encoding")
                self._content_language = head.get("content_language")
                self._content_type = head.get("content_type")
                self._expires = head.get("expires")
                self._metadata = head.get("metadata")
            # CopyObject defaults to COPY. Directory buckets have no object tags.
            copy_tags = self._tagging_directive != "REPLACE"
            if copy_tags and self._source_bucket.endswith("--x-s3"):
                self._tagging = None
            elif copy_tags:
                with self._budget.slot():
                    tags = self._client.get_object_tagging(
                        bucket=self._source_bucket,
                        key=self._source_key,
                        version_id=self._source_version_id,
                        config_overrides=self._config_overrides,
                        request_payer=self._request_payer,
                        expected_bucket_owner=self._expected_source_bucket_owner,
                    )
                pairs = [(tag["key"], tag["value"]) for tag in tags["tag_set"]]
                self._tagging = urlencode(pairs, quote_via=quote) or None
            with self._budget.slot():
                created = self._client.create_multipart_upload(
                    bucket=self._bucket,
                    key=self._key,
                    config_overrides=self._config_overrides,
                    acl=self._acl,
                    cache_control=self._cache_control,
                    checksum_algorithm=self._checksum_algorithm,
                    content_disposition=self._content_disposition,
                    content_encoding=self._content_encoding,
                    content_language=self._content_language,
                    content_type=self._content_type,
                    expires=self._expires,
                    grant_full_control=self._grant_full_control,
                    grant_read=self._grant_read,
                    grant_read_acp=self._grant_read_acp,
                    grant_write_acp=self._grant_write_acp,
                    metadata=self._metadata,
                    server_side_encryption=self._server_side_encryption,
                    storage_class=self._storage_class,
                    website_redirect_location=self._website_redirect_location,
                    sse_customer_algorithm=self._sse_customer_algorithm,
                    sse_customer_key=self._sse_customer_key,
                    sse_customer_key_md5=self._sse_customer_key_md5,
                    ssekms_key_id=self._ssekms_key_id,
                    ssekms_encryption_context=self._ssekms_encryption_context,
                    bucket_key_enabled=self._bucket_key_enabled,
                    request_payer=self._request_payer,
                    tagging=self._tagging,
                    object_lock_mode=self._object_lock_mode,
                    object_lock_retain_until_date=self._object_lock_retain_until_date,
                    object_lock_legal_hold_status=self._object_lock_legal_hold_status,
                    object_lock_event_hold=self._object_lock_event_hold,
                    object_lock_event_hold_duration_days=self._object_lock_event_hold_duration_days,
                    object_lock_event_hold_duration_years=self._object_lock_event_hold_duration_years,
                    expected_bucket_owner=self._expected_bucket_owner,
                )
            assert "upload_id" in created
            self.upload_id = created["upload_id"]
        # Last, so that a transfer that could not be entered leaves no workers behind.
        self._workers = _Workers(
            self._concurrency, self._budget.pool, wait_for_room=False
        ).__enter__()
        self._active = True
        return self

    def __iter__(self) -> Iterator[Transferred]:
        if not self._active:
            raise RuntimeError("Enter the copy first")
        if self._iterating is not None:
            raise RuntimeError("This copy is already being iterated")
        self._iterating = workers = self._workers
        if self.upload_id is None:
            with self._budget.slot():
                self.output = self._client.copy_object(
                    bucket=self._bucket,
                    copy_source=self._copy_source,
                    key=self._key,
                    config_overrides=self._config_overrides,
                    acl=self._acl,
                    cache_control=self._cache_control,
                    checksum_algorithm=self._checksum_algorithm,
                    content_disposition=self._content_disposition,
                    content_encoding=self._content_encoding,
                    content_language=self._content_language,
                    content_type=self._content_type,
                    copy_source_if_match=self._copy_source_if_match,
                    copy_source_if_modified_since=self._copy_source_if_modified_since,
                    copy_source_if_none_match=self._copy_source_if_none_match,
                    copy_source_if_unmodified_since=self._copy_source_if_unmodified_since,
                    expires=self._expires,
                    grant_full_control=self._grant_full_control,
                    grant_read=self._grant_read,
                    grant_read_acp=self._grant_read_acp,
                    grant_write_acp=self._grant_write_acp,
                    if_match=self._if_match,
                    if_none_match=self._if_none_match,
                    metadata=self._metadata,
                    metadata_directive=self._metadata_directive,
                    tagging_directive=self._tagging_directive,
                    server_side_encryption=self._server_side_encryption,
                    storage_class=self._storage_class,
                    website_redirect_location=self._website_redirect_location,
                    sse_customer_algorithm=self._sse_customer_algorithm,
                    sse_customer_key=self._sse_customer_key,
                    sse_customer_key_md5=self._sse_customer_key_md5,
                    ssekms_key_id=self._ssekms_key_id,
                    ssekms_encryption_context=self._ssekms_encryption_context,
                    bucket_key_enabled=self._bucket_key_enabled,
                    copy_source_sse_customer_algorithm=self._copy_source_sse_customer_algorithm,
                    copy_source_sse_customer_key=self._copy_source_sse_customer_key,
                    copy_source_sse_customer_key_md5=self._copy_source_sse_customer_key_md5,
                    request_payer=self._request_payer,
                    tagging=self._tagging,
                    object_lock_mode=self._object_lock_mode,
                    object_lock_retain_until_date=self._object_lock_retain_until_date,
                    object_lock_legal_hold_status=self._object_lock_legal_hold_status,
                    object_lock_event_hold=self._object_lock_event_hold,
                    object_lock_event_hold_duration_days=self._object_lock_event_hold_duration_days,
                    object_lock_event_hold_duration_years=self._object_lock_event_hold_duration_years,
                    expected_bucket_owner=self._expected_bucket_owner,
                    expected_source_bucket_owner=self._expected_source_bucket_owner,
                )
            yield Transferred(self.total_bytes, self.total_bytes, self.total_bytes)
            return

        numbers = range(1, -(-self.total_bytes // self._part_size) + 1)
        transferred = 0
        jobs = (partial(self._copy_part, n) for n in numbers)
        for length in workers.run(jobs):
            transferred += length
            yield Transferred(length, transferred, self.total_bytes)
        # The workers end early once they are stopped, and a suspended iterator from an
        # earlier attempt cannot finish a later one.
        if self._iterating is workers and transferred == self.total_bytes:
            self._all_parts_sent = True

    def _copy_part(self, number: int) -> Iterator[int]:
        """Copy one part and yield its length."""
        assert self.upload_id is not None
        start = (number - 1) * self._part_size
        end = min(start + self._part_size, self.total_bytes) - 1
        with self._budget.slot():
            if self._workers.stopped:
                return
            out = self._client.upload_part_copy(
                bucket=self._bucket,
                copy_source=self._copy_source,
                key=self._key,
                part_number=number,
                upload_id=self.upload_id,
                copy_source_if_match=self._e_tag,
                copy_source_range=f"bytes={start}-{end}",
                config_overrides=self._config_overrides,
                sse_customer_algorithm=self._sse_customer_algorithm,
                sse_customer_key=self._sse_customer_key,
                sse_customer_key_md5=self._sse_customer_key_md5,
                copy_source_sse_customer_algorithm=self._copy_source_sse_customer_algorithm,
                copy_source_sse_customer_key=self._copy_source_sse_customer_key,
                copy_source_sse_customer_key_md5=self._copy_source_sse_customer_key_md5,
                request_payer=self._request_payer,
                expected_bucket_owner=self._expected_bucket_owner,
                expected_source_bucket_owner=self._expected_source_bucket_owner,
            )
            assert "copy_part_result" in out
            copied = out["copy_part_result"]
            assert "e_tag" in copied
            part: capo_s3.types.completed_part.CompletedPart = {
                "part_number": number,
                "e_tag": copied["e_tag"],
            }
            if self._checksum_algorithm is not None:
                # the upload declared this algorithm, so S3 wants each part's checksum back
                if "checksum_crc32" in copied:
                    part["checksum_crc32"] = copied["checksum_crc32"]
                if "checksum_crc32_c" in copied:
                    part["checksum_crc32_c"] = copied["checksum_crc32_c"]
                if "checksum_crc64_nvme" in copied:
                    part["checksum_crc64_nvme"] = copied["checksum_crc64_nvme"]
                if "checksum_sha1" in copied:
                    part["checksum_sha1"] = copied["checksum_sha1"]
                if "checksum_sha256" in copied:
                    part["checksum_sha256"] = copied["checksum_sha256"]
                if "checksum_sha512" in copied:
                    part["checksum_sha512"] = copied["checksum_sha512"]
                if "checksum_md5" in copied:
                    part["checksum_md5"] = copied["checksum_md5"]
                if "checksum_xxhash64" in copied:
                    part["checksum_xxhash64"] = copied["checksum_xxhash64"]
                if "checksum_xxhash3" in copied:
                    part["checksum_xxhash3"] = copied["checksum_xxhash3"]
                if "checksum_xxhash128" in copied:
                    part["checksum_xxhash128"] = copied["checksum_xxhash128"]
            self._parts.append(part)
        yield end + 1 - start

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        completed = False
        try:
            # First, so that no part is still copied below.
            self._workers.__exit__(exc_type, exc, traceback)
            if self.upload_id is None:
                return
            if exc_type is None and self._all_parts_sent:
                with self._budget.slot():
                    self.output = self._client.complete_multipart_upload(
                        bucket=self._bucket,
                        key=self._key,
                        upload_id=self.upload_id,
                        mpu_object_size=self.total_bytes,
                        multipart_upload={
                            "parts": sorted(
                                self._parts, key=lambda part: part.get("part_number", 0)
                            )
                        },
                        config_overrides=self._config_overrides,
                        if_match=self._if_match,
                        if_none_match=self._if_none_match,
                        sse_customer_algorithm=self._sse_customer_algorithm,
                        sse_customer_key=self._sse_customer_key,
                        sse_customer_key_md5=self._sse_customer_key_md5,
                        request_payer=self._request_payer,
                        expected_bucket_owner=self._expected_bucket_owner,
                    )
                completed = True
        except BaseException as error:
            exc = error
            raise
        finally:
            self._iterating = None
            self._active = False
            if self.upload_id is not None and not completed:
                _abort_incomplete(
                    self._client,
                    self._bucket,
                    self._key,
                    self.upload_id,
                    self._config_overrides,
                    self._request_payer,
                    self._expected_bucket_owner,
                    exc,
                )


class DownloadEvents(Iterator[Downloaded]):
    """The chunks of a download, as an iterator that can also be entered.

    Iterated as it is, it fetches one part at a time and gives the chunks in order.
    Entered with ``with``, it fetches the parts in parallel and gives the chunks in any
    order: ``offset`` says where each belongs. Leaving the block stops what still runs.
    Inside the block, a loop over the chunks must not use the same client: the parts
    may hold every connection it has, and wait for the loop.
    """

    def __init__(
        self,
        start: Callable[[_Workers | None], Generator[Downloaded, None, None]],
        concurrency: int,
        budget: _Budget,
    ):
        self._start = start
        self._concurrency = concurrency
        self._budget = budget
        self._workers: _Workers  # set on enter
        self._events = start(None)  # runs nothing before the first step
        self._used = False
        self._interrupted = False

    def __next__(self) -> Downloaded:
        # A generator that raised just stops on the next step, which would pass for the
        # end of the object.
        if self._interrupted:
            raise TransferError("The download was interrupted")
        self._used = True
        try:
            return next(self._events)
        except StopIteration:
            raise
        except BaseException:
            self._interrupted = True
            raise

    def close(self) -> None:
        """End the download. An iterator that was entered is closed by its block."""
        self._used = True
        self._events.close()

    def __enter__(self) -> DownloadEvents:
        if self._used:
            raise RuntimeError("Enter a download once, before its first event is taken")
        self._used = True
        self._workers = _Workers(self._concurrency, self._budget.pool).__enter__()
        self._events = self._start(self._workers)
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        try:
            self._workers.__exit__(exc_type, exc, traceback)
        finally:
            try:
                self._events.close()
            except ValueError as error:
                # A step still runs in another thread, and ends by itself.
                if str(error) != "generator already executing":
                    raise


class Download(Iterator[Downloaded]):
    """Publish a regular file only after successful iteration and exit."""

    def __init__(
        self,
        events: DownloadEvents,
        request: DownloadRequest,
        root: Path | None,
        *,
        checkpoint: DownloadCheckpoint | None = None,
    ):
        self._events = events
        self.request = request
        self._root = root
        self._checkpoint = checkpoint
        self._file: _StagedFile | None = None
        self._writing = False  # stays set by a write that failed
        self._complete = False
        self._total = 0

    def __enter__(self) -> Download:
        # The events are spent after one run: another would publish an empty file.
        if self._file is not None:
            raise RuntimeError("A download cannot be entered again")
        self._file = _StagedFile(
            Path(self.request["destination"]), self._root, self._checkpoint
        )
        self._file.open()
        if self._file.direct:
            # It can't seek, so it needs the chunks in order.
            self._events._concurrency = 1
        try:
            self._events.__enter__()
        except BaseException:
            self._file.finish(False, 0)
            raise
        return self

    def __next__(self) -> Downloaded:
        if self._file is None:
            raise RuntimeError("Enter the download first")
        # Taking another event would record the part whose chunk was not written.
        if self._writing:
            raise TransferError("The download was interrupted")
        try:
            event = next(self._events)
        except StopIteration:
            if self._checkpoint is not None:
                # A retry after a failed rename may require no additional GETs.
                self._total = self._checkpoint.get("total_bytes", self._total)
            self._complete = True
            raise
        self._writing = True
        self._file.write(event)
        self._writing = False
        self._total = event.total_bytes
        return event

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        assert self._file is not None
        commit = False
        try:
            # First, so that no part is still fetched below.
            self._events.__exit__(exc_type, exc, traceback)
            commit = self._complete and exc_type is None
        finally:
            self._file.finish(commit, self._total)


class TransferManager:
    """Uploads, downloads and copies whole files and objects, in parts when they are large.

    Args:
        client: The client every request goes through, with its credentials, region and retries. The manager does not open or close it.
        target_part_size_bytes: Positive target of at most 5 GiB. Multipart uploads and copies raise it to at least 5 MiB and enough to stay within 10,000 parts. Range downloads use the exact target.
        multipart_upload_threshold_bytes: Nonnegative size at which to switch to multipart. Empty files always use PutObject. Files above 5 GiB always use multipart. Copies that fit in one part always use CopyObject. Single PUTs buffer the file in memory.
        multipart_download_type: ``"part"`` downloads an object in the parts it was uploaded in, one ``get_object`` with a ``part_number`` each, and an object uploaded in a single request in a single request. ``"range"`` downloads byte ranges of ``target_part_size_bytes``, whatever the object was uploaded in.
        max_concurrency: How many S3 requests this manager has in flight at once, over all its transfers. Less than 1 counts as 1. The abort that cleans up after a failed transfer, a ``download_iter`` that is only iterated and the listing of ``download_directory`` come on top. 1 transfers one part at a time, in order. A client opens at most 10 connections to a host by default, so more than 10 also needs an ``http_handler`` that allows more.
    """

    def __init__(
        self,
        client: S3Client,
        *,
        target_part_size_bytes: int = 8 * 1024**2,
        multipart_upload_threshold_bytes: int = 8 * 1024**2,
        multipart_download_type: Literal["part", "range"] = "part",
        max_concurrency: int = 10,
    ):
        self.client = client
        self.target_part_size_bytes = target_part_size_bytes
        self.multipart_upload_threshold_bytes = multipart_upload_threshold_bytes
        self.multipart_download_type: Literal["part", "range"] = multipart_download_type
        self.max_concurrency = max(1, max_concurrency)
        self._budget = _Budget(self.max_concurrency)

    def upload_iter(
        self,
        source: str | os.PathLike[str],
        bucket: capo_s3.types.bucket_name.BucketName,
        key: capo_s3.types.object_key.ObjectKey,
        *,
        config_overrides: Optional[S3ClientConfig] = None,
        transfer_config_overrides: Optional[TransferConfig] = None,
        acl: Optional[capo_s3.types.object_canned_acl.ObjectCannedACL] = None,
        cache_control: Optional[capo_s3.types.cache_control.CacheControl] = None,
        content_disposition: Optional[
            capo_s3.types.content_disposition.ContentDisposition
        ] = None,
        content_encoding: Optional[
            capo_s3.types.content_encoding.ContentEncoding
        ] = None,
        content_language: Optional[
            capo_s3.types.content_language.ContentLanguage
        ] = None,
        content_type: Optional[capo_s3.types.content_type.ContentType] = None,
        checksum_algorithm: Optional[
            capo_s3.types.checksum_algorithm.ChecksumAlgorithm
        ] = None,
        expires: Optional[capo_s3.types.expires.Expires] = None,
        if_match: Optional[capo_s3.types.if_match.IfMatch] = None,
        if_none_match: Optional[capo_s3.types.if_none_match.IfNoneMatch] = None,
        grant_full_control: Optional[
            capo_s3.types.grant_full_control.GrantFullControl
        ] = None,
        grant_read: Optional[capo_s3.types.grant_read.GrantRead] = None,
        grant_read_acp: Optional[capo_s3.types.grant_read_acp.GrantReadACP] = None,
        grant_write_acp: Optional[capo_s3.types.grant_write_acp.GrantWriteACP] = None,
        metadata: Optional[capo_s3.types.metadata.Metadata] = None,
        server_side_encryption: Optional[
            capo_s3.types.server_side_encryption.ServerSideEncryption
        ] = None,
        storage_class: Optional[capo_s3.types.storage_class.StorageClass] = None,
        website_redirect_location: Optional[
            capo_s3.types.website_redirect_location.WebsiteRedirectLocation
        ] = None,
        sse_customer_algorithm: Optional[
            capo_s3.types.sse_customer_algorithm.SSECustomerAlgorithm
        ] = None,
        sse_customer_key: Optional[
            capo_s3.types.sse_customer_key.SSECustomerKey
        ] = None,
        sse_customer_key_md5: Optional[
            capo_s3.types.sse_customer_key_md5.SSECustomerKeyMD5
        ] = None,
        ssekms_key_id: Optional[capo_s3.types.ssekms_key_id.SSEKMSKeyId] = None,
        ssekms_encryption_context: Optional[
            capo_s3.types.ssekms_encryption_context.SSEKMSEncryptionContext
        ] = None,
        bucket_key_enabled: Optional[
            capo_s3.types.bucket_key_enabled.BucketKeyEnabled
        ] = None,
        request_payer: Optional[capo_s3.types.request_payer.RequestPayer] = None,
        tagging: Optional[capo_s3.types.tagging_header.TaggingHeader] = None,
        object_lock_mode: Optional[
            capo_s3.types.object_lock_mode.ObjectLockMode
        ] = None,
        object_lock_retain_until_date: Optional[
            capo_s3.types.object_lock_retain_until_date.ObjectLockRetainUntilDate
        ] = None,
        object_lock_legal_hold_status: Optional[
            capo_s3.types.object_lock_legal_hold_status.ObjectLockLegalHoldStatus
        ] = None,
        object_lock_event_hold: Optional[
            capo_s3.types.object_lock_event_hold.ObjectLockEventHold
        ] = None,
        object_lock_event_hold_duration_days: Optional[
            capo_s3.types.object_lock_event_hold_duration_days.ObjectLockEventHoldDurationDays
        ] = None,
        object_lock_event_hold_duration_years: Optional[
            capo_s3.types.object_lock_event_hold_duration_years.ObjectLockEventHoldDurationYears
        ] = None,
        expected_bucket_owner: Optional[capo_s3.types.account_id.AccountId] = None,
        checkpoint: Optional[UploadCheckpoint] = None,
    ) -> Upload:
        overrides: TransferConfig = transfer_config_overrides or {}
        return Upload(
            self.client,
            path=Path(source),
            bucket=bucket,
            key=key,
            part_size=overrides.get(
                "target_part_size_bytes", self.target_part_size_bytes
            ),
            multipart_threshold=overrides.get(
                "multipart_upload_threshold_bytes",
                self.multipart_upload_threshold_bytes,
            ),
            config_overrides=config_overrides,
            acl=acl,
            cache_control=cache_control,
            content_disposition=content_disposition,
            content_encoding=content_encoding,
            content_language=content_language,
            content_type=content_type,
            checksum_algorithm=checksum_algorithm,
            expires=expires,
            if_match=if_match,
            if_none_match=if_none_match,
            grant_full_control=grant_full_control,
            grant_read=grant_read,
            grant_read_acp=grant_read_acp,
            grant_write_acp=grant_write_acp,
            metadata=metadata,
            server_side_encryption=server_side_encryption,
            storage_class=storage_class,
            website_redirect_location=website_redirect_location,
            sse_customer_algorithm=sse_customer_algorithm,
            sse_customer_key=sse_customer_key,
            sse_customer_key_md5=sse_customer_key_md5,
            ssekms_key_id=ssekms_key_id,
            ssekms_encryption_context=ssekms_encryption_context,
            bucket_key_enabled=bucket_key_enabled,
            request_payer=request_payer,
            tagging=tagging,
            object_lock_mode=object_lock_mode,
            object_lock_retain_until_date=object_lock_retain_until_date,
            object_lock_legal_hold_status=object_lock_legal_hold_status,
            object_lock_event_hold=object_lock_event_hold,
            object_lock_event_hold_duration_days=object_lock_event_hold_duration_days,
            object_lock_event_hold_duration_years=object_lock_event_hold_duration_years,
            expected_bucket_owner=expected_bucket_owner,
            checkpoint=checkpoint,
            budget=self._budget,
            concurrency=min(
                self.max_concurrency,
                overrides.get("max_concurrency", self.max_concurrency),
            ),
        )

    def upload(
        self,
        source: str | os.PathLike[str],
        bucket: capo_s3.types.bucket_name.BucketName,
        key: capo_s3.types.object_key.ObjectKey,
        *,
        config_overrides: Optional[S3ClientConfig] = None,
        transfer_config_overrides: Optional[TransferConfig] = None,
        acl: Optional[capo_s3.types.object_canned_acl.ObjectCannedACL] = None,
        cache_control: Optional[capo_s3.types.cache_control.CacheControl] = None,
        content_disposition: Optional[
            capo_s3.types.content_disposition.ContentDisposition
        ] = None,
        content_encoding: Optional[
            capo_s3.types.content_encoding.ContentEncoding
        ] = None,
        content_language: Optional[
            capo_s3.types.content_language.ContentLanguage
        ] = None,
        content_type: Optional[capo_s3.types.content_type.ContentType] = None,
        checksum_algorithm: Optional[
            capo_s3.types.checksum_algorithm.ChecksumAlgorithm
        ] = None,
        expires: Optional[capo_s3.types.expires.Expires] = None,
        if_match: Optional[capo_s3.types.if_match.IfMatch] = None,
        if_none_match: Optional[capo_s3.types.if_none_match.IfNoneMatch] = None,
        grant_full_control: Optional[
            capo_s3.types.grant_full_control.GrantFullControl
        ] = None,
        grant_read: Optional[capo_s3.types.grant_read.GrantRead] = None,
        grant_read_acp: Optional[capo_s3.types.grant_read_acp.GrantReadACP] = None,
        grant_write_acp: Optional[capo_s3.types.grant_write_acp.GrantWriteACP] = None,
        metadata: Optional[capo_s3.types.metadata.Metadata] = None,
        server_side_encryption: Optional[
            capo_s3.types.server_side_encryption.ServerSideEncryption
        ] = None,
        storage_class: Optional[capo_s3.types.storage_class.StorageClass] = None,
        website_redirect_location: Optional[
            capo_s3.types.website_redirect_location.WebsiteRedirectLocation
        ] = None,
        sse_customer_algorithm: Optional[
            capo_s3.types.sse_customer_algorithm.SSECustomerAlgorithm
        ] = None,
        sse_customer_key: Optional[
            capo_s3.types.sse_customer_key.SSECustomerKey
        ] = None,
        sse_customer_key_md5: Optional[
            capo_s3.types.sse_customer_key_md5.SSECustomerKeyMD5
        ] = None,
        ssekms_key_id: Optional[capo_s3.types.ssekms_key_id.SSEKMSKeyId] = None,
        ssekms_encryption_context: Optional[
            capo_s3.types.ssekms_encryption_context.SSEKMSEncryptionContext
        ] = None,
        bucket_key_enabled: Optional[
            capo_s3.types.bucket_key_enabled.BucketKeyEnabled
        ] = None,
        request_payer: Optional[capo_s3.types.request_payer.RequestPayer] = None,
        tagging: Optional[capo_s3.types.tagging_header.TaggingHeader] = None,
        object_lock_mode: Optional[
            capo_s3.types.object_lock_mode.ObjectLockMode
        ] = None,
        object_lock_retain_until_date: Optional[
            capo_s3.types.object_lock_retain_until_date.ObjectLockRetainUntilDate
        ] = None,
        object_lock_legal_hold_status: Optional[
            capo_s3.types.object_lock_legal_hold_status.ObjectLockLegalHoldStatus
        ] = None,
        object_lock_event_hold: Optional[
            capo_s3.types.object_lock_event_hold.ObjectLockEventHold
        ] = None,
        object_lock_event_hold_duration_days: Optional[
            capo_s3.types.object_lock_event_hold_duration_days.ObjectLockEventHoldDurationDays
        ] = None,
        object_lock_event_hold_duration_years: Optional[
            capo_s3.types.object_lock_event_hold_duration_years.ObjectLockEventHoldDurationYears
        ] = None,
        expected_bucket_owner: Optional[capo_s3.types.account_id.AccountId] = None,
        checkpoint: Optional[UploadCheckpoint] = None,
    ) -> (
        capo_s3.types.put_object_output.PutObjectOutput
        | capo_s3.types.complete_multipart_upload_output.CompleteMultipartUploadOutput
    ):
        with self.upload_iter(
            source,
            bucket,
            key,
            config_overrides=config_overrides,
            transfer_config_overrides=transfer_config_overrides,
            acl=acl,
            cache_control=cache_control,
            content_disposition=content_disposition,
            content_encoding=content_encoding,
            content_language=content_language,
            content_type=content_type,
            checksum_algorithm=checksum_algorithm,
            expires=expires,
            if_match=if_match,
            if_none_match=if_none_match,
            grant_full_control=grant_full_control,
            grant_read=grant_read,
            grant_read_acp=grant_read_acp,
            grant_write_acp=grant_write_acp,
            metadata=metadata,
            server_side_encryption=server_side_encryption,
            storage_class=storage_class,
            website_redirect_location=website_redirect_location,
            sse_customer_algorithm=sse_customer_algorithm,
            sse_customer_key=sse_customer_key,
            sse_customer_key_md5=sse_customer_key_md5,
            ssekms_key_id=ssekms_key_id,
            ssekms_encryption_context=ssekms_encryption_context,
            bucket_key_enabled=bucket_key_enabled,
            request_payer=request_payer,
            tagging=tagging,
            object_lock_mode=object_lock_mode,
            object_lock_retain_until_date=object_lock_retain_until_date,
            object_lock_legal_hold_status=object_lock_legal_hold_status,
            object_lock_event_hold=object_lock_event_hold,
            object_lock_event_hold_duration_days=object_lock_event_hold_duration_days,
            object_lock_event_hold_duration_years=object_lock_event_hold_duration_years,
            expected_bucket_owner=expected_bucket_owner,
            checkpoint=checkpoint,
        ) as upload:
            for _ in upload:
                pass
        assert upload.output is not None
        return upload.output

    def resume_upload_iter(
        self,
        checkpoint: UploadCheckpoint,
        *,
        config_overrides: Optional[S3ClientConfig] = None,
        sse_customer_key: Optional[
            capo_s3.types.sse_customer_key.SSECustomerKey
        ] = None,
    ) -> Upload:
        """The upload ``checkpoint`` records, with the arguments it was started with, to run
        as one from ``upload_iter``. It sends only the parts S3 does not have yet; a source
        that changed since starts over, after aborting the old multipart upload.
        """
        request = checkpoint["request"]
        return self.upload_iter(
            request["source"],
            request["bucket"],
            request["key"],
            config_overrides=config_overrides,
            acl=request.get("acl"),
            cache_control=request.get("cache_control"),
            content_disposition=request.get("content_disposition"),
            content_encoding=request.get("content_encoding"),
            content_language=request.get("content_language"),
            content_type=request.get("content_type"),
            checksum_algorithm=request.get("checksum_algorithm"),
            expires=request.get("expires"),
            if_match=request.get("if_match"),
            if_none_match=request.get("if_none_match"),
            grant_full_control=request.get("grant_full_control"),
            grant_read=request.get("grant_read"),
            grant_read_acp=request.get("grant_read_acp"),
            grant_write_acp=request.get("grant_write_acp"),
            metadata=request.get("metadata"),
            server_side_encryption=request.get("server_side_encryption"),
            storage_class=request.get("storage_class"),
            website_redirect_location=request.get("website_redirect_location"),
            sse_customer_algorithm=request.get("sse_customer_algorithm"),
            sse_customer_key_md5=request.get("sse_customer_key_md5"),
            ssekms_key_id=request.get("ssekms_key_id"),
            ssekms_encryption_context=request.get("ssekms_encryption_context"),
            bucket_key_enabled=request.get("bucket_key_enabled"),
            request_payer=request.get("request_payer"),
            tagging=request.get("tagging"),
            object_lock_mode=request.get("object_lock_mode"),
            object_lock_retain_until_date=_restored_time(
                request.get("object_lock_retain_until_date")
            ),
            object_lock_legal_hold_status=request.get("object_lock_legal_hold_status"),
            object_lock_event_hold=request.get("object_lock_event_hold"),
            object_lock_event_hold_duration_days=request.get(
                "object_lock_event_hold_duration_days"
            ),
            object_lock_event_hold_duration_years=request.get(
                "object_lock_event_hold_duration_years"
            ),
            expected_bucket_owner=request.get("expected_bucket_owner"),
            sse_customer_key=sse_customer_key,
            transfer_config_overrides={
                "target_part_size_bytes": checkpoint.get(
                    "part_size", self.target_part_size_bytes
                ),
                "multipart_upload_threshold_bytes": checkpoint.get(
                    "multipart_threshold", self.multipart_upload_threshold_bytes
                ),
            },
            checkpoint=checkpoint,
        )

    def resume_upload(
        self,
        checkpoint: UploadCheckpoint,
        *,
        config_overrides: Optional[S3ClientConfig] = None,
        sse_customer_key: Optional[
            capo_s3.types.sse_customer_key.SSECustomerKey
        ] = None,
    ) -> (
        capo_s3.types.put_object_output.PutObjectOutput
        | capo_s3.types.complete_multipart_upload_output.CompleteMultipartUploadOutput
    ):
        """Finish the upload ``checkpoint`` records, as ``resume_upload_iter`` does."""
        with self.resume_upload_iter(
            checkpoint,
            config_overrides=config_overrides,
            sse_customer_key=sse_customer_key,
        ) as upload:
            for _ in upload:
                pass
        assert upload.output is not None
        return upload.output

    def download_iter(
        self,
        bucket: capo_s3.types.bucket_name.BucketName,
        key: capo_s3.types.object_key.ObjectKey,
        *,
        config_overrides: Optional[S3ClientConfig] = None,
        transfer_config_overrides: Optional[TransferConfig] = None,
        if_match: Optional[capo_s3.types.if_match.IfMatch] = None,
        if_modified_since: Optional[
            capo_s3.types.if_modified_since.IfModifiedSince
        ] = None,
        if_none_match: Optional[capo_s3.types.if_none_match.IfNoneMatch] = None,
        if_unmodified_since: Optional[
            capo_s3.types.if_unmodified_since.IfUnmodifiedSince
        ] = None,
        response_cache_control: Optional[
            capo_s3.types.response_cache_control.ResponseCacheControl
        ] = None,
        response_content_disposition: Optional[
            capo_s3.types.response_content_disposition.ResponseContentDisposition
        ] = None,
        response_content_encoding: Optional[
            capo_s3.types.response_content_encoding.ResponseContentEncoding
        ] = None,
        response_content_language: Optional[
            capo_s3.types.response_content_language.ResponseContentLanguage
        ] = None,
        response_content_type: Optional[
            capo_s3.types.response_content_type.ResponseContentType
        ] = None,
        response_expires: Optional[
            capo_s3.types.response_expires.ResponseExpires
        ] = None,
        version_id: Optional[capo_s3.types.object_version_id.ObjectVersionId] = None,
        sse_customer_algorithm: Optional[
            capo_s3.types.sse_customer_algorithm.SSECustomerAlgorithm
        ] = None,
        sse_customer_key: Optional[
            capo_s3.types.sse_customer_key.SSECustomerKey
        ] = None,
        sse_customer_key_md5: Optional[
            capo_s3.types.sse_customer_key_md5.SSECustomerKeyMD5
        ] = None,
        request_payer: Optional[capo_s3.types.request_payer.RequestPayer] = None,
        expected_bucket_owner: Optional[capo_s3.types.account_id.AccountId] = None,
        checksum_mode: Optional[capo_s3.types.checksum_mode.ChecksumMode] = None,
        checkpoint: Optional[DownloadCheckpoint] = None,
    ) -> DownloadEvents:
        """Stream the chunks of an object, one part at a time and in order.

        Enter the result, with ``with``, to fetch its parts in parallel: the chunks then come
        in any order, and ``offset`` says where each belongs. Don't use the same client inside that
        loop: it could wait forever. Without entering it, wrap it in
        ``contextlib.closing`` if you may stop early.

        After a step that raised, a timeout too, the next one raises ``TransferError``. A
        ``checkpoint`` lets ``resume_download_iter`` fetch the rest.
        """
        overrides: TransferConfig = transfer_config_overrides or {}
        start = partial(
            self._download_events,
            bucket=bucket,
            key=key,
            config_overrides=config_overrides,
            transfer_config_overrides=transfer_config_overrides,
            if_match=if_match,
            if_modified_since=if_modified_since,
            if_none_match=if_none_match,
            if_unmodified_since=if_unmodified_since,
            response_cache_control=response_cache_control,
            response_content_disposition=response_content_disposition,
            response_content_encoding=response_content_encoding,
            response_content_language=response_content_language,
            response_content_type=response_content_type,
            response_expires=response_expires,
            version_id=version_id,
            sse_customer_algorithm=sse_customer_algorithm,
            sse_customer_key=sse_customer_key,
            sse_customer_key_md5=sse_customer_key_md5,
            request_payer=request_payer,
            expected_bucket_owner=expected_bucket_owner,
            checksum_mode=checksum_mode,
            checkpoint=checkpoint,
        )
        return DownloadEvents(
            start,
            min(
                self.max_concurrency,
                overrides.get("max_concurrency", self.max_concurrency),
            ),
            self._budget,
        )

    def _download_events(
        self,
        workers: _Workers | None,
        bucket: capo_s3.types.bucket_name.BucketName,
        key: capo_s3.types.object_key.ObjectKey,
        *,
        config_overrides: Optional[S3ClientConfig] = None,
        transfer_config_overrides: Optional[TransferConfig] = None,
        if_match: Optional[capo_s3.types.if_match.IfMatch] = None,
        if_modified_since: Optional[
            capo_s3.types.if_modified_since.IfModifiedSince
        ] = None,
        if_none_match: Optional[capo_s3.types.if_none_match.IfNoneMatch] = None,
        if_unmodified_since: Optional[
            capo_s3.types.if_unmodified_since.IfUnmodifiedSince
        ] = None,
        response_cache_control: Optional[
            capo_s3.types.response_cache_control.ResponseCacheControl
        ] = None,
        response_content_disposition: Optional[
            capo_s3.types.response_content_disposition.ResponseContentDisposition
        ] = None,
        response_content_encoding: Optional[
            capo_s3.types.response_content_encoding.ResponseContentEncoding
        ] = None,
        response_content_language: Optional[
            capo_s3.types.response_content_language.ResponseContentLanguage
        ] = None,
        response_content_type: Optional[
            capo_s3.types.response_content_type.ResponseContentType
        ] = None,
        response_expires: Optional[
            capo_s3.types.response_expires.ResponseExpires
        ] = None,
        version_id: Optional[capo_s3.types.object_version_id.ObjectVersionId] = None,
        sse_customer_algorithm: Optional[
            capo_s3.types.sse_customer_algorithm.SSECustomerAlgorithm
        ] = None,
        sse_customer_key: Optional[
            capo_s3.types.sse_customer_key.SSECustomerKey
        ] = None,
        sse_customer_key_md5: Optional[
            capo_s3.types.sse_customer_key_md5.SSECustomerKeyMD5
        ] = None,
        request_payer: Optional[capo_s3.types.request_payer.RequestPayer] = None,
        expected_bucket_owner: Optional[capo_s3.types.account_id.AccountId] = None,
        checksum_mode: Optional[capo_s3.types.checksum_mode.ChecksumMode] = None,
        checkpoint: Optional[DownloadCheckpoint] = None,
    ) -> Generator[Downloaded, None, None]:
        """What ``download_iter`` gives, with ``workers`` for its parts if it was entered."""
        overrides: TransferConfig = transfer_config_overrides or {}
        state: DownloadCheckpoint = {} if checkpoint is None else checkpoint
        # a resumed download keeps the settings its parts were counted in
        part_size = state.get(
            "part_size",
            overrides.get("target_part_size_bytes", self.target_part_size_bytes),
        )
        download_type = state.get(
            "download_type",
            overrides.get("multipart_download_type", self.multipart_download_type),
        )
        completed = state.get("completed_parts", [])
        state.update(
            {
                "request": {
                    "bucket": bucket,
                    "key": key,
                    "if_match": if_match,
                    "if_modified_since": _saved_time(if_modified_since),
                    "if_none_match": if_none_match,
                    "if_unmodified_since": _saved_time(if_unmodified_since),
                    "response_cache_control": response_cache_control,
                    "response_content_disposition": response_content_disposition,
                    "response_content_encoding": response_content_encoding,
                    "response_content_language": response_content_language,
                    "response_content_type": response_content_type,
                    "response_expires": _saved_time(response_expires),
                    "version_id": version_id,
                    "sse_customer_algorithm": sse_customer_algorithm,
                    "sse_customer_key_md5": sse_customer_key_md5,
                    "request_payer": request_payer,
                    "expected_bucket_owner": expected_bucket_owner,
                    "checksum_mode": checksum_mode,
                },
                "download_type": download_type,
                "part_size": part_size,
                "completed_parts": completed,
            }
        )
        transferred = state.get("transferred_bytes", 0)
        # Without workers this is one request in the caller, whose loop may use the manager
        # for something else: a slot held meanwhile could make that wait forever.
        slot = nullcontext if workers is None else self._budget.slot

        def fetch(number: int) -> Generator[tuple[int, bytes] | _PartEnd, None, None]:
            """The chunks of one part, each with its offset in the object."""
            e_tag = state.get("e_tag", if_match)
            with slot():
                if workers is not None and workers.stopped:
                    return
                if download_type == "part":
                    response = self.client.get_object(
                        bucket=bucket,
                        key=key,
                        part_number=number,
                        if_match=e_tag,
                        config_overrides=config_overrides,
                        if_modified_since=if_modified_since,
                        if_none_match=if_none_match,
                        if_unmodified_since=if_unmodified_since,
                        response_cache_control=response_cache_control,
                        response_content_disposition=response_content_disposition,
                        response_content_encoding=response_content_encoding,
                        response_content_language=response_content_language,
                        response_content_type=response_content_type,
                        response_expires=response_expires,
                        version_id=version_id,
                        sse_customer_algorithm=sse_customer_algorithm,
                        sse_customer_key=sse_customer_key,
                        sse_customer_key_md5=sse_customer_key_md5,
                        request_payer=request_payer,
                        expected_bucket_owner=expected_bucket_owner,
                        checksum_mode=checksum_mode,
                    )
                else:
                    start = (number - 1) * part_size
                    response = self.client.get_object(
                        bucket=bucket,
                        key=key,
                        range=f"bytes={start}-{start + part_size - 1}",
                        if_match=e_tag,
                        config_overrides=config_overrides,
                        if_modified_since=if_modified_since,
                        if_none_match=if_none_match,
                        if_unmodified_since=if_unmodified_since,
                        response_cache_control=response_cache_control,
                        response_content_disposition=response_content_disposition,
                        response_content_encoding=response_content_encoding,
                        response_content_language=response_content_language,
                        response_content_type=response_content_type,
                        response_expires=response_expires,
                        version_id=version_id,
                        sse_customer_algorithm=sse_customer_algorithm,
                        sse_customer_key=sse_customer_key,
                        sse_customer_key_md5=sse_customer_key_md5,
                        request_payer=request_payer,
                        expected_bucket_owner=expected_bucket_owner,
                        checksum_mode=checksum_mode,
                    )
                with response as out:
                    offset, expected, total = _download_bounds(
                        out.get("content_range"), out.get("content_length")
                    )
                    if "total_bytes" not in state:
                        # the first request, which runs alone and in the caller
                        state["total_bytes"] = total
                        if "parts_count" in out:
                            state["parts_count"] = out["parts_count"]
                        if "e_tag" in out:
                            state["e_tag"] = out["e_tag"]
                    elif e_tag is not None and out.get("e_tag", e_tag) != e_tag:
                        raise TransferError("S3 object changed during download")
                    length = 0
                    for chunk in out["body"]:
                        yield offset + length, chunk
                        length += len(chunk)
                    # Never recorded, so that a resume fetches it again.
                    if length != expected:
                        raise TransferError(f"The body of part {number} ended early")
            yield _PartEnd(number, length)

        def received(item: tuple[int, bytes] | _PartEnd) -> Downloaded | None:
            nonlocal transferred
            if isinstance(item, _PartEnd):
                # The caller is done with every chunk of the part: a file has them written.
                completed.append(item.number)
                state["transferred_bytes"] = (
                    state.get("transferred_bytes", 0) + item.length
                )
                return None
            offset, chunk = item
            transferred += len(chunk)
            return Downloaded(chunk, offset, transferred, state["total_bytes"])

        if "total_bytes" not in state:
            try:
                with closing(fetch(1)) as items:
                    for item in items:
                        if (event := received(item)) is not None:
                            yield event
            except Exception as error:
                # Only opening the first range can signal an empty object.
                # Never retry a failed read, write or close as an empty GET.
                if (
                    "total_bytes" in state
                    or download_type != "range"
                    or not _is_invalid_range(error)
                ):
                    raise
                with slot():
                    head = self.client.head_object(
                        bucket=bucket,
                        key=key,
                        if_match=if_match,
                        config_overrides=config_overrides,
                        if_modified_since=if_modified_since,
                        if_none_match=if_none_match,
                        if_unmodified_since=if_unmodified_since,
                        response_cache_control=response_cache_control,
                        response_content_disposition=response_content_disposition,
                        response_content_encoding=response_content_encoding,
                        response_content_language=response_content_language,
                        response_content_type=response_content_type,
                        response_expires=response_expires,
                        version_id=version_id,
                        sse_customer_algorithm=sse_customer_algorithm,
                        sse_customer_key=sse_customer_key,
                        sse_customer_key_md5=sse_customer_key_md5,
                        request_payer=request_payer,
                        expected_bucket_owner=expected_bucket_owner,
                        checksum_mode=checksum_mode,
                    )
                if head.get("content_length") != 0:
                    raise
                state["total_bytes"] = 0
                if "e_tag" in head:
                    state["e_tag"] = head["e_tag"]
        numbers: Iterable[int]
        if download_type == "range":
            numbers = range(1, -(-state["total_bytes"] // part_size) + 1)
        elif "parts_count" in state:
            numbers = range(1, state["parts_count"] + 1)
        else:
            # S3 sends no count for an object uploaded in one request, and some compatible stores
            # never do: ask for one part after another until every byte is there.
            workers = None
            numbers = takewhile(lambda _: transferred < state["total_bytes"], count(1))
        done = set(completed)
        jobs = (partial(fetch, n) for n in numbers if n not in done)
        if workers is None:
            # one part at a time, in the caller, so there is nothing to enter
            workers = _Workers(1, self._budget.pool)
        with closing(workers.run(jobs)) as items:
            for item in items:
                if (event := received(item)) is not None:
                    yield event
        # The workers end early once they are stopped.
        if state.get("transferred_bytes", 0) < state["total_bytes"]:
            raise TransferError("The download was interrupted")
        # File downloads clear their checkpoint only after the atomic rename.
        if "temporary_file" not in state:
            state.clear()

    def download(
        self,
        bucket: capo_s3.types.bucket_name.BucketName,
        key: capo_s3.types.object_key.ObjectKey,
        destination: str | os.PathLike[str],
        *,
        config_overrides: Optional[S3ClientConfig] = None,
        transfer_config_overrides: Optional[TransferConfig] = None,
        if_match: Optional[capo_s3.types.if_match.IfMatch] = None,
        if_modified_since: Optional[
            capo_s3.types.if_modified_since.IfModifiedSince
        ] = None,
        if_none_match: Optional[capo_s3.types.if_none_match.IfNoneMatch] = None,
        if_unmodified_since: Optional[
            capo_s3.types.if_unmodified_since.IfUnmodifiedSince
        ] = None,
        response_cache_control: Optional[
            capo_s3.types.response_cache_control.ResponseCacheControl
        ] = None,
        response_content_disposition: Optional[
            capo_s3.types.response_content_disposition.ResponseContentDisposition
        ] = None,
        response_content_encoding: Optional[
            capo_s3.types.response_content_encoding.ResponseContentEncoding
        ] = None,
        response_content_language: Optional[
            capo_s3.types.response_content_language.ResponseContentLanguage
        ] = None,
        response_content_type: Optional[
            capo_s3.types.response_content_type.ResponseContentType
        ] = None,
        response_expires: Optional[
            capo_s3.types.response_expires.ResponseExpires
        ] = None,
        version_id: Optional[capo_s3.types.object_version_id.ObjectVersionId] = None,
        sse_customer_algorithm: Optional[
            capo_s3.types.sse_customer_algorithm.SSECustomerAlgorithm
        ] = None,
        sse_customer_key: Optional[
            capo_s3.types.sse_customer_key.SSECustomerKey
        ] = None,
        sse_customer_key_md5: Optional[
            capo_s3.types.sse_customer_key_md5.SSECustomerKeyMD5
        ] = None,
        request_payer: Optional[capo_s3.types.request_payer.RequestPayer] = None,
        expected_bucket_owner: Optional[capo_s3.types.account_id.AccountId] = None,
        checksum_mode: Optional[capo_s3.types.checksum_mode.ChecksumMode] = None,
        checkpoint: Optional[DownloadCheckpoint] = None,
    ) -> None:
        """Replace the destination atomically and keep partial data if resumable.

        Ordinary symlinks target their referents. Explicit descriptors such as
        /dev/stdout and /dev/fd/N, and special files such as /dev/null, stream
        directly without atomic replacement or partial resume.
        Directory downloads still reject symlinks and special files.
        New regular files respect the umask. Replacements keep basic POSIX mode bits.
        """
        events = self.download_iter(
            bucket,
            key,
            config_overrides=config_overrides,
            transfer_config_overrides=transfer_config_overrides,
            if_match=if_match,
            if_modified_since=if_modified_since,
            if_none_match=if_none_match,
            if_unmodified_since=if_unmodified_since,
            response_cache_control=response_cache_control,
            response_content_disposition=response_content_disposition,
            response_content_encoding=response_content_encoding,
            response_content_language=response_content_language,
            response_content_type=response_content_type,
            response_expires=response_expires,
            version_id=version_id,
            sse_customer_algorithm=sse_customer_algorithm,
            sse_customer_key=sse_customer_key,
            sse_customer_key_md5=sse_customer_key_md5,
            request_payer=request_payer,
            expected_bucket_owner=expected_bucket_owner,
            checksum_mode=checksum_mode,
            checkpoint=checkpoint,
        )
        request: DownloadRequest = {
            "bucket": bucket,
            "key": key,
            "destination": Path(destination),
        }
        transfer = Download(events, request, None, checkpoint=checkpoint)
        with transfer:
            for _ in transfer:
                pass

    def resume_download_iter(
        self,
        checkpoint: DownloadCheckpoint,
        *,
        config_overrides: Optional[S3ClientConfig] = None,
        sse_customer_key: Optional[
            capo_s3.types.sse_customer_key.SSECustomerKey
        ] = None,
    ) -> DownloadEvents:
        """The download ``checkpoint`` records, with the arguments it was started with, as
        ``download_iter`` gives it: only the parts that had not arrived, in order, or in parallel
        and in any order once entered.
        """
        request = checkpoint["request"]
        return self.download_iter(
            request["bucket"],
            request["key"],
            config_overrides=config_overrides,
            if_match=request.get("if_match"),
            if_modified_since=_restored_time(request.get("if_modified_since")),
            if_none_match=request.get("if_none_match"),
            if_unmodified_since=_restored_time(request.get("if_unmodified_since")),
            response_cache_control=request.get("response_cache_control"),
            response_content_disposition=request.get("response_content_disposition"),
            response_content_encoding=request.get("response_content_encoding"),
            response_content_language=request.get("response_content_language"),
            response_content_type=request.get("response_content_type"),
            response_expires=_restored_time(request.get("response_expires")),
            version_id=request.get("version_id"),
            sse_customer_algorithm=request.get("sse_customer_algorithm"),
            sse_customer_key_md5=request.get("sse_customer_key_md5"),
            request_payer=request.get("request_payer"),
            expected_bucket_owner=request.get("expected_bucket_owner"),
            checksum_mode=request.get("checksum_mode"),
            sse_customer_key=sse_customer_key,
            checkpoint=checkpoint,
        )

    def resume_download(
        self,
        checkpoint: DownloadCheckpoint,
        *,
        config_overrides: Optional[S3ClientConfig] = None,
        sse_customer_key: Optional[
            capo_s3.types.sse_customer_key.SSECustomerKey
        ] = None,
    ) -> None:
        """Finish the download ``checkpoint`` records: fetch the parts it does not list, and publish the file."""
        request = checkpoint["request"]
        self.download(
            request["bucket"],
            request["key"],
            checkpoint["destination"],
            config_overrides=config_overrides,
            if_match=request.get("if_match"),
            if_modified_since=_restored_time(request.get("if_modified_since")),
            if_none_match=request.get("if_none_match"),
            if_unmodified_since=_restored_time(request.get("if_unmodified_since")),
            response_cache_control=request.get("response_cache_control"),
            response_content_disposition=request.get("response_content_disposition"),
            response_content_encoding=request.get("response_content_encoding"),
            response_content_language=request.get("response_content_language"),
            response_content_type=request.get("response_content_type"),
            response_expires=_restored_time(request.get("response_expires")),
            version_id=request.get("version_id"),
            sse_customer_algorithm=request.get("sse_customer_algorithm"),
            sse_customer_key_md5=request.get("sse_customer_key_md5"),
            request_payer=request.get("request_payer"),
            expected_bucket_owner=request.get("expected_bucket_owner"),
            checksum_mode=request.get("checksum_mode"),
            sse_customer_key=sse_customer_key,
            checkpoint=checkpoint,
        )

    def copy_iter(
        self,
        source_bucket: capo_s3.types.bucket_name.BucketName,
        source_key: capo_s3.types.object_key.ObjectKey,
        bucket: capo_s3.types.bucket_name.BucketName,
        key: capo_s3.types.object_key.ObjectKey,
        *,
        source_version_id: Optional[
            capo_s3.types.object_version_id.ObjectVersionId
        ] = None,
        config_overrides: Optional[S3ClientConfig] = None,
        transfer_config_overrides: Optional[TransferConfig] = None,
        acl: Optional[capo_s3.types.object_canned_acl.ObjectCannedACL] = None,
        cache_control: Optional[capo_s3.types.cache_control.CacheControl] = None,
        checksum_algorithm: Optional[
            capo_s3.types.checksum_algorithm.ChecksumAlgorithm
        ] = None,
        content_disposition: Optional[
            capo_s3.types.content_disposition.ContentDisposition
        ] = None,
        content_encoding: Optional[
            capo_s3.types.content_encoding.ContentEncoding
        ] = None,
        content_language: Optional[
            capo_s3.types.content_language.ContentLanguage
        ] = None,
        content_type: Optional[capo_s3.types.content_type.ContentType] = None,
        copy_source_if_match: Optional[
            capo_s3.types.copy_source_if_match.CopySourceIfMatch
        ] = None,
        copy_source_if_modified_since: Optional[
            capo_s3.types.copy_source_if_modified_since.CopySourceIfModifiedSince
        ] = None,
        copy_source_if_none_match: Optional[
            capo_s3.types.copy_source_if_none_match.CopySourceIfNoneMatch
        ] = None,
        copy_source_if_unmodified_since: Optional[
            capo_s3.types.copy_source_if_unmodified_since.CopySourceIfUnmodifiedSince
        ] = None,
        expires: Optional[capo_s3.types.expires.Expires] = None,
        grant_full_control: Optional[
            capo_s3.types.grant_full_control.GrantFullControl
        ] = None,
        grant_read: Optional[capo_s3.types.grant_read.GrantRead] = None,
        grant_read_acp: Optional[capo_s3.types.grant_read_acp.GrantReadACP] = None,
        grant_write_acp: Optional[capo_s3.types.grant_write_acp.GrantWriteACP] = None,
        if_match: Optional[capo_s3.types.if_match.IfMatch] = None,
        if_none_match: Optional[capo_s3.types.if_none_match.IfNoneMatch] = None,
        metadata: Optional[capo_s3.types.metadata.Metadata] = None,
        metadata_directive: Optional[
            capo_s3.types.metadata_directive.MetadataDirective
        ] = None,
        tagging_directive: Optional[
            capo_s3.types.tagging_directive.TaggingDirective
        ] = None,
        server_side_encryption: Optional[
            capo_s3.types.server_side_encryption.ServerSideEncryption
        ] = None,
        storage_class: Optional[capo_s3.types.storage_class.StorageClass] = None,
        website_redirect_location: Optional[
            capo_s3.types.website_redirect_location.WebsiteRedirectLocation
        ] = None,
        sse_customer_algorithm: Optional[
            capo_s3.types.sse_customer_algorithm.SSECustomerAlgorithm
        ] = None,
        sse_customer_key: Optional[
            capo_s3.types.sse_customer_key.SSECustomerKey
        ] = None,
        sse_customer_key_md5: Optional[
            capo_s3.types.sse_customer_key_md5.SSECustomerKeyMD5
        ] = None,
        ssekms_key_id: Optional[capo_s3.types.ssekms_key_id.SSEKMSKeyId] = None,
        ssekms_encryption_context: Optional[
            capo_s3.types.ssekms_encryption_context.SSEKMSEncryptionContext
        ] = None,
        bucket_key_enabled: Optional[
            capo_s3.types.bucket_key_enabled.BucketKeyEnabled
        ] = None,
        copy_source_sse_customer_algorithm: Optional[
            capo_s3.types.copy_source_sse_customer_algorithm.CopySourceSSECustomerAlgorithm
        ] = None,
        copy_source_sse_customer_key: Optional[
            capo_s3.types.copy_source_sse_customer_key.CopySourceSSECustomerKey
        ] = None,
        copy_source_sse_customer_key_md5: Optional[
            capo_s3.types.copy_source_sse_customer_key_md5.CopySourceSSECustomerKeyMD5
        ] = None,
        request_payer: Optional[capo_s3.types.request_payer.RequestPayer] = None,
        tagging: Optional[capo_s3.types.tagging_header.TaggingHeader] = None,
        object_lock_mode: Optional[
            capo_s3.types.object_lock_mode.ObjectLockMode
        ] = None,
        object_lock_retain_until_date: Optional[
            capo_s3.types.object_lock_retain_until_date.ObjectLockRetainUntilDate
        ] = None,
        object_lock_legal_hold_status: Optional[
            capo_s3.types.object_lock_legal_hold_status.ObjectLockLegalHoldStatus
        ] = None,
        object_lock_event_hold: Optional[
            capo_s3.types.object_lock_event_hold.ObjectLockEventHold
        ] = None,
        object_lock_event_hold_duration_days: Optional[
            capo_s3.types.object_lock_event_hold_duration_days.ObjectLockEventHoldDurationDays
        ] = None,
        object_lock_event_hold_duration_years: Optional[
            capo_s3.types.object_lock_event_hold_duration_years.ObjectLockEventHoldDurationYears
        ] = None,
        expected_bucket_owner: Optional[capo_s3.types.account_id.AccountId] = None,
        expected_source_bucket_owner: Optional[
            capo_s3.types.account_id.AccountId
        ] = None,
    ) -> Copy:
        """Copy an object within S3, in parts when it is large.

        Metadata and tags are copied by default. Use the corresponding ``REPLACE``
        directive to override them. Multipart copies require permission to read
        source tags unless replaced. Annotations are not copied in multipart mode.
        """
        overrides: TransferConfig = transfer_config_overrides or {}
        return Copy(
            self.client,
            source_bucket=source_bucket,
            source_key=source_key,
            bucket=bucket,
            key=key,
            part_size=overrides.get(
                "target_part_size_bytes", self.target_part_size_bytes
            ),
            multipart_threshold=overrides.get(
                "multipart_upload_threshold_bytes",
                self.multipart_upload_threshold_bytes,
            ),
            source_version_id=source_version_id,
            config_overrides=config_overrides,
            acl=acl,
            cache_control=cache_control,
            checksum_algorithm=checksum_algorithm,
            content_disposition=content_disposition,
            content_encoding=content_encoding,
            content_language=content_language,
            content_type=content_type,
            copy_source_if_match=copy_source_if_match,
            copy_source_if_modified_since=copy_source_if_modified_since,
            copy_source_if_none_match=copy_source_if_none_match,
            copy_source_if_unmodified_since=copy_source_if_unmodified_since,
            expires=expires,
            grant_full_control=grant_full_control,
            grant_read=grant_read,
            grant_read_acp=grant_read_acp,
            grant_write_acp=grant_write_acp,
            if_match=if_match,
            if_none_match=if_none_match,
            metadata=metadata,
            metadata_directive=metadata_directive,
            tagging_directive=tagging_directive,
            server_side_encryption=server_side_encryption,
            storage_class=storage_class,
            website_redirect_location=website_redirect_location,
            sse_customer_algorithm=sse_customer_algorithm,
            sse_customer_key=sse_customer_key,
            sse_customer_key_md5=sse_customer_key_md5,
            ssekms_key_id=ssekms_key_id,
            ssekms_encryption_context=ssekms_encryption_context,
            bucket_key_enabled=bucket_key_enabled,
            copy_source_sse_customer_algorithm=copy_source_sse_customer_algorithm,
            copy_source_sse_customer_key=copy_source_sse_customer_key,
            copy_source_sse_customer_key_md5=copy_source_sse_customer_key_md5,
            request_payer=request_payer,
            tagging=tagging,
            object_lock_mode=object_lock_mode,
            object_lock_retain_until_date=object_lock_retain_until_date,
            object_lock_legal_hold_status=object_lock_legal_hold_status,
            object_lock_event_hold=object_lock_event_hold,
            object_lock_event_hold_duration_days=object_lock_event_hold_duration_days,
            object_lock_event_hold_duration_years=object_lock_event_hold_duration_years,
            expected_bucket_owner=expected_bucket_owner,
            expected_source_bucket_owner=expected_source_bucket_owner,
            budget=self._budget,
            concurrency=min(
                self.max_concurrency,
                overrides.get("max_concurrency", self.max_concurrency),
            ),
        )

    def copy(
        self,
        source_bucket: capo_s3.types.bucket_name.BucketName,
        source_key: capo_s3.types.object_key.ObjectKey,
        bucket: capo_s3.types.bucket_name.BucketName,
        key: capo_s3.types.object_key.ObjectKey,
        *,
        source_version_id: Optional[
            capo_s3.types.object_version_id.ObjectVersionId
        ] = None,
        config_overrides: Optional[S3ClientConfig] = None,
        transfer_config_overrides: Optional[TransferConfig] = None,
        acl: Optional[capo_s3.types.object_canned_acl.ObjectCannedACL] = None,
        cache_control: Optional[capo_s3.types.cache_control.CacheControl] = None,
        checksum_algorithm: Optional[
            capo_s3.types.checksum_algorithm.ChecksumAlgorithm
        ] = None,
        content_disposition: Optional[
            capo_s3.types.content_disposition.ContentDisposition
        ] = None,
        content_encoding: Optional[
            capo_s3.types.content_encoding.ContentEncoding
        ] = None,
        content_language: Optional[
            capo_s3.types.content_language.ContentLanguage
        ] = None,
        content_type: Optional[capo_s3.types.content_type.ContentType] = None,
        copy_source_if_match: Optional[
            capo_s3.types.copy_source_if_match.CopySourceIfMatch
        ] = None,
        copy_source_if_modified_since: Optional[
            capo_s3.types.copy_source_if_modified_since.CopySourceIfModifiedSince
        ] = None,
        copy_source_if_none_match: Optional[
            capo_s3.types.copy_source_if_none_match.CopySourceIfNoneMatch
        ] = None,
        copy_source_if_unmodified_since: Optional[
            capo_s3.types.copy_source_if_unmodified_since.CopySourceIfUnmodifiedSince
        ] = None,
        expires: Optional[capo_s3.types.expires.Expires] = None,
        grant_full_control: Optional[
            capo_s3.types.grant_full_control.GrantFullControl
        ] = None,
        grant_read: Optional[capo_s3.types.grant_read.GrantRead] = None,
        grant_read_acp: Optional[capo_s3.types.grant_read_acp.GrantReadACP] = None,
        grant_write_acp: Optional[capo_s3.types.grant_write_acp.GrantWriteACP] = None,
        if_match: Optional[capo_s3.types.if_match.IfMatch] = None,
        if_none_match: Optional[capo_s3.types.if_none_match.IfNoneMatch] = None,
        metadata: Optional[capo_s3.types.metadata.Metadata] = None,
        metadata_directive: Optional[
            capo_s3.types.metadata_directive.MetadataDirective
        ] = None,
        tagging_directive: Optional[
            capo_s3.types.tagging_directive.TaggingDirective
        ] = None,
        server_side_encryption: Optional[
            capo_s3.types.server_side_encryption.ServerSideEncryption
        ] = None,
        storage_class: Optional[capo_s3.types.storage_class.StorageClass] = None,
        website_redirect_location: Optional[
            capo_s3.types.website_redirect_location.WebsiteRedirectLocation
        ] = None,
        sse_customer_algorithm: Optional[
            capo_s3.types.sse_customer_algorithm.SSECustomerAlgorithm
        ] = None,
        sse_customer_key: Optional[
            capo_s3.types.sse_customer_key.SSECustomerKey
        ] = None,
        sse_customer_key_md5: Optional[
            capo_s3.types.sse_customer_key_md5.SSECustomerKeyMD5
        ] = None,
        ssekms_key_id: Optional[capo_s3.types.ssekms_key_id.SSEKMSKeyId] = None,
        ssekms_encryption_context: Optional[
            capo_s3.types.ssekms_encryption_context.SSEKMSEncryptionContext
        ] = None,
        bucket_key_enabled: Optional[
            capo_s3.types.bucket_key_enabled.BucketKeyEnabled
        ] = None,
        copy_source_sse_customer_algorithm: Optional[
            capo_s3.types.copy_source_sse_customer_algorithm.CopySourceSSECustomerAlgorithm
        ] = None,
        copy_source_sse_customer_key: Optional[
            capo_s3.types.copy_source_sse_customer_key.CopySourceSSECustomerKey
        ] = None,
        copy_source_sse_customer_key_md5: Optional[
            capo_s3.types.copy_source_sse_customer_key_md5.CopySourceSSECustomerKeyMD5
        ] = None,
        request_payer: Optional[capo_s3.types.request_payer.RequestPayer] = None,
        tagging: Optional[capo_s3.types.tagging_header.TaggingHeader] = None,
        object_lock_mode: Optional[
            capo_s3.types.object_lock_mode.ObjectLockMode
        ] = None,
        object_lock_retain_until_date: Optional[
            capo_s3.types.object_lock_retain_until_date.ObjectLockRetainUntilDate
        ] = None,
        object_lock_legal_hold_status: Optional[
            capo_s3.types.object_lock_legal_hold_status.ObjectLockLegalHoldStatus
        ] = None,
        object_lock_event_hold: Optional[
            capo_s3.types.object_lock_event_hold.ObjectLockEventHold
        ] = None,
        object_lock_event_hold_duration_days: Optional[
            capo_s3.types.object_lock_event_hold_duration_days.ObjectLockEventHoldDurationDays
        ] = None,
        object_lock_event_hold_duration_years: Optional[
            capo_s3.types.object_lock_event_hold_duration_years.ObjectLockEventHoldDurationYears
        ] = None,
        expected_bucket_owner: Optional[capo_s3.types.account_id.AccountId] = None,
        expected_source_bucket_owner: Optional[
            capo_s3.types.account_id.AccountId
        ] = None,
    ) -> (
        capo_s3.types.copy_object_output.CopyObjectOutput
        | capo_s3.types.complete_multipart_upload_output.CompleteMultipartUploadOutput
    ):
        """Copy an object within S3, in parts when it is large.

        Metadata and tags are copied by default. Use the corresponding ``REPLACE``
        directive to override them. Multipart copies require permission to read
        source tags unless replaced. Annotations are not copied in multipart mode.
        """
        with self.copy_iter(
            source_bucket,
            source_key,
            bucket,
            key,
            source_version_id=source_version_id,
            config_overrides=config_overrides,
            transfer_config_overrides=transfer_config_overrides,
            acl=acl,
            cache_control=cache_control,
            checksum_algorithm=checksum_algorithm,
            content_disposition=content_disposition,
            content_encoding=content_encoding,
            content_language=content_language,
            content_type=content_type,
            copy_source_if_match=copy_source_if_match,
            copy_source_if_modified_since=copy_source_if_modified_since,
            copy_source_if_none_match=copy_source_if_none_match,
            copy_source_if_unmodified_since=copy_source_if_unmodified_since,
            expires=expires,
            grant_full_control=grant_full_control,
            grant_read=grant_read,
            grant_read_acp=grant_read_acp,
            grant_write_acp=grant_write_acp,
            if_match=if_match,
            if_none_match=if_none_match,
            metadata=metadata,
            metadata_directive=metadata_directive,
            tagging_directive=tagging_directive,
            server_side_encryption=server_side_encryption,
            storage_class=storage_class,
            website_redirect_location=website_redirect_location,
            sse_customer_algorithm=sse_customer_algorithm,
            sse_customer_key=sse_customer_key,
            sse_customer_key_md5=sse_customer_key_md5,
            ssekms_key_id=ssekms_key_id,
            ssekms_encryption_context=ssekms_encryption_context,
            bucket_key_enabled=bucket_key_enabled,
            copy_source_sse_customer_algorithm=copy_source_sse_customer_algorithm,
            copy_source_sse_customer_key=copy_source_sse_customer_key,
            copy_source_sse_customer_key_md5=copy_source_sse_customer_key_md5,
            request_payer=request_payer,
            tagging=tagging,
            object_lock_mode=object_lock_mode,
            object_lock_retain_until_date=object_lock_retain_until_date,
            object_lock_legal_hold_status=object_lock_legal_hold_status,
            object_lock_event_hold=object_lock_event_hold,
            object_lock_event_hold_duration_days=object_lock_event_hold_duration_days,
            object_lock_event_hold_duration_years=object_lock_event_hold_duration_years,
            expected_bucket_owner=expected_bucket_owner,
            expected_source_bucket_owner=expected_source_bucket_owner,
        ) as copy:
            for _ in copy:
                pass
        assert copy.output is not None
        return copy.output

    def upload_directory_iter(
        self,
        source: str | os.PathLike[str],
        bucket: capo_s3.types.bucket_name.BucketName,
        *,
        prefix: str = "",
        delimiter: str = "/",
        follow_symbolic_links: bool = False,
        max_depth: Optional[int] = None,
        transform: Optional[Callable[[UploadRequest], UploadRequest]] = None,
        config_overrides: Optional[S3ClientConfig] = None,
        transfer_config_overrides: Optional[TransferConfig] = None,
    ) -> Iterator[Upload]:
        """An upload for each file under ``source``, to run as one from ``upload_iter``.

        A file's key is its path below ``source``, its parts joined by ``delimiter``, after
        ``prefix`` and a ``delimiter``. Symbolic links are skipped unless
        ``follow_symbolic_links``; ``max_depth`` 1 takes only the files directly in ``source``.
        ``transform`` changes the arguments of one.
        """
        root = Path(source)
        if prefix and not prefix.endswith(delimiter):
            prefix += delimiter
        with _closing(_files(Path(source), follow_symbolic_links, max_depth)) as paths:
            for path in paths:
                key = prefix + delimiter.join(path.relative_to(root).parts)
                request: UploadRequest = {"source": path, "bucket": bucket, "key": key}
                if transform is not None:
                    request = transform(request)
                yield self.upload_iter(
                    **request,
                    config_overrides=config_overrides,
                    transfer_config_overrides=transfer_config_overrides,
                )

    def upload_directory(
        self,
        source: str | os.PathLike[str],
        bucket: capo_s3.types.bucket_name.BucketName,
        *,
        prefix: str = "",
        delimiter: str = "/",
        follow_symbolic_links: bool = False,
        max_depth: Optional[int] = None,
        transform: Optional[Callable[[UploadRequest], UploadRequest]] = None,
        config_overrides: Optional[S3ClientConfig] = None,
        transfer_config_overrides: Optional[TransferConfig] = None,
    ) -> list[FileUploadFailed]:
        """Upload every file under ``source`` to ``bucket``.

        A file's key is its path below ``source``, its parts joined by ``delimiter``, after
        ``prefix`` and a ``delimiter``. Symbolic links are skipped unless
        ``follow_symbolic_links``; ``max_depth`` 1 takes only the files directly in ``source``.
        ``transform`` changes the arguments of one.

        Of the files that end up with the same bucket and key, only the first is uploaded: the others fail.

        Carries on past one that fails, as Java does, and returns those, in the order they failed.
        """
        failed: list[FileUploadFailed] = []
        # Only a transform, or a delimiter that a file name can hold, gives two files one key.
        sources: dict[tuple[str, str], Path] | None = (
            None if transform is None and delimiter in ("/", os.sep) else {}
        )

        def run(upload: Upload) -> Iterator[FileUploadFailed]:
            try:
                with upload:
                    for _ in upload:
                        # The method is being left with an error: don't move the rest of the file.
                        if workers.stopped:
                            break
            except Exception as error:
                yield FileUploadFailed(upload.request, error)

        def jobs() -> Generator[Callable[[], Iterator[FileUploadFailed]], None, None]:
            with _closing(
                self.upload_directory_iter(
                    source,
                    bucket,
                    prefix=prefix,
                    delimiter=delimiter,
                    follow_symbolic_links=follow_symbolic_links,
                    max_depth=max_depth,
                    transform=transform,
                    config_overrides=config_overrides,
                    transfer_config_overrides=transfer_config_overrides,
                )
            ) as uploads:
                for upload in uploads:
                    try:
                        if sources is not None:
                            request = upload.request
                            path = request["source"]
                            earlier = sources.setdefault(
                                (request["bucket"], request["key"]), path
                            )
                            if earlier is not path:
                                raise TransferError(
                                    f"{path} has the key of {earlier}: {request['key']}"
                                )
                    except Exception as error:
                        failed.append(FileUploadFailed(upload.request, error))
                    else:
                        yield partial(run, upload)

        with (
            closing(jobs()) as uploads,
            _Workers(
                self._budget.limit, self._budget.files, wait_for_room=False
            ) as workers,
        ):
            for failure in workers.run(uploads):
                failed.append(failure)
        return failed

    def download_directory_iter(
        self,
        bucket: capo_s3.types.bucket_name.BucketName,
        destination: str | os.PathLike[str],
        *,
        prefix: str = "",
        delimiter: str = "/",
        filter: Optional[Callable[[capo_s3.types.object.Object], bool]] = None,
        transform: Optional[Callable[[DownloadRequest], DownloadRequest]] = None,
        config_overrides: Optional[S3ClientConfig] = None,
        transfer_config_overrides: Optional[TransferConfig] = None,
    ) -> Iterator[Download]:
        """A download for each object of ``bucket`` under ``prefix``, into ``destination``.

        An object's path is its key after ``prefix``, split at ``delimiter``. A key ending in
        ``delimiter`` marks a folder and is skipped, and a path outside ``destination`` fails.
        ``filter`` picks the objects, ``transform`` changes the arguments of one.

        Each fetches one part at a time, in order, unless ``transfer_config_overrides`` sets
        ``max_concurrency``. Above 1 its events come in any order, and the loop over them must not
        use the same client: it could wait forever.
        """
        # So that the loop over a download may call the manager: parallel parts could hold every slot.
        transfer_config_overrides = {
            "max_concurrency": 1,
            **(transfer_config_overrides or {}),
        }
        root = Path(os.path.abspath(destination))
        with _closing(
            self.client.iter_list_objects_v2(
                bucket=bucket, prefix=prefix or None, config_overrides=config_overrides
            )
        ) as pages:
            for page in pages:
                for listed in page.get("contents", []):
                    assert "key" in listed
                    key = listed["key"]
                    if key.endswith(delimiter) or (
                        filter is not None and not filter(listed)
                    ):
                        continue
                    relative = key.removeprefix(prefix).removeprefix(delimiter)
                    path = root.joinpath(*relative.split(delimiter))
                    request: DownloadRequest = {
                        "bucket": bucket,
                        "key": key,
                        "destination": path,
                    }
                    if transform is not None:
                        request = transform(request)
                    # nothing is requested before the download is entered
                    yield Download(
                        self.download_iter(
                            request["bucket"],
                            request["key"],
                            config_overrides=config_overrides,
                            transfer_config_overrides=transfer_config_overrides,
                            if_match=request.get("if_match"),
                            if_modified_since=request.get("if_modified_since"),
                            if_none_match=request.get("if_none_match"),
                            if_unmodified_since=request.get("if_unmodified_since"),
                            response_cache_control=request.get(
                                "response_cache_control"
                            ),
                            response_content_disposition=request.get(
                                "response_content_disposition"
                            ),
                            response_content_encoding=request.get(
                                "response_content_encoding"
                            ),
                            response_content_language=request.get(
                                "response_content_language"
                            ),
                            response_content_type=request.get("response_content_type"),
                            response_expires=request.get("response_expires"),
                            version_id=request.get("version_id"),
                            sse_customer_algorithm=request.get(
                                "sse_customer_algorithm"
                            ),
                            sse_customer_key=request.get("sse_customer_key"),
                            sse_customer_key_md5=request.get("sse_customer_key_md5"),
                            request_payer=request.get("request_payer"),
                            expected_bucket_owner=request.get("expected_bucket_owner"),
                            checksum_mode=request.get("checksum_mode"),
                        ),
                        request,
                        root,
                    )

    def download_directory(
        self,
        bucket: capo_s3.types.bucket_name.BucketName,
        destination: str | os.PathLike[str],
        *,
        prefix: str = "",
        delimiter: str = "/",
        filter: Optional[Callable[[capo_s3.types.object.Object], bool]] = None,
        transform: Optional[Callable[[DownloadRequest], DownloadRequest]] = None,
        config_overrides: Optional[S3ClientConfig] = None,
        transfer_config_overrides: Optional[TransferConfig] = None,
    ) -> list[FileDownloadFailed]:
        """Download every object of ``bucket`` under ``prefix`` into ``destination``.

        An object's path is its key after ``prefix``, split at ``delimiter``. A key ending in
        ``delimiter`` marks a folder and is skipped, and a path outside ``destination`` fails.
        ``filter`` picks the objects, ``transform`` changes the arguments of one.

        Of the objects that end up at the same path, the last to finish wins.

        Carries on past one that fails, as Java does, and returns those, in the order they failed.
        """
        failed: list[FileDownloadFailed] = []
        transfer_config_overrides = {
            "max_concurrency": self.max_concurrency,
            **(transfer_config_overrides or {}),
        }

        def run(download: Download) -> Iterator[FileDownloadFailed]:
            try:
                with download:
                    for _ in download:
                        # The method is being left with an error: don't move the rest of the file.
                        if workers.stopped:
                            break
            except Exception as error:
                yield FileDownloadFailed(download.request, error)

        def jobs() -> Generator[Callable[[], Iterator[FileDownloadFailed]], None, None]:
            with _closing(
                self.download_directory_iter(
                    bucket,
                    destination,
                    prefix=prefix,
                    delimiter=delimiter,
                    filter=filter,
                    transform=transform,
                    config_overrides=config_overrides,
                    transfer_config_overrides=transfer_config_overrides,
                )
            ) as downloads:
                for download in downloads:
                    yield partial(run, download)

        with (
            closing(jobs()) as downloads,
            _Workers(
                self._budget.limit, self._budget.files, wait_for_room=False
            ) as workers,
        ):
            for failure in workers.run(downloads):
                failed.append(failure)
        return failed


class _AsyncBudget:
    """The S3 requests a manager may have in flight at once."""

    def __init__(self, limit: int):
        self.limit = limit
        self._slots: anyio.CapacityLimiter | None = None

    def slot(self) -> anyio.CapacityLimiter:
        """Hold it, with ``async with``, for as long as one request runs."""
        # anyio 3 can't create a limiter outside a running event loop.
        if self._slots is None:
            self._slots = anyio.CapacityLimiter(self.limit)
        return self._slots

    @asynccontextmanager
    async def open_slot(self) -> AsyncIterator[None]:
        """A slot for a request that stays open across a ``yield``.

        It belongs to no task: the task that opened the request may take another slot
        meanwhile, and another task may close the request.
        """
        slots, borrower = self.slot(), object()
        await slots.acquire_on_behalf_of(borrower)
        try:
            yield
        finally:
            slots.release_on_behalf_of(borrower)


class _AsyncWorkers:
    """Runs up to ``limit`` jobs at once, as tasks that end with the block.

    Leaving cancels the jobs. With ``finish_requests`` it lets the requests in flight end first,
    as one that was cancelled may still reach S3, and no job starts another. A cancellation
    from outside, also one that comes during that wait, cancels them at once.

    The block is a cancel scope: enter and leave it inside the same scopes, not in a shield
    that covers only one of the two.
    """

    def __init__(self, limit: int, *, finish_requests: bool = False):
        self._limit = limit
        self._finish_requests = finish_requests
        self.stopped = False  # a job that has not sent its request must not send it
        self._requests = 0
        self._requests_ended: anyio.Event | None = None
        self._running = 0
        self._events: AsyncGenerator[Any, None] | None = None
        self._group: TaskGroup | None = None
        self._send: MemoryObjectSendStream[Any]
        self._receive: MemoryObjectReceiveStream[Any]

    async def __aenter__(self) -> _AsyncWorkers:
        if self._limit > 1:
            self._send, self._receive = anyio.create_memory_object_stream(0)
            self._group = await anyio.create_task_group().__aenter__()
        return self

    def run(
        self, jobs: AsyncIterator[Callable[[], AsyncIterator[_T]]]
    ) -> AsyncGenerator[_T, None]:
        """The events of the jobs, in the order they come. Call it once."""
        events = self._events = self._iterate(jobs)
        return events

    @contextmanager
    def request(self) -> Iterator[None]:
        """For a job to make its request in, so that ``finish_requests`` knows of it."""
        self._requests += 1
        try:
            yield
        finally:
            self._requests -= 1
            if self._requests_ended is not None and not self._requests:
                self._requests_ended.set()

    async def _iterate(
        self, jobs: AsyncIterator[Callable[[], AsyncIterator[_T]]]
    ) -> AsyncGenerator[_T, None]:
        if self._group is None:
            async for job in jobs:
                if self.stopped:
                    break
                events = job()
                try:
                    async for event in events:
                        yield event
                finally:
                    close = getattr(events, "aclose", None)
                    if close is not None:
                        await close()
            return
        while True:
            while (
                not self.stopped
                and self._running < self._limit
                and (job := await anext(jobs, None)) is not None
            ):
                self._group.start_soon(self._work, job)
                self._running += 1
            if not self._running:
                break
            item = await self._receive.receive()
            if isinstance(item, _JobEnd):
                self._running -= 1
                if item.error is not None:
                    raise item.error
            else:
                yield item

    async def _work(self, job: Callable[[], AsyncIterator[_T]]) -> None:
        failure: Exception | None = None
        try:
            events = job()
            try:
                async for event in events:
                    await self._send.send(event)
            finally:
                close = getattr(events, "aclose", None)
                if close is not None:
                    await close()
        except Exception as exc:
            failure = exc
            self.stopped = True
        await self._send.send(_JobEnd(failure))

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        self.stopped = True
        try:
            if self._group is not None:
                async with self._send, self._receive:
                    try:
                        if (
                            self._finish_requests
                            and self._requests
                            and not isinstance(exc, anyio.get_cancelled_exc_class())
                        ):
                            self._requests_ended = anyio.Event()
                            await self._requests_ended.wait()
                    except BaseException as error:
                        exc = error
                        raise
                    finally:
                        self._group.cancel_scope.cancel()
                        if isinstance(exc, anyio.get_cancelled_exc_class()):
                            await self._group.__aexit__(
                                type(exc), exc, exc.__traceback__
                            )
                        else:
                            # anyio 4 would wrap any other exception in an ExceptionGroup.
                            await self._group.__aexit__(None, None, None)
        finally:
            if self._events is not None:
                try:
                    await self._events.aclose()
                except RuntimeError as error:
                    # A step still runs in another task, and ends by itself.
                    if (
                        str(error)
                        != "aclose(): asynchronous generator is already running"
                    ):
                        raise


class _AsAsync(AsyncIterator[_T]):
    """Hands out ``items`` to an ``async for``."""

    def __init__(self, items: Iterator[_T]):
        self._items = items

    async def __anext__(self) -> _T:
        for item in self._items:
            return item
        raise StopAsyncIteration


@asynccontextmanager
async def _shielded_response(
    response: AbstractAsyncContextManager[_T],
) -> AsyncIterator[_T]:
    """Keep opening and streaming cancellable. Shield only response cleanup."""
    out = await response.__aenter__()
    try:
        yield out
    except BaseException as error:
        with anyio.CancelScope(shield=True):
            await response.__aexit__(type(error), error, error.__traceback__)
        raise
    else:
        with anyio.CancelScope(shield=True):
            await response.__aexit__(None, None, None)


async def _async_abort_incomplete(
    client: AsyncS3Client,
    bucket: str,
    key: str,
    upload_id: str,
    config_overrides: AsyncS3ClientConfig | None,
    request_payer: capo_s3.types.request_payer.RequestPayer | None,
    expected_bucket_owner: capo_s3.types.account_id.AccountId | None,
    primary: BaseException | None,
) -> None:
    try:
        with anyio.fail_after(30, shield=True):
            await client.abort_multipart_upload(
                bucket=bucket,
                key=key,
                upload_id=upload_id,
                config_overrides=config_overrides,
                request_payer=request_payer,
                expected_bucket_owner=expected_bucket_owner,
            )
    except Exception as cleanup:
        if primary is None:
            raise
        if hasattr(primary, "add_note"):
            primary.add_note(
                f"AbortMultipartUpload also failed ({type(cleanup).__name__})"
            )


class AsyncUpload:
    """Entering creates the upload, iterating sends the bytes, exiting completes or aborts it."""

    def __init__(
        self,
        client: AsyncS3Client,
        *,
        path: anyio.Path,
        bucket: capo_s3.types.bucket_name.BucketName,
        key: capo_s3.types.object_key.ObjectKey,
        part_size: int,
        multipart_threshold: int,
        config_overrides: Optional[AsyncS3ClientConfig] = None,
        acl: Optional[capo_s3.types.object_canned_acl.ObjectCannedACL] = None,
        cache_control: Optional[capo_s3.types.cache_control.CacheControl] = None,
        content_disposition: Optional[
            capo_s3.types.content_disposition.ContentDisposition
        ] = None,
        content_encoding: Optional[
            capo_s3.types.content_encoding.ContentEncoding
        ] = None,
        content_language: Optional[
            capo_s3.types.content_language.ContentLanguage
        ] = None,
        content_type: Optional[capo_s3.types.content_type.ContentType] = None,
        checksum_algorithm: Optional[
            capo_s3.types.checksum_algorithm.ChecksumAlgorithm
        ] = None,
        expires: Optional[capo_s3.types.expires.Expires] = None,
        if_match: Optional[capo_s3.types.if_match.IfMatch] = None,
        if_none_match: Optional[capo_s3.types.if_none_match.IfNoneMatch] = None,
        grant_full_control: Optional[
            capo_s3.types.grant_full_control.GrantFullControl
        ] = None,
        grant_read: Optional[capo_s3.types.grant_read.GrantRead] = None,
        grant_read_acp: Optional[capo_s3.types.grant_read_acp.GrantReadACP] = None,
        grant_write_acp: Optional[capo_s3.types.grant_write_acp.GrantWriteACP] = None,
        metadata: Optional[capo_s3.types.metadata.Metadata] = None,
        server_side_encryption: Optional[
            capo_s3.types.server_side_encryption.ServerSideEncryption
        ] = None,
        storage_class: Optional[capo_s3.types.storage_class.StorageClass] = None,
        website_redirect_location: Optional[
            capo_s3.types.website_redirect_location.WebsiteRedirectLocation
        ] = None,
        sse_customer_algorithm: Optional[
            capo_s3.types.sse_customer_algorithm.SSECustomerAlgorithm
        ] = None,
        sse_customer_key: Optional[
            capo_s3.types.sse_customer_key.SSECustomerKey
        ] = None,
        sse_customer_key_md5: Optional[
            capo_s3.types.sse_customer_key_md5.SSECustomerKeyMD5
        ] = None,
        ssekms_key_id: Optional[capo_s3.types.ssekms_key_id.SSEKMSKeyId] = None,
        ssekms_encryption_context: Optional[
            capo_s3.types.ssekms_encryption_context.SSEKMSEncryptionContext
        ] = None,
        bucket_key_enabled: Optional[
            capo_s3.types.bucket_key_enabled.BucketKeyEnabled
        ] = None,
        request_payer: Optional[capo_s3.types.request_payer.RequestPayer] = None,
        tagging: Optional[capo_s3.types.tagging_header.TaggingHeader] = None,
        object_lock_mode: Optional[
            capo_s3.types.object_lock_mode.ObjectLockMode
        ] = None,
        object_lock_retain_until_date: Optional[
            capo_s3.types.object_lock_retain_until_date.ObjectLockRetainUntilDate
        ] = None,
        object_lock_legal_hold_status: Optional[
            capo_s3.types.object_lock_legal_hold_status.ObjectLockLegalHoldStatus
        ] = None,
        object_lock_event_hold: Optional[
            capo_s3.types.object_lock_event_hold.ObjectLockEventHold
        ] = None,
        object_lock_event_hold_duration_days: Optional[
            capo_s3.types.object_lock_event_hold_duration_days.ObjectLockEventHoldDurationDays
        ] = None,
        object_lock_event_hold_duration_years: Optional[
            capo_s3.types.object_lock_event_hold_duration_years.ObjectLockEventHoldDurationYears
        ] = None,
        expected_bucket_owner: Optional[capo_s3.types.account_id.AccountId] = None,
        checkpoint: Optional[UploadCheckpoint] = None,
        budget: _AsyncBudget,
        concurrency: int,
    ):
        self._budget = budget
        self._concurrency = concurrency
        self._workers: _AsyncWorkers  # new ones on each enter
        self._source_stat: os.stat_result
        self._active = False
        self._requested_part_size = part_size
        self._file: anyio.AsyncFile[bytes] | None = None
        self._client = client
        self._path = path
        self._bucket = bucket
        self._key = key
        self._part_size = part_size
        self._multipart_threshold = multipart_threshold
        self._config_overrides = config_overrides
        self._acl = acl
        self._cache_control = cache_control
        self._content_disposition = content_disposition
        self._content_encoding = content_encoding
        self._content_language = content_language
        self._content_type = content_type
        self._checksum_algorithm = checksum_algorithm
        self._expires = expires
        self._if_match = if_match
        self._if_none_match = if_none_match
        self._grant_full_control = grant_full_control
        self._grant_read = grant_read
        self._grant_read_acp = grant_read_acp
        self._grant_write_acp = grant_write_acp
        self._metadata = metadata
        self._server_side_encryption = server_side_encryption
        self._storage_class = storage_class
        self._website_redirect_location = website_redirect_location
        self._sse_customer_algorithm = sse_customer_algorithm
        self._sse_customer_key = sse_customer_key
        self._sse_customer_key_md5 = sse_customer_key_md5
        self._ssekms_key_id = ssekms_key_id
        self._ssekms_encryption_context = ssekms_encryption_context
        self._bucket_key_enabled = bucket_key_enabled
        self._request_payer = request_payer
        self._tagging = tagging
        self._object_lock_mode = object_lock_mode
        self._object_lock_retain_until_date = object_lock_retain_until_date
        self._object_lock_legal_hold_status = object_lock_legal_hold_status
        self._object_lock_event_hold = object_lock_event_hold
        self._object_lock_event_hold_duration_days = (
            object_lock_event_hold_duration_days
        )
        self._object_lock_event_hold_duration_years = (
            object_lock_event_hold_duration_years
        )
        self._expected_bucket_owner = expected_bucket_owner
        # what the upload was asked for, as upload_directory hands it on
        self.request: UploadRequest = {
            "source": Path(path),
            "bucket": bucket,
            "key": key,
            "acl": acl,
            "cache_control": cache_control,
            "content_disposition": content_disposition,
            "content_encoding": content_encoding,
            "content_language": content_language,
            "content_type": content_type,
            "checksum_algorithm": checksum_algorithm,
            "expires": expires,
            "if_match": if_match,
            "if_none_match": if_none_match,
            "grant_full_control": grant_full_control,
            "grant_read": grant_read,
            "grant_read_acp": grant_read_acp,
            "grant_write_acp": grant_write_acp,
            "metadata": metadata,
            "server_side_encryption": server_side_encryption,
            "storage_class": storage_class,
            "website_redirect_location": website_redirect_location,
            "sse_customer_algorithm": sse_customer_algorithm,
            "sse_customer_key": sse_customer_key,
            "sse_customer_key_md5": sse_customer_key_md5,
            "ssekms_key_id": ssekms_key_id,
            "ssekms_encryption_context": ssekms_encryption_context,
            "bucket_key_enabled": bucket_key_enabled,
            "request_payer": request_payer,
            "tagging": tagging,
            "object_lock_mode": object_lock_mode,
            "object_lock_retain_until_date": object_lock_retain_until_date,
            "object_lock_legal_hold_status": object_lock_legal_hold_status,
            "object_lock_event_hold": object_lock_event_hold,
            "object_lock_event_hold_duration_days": object_lock_event_hold_duration_days,
            "object_lock_event_hold_duration_years": object_lock_event_hold_duration_years,
            "expected_bucket_owner": expected_bucket_owner,
        }
        self.total_bytes: int  # set on enter
        self._checkpoint: UploadCheckpoint = {} if checkpoint is None else checkpoint
        # a caller with a checkpoint means to resume, so a failure keeps the upload open
        self._resumable = checkpoint is not None
        # recorded before any request, so even an upload that fails at once can be resumed
        self._checkpoint_request: UploadCheckpointRequest = {
            "source": os.path.abspath(path),
            "bucket": bucket,
            "key": key,
            "acl": acl,
            "cache_control": cache_control,
            "content_disposition": content_disposition,
            "content_encoding": content_encoding,
            "content_language": content_language,
            "content_type": content_type,
            "checksum_algorithm": checksum_algorithm,
            "expires": expires,
            "if_match": if_match,
            "if_none_match": if_none_match,
            "grant_full_control": grant_full_control,
            "grant_read": grant_read,
            "grant_read_acp": grant_read_acp,
            "grant_write_acp": grant_write_acp,
            "metadata": metadata,
            "server_side_encryption": server_side_encryption,
            "storage_class": storage_class,
            "website_redirect_location": website_redirect_location,
            "sse_customer_algorithm": sse_customer_algorithm,
            "sse_customer_key_md5": sse_customer_key_md5,
            "ssekms_key_id": ssekms_key_id,
            "ssekms_encryption_context": ssekms_encryption_context,
            "bucket_key_enabled": bucket_key_enabled,
            "request_payer": request_payer,
            "tagging": tagging,
            "object_lock_mode": object_lock_mode,
            "object_lock_retain_until_date": _saved_time(object_lock_retain_until_date),
            "object_lock_legal_hold_status": object_lock_legal_hold_status,
            "object_lock_event_hold": object_lock_event_hold,
            "object_lock_event_hold_duration_days": object_lock_event_hold_duration_days,
            "object_lock_event_hold_duration_years": object_lock_event_hold_duration_years,
            "expected_bucket_owner": expected_bucket_owner,
        }
        self._checkpoint["request"] = self._checkpoint_request
        self._checkpoint["multipart_threshold"] = multipart_threshold
        self._parts: list[capo_s3.types.completed_part.CompletedPart] = []
        self._all_parts_sent = False
        self.upload_id: str | None = None  # stays None for a single put_object
        # set once the upload is complete
        self.output: (
            capo_s3.types.put_object_output.PutObjectOutput
            | capo_s3.types.complete_multipart_upload_output.CompleteMultipartUploadOutput
            | None
        ) = None

    def _check_source(self, current: os.stat_result) -> None:
        initial = self._source_stat
        if (
            not os.path.samestat(initial, current)
            or current.st_size != initial.st_size
            or current.st_mtime_ns != initial.st_mtime_ns
        ):
            raise SourceFileChangedError(f"Source changed during upload: {self._path}")

    async def __aenter__(self) -> AsyncUpload:
        if self._active:
            raise RuntimeError("This upload is already open")
        # A new attempt may only reuse parts from an unfinished caller checkpoint.
        self._parts = []
        self._all_parts_sent = False
        self._part_size = self._requested_part_size
        self.upload_id = None
        self.output = None
        if not self._resumable:
            self._checkpoint.clear()
        self._checkpoint["request"] = self._checkpoint_request
        self._checkpoint["multipart_threshold"] = self._multipart_threshold
        stat = self._source_stat = await self._path.stat()
        self.total_bytes = stat.st_size
        checkpoint = self._checkpoint
        if "upload_id" in checkpoint:
            self.upload_id = checkpoint["upload_id"]
            if (
                not self.total_bytes
                or checkpoint.get("source_size") != stat.st_size
                or checkpoint.get("source_modified_ns") != stat.st_mtime_ns
                or checkpoint.get("source_inode") != stat.st_ino
            ):
                # the file changed since its parts were sent, so they are of no use;
                # the saved request stays, for the restart to be resumed or aborted
                try:
                    async with self._budget.slot():
                        await self._client.abort_multipart_upload(
                            bucket=self._bucket,
                            key=self._key,
                            upload_id=self.upload_id,
                            config_overrides=self._config_overrides,
                            request_payer=self._request_payer,
                            expected_bucket_owner=self._expected_bucket_owner,
                        )
                except Exception:
                    # As in Java: the old upload may be gone already.
                    pass
                self.upload_id = None
                checkpoint.pop("upload_id", None)
                checkpoint.pop("part_size", None)
                checkpoint.pop("source_size", None)
                checkpoint.pop("source_modified_ns", None)
                checkpoint.pop("source_inode", None)
                checkpoint.pop("parts", None)
            else:
                # the parts already sent fix the part size
                self._part_size = checkpoint["part_size"]
                if self.total_bytes > self._part_size * _MAX_PARTS or (
                    self.total_bytes > self._part_size
                    and self._part_size < _MIN_PART_SIZE
                ):
                    raise ValueError("Invalid part size in upload checkpoint")
                self._parts = checkpoint.setdefault("parts", [])
        if (
            self.upload_id is None
            and self.total_bytes
            and (
                self.total_bytes >= self._multipart_threshold
                or self.total_bytes > _MAX_PUT_OBJECT_BYTES
            )
        ):
            self._part_size = _multipart_size(self.total_bytes, self._part_size)
            async with self._budget.slot():
                created = await self._client.create_multipart_upload(
                    bucket=self._bucket,
                    key=self._key,
                    config_overrides=self._config_overrides,
                    acl=self._acl,
                    cache_control=self._cache_control,
                    content_disposition=self._content_disposition,
                    content_encoding=self._content_encoding,
                    content_language=self._content_language,
                    content_type=self._content_type,
                    checksum_algorithm=self._checksum_algorithm,
                    expires=self._expires,
                    grant_full_control=self._grant_full_control,
                    grant_read=self._grant_read,
                    grant_read_acp=self._grant_read_acp,
                    grant_write_acp=self._grant_write_acp,
                    metadata=self._metadata,
                    server_side_encryption=self._server_side_encryption,
                    storage_class=self._storage_class,
                    website_redirect_location=self._website_redirect_location,
                    sse_customer_algorithm=self._sse_customer_algorithm,
                    sse_customer_key=self._sse_customer_key,
                    sse_customer_key_md5=self._sse_customer_key_md5,
                    ssekms_key_id=self._ssekms_key_id,
                    ssekms_encryption_context=self._ssekms_encryption_context,
                    bucket_key_enabled=self._bucket_key_enabled,
                    request_payer=self._request_payer,
                    tagging=self._tagging,
                    object_lock_mode=self._object_lock_mode,
                    object_lock_retain_until_date=self._object_lock_retain_until_date,
                    object_lock_legal_hold_status=self._object_lock_legal_hold_status,
                    object_lock_event_hold=self._object_lock_event_hold,
                    object_lock_event_hold_duration_days=self._object_lock_event_hold_duration_days,
                    object_lock_event_hold_duration_years=self._object_lock_event_hold_duration_years,
                    expected_bucket_owner=self._expected_bucket_owner,
                )
            assert "upload_id" in created
            self.upload_id = created["upload_id"]
            checkpoint.update(
                {
                    "upload_id": self.upload_id,
                    "part_size": self._part_size,
                    "source_size": stat.st_size,
                    "source_modified_ns": stat.st_mtime_ns,
                    "source_inode": stat.st_ino,
                    "parts": self._parts,
                }
            )
        # Last, so that a transfer that could not be entered leaves no workers behind.
        self._workers = await _AsyncWorkers(
            self._concurrency, finish_requests=True
        ).__aenter__()
        self._active = True
        return self

    async def __aiter__(self) -> AsyncIterator[Transferred]:
        if not self._active:
            raise RuntimeError("Enter the upload first")
        if self._file is not None:
            raise RuntimeError("This upload is already being iterated")
        # The context manager owns the handle, even when the caller keeps a
        # reference to a suspended iterator after leaving the context.
        self._file = f = await self._path.open("rb")
        self._check_source(await anyio.to_thread.run_sync(os.fstat, f.wrapped.fileno()))
        if self.upload_id is None:
            async with self._budget.slot():
                body = await f.read(self.total_bytes)
                if len(body) != self.total_bytes:
                    raise SourceFileChangedError(f"Short read from {self._path}")
                self._check_source(await self._path.stat())
                self.output = await self._client.put_object(
                    bucket=self._bucket,
                    key=self._key,
                    body=body,
                    content_length=self.total_bytes,
                    config_overrides=self._config_overrides,
                    acl=self._acl,
                    cache_control=self._cache_control,
                    content_disposition=self._content_disposition,
                    content_encoding=self._content_encoding,
                    content_language=self._content_language,
                    content_type=self._content_type,
                    checksum_algorithm=self._checksum_algorithm,
                    expires=self._expires,
                    if_match=self._if_match,
                    if_none_match=self._if_none_match,
                    grant_full_control=self._grant_full_control,
                    grant_read=self._grant_read,
                    grant_read_acp=self._grant_read_acp,
                    grant_write_acp=self._grant_write_acp,
                    metadata=self._metadata,
                    server_side_encryption=self._server_side_encryption,
                    storage_class=self._storage_class,
                    website_redirect_location=self._website_redirect_location,
                    sse_customer_algorithm=self._sse_customer_algorithm,
                    sse_customer_key=self._sse_customer_key,
                    sse_customer_key_md5=self._sse_customer_key_md5,
                    ssekms_key_id=self._ssekms_key_id,
                    ssekms_encryption_context=self._ssekms_encryption_context,
                    bucket_key_enabled=self._bucket_key_enabled,
                    request_payer=self._request_payer,
                    tagging=self._tagging,
                    object_lock_mode=self._object_lock_mode,
                    object_lock_retain_until_date=self._object_lock_retain_until_date,
                    object_lock_legal_hold_status=self._object_lock_legal_hold_status,
                    object_lock_event_hold=self._object_lock_event_hold,
                    object_lock_event_hold_duration_days=self._object_lock_event_hold_duration_days,
                    object_lock_event_hold_duration_years=self._object_lock_event_hold_duration_years,
                    expected_bucket_owner=self._expected_bucket_owner,
                )
            self._checkpoint.clear()
            yield Transferred(self.total_bytes, self.total_bytes, self.total_bytes)
            return

        numbers = range(1, -(-self.total_bytes // self._part_size) + 1)
        # a resumed upload skips the parts S3 already has, and counts them as sent
        sent = {part.get("part_number") for part in self._parts}
        transferred = sum(
            min(self._part_size, self.total_bytes - (n - 1) * self._part_size)
            for n in numbers
            if n in sent
        )
        # The parts share one open file, and so one position in it.
        reading = anyio.Lock()
        jobs = (
            partial(self._send_part, f, reading, n) for n in numbers if n not in sent
        )
        async for length in self._workers.run(_AsAsync(jobs)):
            transferred += length
            yield Transferred(length, transferred, self.total_bytes)
        # The workers end early once they are stopped, and a suspended iterator from an
        # earlier attempt cannot finish a later one.
        if self._file is f and transferred == self.total_bytes:
            self._all_parts_sent = True

    async def _send_part(
        self, f: anyio.AsyncFile[bytes], reading: anyio.Lock, number: int
    ) -> AsyncIterator[int]:
        """Send one part and yield its length."""
        assert self.upload_id is not None
        offset = (number - 1) * self._part_size
        expected = min(self._part_size, self.total_bytes - offset)
        async with self._budget.slot():
            async with reading:
                await f.seek(offset)
                chunk = await f.read(expected)
            if len(chunk) != expected:
                raise SourceFileChangedError(
                    f"Short read from {self._path} at {offset}"
                )
            if self._workers.stopped:
                return
            with self._workers.request():
                out = await self._client.upload_part(
                    bucket=self._bucket,
                    key=self._key,
                    part_number=number,
                    upload_id=self.upload_id,
                    body=chunk,
                    content_length=len(chunk),
                    config_overrides=self._config_overrides,
                    checksum_algorithm=self._checksum_algorithm,
                    sse_customer_algorithm=self._sse_customer_algorithm,
                    sse_customer_key=self._sse_customer_key,
                    sse_customer_key_md5=self._sse_customer_key_md5,
                    request_payer=self._request_payer,
                    expected_bucket_owner=self._expected_bucket_owner,
                )
            assert "e_tag" in out
            part: capo_s3.types.completed_part.CompletedPart = {
                "part_number": number,
                "e_tag": out["e_tag"],
            }
            if self._checksum_algorithm is not None:
                # the upload declared this algorithm, so S3 wants each part's checksum back
                if "checksum_crc32" in out:
                    part["checksum_crc32"] = out["checksum_crc32"]
                if "checksum_crc32_c" in out:
                    part["checksum_crc32_c"] = out["checksum_crc32_c"]
                if "checksum_crc64_nvme" in out:
                    part["checksum_crc64_nvme"] = out["checksum_crc64_nvme"]
                if "checksum_sha1" in out:
                    part["checksum_sha1"] = out["checksum_sha1"]
                if "checksum_sha256" in out:
                    part["checksum_sha256"] = out["checksum_sha256"]
                if "checksum_sha512" in out:
                    part["checksum_sha512"] = out["checksum_sha512"]
                if "checksum_md5" in out:
                    part["checksum_md5"] = out["checksum_md5"]
                if "checksum_xxhash64" in out:
                    part["checksum_xxhash64"] = out["checksum_xxhash64"]
                if "checksum_xxhash3" in out:
                    part["checksum_xxhash3"] = out["checksum_xxhash3"]
                if "checksum_xxhash128" in out:
                    part["checksum_xxhash128"] = out["checksum_xxhash128"]
            self._parts.append(part)
            del chunk  # the event may wait for the caller long after the slot is free
        yield expected

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        completed = False
        try:
            # First, so that no part is still read or sent below.
            try:
                await self._workers.__aexit__(exc_type, exc, traceback)
            finally:
                if self._file is not None:
                    with anyio.CancelScope(shield=True):
                        await self._file.aclose()
            if self.upload_id is None:
                return
            if exc_type is None and self._all_parts_sent:
                self._check_source(await self._path.stat())
                async with self._budget.slot():
                    self.output = await self._client.complete_multipart_upload(
                        bucket=self._bucket,
                        key=self._key,
                        upload_id=self.upload_id,
                        mpu_object_size=self.total_bytes,
                        multipart_upload={
                            "parts": sorted(
                                self._parts, key=lambda part: part.get("part_number", 0)
                            )
                        },
                        config_overrides=self._config_overrides,
                        if_match=self._if_match,
                        if_none_match=self._if_none_match,
                        sse_customer_algorithm=self._sse_customer_algorithm,
                        sse_customer_key=self._sse_customer_key,
                        sse_customer_key_md5=self._sse_customer_key_md5,
                        request_payer=self._request_payer,
                        expected_bucket_owner=self._expected_bucket_owner,
                    )
                self._checkpoint.clear()
                completed = True
        except BaseException as error:
            exc = error
            raise
        finally:
            self._file = None
            self._active = False
            if self.upload_id is not None and not completed and not self._resumable:
                await _async_abort_incomplete(
                    self._client,
                    self._bucket,
                    self._key,
                    self.upload_id,
                    self._config_overrides,
                    self._request_payer,
                    self._expected_bucket_owner,
                    exc,
                )


class AsyncCopy:
    """Entering reads the source and creates the upload, iterating copies the bytes, exiting
    completes or aborts it.

    Metadata and tags are copied by default. Use the corresponding ``REPLACE``
    directive to override them. Multipart copies require permission to read
    source tags unless replaced. Annotations are not copied in multipart mode.
    """

    def __init__(
        self,
        client: AsyncS3Client,
        *,
        source_bucket: capo_s3.types.bucket_name.BucketName,
        source_key: capo_s3.types.object_key.ObjectKey,
        bucket: capo_s3.types.bucket_name.BucketName,
        key: capo_s3.types.object_key.ObjectKey,
        part_size: int,
        multipart_threshold: int,
        source_version_id: Optional[
            capo_s3.types.object_version_id.ObjectVersionId
        ] = None,
        config_overrides: Optional[AsyncS3ClientConfig] = None,
        acl: Optional[capo_s3.types.object_canned_acl.ObjectCannedACL] = None,
        cache_control: Optional[capo_s3.types.cache_control.CacheControl] = None,
        checksum_algorithm: Optional[
            capo_s3.types.checksum_algorithm.ChecksumAlgorithm
        ] = None,
        content_disposition: Optional[
            capo_s3.types.content_disposition.ContentDisposition
        ] = None,
        content_encoding: Optional[
            capo_s3.types.content_encoding.ContentEncoding
        ] = None,
        content_language: Optional[
            capo_s3.types.content_language.ContentLanguage
        ] = None,
        content_type: Optional[capo_s3.types.content_type.ContentType] = None,
        copy_source_if_match: Optional[
            capo_s3.types.copy_source_if_match.CopySourceIfMatch
        ] = None,
        copy_source_if_modified_since: Optional[
            capo_s3.types.copy_source_if_modified_since.CopySourceIfModifiedSince
        ] = None,
        copy_source_if_none_match: Optional[
            capo_s3.types.copy_source_if_none_match.CopySourceIfNoneMatch
        ] = None,
        copy_source_if_unmodified_since: Optional[
            capo_s3.types.copy_source_if_unmodified_since.CopySourceIfUnmodifiedSince
        ] = None,
        expires: Optional[capo_s3.types.expires.Expires] = None,
        grant_full_control: Optional[
            capo_s3.types.grant_full_control.GrantFullControl
        ] = None,
        grant_read: Optional[capo_s3.types.grant_read.GrantRead] = None,
        grant_read_acp: Optional[capo_s3.types.grant_read_acp.GrantReadACP] = None,
        grant_write_acp: Optional[capo_s3.types.grant_write_acp.GrantWriteACP] = None,
        if_match: Optional[capo_s3.types.if_match.IfMatch] = None,
        if_none_match: Optional[capo_s3.types.if_none_match.IfNoneMatch] = None,
        metadata: Optional[capo_s3.types.metadata.Metadata] = None,
        metadata_directive: Optional[
            capo_s3.types.metadata_directive.MetadataDirective
        ] = None,
        tagging_directive: Optional[
            capo_s3.types.tagging_directive.TaggingDirective
        ] = None,
        server_side_encryption: Optional[
            capo_s3.types.server_side_encryption.ServerSideEncryption
        ] = None,
        storage_class: Optional[capo_s3.types.storage_class.StorageClass] = None,
        website_redirect_location: Optional[
            capo_s3.types.website_redirect_location.WebsiteRedirectLocation
        ] = None,
        sse_customer_algorithm: Optional[
            capo_s3.types.sse_customer_algorithm.SSECustomerAlgorithm
        ] = None,
        sse_customer_key: Optional[
            capo_s3.types.sse_customer_key.SSECustomerKey
        ] = None,
        sse_customer_key_md5: Optional[
            capo_s3.types.sse_customer_key_md5.SSECustomerKeyMD5
        ] = None,
        ssekms_key_id: Optional[capo_s3.types.ssekms_key_id.SSEKMSKeyId] = None,
        ssekms_encryption_context: Optional[
            capo_s3.types.ssekms_encryption_context.SSEKMSEncryptionContext
        ] = None,
        bucket_key_enabled: Optional[
            capo_s3.types.bucket_key_enabled.BucketKeyEnabled
        ] = None,
        copy_source_sse_customer_algorithm: Optional[
            capo_s3.types.copy_source_sse_customer_algorithm.CopySourceSSECustomerAlgorithm
        ] = None,
        copy_source_sse_customer_key: Optional[
            capo_s3.types.copy_source_sse_customer_key.CopySourceSSECustomerKey
        ] = None,
        copy_source_sse_customer_key_md5: Optional[
            capo_s3.types.copy_source_sse_customer_key_md5.CopySourceSSECustomerKeyMD5
        ] = None,
        request_payer: Optional[capo_s3.types.request_payer.RequestPayer] = None,
        tagging: Optional[capo_s3.types.tagging_header.TaggingHeader] = None,
        object_lock_mode: Optional[
            capo_s3.types.object_lock_mode.ObjectLockMode
        ] = None,
        object_lock_retain_until_date: Optional[
            capo_s3.types.object_lock_retain_until_date.ObjectLockRetainUntilDate
        ] = None,
        object_lock_legal_hold_status: Optional[
            capo_s3.types.object_lock_legal_hold_status.ObjectLockLegalHoldStatus
        ] = None,
        object_lock_event_hold: Optional[
            capo_s3.types.object_lock_event_hold.ObjectLockEventHold
        ] = None,
        object_lock_event_hold_duration_days: Optional[
            capo_s3.types.object_lock_event_hold_duration_days.ObjectLockEventHoldDurationDays
        ] = None,
        object_lock_event_hold_duration_years: Optional[
            capo_s3.types.object_lock_event_hold_duration_years.ObjectLockEventHoldDurationYears
        ] = None,
        expected_bucket_owner: Optional[capo_s3.types.account_id.AccountId] = None,
        expected_source_bucket_owner: Optional[
            capo_s3.types.account_id.AccountId
        ] = None,
        budget: _AsyncBudget,
        concurrency: int,
    ):
        self._budget = budget
        self._concurrency = concurrency
        self._workers: _AsyncWorkers  # new ones on each enter
        self._active = False
        self._iterating: _AsyncWorkers | None = None  # the workers of the iteration
        self._client = client
        self._source_bucket = source_bucket
        self._source_key = source_key
        self._bucket = bucket
        self._key = key
        self._part_size = part_size
        self._multipart_threshold = multipart_threshold
        self._source_version_id = source_version_id
        self._config_overrides = config_overrides
        self._acl = acl
        self._cache_control = cache_control
        self._checksum_algorithm = checksum_algorithm
        self._content_disposition = content_disposition
        self._content_encoding = content_encoding
        self._content_language = content_language
        self._content_type = content_type
        self._copy_source_if_match = copy_source_if_match
        self._copy_source_if_modified_since = copy_source_if_modified_since
        self._copy_source_if_none_match = copy_source_if_none_match
        self._copy_source_if_unmodified_since = copy_source_if_unmodified_since
        self._expires = expires
        self._grant_full_control = grant_full_control
        self._grant_read = grant_read
        self._grant_read_acp = grant_read_acp
        self._grant_write_acp = grant_write_acp
        self._if_match = if_match
        self._if_none_match = if_none_match
        self._metadata = metadata
        self._metadata_directive = metadata_directive
        self._tagging_directive = tagging_directive
        self._server_side_encryption = server_side_encryption
        self._storage_class = storage_class
        self._website_redirect_location = website_redirect_location
        self._sse_customer_algorithm = sse_customer_algorithm
        self._sse_customer_key = sse_customer_key
        self._sse_customer_key_md5 = sse_customer_key_md5
        self._ssekms_key_id = ssekms_key_id
        self._ssekms_encryption_context = ssekms_encryption_context
        self._bucket_key_enabled = bucket_key_enabled
        self._copy_source_sse_customer_algorithm = copy_source_sse_customer_algorithm
        self._copy_source_sse_customer_key = copy_source_sse_customer_key
        self._copy_source_sse_customer_key_md5 = copy_source_sse_customer_key_md5
        self._request_payer = request_payer
        self._tagging = tagging
        self._object_lock_mode = object_lock_mode
        self._object_lock_retain_until_date = object_lock_retain_until_date
        self._object_lock_legal_hold_status = object_lock_legal_hold_status
        self._object_lock_event_hold = object_lock_event_hold
        self._object_lock_event_hold_duration_days = (
            object_lock_event_hold_duration_days
        )
        self._object_lock_event_hold_duration_years = (
            object_lock_event_hold_duration_years
        )
        self._expected_bucket_owner = expected_bucket_owner
        self._expected_source_bucket_owner = expected_source_bucket_owner
        self._copy_source = _copy_source(source_bucket, source_key, source_version_id)
        self._e_tag: str | None = None
        self.total_bytes: int  # set on enter
        self._parts: list[capo_s3.types.completed_part.CompletedPart] = []
        self._all_parts_sent = False
        self.upload_id: str | None = None  # stays None for a single copy_object
        # set once the copy is complete
        self.output: (
            capo_s3.types.copy_object_output.CopyObjectOutput
            | capo_s3.types.complete_multipart_upload_output.CompleteMultipartUploadOutput
            | None
        ) = None

    async def __aenter__(self) -> AsyncCopy:
        if self._active:
            raise RuntimeError("This copy is already open")
        # A copy entered again starts over: the parts it has belong to the last attempt.
        self._parts = []
        self._all_parts_sent = False
        self.upload_id = None
        self.output = None
        async with self._budget.slot():
            head = await self._client.head_object(
                bucket=self._source_bucket,
                key=self._source_key,
                version_id=self._source_version_id,
                config_overrides=self._config_overrides,
                if_match=self._copy_source_if_match,
                if_modified_since=self._copy_source_if_modified_since,
                if_none_match=self._copy_source_if_none_match,
                if_unmodified_since=self._copy_source_if_unmodified_since,
                sse_customer_algorithm=self._copy_source_sse_customer_algorithm,
                sse_customer_key=self._copy_source_sse_customer_key,
                sse_customer_key_md5=self._copy_source_sse_customer_key_md5,
                request_payer=self._request_payer,
                expected_bucket_owner=self._expected_source_bucket_owner,
            )
        assert "content_length" in head
        self.total_bytes = head["content_length"]
        self._e_tag = head.get("e_tag")
        # As in Java, an object that fits in one part is not worth a multipart upload.
        if self.total_bytes > max(self._part_size, _MIN_PART_SIZE) and (
            self.total_bytes >= self._multipart_threshold
            or self.total_bytes > _MAX_COPY_OBJECT_BYTES
        ):
            self._part_size = _multipart_size(self.total_bytes, self._part_size)

            # CopyObject copies these by itself, a multipart upload starts without them
            if self._metadata_directive != "REPLACE":
                self._cache_control = head.get("cache_control")
                self._content_disposition = head.get("content_disposition")
                self._content_encoding = head.get("content_encoding")
                self._content_language = head.get("content_language")
                self._content_type = head.get("content_type")
                self._expires = head.get("expires")
                self._metadata = head.get("metadata")
            # CopyObject defaults to COPY. Directory buckets have no object tags.
            copy_tags = self._tagging_directive != "REPLACE"
            if copy_tags and self._source_bucket.endswith("--x-s3"):
                self._tagging = None
            elif copy_tags:
                async with self._budget.slot():
                    tags = await self._client.get_object_tagging(
                        bucket=self._source_bucket,
                        key=self._source_key,
                        version_id=self._source_version_id,
                        config_overrides=self._config_overrides,
                        request_payer=self._request_payer,
                        expected_bucket_owner=self._expected_source_bucket_owner,
                    )
                pairs = [(tag["key"], tag["value"]) for tag in tags["tag_set"]]
                self._tagging = urlencode(pairs, quote_via=quote) or None
            async with self._budget.slot():
                created = await self._client.create_multipart_upload(
                    bucket=self._bucket,
                    key=self._key,
                    config_overrides=self._config_overrides,
                    acl=self._acl,
                    cache_control=self._cache_control,
                    checksum_algorithm=self._checksum_algorithm,
                    content_disposition=self._content_disposition,
                    content_encoding=self._content_encoding,
                    content_language=self._content_language,
                    content_type=self._content_type,
                    expires=self._expires,
                    grant_full_control=self._grant_full_control,
                    grant_read=self._grant_read,
                    grant_read_acp=self._grant_read_acp,
                    grant_write_acp=self._grant_write_acp,
                    metadata=self._metadata,
                    server_side_encryption=self._server_side_encryption,
                    storage_class=self._storage_class,
                    website_redirect_location=self._website_redirect_location,
                    sse_customer_algorithm=self._sse_customer_algorithm,
                    sse_customer_key=self._sse_customer_key,
                    sse_customer_key_md5=self._sse_customer_key_md5,
                    ssekms_key_id=self._ssekms_key_id,
                    ssekms_encryption_context=self._ssekms_encryption_context,
                    bucket_key_enabled=self._bucket_key_enabled,
                    request_payer=self._request_payer,
                    tagging=self._tagging,
                    object_lock_mode=self._object_lock_mode,
                    object_lock_retain_until_date=self._object_lock_retain_until_date,
                    object_lock_legal_hold_status=self._object_lock_legal_hold_status,
                    object_lock_event_hold=self._object_lock_event_hold,
                    object_lock_event_hold_duration_days=self._object_lock_event_hold_duration_days,
                    object_lock_event_hold_duration_years=self._object_lock_event_hold_duration_years,
                    expected_bucket_owner=self._expected_bucket_owner,
                )
            assert "upload_id" in created
            self.upload_id = created["upload_id"]
        # Last, so that a transfer that could not be entered leaves no workers behind.
        self._workers = await _AsyncWorkers(
            self._concurrency, finish_requests=True
        ).__aenter__()
        self._active = True
        return self

    async def __aiter__(self) -> AsyncIterator[Transferred]:
        if not self._active:
            raise RuntimeError("Enter the copy first")
        if self._iterating is not None:
            raise RuntimeError("This copy is already being iterated")
        self._iterating = workers = self._workers
        if self.upload_id is None:
            async with self._budget.slot():
                self.output = await self._client.copy_object(
                    bucket=self._bucket,
                    copy_source=self._copy_source,
                    key=self._key,
                    config_overrides=self._config_overrides,
                    acl=self._acl,
                    cache_control=self._cache_control,
                    checksum_algorithm=self._checksum_algorithm,
                    content_disposition=self._content_disposition,
                    content_encoding=self._content_encoding,
                    content_language=self._content_language,
                    content_type=self._content_type,
                    copy_source_if_match=self._copy_source_if_match,
                    copy_source_if_modified_since=self._copy_source_if_modified_since,
                    copy_source_if_none_match=self._copy_source_if_none_match,
                    copy_source_if_unmodified_since=self._copy_source_if_unmodified_since,
                    expires=self._expires,
                    grant_full_control=self._grant_full_control,
                    grant_read=self._grant_read,
                    grant_read_acp=self._grant_read_acp,
                    grant_write_acp=self._grant_write_acp,
                    if_match=self._if_match,
                    if_none_match=self._if_none_match,
                    metadata=self._metadata,
                    metadata_directive=self._metadata_directive,
                    tagging_directive=self._tagging_directive,
                    server_side_encryption=self._server_side_encryption,
                    storage_class=self._storage_class,
                    website_redirect_location=self._website_redirect_location,
                    sse_customer_algorithm=self._sse_customer_algorithm,
                    sse_customer_key=self._sse_customer_key,
                    sse_customer_key_md5=self._sse_customer_key_md5,
                    ssekms_key_id=self._ssekms_key_id,
                    ssekms_encryption_context=self._ssekms_encryption_context,
                    bucket_key_enabled=self._bucket_key_enabled,
                    copy_source_sse_customer_algorithm=self._copy_source_sse_customer_algorithm,
                    copy_source_sse_customer_key=self._copy_source_sse_customer_key,
                    copy_source_sse_customer_key_md5=self._copy_source_sse_customer_key_md5,
                    request_payer=self._request_payer,
                    tagging=self._tagging,
                    object_lock_mode=self._object_lock_mode,
                    object_lock_retain_until_date=self._object_lock_retain_until_date,
                    object_lock_legal_hold_status=self._object_lock_legal_hold_status,
                    object_lock_event_hold=self._object_lock_event_hold,
                    object_lock_event_hold_duration_days=self._object_lock_event_hold_duration_days,
                    object_lock_event_hold_duration_years=self._object_lock_event_hold_duration_years,
                    expected_bucket_owner=self._expected_bucket_owner,
                    expected_source_bucket_owner=self._expected_source_bucket_owner,
                )
            yield Transferred(self.total_bytes, self.total_bytes, self.total_bytes)
            return

        numbers = range(1, -(-self.total_bytes // self._part_size) + 1)
        transferred = 0
        jobs = (partial(self._copy_part, n) for n in numbers)
        async for length in workers.run(_AsAsync(jobs)):
            transferred += length
            yield Transferred(length, transferred, self.total_bytes)
        # The workers end early once they are stopped, and a suspended iterator from an
        # earlier attempt cannot finish a later one.
        if self._iterating is workers and transferred == self.total_bytes:
            self._all_parts_sent = True

    async def _copy_part(self, number: int) -> AsyncIterator[int]:
        """Copy one part and yield its length."""
        assert self.upload_id is not None
        start = (number - 1) * self._part_size
        end = min(start + self._part_size, self.total_bytes) - 1
        async with self._budget.slot():
            if self._workers.stopped:
                return
            with self._workers.request():
                out = await self._client.upload_part_copy(
                    bucket=self._bucket,
                    copy_source=self._copy_source,
                    key=self._key,
                    part_number=number,
                    upload_id=self.upload_id,
                    copy_source_if_match=self._e_tag,
                    copy_source_range=f"bytes={start}-{end}",
                    config_overrides=self._config_overrides,
                    sse_customer_algorithm=self._sse_customer_algorithm,
                    sse_customer_key=self._sse_customer_key,
                    sse_customer_key_md5=self._sse_customer_key_md5,
                    copy_source_sse_customer_algorithm=self._copy_source_sse_customer_algorithm,
                    copy_source_sse_customer_key=self._copy_source_sse_customer_key,
                    copy_source_sse_customer_key_md5=self._copy_source_sse_customer_key_md5,
                    request_payer=self._request_payer,
                    expected_bucket_owner=self._expected_bucket_owner,
                    expected_source_bucket_owner=self._expected_source_bucket_owner,
                )
            assert "copy_part_result" in out
            copied = out["copy_part_result"]
            assert "e_tag" in copied
            part: capo_s3.types.completed_part.CompletedPart = {
                "part_number": number,
                "e_tag": copied["e_tag"],
            }
            if self._checksum_algorithm is not None:
                # the upload declared this algorithm, so S3 wants each part's checksum back
                if "checksum_crc32" in copied:
                    part["checksum_crc32"] = copied["checksum_crc32"]
                if "checksum_crc32_c" in copied:
                    part["checksum_crc32_c"] = copied["checksum_crc32_c"]
                if "checksum_crc64_nvme" in copied:
                    part["checksum_crc64_nvme"] = copied["checksum_crc64_nvme"]
                if "checksum_sha1" in copied:
                    part["checksum_sha1"] = copied["checksum_sha1"]
                if "checksum_sha256" in copied:
                    part["checksum_sha256"] = copied["checksum_sha256"]
                if "checksum_sha512" in copied:
                    part["checksum_sha512"] = copied["checksum_sha512"]
                if "checksum_md5" in copied:
                    part["checksum_md5"] = copied["checksum_md5"]
                if "checksum_xxhash64" in copied:
                    part["checksum_xxhash64"] = copied["checksum_xxhash64"]
                if "checksum_xxhash3" in copied:
                    part["checksum_xxhash3"] = copied["checksum_xxhash3"]
                if "checksum_xxhash128" in copied:
                    part["checksum_xxhash128"] = copied["checksum_xxhash128"]
            self._parts.append(part)
        yield end + 1 - start

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        completed = False
        try:
            # First, so that no part is still copied below.
            await self._workers.__aexit__(exc_type, exc, traceback)
            if self.upload_id is None:
                return
            if exc_type is None and self._all_parts_sent:
                async with self._budget.slot():
                    self.output = await self._client.complete_multipart_upload(
                        bucket=self._bucket,
                        key=self._key,
                        upload_id=self.upload_id,
                        mpu_object_size=self.total_bytes,
                        multipart_upload={
                            "parts": sorted(
                                self._parts, key=lambda part: part.get("part_number", 0)
                            )
                        },
                        config_overrides=self._config_overrides,
                        if_match=self._if_match,
                        if_none_match=self._if_none_match,
                        sse_customer_algorithm=self._sse_customer_algorithm,
                        sse_customer_key=self._sse_customer_key,
                        sse_customer_key_md5=self._sse_customer_key_md5,
                        request_payer=self._request_payer,
                        expected_bucket_owner=self._expected_bucket_owner,
                    )
                completed = True
        except BaseException as error:
            exc = error
            raise
        finally:
            self._iterating = None
            self._active = False
            if self.upload_id is not None and not completed:
                await _async_abort_incomplete(
                    self._client,
                    self._bucket,
                    self._key,
                    self.upload_id,
                    self._config_overrides,
                    self._request_payer,
                    self._expected_bucket_owner,
                    exc,
                )


class AsyncDownloadEvents(AsyncIterator[Downloaded]):
    """The chunks of a download, as an iterator that can also be entered.

    Iterated as it is, it fetches one part at a time and gives the chunks in order.
    Entered with ``async with``, it fetches the parts in parallel and gives the chunks in any
    order: ``offset`` says where each belongs. Leaving the block stops what still runs.
    Inside the block, a loop over the chunks must not use the same client: the parts
    may hold every connection it has, and wait for the loop.
    """

    def __init__(
        self,
        start: Callable[[_AsyncWorkers | None], AsyncGenerator[Downloaded, None]],
        concurrency: int,
        budget: _AsyncBudget,
    ):
        self._start = start
        self._concurrency = concurrency
        self._budget = budget
        self._workers: _AsyncWorkers  # set on enter
        self._events = start(None)  # runs nothing before the first step
        self._used = False
        self._interrupted = False

    async def __anext__(self) -> Downloaded:
        # A generator that raised just stops on the next step, which would pass for the
        # end of the object.
        if self._interrupted:
            raise TransferError("The download was interrupted")
        self._used = True
        try:
            return await anext(self._events)
        except StopAsyncIteration:
            raise
        except BaseException:
            self._interrupted = True
            raise

    async def aclose(self) -> None:
        """End the download. An iterator that was entered is closed by its block."""
        self._used = True
        await self._events.aclose()

    async def __aenter__(self) -> AsyncDownloadEvents:
        if self._used:
            raise RuntimeError("Enter a download once, before its first event is taken")
        self._used = True
        self._workers = await _AsyncWorkers(self._concurrency).__aenter__()
        self._events = self._start(self._workers)
        return self

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        try:
            await self._workers.__aexit__(exc_type, exc, traceback)
        finally:
            try:
                await self._events.aclose()
            except RuntimeError as error:
                # A step still runs in another task, and ends by itself.
                if str(error) != "aclose(): asynchronous generator is already running":
                    raise


class AsyncDownload(AsyncIterator[Downloaded]):
    """Publish a regular file only after successful iteration and exit."""

    def __init__(
        self,
        events: AsyncDownloadEvents,
        request: DownloadRequest,
        root: Path | None,
        *,
        checkpoint: DownloadCheckpoint | None = None,
    ):
        self._events = events
        self.request = request
        self._root = root
        self._checkpoint = checkpoint
        self._file: _StagedFile | None = None
        self._writing = False  # stays set by a write that failed
        self._complete = False
        self._total = 0

    async def __aenter__(self) -> AsyncDownload:
        # The events are spent after one run: another would publish an empty file.
        if self._file is not None:
            raise RuntimeError("A download cannot be entered again")
        self._file = _StagedFile(
            Path(self.request["destination"]), self._root, self._checkpoint
        )
        await anyio.to_thread.run_sync(self._file.open)
        if self._file.direct:
            # It can't seek, so it needs the chunks in order.
            self._events._concurrency = 1
        try:
            await self._events.__aenter__()
        except BaseException:
            with anyio.CancelScope(shield=True):
                await anyio.to_thread.run_sync(self._file.finish, False, 0)
            raise
        return self

    async def __anext__(self) -> Downloaded:
        if self._file is None:
            raise RuntimeError("Enter the download first")
        # Taking another event would record the part whose chunk was not written.
        if self._writing:
            raise TransferError("The download was interrupted")
        try:
            event = await anext(self._events)
        except StopAsyncIteration:
            if self._checkpoint is not None:
                # A retry after a failed rename may require no additional GETs.
                self._total = self._checkpoint.get("total_bytes", self._total)
            self._complete = True
            raise
        self._writing = True
        await anyio.to_thread.run_sync(self._file.write, event)
        self._writing = False
        self._total = event.total_bytes
        return event

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        assert self._file is not None
        commit = False
        try:
            # First, so that no part is still fetched below.
            await self._events.__aexit__(exc_type, exc, traceback)
            commit = self._complete and exc_type is None
        finally:
            with anyio.CancelScope(shield=True):
                await anyio.to_thread.run_sync(self._file.finish, commit, self._total)


class AsyncTransferManager:
    """Uploads, downloads and copies whole files and objects, in parts when they are large.

    Args:
        client: The client every request goes through, with its credentials, region and retries. The manager does not open or close it.
        target_part_size_bytes: Positive target of at most 5 GiB. Multipart uploads and copies raise it to at least 5 MiB and enough to stay within 10,000 parts. Range downloads use the exact target.
        multipart_upload_threshold_bytes: Nonnegative size at which to switch to multipart. Empty files always use PutObject. Files above 5 GiB always use multipart. Copies that fit in one part always use CopyObject. Single PUTs buffer the file in memory.
        multipart_download_type: ``"part"`` downloads an object in the parts it was uploaded in, one ``get_object`` with a ``part_number`` each, and an object uploaded in a single request in a single request. ``"range"`` downloads byte ranges of ``target_part_size_bytes``, whatever the object was uploaded in.
        max_concurrency: How many S3 requests this manager has in flight at once, over all its transfers. Less than 1 counts as 1. The abort that cleans up after a failed transfer, a ``download_iter`` that is only iterated and the listing of ``download_directory`` come on top. 1 transfers one part at a time, in order. A client opens at most 10 connections to a host by default, so more than 10 also needs an ``http_handler`` that allows more.
    """

    def __init__(
        self,
        client: AsyncS3Client,
        *,
        target_part_size_bytes: int = 8 * 1024**2,
        multipart_upload_threshold_bytes: int = 8 * 1024**2,
        multipart_download_type: Literal["part", "range"] = "part",
        max_concurrency: int = 10,
    ):
        self.client = client
        self.target_part_size_bytes = target_part_size_bytes
        self.multipart_upload_threshold_bytes = multipart_upload_threshold_bytes
        self.multipart_download_type: Literal["part", "range"] = multipart_download_type
        self.max_concurrency = max(1, max_concurrency)
        self._budget = _AsyncBudget(self.max_concurrency)

    def upload_iter(
        self,
        source: str | os.PathLike[str],
        bucket: capo_s3.types.bucket_name.BucketName,
        key: capo_s3.types.object_key.ObjectKey,
        *,
        config_overrides: Optional[AsyncS3ClientConfig] = None,
        transfer_config_overrides: Optional[TransferConfig] = None,
        acl: Optional[capo_s3.types.object_canned_acl.ObjectCannedACL] = None,
        cache_control: Optional[capo_s3.types.cache_control.CacheControl] = None,
        content_disposition: Optional[
            capo_s3.types.content_disposition.ContentDisposition
        ] = None,
        content_encoding: Optional[
            capo_s3.types.content_encoding.ContentEncoding
        ] = None,
        content_language: Optional[
            capo_s3.types.content_language.ContentLanguage
        ] = None,
        content_type: Optional[capo_s3.types.content_type.ContentType] = None,
        checksum_algorithm: Optional[
            capo_s3.types.checksum_algorithm.ChecksumAlgorithm
        ] = None,
        expires: Optional[capo_s3.types.expires.Expires] = None,
        if_match: Optional[capo_s3.types.if_match.IfMatch] = None,
        if_none_match: Optional[capo_s3.types.if_none_match.IfNoneMatch] = None,
        grant_full_control: Optional[
            capo_s3.types.grant_full_control.GrantFullControl
        ] = None,
        grant_read: Optional[capo_s3.types.grant_read.GrantRead] = None,
        grant_read_acp: Optional[capo_s3.types.grant_read_acp.GrantReadACP] = None,
        grant_write_acp: Optional[capo_s3.types.grant_write_acp.GrantWriteACP] = None,
        metadata: Optional[capo_s3.types.metadata.Metadata] = None,
        server_side_encryption: Optional[
            capo_s3.types.server_side_encryption.ServerSideEncryption
        ] = None,
        storage_class: Optional[capo_s3.types.storage_class.StorageClass] = None,
        website_redirect_location: Optional[
            capo_s3.types.website_redirect_location.WebsiteRedirectLocation
        ] = None,
        sse_customer_algorithm: Optional[
            capo_s3.types.sse_customer_algorithm.SSECustomerAlgorithm
        ] = None,
        sse_customer_key: Optional[
            capo_s3.types.sse_customer_key.SSECustomerKey
        ] = None,
        sse_customer_key_md5: Optional[
            capo_s3.types.sse_customer_key_md5.SSECustomerKeyMD5
        ] = None,
        ssekms_key_id: Optional[capo_s3.types.ssekms_key_id.SSEKMSKeyId] = None,
        ssekms_encryption_context: Optional[
            capo_s3.types.ssekms_encryption_context.SSEKMSEncryptionContext
        ] = None,
        bucket_key_enabled: Optional[
            capo_s3.types.bucket_key_enabled.BucketKeyEnabled
        ] = None,
        request_payer: Optional[capo_s3.types.request_payer.RequestPayer] = None,
        tagging: Optional[capo_s3.types.tagging_header.TaggingHeader] = None,
        object_lock_mode: Optional[
            capo_s3.types.object_lock_mode.ObjectLockMode
        ] = None,
        object_lock_retain_until_date: Optional[
            capo_s3.types.object_lock_retain_until_date.ObjectLockRetainUntilDate
        ] = None,
        object_lock_legal_hold_status: Optional[
            capo_s3.types.object_lock_legal_hold_status.ObjectLockLegalHoldStatus
        ] = None,
        object_lock_event_hold: Optional[
            capo_s3.types.object_lock_event_hold.ObjectLockEventHold
        ] = None,
        object_lock_event_hold_duration_days: Optional[
            capo_s3.types.object_lock_event_hold_duration_days.ObjectLockEventHoldDurationDays
        ] = None,
        object_lock_event_hold_duration_years: Optional[
            capo_s3.types.object_lock_event_hold_duration_years.ObjectLockEventHoldDurationYears
        ] = None,
        expected_bucket_owner: Optional[capo_s3.types.account_id.AccountId] = None,
        checkpoint: Optional[UploadCheckpoint] = None,
    ) -> AsyncUpload:
        overrides: TransferConfig = transfer_config_overrides or {}
        return AsyncUpload(
            self.client,
            path=anyio.Path(source),
            bucket=bucket,
            key=key,
            part_size=overrides.get(
                "target_part_size_bytes", self.target_part_size_bytes
            ),
            multipart_threshold=overrides.get(
                "multipart_upload_threshold_bytes",
                self.multipart_upload_threshold_bytes,
            ),
            config_overrides=config_overrides,
            acl=acl,
            cache_control=cache_control,
            content_disposition=content_disposition,
            content_encoding=content_encoding,
            content_language=content_language,
            content_type=content_type,
            checksum_algorithm=checksum_algorithm,
            expires=expires,
            if_match=if_match,
            if_none_match=if_none_match,
            grant_full_control=grant_full_control,
            grant_read=grant_read,
            grant_read_acp=grant_read_acp,
            grant_write_acp=grant_write_acp,
            metadata=metadata,
            server_side_encryption=server_side_encryption,
            storage_class=storage_class,
            website_redirect_location=website_redirect_location,
            sse_customer_algorithm=sse_customer_algorithm,
            sse_customer_key=sse_customer_key,
            sse_customer_key_md5=sse_customer_key_md5,
            ssekms_key_id=ssekms_key_id,
            ssekms_encryption_context=ssekms_encryption_context,
            bucket_key_enabled=bucket_key_enabled,
            request_payer=request_payer,
            tagging=tagging,
            object_lock_mode=object_lock_mode,
            object_lock_retain_until_date=object_lock_retain_until_date,
            object_lock_legal_hold_status=object_lock_legal_hold_status,
            object_lock_event_hold=object_lock_event_hold,
            object_lock_event_hold_duration_days=object_lock_event_hold_duration_days,
            object_lock_event_hold_duration_years=object_lock_event_hold_duration_years,
            expected_bucket_owner=expected_bucket_owner,
            checkpoint=checkpoint,
            budget=self._budget,
            concurrency=min(
                self.max_concurrency,
                overrides.get("max_concurrency", self.max_concurrency),
            ),
        )

    async def upload(
        self,
        source: str | os.PathLike[str],
        bucket: capo_s3.types.bucket_name.BucketName,
        key: capo_s3.types.object_key.ObjectKey,
        *,
        config_overrides: Optional[AsyncS3ClientConfig] = None,
        transfer_config_overrides: Optional[TransferConfig] = None,
        acl: Optional[capo_s3.types.object_canned_acl.ObjectCannedACL] = None,
        cache_control: Optional[capo_s3.types.cache_control.CacheControl] = None,
        content_disposition: Optional[
            capo_s3.types.content_disposition.ContentDisposition
        ] = None,
        content_encoding: Optional[
            capo_s3.types.content_encoding.ContentEncoding
        ] = None,
        content_language: Optional[
            capo_s3.types.content_language.ContentLanguage
        ] = None,
        content_type: Optional[capo_s3.types.content_type.ContentType] = None,
        checksum_algorithm: Optional[
            capo_s3.types.checksum_algorithm.ChecksumAlgorithm
        ] = None,
        expires: Optional[capo_s3.types.expires.Expires] = None,
        if_match: Optional[capo_s3.types.if_match.IfMatch] = None,
        if_none_match: Optional[capo_s3.types.if_none_match.IfNoneMatch] = None,
        grant_full_control: Optional[
            capo_s3.types.grant_full_control.GrantFullControl
        ] = None,
        grant_read: Optional[capo_s3.types.grant_read.GrantRead] = None,
        grant_read_acp: Optional[capo_s3.types.grant_read_acp.GrantReadACP] = None,
        grant_write_acp: Optional[capo_s3.types.grant_write_acp.GrantWriteACP] = None,
        metadata: Optional[capo_s3.types.metadata.Metadata] = None,
        server_side_encryption: Optional[
            capo_s3.types.server_side_encryption.ServerSideEncryption
        ] = None,
        storage_class: Optional[capo_s3.types.storage_class.StorageClass] = None,
        website_redirect_location: Optional[
            capo_s3.types.website_redirect_location.WebsiteRedirectLocation
        ] = None,
        sse_customer_algorithm: Optional[
            capo_s3.types.sse_customer_algorithm.SSECustomerAlgorithm
        ] = None,
        sse_customer_key: Optional[
            capo_s3.types.sse_customer_key.SSECustomerKey
        ] = None,
        sse_customer_key_md5: Optional[
            capo_s3.types.sse_customer_key_md5.SSECustomerKeyMD5
        ] = None,
        ssekms_key_id: Optional[capo_s3.types.ssekms_key_id.SSEKMSKeyId] = None,
        ssekms_encryption_context: Optional[
            capo_s3.types.ssekms_encryption_context.SSEKMSEncryptionContext
        ] = None,
        bucket_key_enabled: Optional[
            capo_s3.types.bucket_key_enabled.BucketKeyEnabled
        ] = None,
        request_payer: Optional[capo_s3.types.request_payer.RequestPayer] = None,
        tagging: Optional[capo_s3.types.tagging_header.TaggingHeader] = None,
        object_lock_mode: Optional[
            capo_s3.types.object_lock_mode.ObjectLockMode
        ] = None,
        object_lock_retain_until_date: Optional[
            capo_s3.types.object_lock_retain_until_date.ObjectLockRetainUntilDate
        ] = None,
        object_lock_legal_hold_status: Optional[
            capo_s3.types.object_lock_legal_hold_status.ObjectLockLegalHoldStatus
        ] = None,
        object_lock_event_hold: Optional[
            capo_s3.types.object_lock_event_hold.ObjectLockEventHold
        ] = None,
        object_lock_event_hold_duration_days: Optional[
            capo_s3.types.object_lock_event_hold_duration_days.ObjectLockEventHoldDurationDays
        ] = None,
        object_lock_event_hold_duration_years: Optional[
            capo_s3.types.object_lock_event_hold_duration_years.ObjectLockEventHoldDurationYears
        ] = None,
        expected_bucket_owner: Optional[capo_s3.types.account_id.AccountId] = None,
        checkpoint: Optional[UploadCheckpoint] = None,
    ) -> (
        capo_s3.types.put_object_output.PutObjectOutput
        | capo_s3.types.complete_multipart_upload_output.CompleteMultipartUploadOutput
    ):
        async with self.upload_iter(
            source,
            bucket,
            key,
            config_overrides=config_overrides,
            transfer_config_overrides=transfer_config_overrides,
            acl=acl,
            cache_control=cache_control,
            content_disposition=content_disposition,
            content_encoding=content_encoding,
            content_language=content_language,
            content_type=content_type,
            checksum_algorithm=checksum_algorithm,
            expires=expires,
            if_match=if_match,
            if_none_match=if_none_match,
            grant_full_control=grant_full_control,
            grant_read=grant_read,
            grant_read_acp=grant_read_acp,
            grant_write_acp=grant_write_acp,
            metadata=metadata,
            server_side_encryption=server_side_encryption,
            storage_class=storage_class,
            website_redirect_location=website_redirect_location,
            sse_customer_algorithm=sse_customer_algorithm,
            sse_customer_key=sse_customer_key,
            sse_customer_key_md5=sse_customer_key_md5,
            ssekms_key_id=ssekms_key_id,
            ssekms_encryption_context=ssekms_encryption_context,
            bucket_key_enabled=bucket_key_enabled,
            request_payer=request_payer,
            tagging=tagging,
            object_lock_mode=object_lock_mode,
            object_lock_retain_until_date=object_lock_retain_until_date,
            object_lock_legal_hold_status=object_lock_legal_hold_status,
            object_lock_event_hold=object_lock_event_hold,
            object_lock_event_hold_duration_days=object_lock_event_hold_duration_days,
            object_lock_event_hold_duration_years=object_lock_event_hold_duration_years,
            expected_bucket_owner=expected_bucket_owner,
            checkpoint=checkpoint,
        ) as upload:
            async for _ in upload:
                pass
        assert upload.output is not None
        return upload.output

    def resume_upload_iter(
        self,
        checkpoint: UploadCheckpoint,
        *,
        config_overrides: Optional[AsyncS3ClientConfig] = None,
        sse_customer_key: Optional[
            capo_s3.types.sse_customer_key.SSECustomerKey
        ] = None,
    ) -> AsyncUpload:
        """The upload ``checkpoint`` records, with the arguments it was started with, to run
        as one from ``upload_iter``. It sends only the parts S3 does not have yet; a source
        that changed since starts over, after aborting the old multipart upload.
        """
        request = checkpoint["request"]
        return self.upload_iter(
            request["source"],
            request["bucket"],
            request["key"],
            config_overrides=config_overrides,
            acl=request.get("acl"),
            cache_control=request.get("cache_control"),
            content_disposition=request.get("content_disposition"),
            content_encoding=request.get("content_encoding"),
            content_language=request.get("content_language"),
            content_type=request.get("content_type"),
            checksum_algorithm=request.get("checksum_algorithm"),
            expires=request.get("expires"),
            if_match=request.get("if_match"),
            if_none_match=request.get("if_none_match"),
            grant_full_control=request.get("grant_full_control"),
            grant_read=request.get("grant_read"),
            grant_read_acp=request.get("grant_read_acp"),
            grant_write_acp=request.get("grant_write_acp"),
            metadata=request.get("metadata"),
            server_side_encryption=request.get("server_side_encryption"),
            storage_class=request.get("storage_class"),
            website_redirect_location=request.get("website_redirect_location"),
            sse_customer_algorithm=request.get("sse_customer_algorithm"),
            sse_customer_key_md5=request.get("sse_customer_key_md5"),
            ssekms_key_id=request.get("ssekms_key_id"),
            ssekms_encryption_context=request.get("ssekms_encryption_context"),
            bucket_key_enabled=request.get("bucket_key_enabled"),
            request_payer=request.get("request_payer"),
            tagging=request.get("tagging"),
            object_lock_mode=request.get("object_lock_mode"),
            object_lock_retain_until_date=_restored_time(
                request.get("object_lock_retain_until_date")
            ),
            object_lock_legal_hold_status=request.get("object_lock_legal_hold_status"),
            object_lock_event_hold=request.get("object_lock_event_hold"),
            object_lock_event_hold_duration_days=request.get(
                "object_lock_event_hold_duration_days"
            ),
            object_lock_event_hold_duration_years=request.get(
                "object_lock_event_hold_duration_years"
            ),
            expected_bucket_owner=request.get("expected_bucket_owner"),
            sse_customer_key=sse_customer_key,
            transfer_config_overrides={
                "target_part_size_bytes": checkpoint.get(
                    "part_size", self.target_part_size_bytes
                ),
                "multipart_upload_threshold_bytes": checkpoint.get(
                    "multipart_threshold", self.multipart_upload_threshold_bytes
                ),
            },
            checkpoint=checkpoint,
        )

    async def resume_upload(
        self,
        checkpoint: UploadCheckpoint,
        *,
        config_overrides: Optional[AsyncS3ClientConfig] = None,
        sse_customer_key: Optional[
            capo_s3.types.sse_customer_key.SSECustomerKey
        ] = None,
    ) -> (
        capo_s3.types.put_object_output.PutObjectOutput
        | capo_s3.types.complete_multipart_upload_output.CompleteMultipartUploadOutput
    ):
        """Finish the upload ``checkpoint`` records, as ``resume_upload_iter`` does."""
        async with self.resume_upload_iter(
            checkpoint,
            config_overrides=config_overrides,
            sse_customer_key=sse_customer_key,
        ) as upload:
            async for _ in upload:
                pass
        assert upload.output is not None
        return upload.output

    def download_iter(
        self,
        bucket: capo_s3.types.bucket_name.BucketName,
        key: capo_s3.types.object_key.ObjectKey,
        *,
        config_overrides: Optional[AsyncS3ClientConfig] = None,
        transfer_config_overrides: Optional[TransferConfig] = None,
        if_match: Optional[capo_s3.types.if_match.IfMatch] = None,
        if_modified_since: Optional[
            capo_s3.types.if_modified_since.IfModifiedSince
        ] = None,
        if_none_match: Optional[capo_s3.types.if_none_match.IfNoneMatch] = None,
        if_unmodified_since: Optional[
            capo_s3.types.if_unmodified_since.IfUnmodifiedSince
        ] = None,
        response_cache_control: Optional[
            capo_s3.types.response_cache_control.ResponseCacheControl
        ] = None,
        response_content_disposition: Optional[
            capo_s3.types.response_content_disposition.ResponseContentDisposition
        ] = None,
        response_content_encoding: Optional[
            capo_s3.types.response_content_encoding.ResponseContentEncoding
        ] = None,
        response_content_language: Optional[
            capo_s3.types.response_content_language.ResponseContentLanguage
        ] = None,
        response_content_type: Optional[
            capo_s3.types.response_content_type.ResponseContentType
        ] = None,
        response_expires: Optional[
            capo_s3.types.response_expires.ResponseExpires
        ] = None,
        version_id: Optional[capo_s3.types.object_version_id.ObjectVersionId] = None,
        sse_customer_algorithm: Optional[
            capo_s3.types.sse_customer_algorithm.SSECustomerAlgorithm
        ] = None,
        sse_customer_key: Optional[
            capo_s3.types.sse_customer_key.SSECustomerKey
        ] = None,
        sse_customer_key_md5: Optional[
            capo_s3.types.sse_customer_key_md5.SSECustomerKeyMD5
        ] = None,
        request_payer: Optional[capo_s3.types.request_payer.RequestPayer] = None,
        expected_bucket_owner: Optional[capo_s3.types.account_id.AccountId] = None,
        checksum_mode: Optional[capo_s3.types.checksum_mode.ChecksumMode] = None,
        checkpoint: Optional[DownloadCheckpoint] = None,
    ) -> AsyncDownloadEvents:
        """Stream the chunks of an object, one part at a time and in order.

        Enter the result, with ``async with``, to fetch its parts in parallel: the chunks then come
        in any order, and ``offset`` says where each belongs. Don't use the same client inside that
        loop: it could wait forever. Without entering it, wrap it in
        ``contextlib.aclosing`` if you may stop early.

        After a step that raised, a timeout too, the next one raises ``TransferError``. A
        ``checkpoint`` lets ``resume_download_iter`` fetch the rest.
        """
        overrides: TransferConfig = transfer_config_overrides or {}
        start = partial(
            self._download_events,
            bucket=bucket,
            key=key,
            config_overrides=config_overrides,
            transfer_config_overrides=transfer_config_overrides,
            if_match=if_match,
            if_modified_since=if_modified_since,
            if_none_match=if_none_match,
            if_unmodified_since=if_unmodified_since,
            response_cache_control=response_cache_control,
            response_content_disposition=response_content_disposition,
            response_content_encoding=response_content_encoding,
            response_content_language=response_content_language,
            response_content_type=response_content_type,
            response_expires=response_expires,
            version_id=version_id,
            sse_customer_algorithm=sse_customer_algorithm,
            sse_customer_key=sse_customer_key,
            sse_customer_key_md5=sse_customer_key_md5,
            request_payer=request_payer,
            expected_bucket_owner=expected_bucket_owner,
            checksum_mode=checksum_mode,
            checkpoint=checkpoint,
        )
        return AsyncDownloadEvents(
            start,
            min(
                self.max_concurrency,
                overrides.get("max_concurrency", self.max_concurrency),
            ),
            self._budget,
        )

    async def _download_events(
        self,
        workers: _AsyncWorkers | None,
        bucket: capo_s3.types.bucket_name.BucketName,
        key: capo_s3.types.object_key.ObjectKey,
        *,
        config_overrides: Optional[AsyncS3ClientConfig] = None,
        transfer_config_overrides: Optional[TransferConfig] = None,
        if_match: Optional[capo_s3.types.if_match.IfMatch] = None,
        if_modified_since: Optional[
            capo_s3.types.if_modified_since.IfModifiedSince
        ] = None,
        if_none_match: Optional[capo_s3.types.if_none_match.IfNoneMatch] = None,
        if_unmodified_since: Optional[
            capo_s3.types.if_unmodified_since.IfUnmodifiedSince
        ] = None,
        response_cache_control: Optional[
            capo_s3.types.response_cache_control.ResponseCacheControl
        ] = None,
        response_content_disposition: Optional[
            capo_s3.types.response_content_disposition.ResponseContentDisposition
        ] = None,
        response_content_encoding: Optional[
            capo_s3.types.response_content_encoding.ResponseContentEncoding
        ] = None,
        response_content_language: Optional[
            capo_s3.types.response_content_language.ResponseContentLanguage
        ] = None,
        response_content_type: Optional[
            capo_s3.types.response_content_type.ResponseContentType
        ] = None,
        response_expires: Optional[
            capo_s3.types.response_expires.ResponseExpires
        ] = None,
        version_id: Optional[capo_s3.types.object_version_id.ObjectVersionId] = None,
        sse_customer_algorithm: Optional[
            capo_s3.types.sse_customer_algorithm.SSECustomerAlgorithm
        ] = None,
        sse_customer_key: Optional[
            capo_s3.types.sse_customer_key.SSECustomerKey
        ] = None,
        sse_customer_key_md5: Optional[
            capo_s3.types.sse_customer_key_md5.SSECustomerKeyMD5
        ] = None,
        request_payer: Optional[capo_s3.types.request_payer.RequestPayer] = None,
        expected_bucket_owner: Optional[capo_s3.types.account_id.AccountId] = None,
        checksum_mode: Optional[capo_s3.types.checksum_mode.ChecksumMode] = None,
        checkpoint: Optional[DownloadCheckpoint] = None,
    ) -> AsyncGenerator[Downloaded, None]:
        """What ``download_iter`` gives, with ``workers`` for its parts if it was entered."""
        overrides: TransferConfig = transfer_config_overrides or {}
        state: DownloadCheckpoint = {} if checkpoint is None else checkpoint
        # a resumed download keeps the settings its parts were counted in
        part_size = state.get(
            "part_size",
            overrides.get("target_part_size_bytes", self.target_part_size_bytes),
        )
        download_type = state.get(
            "download_type",
            overrides.get("multipart_download_type", self.multipart_download_type),
        )
        completed = state.get("completed_parts", [])
        state.update(
            {
                "request": {
                    "bucket": bucket,
                    "key": key,
                    "if_match": if_match,
                    "if_modified_since": _saved_time(if_modified_since),
                    "if_none_match": if_none_match,
                    "if_unmodified_since": _saved_time(if_unmodified_since),
                    "response_cache_control": response_cache_control,
                    "response_content_disposition": response_content_disposition,
                    "response_content_encoding": response_content_encoding,
                    "response_content_language": response_content_language,
                    "response_content_type": response_content_type,
                    "response_expires": _saved_time(response_expires),
                    "version_id": version_id,
                    "sse_customer_algorithm": sse_customer_algorithm,
                    "sse_customer_key_md5": sse_customer_key_md5,
                    "request_payer": request_payer,
                    "expected_bucket_owner": expected_bucket_owner,
                    "checksum_mode": checksum_mode,
                },
                "download_type": download_type,
                "part_size": part_size,
                "completed_parts": completed,
            }
        )
        transferred = state.get("transferred_bytes", 0)
        # Without workers this is one request in the caller, whose loop may use the manager
        # for something else: a slot held meanwhile could make that wait forever.
        slot = nullcontext if workers is None else self._budget.open_slot

        async def fetch(
            number: int,
        ) -> AsyncGenerator[tuple[int, bytes] | _PartEnd, None]:
            """The chunks of one part, each with its offset in the object."""
            e_tag = state.get("e_tag", if_match)
            async with slot():
                if workers is not None and workers.stopped:
                    return
                if download_type == "part":
                    response = self.client.get_object(
                        bucket=bucket,
                        key=key,
                        part_number=number,
                        if_match=e_tag,
                        config_overrides=config_overrides,
                        if_modified_since=if_modified_since,
                        if_none_match=if_none_match,
                        if_unmodified_since=if_unmodified_since,
                        response_cache_control=response_cache_control,
                        response_content_disposition=response_content_disposition,
                        response_content_encoding=response_content_encoding,
                        response_content_language=response_content_language,
                        response_content_type=response_content_type,
                        response_expires=response_expires,
                        version_id=version_id,
                        sse_customer_algorithm=sse_customer_algorithm,
                        sse_customer_key=sse_customer_key,
                        sse_customer_key_md5=sse_customer_key_md5,
                        request_payer=request_payer,
                        expected_bucket_owner=expected_bucket_owner,
                        checksum_mode=checksum_mode,
                    )
                else:
                    start = (number - 1) * part_size
                    response = self.client.get_object(
                        bucket=bucket,
                        key=key,
                        range=f"bytes={start}-{start + part_size - 1}",
                        if_match=e_tag,
                        config_overrides=config_overrides,
                        if_modified_since=if_modified_since,
                        if_none_match=if_none_match,
                        if_unmodified_since=if_unmodified_since,
                        response_cache_control=response_cache_control,
                        response_content_disposition=response_content_disposition,
                        response_content_encoding=response_content_encoding,
                        response_content_language=response_content_language,
                        response_content_type=response_content_type,
                        response_expires=response_expires,
                        version_id=version_id,
                        sse_customer_algorithm=sse_customer_algorithm,
                        sse_customer_key=sse_customer_key,
                        sse_customer_key_md5=sse_customer_key_md5,
                        request_payer=request_payer,
                        expected_bucket_owner=expected_bucket_owner,
                        checksum_mode=checksum_mode,
                    )
                async with _shielded_response(response) as out:
                    offset, expected, total = _download_bounds(
                        out.get("content_range"), out.get("content_length")
                    )
                    if "total_bytes" not in state:
                        # the first request, which runs alone and in the caller
                        state["total_bytes"] = total
                        if "parts_count" in out:
                            state["parts_count"] = out["parts_count"]
                        if "e_tag" in out:
                            state["e_tag"] = out["e_tag"]
                    elif e_tag is not None and out.get("e_tag", e_tag) != e_tag:
                        raise TransferError("S3 object changed during download")
                    length = 0
                    async for chunk in out["body"]:
                        yield offset + length, chunk
                        length += len(chunk)
                    # Never recorded, so that a resume fetches it again.
                    if length != expected:
                        raise TransferError(f"The body of part {number} ended early")
            yield _PartEnd(number, length)

        def received(item: tuple[int, bytes] | _PartEnd) -> Downloaded | None:
            nonlocal transferred
            if isinstance(item, _PartEnd):
                # The caller is done with every chunk of the part: a file has them written.
                completed.append(item.number)
                state["transferred_bytes"] = (
                    state.get("transferred_bytes", 0) + item.length
                )
                return None
            offset, chunk = item
            transferred += len(chunk)
            return Downloaded(chunk, offset, transferred, state["total_bytes"])

        if "total_bytes" not in state:
            try:
                async with aclosing(fetch(1)) as items:
                    async for item in items:
                        if (event := received(item)) is not None:
                            yield event
            except Exception as error:
                # Only opening the first range can signal an empty object.
                # Never retry a failed read, write or close as an empty GET.
                if (
                    "total_bytes" in state
                    or download_type != "range"
                    or not _is_invalid_range(error)
                ):
                    raise
                async with slot():
                    head = await self.client.head_object(
                        bucket=bucket,
                        key=key,
                        if_match=if_match,
                        config_overrides=config_overrides,
                        if_modified_since=if_modified_since,
                        if_none_match=if_none_match,
                        if_unmodified_since=if_unmodified_since,
                        response_cache_control=response_cache_control,
                        response_content_disposition=response_content_disposition,
                        response_content_encoding=response_content_encoding,
                        response_content_language=response_content_language,
                        response_content_type=response_content_type,
                        response_expires=response_expires,
                        version_id=version_id,
                        sse_customer_algorithm=sse_customer_algorithm,
                        sse_customer_key=sse_customer_key,
                        sse_customer_key_md5=sse_customer_key_md5,
                        request_payer=request_payer,
                        expected_bucket_owner=expected_bucket_owner,
                        checksum_mode=checksum_mode,
                    )
                if head.get("content_length") != 0:
                    raise
                state["total_bytes"] = 0
                if "e_tag" in head:
                    state["e_tag"] = head["e_tag"]
        numbers: Iterable[int]
        if download_type == "range":
            numbers = range(1, -(-state["total_bytes"] // part_size) + 1)
        elif "parts_count" in state:
            numbers = range(1, state["parts_count"] + 1)
        else:
            # S3 sends no count for an object uploaded in one request, and some compatible stores
            # never do: ask for one part after another until every byte is there.
            workers = None
            numbers = takewhile(lambda _: transferred < state["total_bytes"], count(1))
        done = set(completed)
        jobs = (partial(fetch, n) for n in numbers if n not in done)
        if workers is None:
            # one part at a time, in the caller, so there is nothing to enter
            workers = _AsyncWorkers(1)
        async with aclosing(workers.run(_AsAsync(jobs))) as items:
            async for item in items:
                if (event := received(item)) is not None:
                    yield event
        # The workers end early once they are stopped.
        if state.get("transferred_bytes", 0) < state["total_bytes"]:
            raise TransferError("The download was interrupted")
        # File downloads clear their checkpoint only after the atomic rename.
        if "temporary_file" not in state:
            state.clear()

    async def download(
        self,
        bucket: capo_s3.types.bucket_name.BucketName,
        key: capo_s3.types.object_key.ObjectKey,
        destination: str | os.PathLike[str],
        *,
        config_overrides: Optional[AsyncS3ClientConfig] = None,
        transfer_config_overrides: Optional[TransferConfig] = None,
        if_match: Optional[capo_s3.types.if_match.IfMatch] = None,
        if_modified_since: Optional[
            capo_s3.types.if_modified_since.IfModifiedSince
        ] = None,
        if_none_match: Optional[capo_s3.types.if_none_match.IfNoneMatch] = None,
        if_unmodified_since: Optional[
            capo_s3.types.if_unmodified_since.IfUnmodifiedSince
        ] = None,
        response_cache_control: Optional[
            capo_s3.types.response_cache_control.ResponseCacheControl
        ] = None,
        response_content_disposition: Optional[
            capo_s3.types.response_content_disposition.ResponseContentDisposition
        ] = None,
        response_content_encoding: Optional[
            capo_s3.types.response_content_encoding.ResponseContentEncoding
        ] = None,
        response_content_language: Optional[
            capo_s3.types.response_content_language.ResponseContentLanguage
        ] = None,
        response_content_type: Optional[
            capo_s3.types.response_content_type.ResponseContentType
        ] = None,
        response_expires: Optional[
            capo_s3.types.response_expires.ResponseExpires
        ] = None,
        version_id: Optional[capo_s3.types.object_version_id.ObjectVersionId] = None,
        sse_customer_algorithm: Optional[
            capo_s3.types.sse_customer_algorithm.SSECustomerAlgorithm
        ] = None,
        sse_customer_key: Optional[
            capo_s3.types.sse_customer_key.SSECustomerKey
        ] = None,
        sse_customer_key_md5: Optional[
            capo_s3.types.sse_customer_key_md5.SSECustomerKeyMD5
        ] = None,
        request_payer: Optional[capo_s3.types.request_payer.RequestPayer] = None,
        expected_bucket_owner: Optional[capo_s3.types.account_id.AccountId] = None,
        checksum_mode: Optional[capo_s3.types.checksum_mode.ChecksumMode] = None,
        checkpoint: Optional[DownloadCheckpoint] = None,
    ) -> None:
        """Replace the destination atomically and keep partial data if resumable.

        Ordinary symlinks target their referents. Explicit descriptors such as
        /dev/stdout and /dev/fd/N, and special files such as /dev/null, stream
        directly without atomic replacement or partial resume.
        Directory downloads still reject symlinks and special files.
        New regular files respect the umask. Replacements keep basic POSIX mode bits.
        """
        events = self.download_iter(
            bucket,
            key,
            config_overrides=config_overrides,
            transfer_config_overrides=transfer_config_overrides,
            if_match=if_match,
            if_modified_since=if_modified_since,
            if_none_match=if_none_match,
            if_unmodified_since=if_unmodified_since,
            response_cache_control=response_cache_control,
            response_content_disposition=response_content_disposition,
            response_content_encoding=response_content_encoding,
            response_content_language=response_content_language,
            response_content_type=response_content_type,
            response_expires=response_expires,
            version_id=version_id,
            sse_customer_algorithm=sse_customer_algorithm,
            sse_customer_key=sse_customer_key,
            sse_customer_key_md5=sse_customer_key_md5,
            request_payer=request_payer,
            expected_bucket_owner=expected_bucket_owner,
            checksum_mode=checksum_mode,
            checkpoint=checkpoint,
        )
        request: DownloadRequest = {
            "bucket": bucket,
            "key": key,
            "destination": Path(destination),
        }
        transfer = AsyncDownload(events, request, None, checkpoint=checkpoint)
        async with transfer:
            async for _ in transfer:
                pass

    def resume_download_iter(
        self,
        checkpoint: DownloadCheckpoint,
        *,
        config_overrides: Optional[AsyncS3ClientConfig] = None,
        sse_customer_key: Optional[
            capo_s3.types.sse_customer_key.SSECustomerKey
        ] = None,
    ) -> AsyncDownloadEvents:
        """The download ``checkpoint`` records, with the arguments it was started with, as
        ``download_iter`` gives it: only the parts that had not arrived, in order, or in parallel
        and in any order once entered.
        """
        request = checkpoint["request"]
        return self.download_iter(
            request["bucket"],
            request["key"],
            config_overrides=config_overrides,
            if_match=request.get("if_match"),
            if_modified_since=_restored_time(request.get("if_modified_since")),
            if_none_match=request.get("if_none_match"),
            if_unmodified_since=_restored_time(request.get("if_unmodified_since")),
            response_cache_control=request.get("response_cache_control"),
            response_content_disposition=request.get("response_content_disposition"),
            response_content_encoding=request.get("response_content_encoding"),
            response_content_language=request.get("response_content_language"),
            response_content_type=request.get("response_content_type"),
            response_expires=_restored_time(request.get("response_expires")),
            version_id=request.get("version_id"),
            sse_customer_algorithm=request.get("sse_customer_algorithm"),
            sse_customer_key_md5=request.get("sse_customer_key_md5"),
            request_payer=request.get("request_payer"),
            expected_bucket_owner=request.get("expected_bucket_owner"),
            checksum_mode=request.get("checksum_mode"),
            sse_customer_key=sse_customer_key,
            checkpoint=checkpoint,
        )

    async def resume_download(
        self,
        checkpoint: DownloadCheckpoint,
        *,
        config_overrides: Optional[AsyncS3ClientConfig] = None,
        sse_customer_key: Optional[
            capo_s3.types.sse_customer_key.SSECustomerKey
        ] = None,
    ) -> None:
        """Finish the download ``checkpoint`` records: fetch the parts it does not list, and publish the file."""
        request = checkpoint["request"]
        await self.download(
            request["bucket"],
            request["key"],
            checkpoint["destination"],
            config_overrides=config_overrides,
            if_match=request.get("if_match"),
            if_modified_since=_restored_time(request.get("if_modified_since")),
            if_none_match=request.get("if_none_match"),
            if_unmodified_since=_restored_time(request.get("if_unmodified_since")),
            response_cache_control=request.get("response_cache_control"),
            response_content_disposition=request.get("response_content_disposition"),
            response_content_encoding=request.get("response_content_encoding"),
            response_content_language=request.get("response_content_language"),
            response_content_type=request.get("response_content_type"),
            response_expires=_restored_time(request.get("response_expires")),
            version_id=request.get("version_id"),
            sse_customer_algorithm=request.get("sse_customer_algorithm"),
            sse_customer_key_md5=request.get("sse_customer_key_md5"),
            request_payer=request.get("request_payer"),
            expected_bucket_owner=request.get("expected_bucket_owner"),
            checksum_mode=request.get("checksum_mode"),
            sse_customer_key=sse_customer_key,
            checkpoint=checkpoint,
        )

    def copy_iter(
        self,
        source_bucket: capo_s3.types.bucket_name.BucketName,
        source_key: capo_s3.types.object_key.ObjectKey,
        bucket: capo_s3.types.bucket_name.BucketName,
        key: capo_s3.types.object_key.ObjectKey,
        *,
        source_version_id: Optional[
            capo_s3.types.object_version_id.ObjectVersionId
        ] = None,
        config_overrides: Optional[AsyncS3ClientConfig] = None,
        transfer_config_overrides: Optional[TransferConfig] = None,
        acl: Optional[capo_s3.types.object_canned_acl.ObjectCannedACL] = None,
        cache_control: Optional[capo_s3.types.cache_control.CacheControl] = None,
        checksum_algorithm: Optional[
            capo_s3.types.checksum_algorithm.ChecksumAlgorithm
        ] = None,
        content_disposition: Optional[
            capo_s3.types.content_disposition.ContentDisposition
        ] = None,
        content_encoding: Optional[
            capo_s3.types.content_encoding.ContentEncoding
        ] = None,
        content_language: Optional[
            capo_s3.types.content_language.ContentLanguage
        ] = None,
        content_type: Optional[capo_s3.types.content_type.ContentType] = None,
        copy_source_if_match: Optional[
            capo_s3.types.copy_source_if_match.CopySourceIfMatch
        ] = None,
        copy_source_if_modified_since: Optional[
            capo_s3.types.copy_source_if_modified_since.CopySourceIfModifiedSince
        ] = None,
        copy_source_if_none_match: Optional[
            capo_s3.types.copy_source_if_none_match.CopySourceIfNoneMatch
        ] = None,
        copy_source_if_unmodified_since: Optional[
            capo_s3.types.copy_source_if_unmodified_since.CopySourceIfUnmodifiedSince
        ] = None,
        expires: Optional[capo_s3.types.expires.Expires] = None,
        grant_full_control: Optional[
            capo_s3.types.grant_full_control.GrantFullControl
        ] = None,
        grant_read: Optional[capo_s3.types.grant_read.GrantRead] = None,
        grant_read_acp: Optional[capo_s3.types.grant_read_acp.GrantReadACP] = None,
        grant_write_acp: Optional[capo_s3.types.grant_write_acp.GrantWriteACP] = None,
        if_match: Optional[capo_s3.types.if_match.IfMatch] = None,
        if_none_match: Optional[capo_s3.types.if_none_match.IfNoneMatch] = None,
        metadata: Optional[capo_s3.types.metadata.Metadata] = None,
        metadata_directive: Optional[
            capo_s3.types.metadata_directive.MetadataDirective
        ] = None,
        tagging_directive: Optional[
            capo_s3.types.tagging_directive.TaggingDirective
        ] = None,
        server_side_encryption: Optional[
            capo_s3.types.server_side_encryption.ServerSideEncryption
        ] = None,
        storage_class: Optional[capo_s3.types.storage_class.StorageClass] = None,
        website_redirect_location: Optional[
            capo_s3.types.website_redirect_location.WebsiteRedirectLocation
        ] = None,
        sse_customer_algorithm: Optional[
            capo_s3.types.sse_customer_algorithm.SSECustomerAlgorithm
        ] = None,
        sse_customer_key: Optional[
            capo_s3.types.sse_customer_key.SSECustomerKey
        ] = None,
        sse_customer_key_md5: Optional[
            capo_s3.types.sse_customer_key_md5.SSECustomerKeyMD5
        ] = None,
        ssekms_key_id: Optional[capo_s3.types.ssekms_key_id.SSEKMSKeyId] = None,
        ssekms_encryption_context: Optional[
            capo_s3.types.ssekms_encryption_context.SSEKMSEncryptionContext
        ] = None,
        bucket_key_enabled: Optional[
            capo_s3.types.bucket_key_enabled.BucketKeyEnabled
        ] = None,
        copy_source_sse_customer_algorithm: Optional[
            capo_s3.types.copy_source_sse_customer_algorithm.CopySourceSSECustomerAlgorithm
        ] = None,
        copy_source_sse_customer_key: Optional[
            capo_s3.types.copy_source_sse_customer_key.CopySourceSSECustomerKey
        ] = None,
        copy_source_sse_customer_key_md5: Optional[
            capo_s3.types.copy_source_sse_customer_key_md5.CopySourceSSECustomerKeyMD5
        ] = None,
        request_payer: Optional[capo_s3.types.request_payer.RequestPayer] = None,
        tagging: Optional[capo_s3.types.tagging_header.TaggingHeader] = None,
        object_lock_mode: Optional[
            capo_s3.types.object_lock_mode.ObjectLockMode
        ] = None,
        object_lock_retain_until_date: Optional[
            capo_s3.types.object_lock_retain_until_date.ObjectLockRetainUntilDate
        ] = None,
        object_lock_legal_hold_status: Optional[
            capo_s3.types.object_lock_legal_hold_status.ObjectLockLegalHoldStatus
        ] = None,
        object_lock_event_hold: Optional[
            capo_s3.types.object_lock_event_hold.ObjectLockEventHold
        ] = None,
        object_lock_event_hold_duration_days: Optional[
            capo_s3.types.object_lock_event_hold_duration_days.ObjectLockEventHoldDurationDays
        ] = None,
        object_lock_event_hold_duration_years: Optional[
            capo_s3.types.object_lock_event_hold_duration_years.ObjectLockEventHoldDurationYears
        ] = None,
        expected_bucket_owner: Optional[capo_s3.types.account_id.AccountId] = None,
        expected_source_bucket_owner: Optional[
            capo_s3.types.account_id.AccountId
        ] = None,
    ) -> AsyncCopy:
        """Copy an object within S3, in parts when it is large.

        Metadata and tags are copied by default. Use the corresponding ``REPLACE``
        directive to override them. Multipart copies require permission to read
        source tags unless replaced. Annotations are not copied in multipart mode.
        """
        overrides: TransferConfig = transfer_config_overrides or {}
        return AsyncCopy(
            self.client,
            source_bucket=source_bucket,
            source_key=source_key,
            bucket=bucket,
            key=key,
            part_size=overrides.get(
                "target_part_size_bytes", self.target_part_size_bytes
            ),
            multipart_threshold=overrides.get(
                "multipart_upload_threshold_bytes",
                self.multipart_upload_threshold_bytes,
            ),
            source_version_id=source_version_id,
            config_overrides=config_overrides,
            acl=acl,
            cache_control=cache_control,
            checksum_algorithm=checksum_algorithm,
            content_disposition=content_disposition,
            content_encoding=content_encoding,
            content_language=content_language,
            content_type=content_type,
            copy_source_if_match=copy_source_if_match,
            copy_source_if_modified_since=copy_source_if_modified_since,
            copy_source_if_none_match=copy_source_if_none_match,
            copy_source_if_unmodified_since=copy_source_if_unmodified_since,
            expires=expires,
            grant_full_control=grant_full_control,
            grant_read=grant_read,
            grant_read_acp=grant_read_acp,
            grant_write_acp=grant_write_acp,
            if_match=if_match,
            if_none_match=if_none_match,
            metadata=metadata,
            metadata_directive=metadata_directive,
            tagging_directive=tagging_directive,
            server_side_encryption=server_side_encryption,
            storage_class=storage_class,
            website_redirect_location=website_redirect_location,
            sse_customer_algorithm=sse_customer_algorithm,
            sse_customer_key=sse_customer_key,
            sse_customer_key_md5=sse_customer_key_md5,
            ssekms_key_id=ssekms_key_id,
            ssekms_encryption_context=ssekms_encryption_context,
            bucket_key_enabled=bucket_key_enabled,
            copy_source_sse_customer_algorithm=copy_source_sse_customer_algorithm,
            copy_source_sse_customer_key=copy_source_sse_customer_key,
            copy_source_sse_customer_key_md5=copy_source_sse_customer_key_md5,
            request_payer=request_payer,
            tagging=tagging,
            object_lock_mode=object_lock_mode,
            object_lock_retain_until_date=object_lock_retain_until_date,
            object_lock_legal_hold_status=object_lock_legal_hold_status,
            object_lock_event_hold=object_lock_event_hold,
            object_lock_event_hold_duration_days=object_lock_event_hold_duration_days,
            object_lock_event_hold_duration_years=object_lock_event_hold_duration_years,
            expected_bucket_owner=expected_bucket_owner,
            expected_source_bucket_owner=expected_source_bucket_owner,
            budget=self._budget,
            concurrency=min(
                self.max_concurrency,
                overrides.get("max_concurrency", self.max_concurrency),
            ),
        )

    async def copy(
        self,
        source_bucket: capo_s3.types.bucket_name.BucketName,
        source_key: capo_s3.types.object_key.ObjectKey,
        bucket: capo_s3.types.bucket_name.BucketName,
        key: capo_s3.types.object_key.ObjectKey,
        *,
        source_version_id: Optional[
            capo_s3.types.object_version_id.ObjectVersionId
        ] = None,
        config_overrides: Optional[AsyncS3ClientConfig] = None,
        transfer_config_overrides: Optional[TransferConfig] = None,
        acl: Optional[capo_s3.types.object_canned_acl.ObjectCannedACL] = None,
        cache_control: Optional[capo_s3.types.cache_control.CacheControl] = None,
        checksum_algorithm: Optional[
            capo_s3.types.checksum_algorithm.ChecksumAlgorithm
        ] = None,
        content_disposition: Optional[
            capo_s3.types.content_disposition.ContentDisposition
        ] = None,
        content_encoding: Optional[
            capo_s3.types.content_encoding.ContentEncoding
        ] = None,
        content_language: Optional[
            capo_s3.types.content_language.ContentLanguage
        ] = None,
        content_type: Optional[capo_s3.types.content_type.ContentType] = None,
        copy_source_if_match: Optional[
            capo_s3.types.copy_source_if_match.CopySourceIfMatch
        ] = None,
        copy_source_if_modified_since: Optional[
            capo_s3.types.copy_source_if_modified_since.CopySourceIfModifiedSince
        ] = None,
        copy_source_if_none_match: Optional[
            capo_s3.types.copy_source_if_none_match.CopySourceIfNoneMatch
        ] = None,
        copy_source_if_unmodified_since: Optional[
            capo_s3.types.copy_source_if_unmodified_since.CopySourceIfUnmodifiedSince
        ] = None,
        expires: Optional[capo_s3.types.expires.Expires] = None,
        grant_full_control: Optional[
            capo_s3.types.grant_full_control.GrantFullControl
        ] = None,
        grant_read: Optional[capo_s3.types.grant_read.GrantRead] = None,
        grant_read_acp: Optional[capo_s3.types.grant_read_acp.GrantReadACP] = None,
        grant_write_acp: Optional[capo_s3.types.grant_write_acp.GrantWriteACP] = None,
        if_match: Optional[capo_s3.types.if_match.IfMatch] = None,
        if_none_match: Optional[capo_s3.types.if_none_match.IfNoneMatch] = None,
        metadata: Optional[capo_s3.types.metadata.Metadata] = None,
        metadata_directive: Optional[
            capo_s3.types.metadata_directive.MetadataDirective
        ] = None,
        tagging_directive: Optional[
            capo_s3.types.tagging_directive.TaggingDirective
        ] = None,
        server_side_encryption: Optional[
            capo_s3.types.server_side_encryption.ServerSideEncryption
        ] = None,
        storage_class: Optional[capo_s3.types.storage_class.StorageClass] = None,
        website_redirect_location: Optional[
            capo_s3.types.website_redirect_location.WebsiteRedirectLocation
        ] = None,
        sse_customer_algorithm: Optional[
            capo_s3.types.sse_customer_algorithm.SSECustomerAlgorithm
        ] = None,
        sse_customer_key: Optional[
            capo_s3.types.sse_customer_key.SSECustomerKey
        ] = None,
        sse_customer_key_md5: Optional[
            capo_s3.types.sse_customer_key_md5.SSECustomerKeyMD5
        ] = None,
        ssekms_key_id: Optional[capo_s3.types.ssekms_key_id.SSEKMSKeyId] = None,
        ssekms_encryption_context: Optional[
            capo_s3.types.ssekms_encryption_context.SSEKMSEncryptionContext
        ] = None,
        bucket_key_enabled: Optional[
            capo_s3.types.bucket_key_enabled.BucketKeyEnabled
        ] = None,
        copy_source_sse_customer_algorithm: Optional[
            capo_s3.types.copy_source_sse_customer_algorithm.CopySourceSSECustomerAlgorithm
        ] = None,
        copy_source_sse_customer_key: Optional[
            capo_s3.types.copy_source_sse_customer_key.CopySourceSSECustomerKey
        ] = None,
        copy_source_sse_customer_key_md5: Optional[
            capo_s3.types.copy_source_sse_customer_key_md5.CopySourceSSECustomerKeyMD5
        ] = None,
        request_payer: Optional[capo_s3.types.request_payer.RequestPayer] = None,
        tagging: Optional[capo_s3.types.tagging_header.TaggingHeader] = None,
        object_lock_mode: Optional[
            capo_s3.types.object_lock_mode.ObjectLockMode
        ] = None,
        object_lock_retain_until_date: Optional[
            capo_s3.types.object_lock_retain_until_date.ObjectLockRetainUntilDate
        ] = None,
        object_lock_legal_hold_status: Optional[
            capo_s3.types.object_lock_legal_hold_status.ObjectLockLegalHoldStatus
        ] = None,
        object_lock_event_hold: Optional[
            capo_s3.types.object_lock_event_hold.ObjectLockEventHold
        ] = None,
        object_lock_event_hold_duration_days: Optional[
            capo_s3.types.object_lock_event_hold_duration_days.ObjectLockEventHoldDurationDays
        ] = None,
        object_lock_event_hold_duration_years: Optional[
            capo_s3.types.object_lock_event_hold_duration_years.ObjectLockEventHoldDurationYears
        ] = None,
        expected_bucket_owner: Optional[capo_s3.types.account_id.AccountId] = None,
        expected_source_bucket_owner: Optional[
            capo_s3.types.account_id.AccountId
        ] = None,
    ) -> (
        capo_s3.types.copy_object_output.CopyObjectOutput
        | capo_s3.types.complete_multipart_upload_output.CompleteMultipartUploadOutput
    ):
        """Copy an object within S3, in parts when it is large.

        Metadata and tags are copied by default. Use the corresponding ``REPLACE``
        directive to override them. Multipart copies require permission to read
        source tags unless replaced. Annotations are not copied in multipart mode.
        """
        async with self.copy_iter(
            source_bucket,
            source_key,
            bucket,
            key,
            source_version_id=source_version_id,
            config_overrides=config_overrides,
            transfer_config_overrides=transfer_config_overrides,
            acl=acl,
            cache_control=cache_control,
            checksum_algorithm=checksum_algorithm,
            content_disposition=content_disposition,
            content_encoding=content_encoding,
            content_language=content_language,
            content_type=content_type,
            copy_source_if_match=copy_source_if_match,
            copy_source_if_modified_since=copy_source_if_modified_since,
            copy_source_if_none_match=copy_source_if_none_match,
            copy_source_if_unmodified_since=copy_source_if_unmodified_since,
            expires=expires,
            grant_full_control=grant_full_control,
            grant_read=grant_read,
            grant_read_acp=grant_read_acp,
            grant_write_acp=grant_write_acp,
            if_match=if_match,
            if_none_match=if_none_match,
            metadata=metadata,
            metadata_directive=metadata_directive,
            tagging_directive=tagging_directive,
            server_side_encryption=server_side_encryption,
            storage_class=storage_class,
            website_redirect_location=website_redirect_location,
            sse_customer_algorithm=sse_customer_algorithm,
            sse_customer_key=sse_customer_key,
            sse_customer_key_md5=sse_customer_key_md5,
            ssekms_key_id=ssekms_key_id,
            ssekms_encryption_context=ssekms_encryption_context,
            bucket_key_enabled=bucket_key_enabled,
            copy_source_sse_customer_algorithm=copy_source_sse_customer_algorithm,
            copy_source_sse_customer_key=copy_source_sse_customer_key,
            copy_source_sse_customer_key_md5=copy_source_sse_customer_key_md5,
            request_payer=request_payer,
            tagging=tagging,
            object_lock_mode=object_lock_mode,
            object_lock_retain_until_date=object_lock_retain_until_date,
            object_lock_legal_hold_status=object_lock_legal_hold_status,
            object_lock_event_hold=object_lock_event_hold,
            object_lock_event_hold_duration_days=object_lock_event_hold_duration_days,
            object_lock_event_hold_duration_years=object_lock_event_hold_duration_years,
            expected_bucket_owner=expected_bucket_owner,
            expected_source_bucket_owner=expected_source_bucket_owner,
        ) as copy:
            async for _ in copy:
                pass
        assert copy.output is not None
        return copy.output

    async def upload_directory_iter(
        self,
        source: str | os.PathLike[str],
        bucket: capo_s3.types.bucket_name.BucketName,
        *,
        prefix: str = "",
        delimiter: str = "/",
        follow_symbolic_links: bool = False,
        max_depth: Optional[int] = None,
        transform: Optional[Callable[[UploadRequest], UploadRequest]] = None,
        config_overrides: Optional[AsyncS3ClientConfig] = None,
        transfer_config_overrides: Optional[TransferConfig] = None,
    ) -> AsyncIterator[AsyncUpload]:
        """An upload for each file under ``source``, to run as one from ``upload_iter``.

        A file's key is its path below ``source``, its parts joined by ``delimiter``, after
        ``prefix`` and a ``delimiter``. Symbolic links are skipped unless
        ``follow_symbolic_links``; ``max_depth`` 1 takes only the files directly in ``source``.
        ``transform`` changes the arguments of one.
        """
        root = Path(source)
        if prefix and not prefix.endswith(delimiter):
            prefix += delimiter
        async with _async_closing(
            _async_files(anyio.Path(source), follow_symbolic_links, max_depth)
        ) as paths:
            async for path in paths:
                key = prefix + delimiter.join(path.relative_to(root).parts)
                request: UploadRequest = {"source": path, "bucket": bucket, "key": key}
                if transform is not None:
                    request = transform(request)
                yield self.upload_iter(
                    **request,
                    config_overrides=config_overrides,
                    transfer_config_overrides=transfer_config_overrides,
                )

    async def upload_directory(
        self,
        source: str | os.PathLike[str],
        bucket: capo_s3.types.bucket_name.BucketName,
        *,
        prefix: str = "",
        delimiter: str = "/",
        follow_symbolic_links: bool = False,
        max_depth: Optional[int] = None,
        transform: Optional[Callable[[UploadRequest], UploadRequest]] = None,
        config_overrides: Optional[AsyncS3ClientConfig] = None,
        transfer_config_overrides: Optional[TransferConfig] = None,
    ) -> list[FileUploadFailed]:
        """Upload every file under ``source`` to ``bucket``.

        A file's key is its path below ``source``, its parts joined by ``delimiter``, after
        ``prefix`` and a ``delimiter``. Symbolic links are skipped unless
        ``follow_symbolic_links``; ``max_depth`` 1 takes only the files directly in ``source``.
        ``transform`` changes the arguments of one.

        Of the files that end up with the same bucket and key, only the first is uploaded: the others fail.

        Carries on past one that fails, as Java does, and returns those, in the order they failed.
        """
        failed: list[FileUploadFailed] = []
        # Only a transform, or a delimiter that a file name can hold, gives two files one key.
        sources: dict[tuple[str, str], Path] | None = (
            None if transform is None and delimiter in ("/", os.sep) else {}
        )

        async def run(upload: AsyncUpload) -> AsyncIterator[FileUploadFailed]:
            try:
                async with upload:
                    async for _ in upload:
                        pass
            except Exception as error:
                yield FileUploadFailed(upload.request, error)

        async def jobs() -> AsyncGenerator[
            Callable[[], AsyncIterator[FileUploadFailed]], None
        ]:
            async with _async_closing(
                self.upload_directory_iter(
                    source,
                    bucket,
                    prefix=prefix,
                    delimiter=delimiter,
                    follow_symbolic_links=follow_symbolic_links,
                    max_depth=max_depth,
                    transform=transform,
                    config_overrides=config_overrides,
                    transfer_config_overrides=transfer_config_overrides,
                )
            ) as uploads:
                async for upload in uploads:
                    try:
                        if sources is not None:
                            request = upload.request
                            path = request["source"]
                            earlier = sources.setdefault(
                                (request["bucket"], request["key"]), path
                            )
                            if earlier is not path:
                                raise TransferError(
                                    f"{path} has the key of {earlier}: {request['key']}"
                                )
                    except Exception as error:
                        failed.append(FileUploadFailed(upload.request, error))
                    else:
                        yield partial(run, upload)

        async with (
            aclosing(jobs()) as uploads,
            _AsyncWorkers(self._budget.limit) as workers,
        ):
            async for failure in workers.run(uploads):
                failed.append(failure)
        return failed

    async def download_directory_iter(
        self,
        bucket: capo_s3.types.bucket_name.BucketName,
        destination: str | os.PathLike[str],
        *,
        prefix: str = "",
        delimiter: str = "/",
        filter: Optional[Callable[[capo_s3.types.object.Object], bool]] = None,
        transform: Optional[Callable[[DownloadRequest], DownloadRequest]] = None,
        config_overrides: Optional[AsyncS3ClientConfig] = None,
        transfer_config_overrides: Optional[TransferConfig] = None,
    ) -> AsyncIterator[AsyncDownload]:
        """A download for each object of ``bucket`` under ``prefix``, into ``destination``.

        An object's path is its key after ``prefix``, split at ``delimiter``. A key ending in
        ``delimiter`` marks a folder and is skipped, and a path outside ``destination`` fails.
        ``filter`` picks the objects, ``transform`` changes the arguments of one.

        Each fetches one part at a time, in order, unless ``transfer_config_overrides`` sets
        ``max_concurrency``. Above 1 its events come in any order, and the loop over them must not
        use the same client: it could wait forever.
        """
        # So that the loop over a download may call the manager: parallel parts could hold every slot.
        transfer_config_overrides = {
            "max_concurrency": 1,
            **(transfer_config_overrides or {}),
        }
        root = Path(os.path.abspath(destination))
        async with _async_closing(
            self.client.iter_list_objects_v2(
                bucket=bucket, prefix=prefix or None, config_overrides=config_overrides
            )
        ) as pages:
            async for page in pages:
                for listed in page.get("contents", []):
                    assert "key" in listed
                    key = listed["key"]
                    if key.endswith(delimiter) or (
                        filter is not None and not filter(listed)
                    ):
                        continue
                    relative = key.removeprefix(prefix).removeprefix(delimiter)
                    path = root.joinpath(*relative.split(delimiter))
                    request: DownloadRequest = {
                        "bucket": bucket,
                        "key": key,
                        "destination": path,
                    }
                    if transform is not None:
                        request = transform(request)
                    # nothing is requested before the download is entered
                    yield AsyncDownload(
                        self.download_iter(
                            request["bucket"],
                            request["key"],
                            config_overrides=config_overrides,
                            transfer_config_overrides=transfer_config_overrides,
                            if_match=request.get("if_match"),
                            if_modified_since=request.get("if_modified_since"),
                            if_none_match=request.get("if_none_match"),
                            if_unmodified_since=request.get("if_unmodified_since"),
                            response_cache_control=request.get(
                                "response_cache_control"
                            ),
                            response_content_disposition=request.get(
                                "response_content_disposition"
                            ),
                            response_content_encoding=request.get(
                                "response_content_encoding"
                            ),
                            response_content_language=request.get(
                                "response_content_language"
                            ),
                            response_content_type=request.get("response_content_type"),
                            response_expires=request.get("response_expires"),
                            version_id=request.get("version_id"),
                            sse_customer_algorithm=request.get(
                                "sse_customer_algorithm"
                            ),
                            sse_customer_key=request.get("sse_customer_key"),
                            sse_customer_key_md5=request.get("sse_customer_key_md5"),
                            request_payer=request.get("request_payer"),
                            expected_bucket_owner=request.get("expected_bucket_owner"),
                            checksum_mode=request.get("checksum_mode"),
                        ),
                        request,
                        root,
                    )

    async def download_directory(
        self,
        bucket: capo_s3.types.bucket_name.BucketName,
        destination: str | os.PathLike[str],
        *,
        prefix: str = "",
        delimiter: str = "/",
        filter: Optional[Callable[[capo_s3.types.object.Object], bool]] = None,
        transform: Optional[Callable[[DownloadRequest], DownloadRequest]] = None,
        config_overrides: Optional[AsyncS3ClientConfig] = None,
        transfer_config_overrides: Optional[TransferConfig] = None,
    ) -> list[FileDownloadFailed]:
        """Download every object of ``bucket`` under ``prefix`` into ``destination``.

        An object's path is its key after ``prefix``, split at ``delimiter``. A key ending in
        ``delimiter`` marks a folder and is skipped, and a path outside ``destination`` fails.
        ``filter`` picks the objects, ``transform`` changes the arguments of one.

        Of the objects that end up at the same path, the last to finish wins.

        Carries on past one that fails, as Java does, and returns those, in the order they failed.
        """
        failed: list[FileDownloadFailed] = []
        transfer_config_overrides = {
            "max_concurrency": self.max_concurrency,
            **(transfer_config_overrides or {}),
        }

        async def run(download: AsyncDownload) -> AsyncIterator[FileDownloadFailed]:
            try:
                async with download:
                    async for _ in download:
                        pass
            except Exception as error:
                yield FileDownloadFailed(download.request, error)

        async def jobs() -> AsyncGenerator[
            Callable[[], AsyncIterator[FileDownloadFailed]], None
        ]:
            async with _async_closing(
                self.download_directory_iter(
                    bucket,
                    destination,
                    prefix=prefix,
                    delimiter=delimiter,
                    filter=filter,
                    transform=transform,
                    config_overrides=config_overrides,
                    transfer_config_overrides=transfer_config_overrides,
                )
            ) as downloads:
                async for download in downloads:
                    yield partial(run, download)

        async with (
            aclosing(jobs()) as downloads,
            _AsyncWorkers(self._budget.limit) as workers,
        ):
            async for failure in workers.run(downloads):
                failed.append(failure)
        return failed
