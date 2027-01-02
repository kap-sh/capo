"""What the sync and the async transfer manager share. Generated from Smithy shape ``com.amazonaws.s3#AmazonS3``."""

from __future__ import annotations

import datetime
import os
import re
import secrets
import stat as stat_mode
from dataclasses import dataclass, field
from pathlib import Path
from typing import TYPE_CHECKING, Literal, Optional, TypeVar
from urllib.parse import quote

from typing_extensions import Required, TypedDict

from capo_s3.errors import TransferError

if TYPE_CHECKING:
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

    Treat it as opaque: save it and pass it back to ``resume_upload``. Only
    ``request`` and ``upload_id`` are meant to be read. The other fields can change
    in any release.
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

    Treat it as opaque: save it and pass it back to ``resume_download``. Only
    ``request``, ``destination`` and ``temporary_file`` are meant to be read. The
    other fields can change in any release.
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


_MIN_PART_SIZE = 5 * 1024**2
_MAX_PART_SIZE = 5 * 1024**3
_MAX_PUT_OBJECT_BYTES = 5 * 1024**3


def _multipart_size(total: int, target: int) -> int:
    size = max(_MIN_PART_SIZE, target, -(-total // _MAX_PARTS))
    if size > _MAX_PART_SIZE:
        raise TransferError("Object exceeds the S3 multipart upload size limit")
    return size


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
