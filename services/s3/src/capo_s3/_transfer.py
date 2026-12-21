"""Multipart upload, download and copy. Generated from Smithy shape ``com.amazonaws.s3#AmazonS3``."""

from __future__ import annotations

import datetime
import os
import re
import secrets
import stat as stat_mode
import sys
import traceback
from binascii import crc32
from collections.abc import AsyncIterator, Callable, Iterator
from contextlib import AbstractAsyncContextManager, asynccontextmanager
from dataclasses import dataclass, field
from pathlib import Path
from typing import TYPE_CHECKING, BinaryIO, Literal, Optional, TypeVar
from urllib.parse import quote, urlencode

import anyio
from typing_extensions import Required, TypedDict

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
    """Settings that replace the manager's for one call, as ``transfer_config_overrides``: each key means what the transfer manager's argument of the same name does."""

    target_part_size_bytes: int
    multipart_upload_threshold_bytes: int
    multipart_download_type: Literal["part", "range"]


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
    bills for, the parts until ``resume_upload`` completes it or ``abort_upload``
    gives it up. A bucket lifecycle rule that aborts incomplete multipart uploads
    catches the ones a crash leaves behind. The SSE-C key is not kept, so pass it
    to the resume again. It holds plain values, so it can be saved as JSON.
    Completing the upload empties it.
    """

    request: UploadCheckpointRequest
    multipart_threshold: int
    upload_id: str
    part_size: int
    # the source as its parts were read; a change starts the upload over
    source_size: int
    # Readable in older JSON checkpoints. Neither value identifies content
    # across chmod or a filesystem remount.
    source_changed_ns: int
    source_device: int
    source_inode: int
    source_modified_ns: int
    # the parts S3 has, in no particular order
    parts: list[capo_s3.types.completed_part.CompletedPart]


class DownloadCheckpoint(TypedDict, total=False, closed=True):
    """Where a download stands, for ``resume_download`` to pick it up.

    Pass an empty one to ``download``: it records the download's arguments and
    file, then its parts as they arrive. File downloads keep a temporary
    sibling of the destination while there are completed parts to reuse.
    Resume verifies the saved prefix if the file grew after the last save.
    An iterator checkpoint has no file and resumes with ``resume_download_iter``.
    If S3 rejects the saved ETag, call ``manager.abort_download(checkpoint)``
    before starting over. Await that call on the async manager. Both managers
    accept the same JSON checkpoint. Supply any SSE-C key again on resume.
    Completing the download empties it.
    """

    request: DownloadCheckpointRequest
    destination: str  # set by download, not by download_iter
    temporary_file: str
    file_device: int
    file_inode: int
    file_size: int
    file_modified_ns: int
    file_mode: int  # final mode, while the temporary stays private
    prefix_crc32: int  # completed bytes only, independent of any uncommitted tail
    e_tag: str
    total_bytes: int
    download_type: Literal["part", "range"]
    part_size: int
    # part numbers, or in range mode the byte ranges of part_size, counted from 1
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


class CopyRequest(TypedDict, total=False, closed=True):
    """The arguments of one copy: those of ``copy``."""

    source_bucket: Required[capo_s3.types.bucket_name.BucketName]
    source_key: Required[capo_s3.types.object_key.ObjectKey]
    bucket: Required[capo_s3.types.bucket_name.BucketName]
    key: Required[capo_s3.types.object_key.ObjectKey]
    source_version_id: Optional[capo_s3.types.object_version_id.ObjectVersionId]
    acl: Optional[capo_s3.types.object_canned_acl.ObjectCannedACL]
    cache_control: Optional[capo_s3.types.cache_control.CacheControl]
    checksum_algorithm: Optional[capo_s3.types.checksum_algorithm.ChecksumAlgorithm]
    content_disposition: Optional[capo_s3.types.content_disposition.ContentDisposition]
    content_encoding: Optional[capo_s3.types.content_encoding.ContentEncoding]
    content_language: Optional[capo_s3.types.content_language.ContentLanguage]
    content_type: Optional[capo_s3.types.content_type.ContentType]
    copy_source_if_match: Optional[capo_s3.types.copy_source_if_match.CopySourceIfMatch]
    copy_source_if_modified_since: Optional[
        capo_s3.types.copy_source_if_modified_since.CopySourceIfModifiedSince
    ]
    copy_source_if_none_match: Optional[
        capo_s3.types.copy_source_if_none_match.CopySourceIfNoneMatch
    ]
    copy_source_if_unmodified_since: Optional[
        capo_s3.types.copy_source_if_unmodified_since.CopySourceIfUnmodifiedSince
    ]
    expires: Optional[capo_s3.types.expires.Expires]
    grant_full_control: Optional[capo_s3.types.grant_full_control.GrantFullControl]
    grant_read: Optional[capo_s3.types.grant_read.GrantRead]
    grant_read_acp: Optional[capo_s3.types.grant_read_acp.GrantReadACP]
    grant_write_acp: Optional[capo_s3.types.grant_write_acp.GrantWriteACP]
    if_match: Optional[capo_s3.types.if_match.IfMatch]
    if_none_match: Optional[capo_s3.types.if_none_match.IfNoneMatch]
    metadata: Optional[capo_s3.types.metadata.Metadata]
    metadata_directive: Optional[capo_s3.types.metadata_directive.MetadataDirective]
    tagging_directive: Optional[capo_s3.types.tagging_directive.TaggingDirective]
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
    copy_source_sse_customer_algorithm: Optional[
        capo_s3.types.copy_source_sse_customer_algorithm.CopySourceSSECustomerAlgorithm
    ]
    copy_source_sse_customer_key: Optional[
        capo_s3.types.copy_source_sse_customer_key.CopySourceSSECustomerKey
    ]
    copy_source_sse_customer_key_md5: Optional[
        capo_s3.types.copy_source_sse_customer_key_md5.CopySourceSSECustomerKeyMD5
    ]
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
    expected_source_bucket_owner: Optional[capo_s3.types.account_id.AccountId]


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


@dataclass(frozen=True, slots=True)
class ObjectCopyFailed:
    """An object that was not copied."""

    request: CopyRequest = field(repr=False)  # may contain SSE-C keys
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
                async for path in _async_files(
                    child,
                    follow_symbolic_links,
                    None if max_depth is None else max_depth - 1,
                ):
                    yield path
        elif await child.is_file():
            yield Path(child)


_MIN_PART_SIZE = 5 * 1024**2
_MAX_PART_SIZE = 5 * 1024**3
_MAX_PUT_OBJECT_BYTES = 5 * 1024**3


class SourceFileChangedError(OSError):
    """The source file changed between starting and finishing an upload."""


def _validate_sizes(target: int, threshold: int) -> None:
    if not 0 < target <= _MAX_PART_SIZE:
        raise ValueError("target_part_size_bytes must be positive and at most 5 GiB")
    if threshold < 0:
        raise ValueError("multipart_upload_threshold_bytes cannot be negative")


def _multipart_size(total: int, target: int) -> int:
    size = max(_MIN_PART_SIZE, target, -(-total // _MAX_PARTS))
    if size > _MAX_PART_SIZE:
        raise ValueError("Object exceeds the S3 multipart upload size limit")
    return size


def _is_invalid_range(error: Exception) -> bool:
    response = getattr(error, "response", None)
    status = getattr(response, "status", None)
    if status is None:
        status = getattr(response, "status_code", None)
    return getattr(error, "code", None) == "InvalidRange" or status == 416


def _download_bounds(
    content_range: str | None,
    content_length: int | None,
    *,
    number: int,
    transferred: int,
    total: int | None,
    range_size: int | None,
) -> tuple[int, int, int]:
    """Check the response before yielding bytes. The returned end is exclusive."""
    if content_range is not None:
        bounds, raw_total = content_range.removeprefix("bytes ").split("/")
        first, last = bounds.split("-")
        offset, end, reported = int(first), int(last) + 1, int(raw_total)
    elif number == 1 and content_length is not None:
        offset = 0
        end = reported = content_length
    else:
        raise OSError("S3 response is missing its content range")
    if (
        offset != transferred
        or end > reported
        or (end <= offset and (reported != 0 or end != 0))
        or (total is not None and reported != total)
        or (content_length is not None and content_length != end - offset)
        or (range_size is not None and end != min(offset + range_size, reported))
    ):
        raise OSError("Inconsistent S3 content range or length")
    return offset, end, reported


def _release_frames(error: Exception) -> None:
    # Earlier Python versions can finalize a suspended generator or coroutine
    # if its frame appears in a shared exception's traceback.
    if sys.version_info < (3, 13):
        return
    # Keep the original exception and traceback locations for diagnosis, but
    # release completed frames holding request bodies, buffers or responses.
    pending: list[BaseException] = [error]
    seen: set[int] = set()
    while pending:
        current = pending.pop()
        if id(current) in seen:
            continue
        seen.add(id(current))
        if current.__traceback__ is not None:
            traceback.clear_frames(current.__traceback__)
        if current.__cause__ is not None:
            pending.append(current.__cause__)
        if current.__context__ is not None:
            pending.append(current.__context__)


def _directory_parent(root: Path, destination: Path) -> tuple[Path, int | None]:
    """Validate the transformed path and pin its parent on platforms with openat."""
    try:
        relative = destination.relative_to(root)
    except ValueError:
        raise ValueError(f"{destination} is outside {root}") from None
    if not relative.parts or ".." in relative.parts:
        raise ValueError(f"{destination} is outside {root}")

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
            raise ValueError(f"Unsafe download directory: {parent}")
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


def _abort_download(state: DownloadCheckpoint) -> None:
    if "temporary_file" in state:
        candidate = _partial_path(state)
        try:
            info = candidate.lstat()
        except FileNotFoundError:
            pass
        else:
            if (
                not stat_mode.S_ISREG(info.st_mode)
                or info.st_nlink != 1
                or info.st_dev != state.get("file_device")
                or info.st_ino != state.get("file_inode")
            ):
                raise ValueError("Refusing to delete a different partial file")
            candidate.unlink(missing_ok=True)
    state.clear()


def _prefix_crc32(fd: int, length: int) -> int:
    """Read only the confirmed prefix, in bounded chunks on a worker thread."""
    os.lseek(fd, 0, os.SEEK_SET)
    result = 0
    while length:
        chunk = os.read(fd, min(length, 1024 * 1024))
        if not chunk:
            raise OSError("Short read while verifying a partial download")
        result = crc32(chunk, result)
        length -= len(chunk)
    return result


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
                file_device=info.st_dev,
                file_inode=info.st_ino,
                file_size=info.st_size,
                file_modified_ns=info.st_mtime_ns,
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
            raise OSError("Temporary file changed while resuming")
        self.temporary = candidate
        confirmed = state.get("transferred_bytes", 0)
        if confirmed < 0 or confirmed > state.get("total_bytes", opened.st_size):
            raise ValueError("Invalid completed byte count in checkpoint")
        same_device = opened.st_dev == state.get("file_device")
        unchanged = (
            same_device
            and opened.st_size == state.get("file_size")
            and opened.st_mtime_ns == state.get("file_modified_ns")
        )
        valid = opened.st_size >= confirmed
        if valid and "prefix_crc32" not in state:
            # Older checkpoints can only establish a baseline on an exact match.
            valid = unchanged
            if valid:
                state["prefix_crc32"] = _prefix_crc32(self.fd, confirmed)
        elif valid and not unchanged:
            # A periodic JSON save may lag the disk. Only completed bytes
            # count. A longer file alone cannot prove those bytes are intact.
            valid = _prefix_crc32(self.fd, confirmed) == state["prefix_crc32"]
        if not same_device and (not valid or not confirmed):
            # A changed device number alone is inconclusive after a remount.
            # Do not truncate a file whose prior contents we could not verify.
            fd, self.fd = self.fd, None
            os.close(fd)
            return False
        if self.final_mode is None:
            self.final_mode = state.get("file_mode", 0o600) & 0o777
        keep = confirmed if valid else 0
        if opened.st_size != keep:
            os.ftruncate(self.fd, keep)
        return valid

    def _open_sink(self, info: os.stat_result, descriptor: int | None = None) -> None:
        """Only explicit descriptors and special files may bypass staging."""
        if self.root is not None:
            raise ValueError(f"Expected a regular destination: {self.destination}")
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
            raise OSError("Destination changed during open")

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
                state["prefix_crc32"] = 0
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
                raise OSError("Short write to download file")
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
                    raise OSError("Download file changed before commit")
                if self.root is not None:
                    parent = self.destination.parent
                    if parent.resolve() != parent or (
                        self.parent_fd is not None
                        and not os.path.samestat(
                            parent.stat(), os.fstat(self.parent_fd)
                        )
                    ):
                        raise OSError("Download directory changed during transfer")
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
                        self.checkpoint.pop("file_device", None)
                        self.checkpoint.pop("file_inode", None)
                        self.checkpoint.pop("file_size", None)
                        self.checkpoint.pop("file_modified_ns", None)
                        self.checkpoint.pop("file_mode", None)
                        self.checkpoint.pop("prefix_crc32", None)
            finally:
                self._close()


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
    ):
        _validate_sizes(part_size, multipart_threshold)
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
                or checkpoint.get("source_inode", stat.st_ino) != stat.st_ino
            ):
                # the file changed since its parts were sent, so they are of no use;
                # the saved request stays, for the restart to be resumed or aborted
                self._client.abort_multipart_upload(
                    bucket=self._bucket,
                    key=self._key,
                    upload_id=self.upload_id,
                    config_overrides=self._config_overrides,
                    request_payer=self._request_payer,
                    expected_bucket_owner=self._expected_bucket_owner,
                )
                self.upload_id = None
                checkpoint.pop("upload_id", None)
                checkpoint.pop("part_size", None)
                checkpoint.pop("source_size", None)
                checkpoint.pop("source_modified_ns", None)
                checkpoint.pop("source_changed_ns", None)
                checkpoint.pop("source_device", None)
                checkpoint.pop("source_inode", None)
                checkpoint.pop("parts", None)
            else:
                # Device numbers need not survive a remount. Live handles still
                # use samestat, and resume retains the inode, size and mtime checks.
                checkpoint.pop("source_changed_ns", None)
                checkpoint.pop("source_device", None)
                # the parts already sent fix the part size
                self._part_size = checkpoint["part_size"]
                _validate_sizes(self._part_size, self._multipart_threshold)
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
        for number in numbers:
            if number in sent:
                continue
            offset = (number - 1) * self._part_size
            expected = min(self._part_size, self.total_bytes - offset)
            f.seek(offset)
            chunk = f.read(expected)
            if len(chunk) != expected:
                raise SourceFileChangedError(
                    f"Short read from {self._path} at {offset}"
                )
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
            transferred += len(chunk)
            yield Transferred(len(chunk), transferred, self.total_bytes)
        # A suspended iterator from an earlier attempt cannot finish a later one.
        if self._file is f:
            self._all_parts_sent = True

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        *_: object,
    ) -> None:
        completed = False
        try:
            if self._file is not None:
                self._file.close()
            if self.upload_id is None:
                return
            if exc_type is None and self._all_parts_sent:
                self._check_source(self._path.stat())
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
    ):
        _validate_sizes(part_size, multipart_threshold)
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
        # what the copy was asked for, as copy_directory hands it on
        self.request: CopyRequest = {
            "source_bucket": source_bucket,
            "source_key": source_key,
            "bucket": bucket,
            "key": key,
            "source_version_id": source_version_id,
            "acl": acl,
            "cache_control": cache_control,
            "checksum_algorithm": checksum_algorithm,
            "content_disposition": content_disposition,
            "content_encoding": content_encoding,
            "content_language": content_language,
            "content_type": content_type,
            "copy_source_if_match": copy_source_if_match,
            "copy_source_if_modified_since": copy_source_if_modified_since,
            "copy_source_if_none_match": copy_source_if_none_match,
            "copy_source_if_unmodified_since": copy_source_if_unmodified_since,
            "expires": expires,
            "grant_full_control": grant_full_control,
            "grant_read": grant_read,
            "grant_read_acp": grant_read_acp,
            "grant_write_acp": grant_write_acp,
            "if_match": if_match,
            "if_none_match": if_none_match,
            "metadata": metadata,
            "metadata_directive": metadata_directive,
            "tagging_directive": tagging_directive,
            "server_side_encryption": server_side_encryption,
            "storage_class": storage_class,
            "website_redirect_location": website_redirect_location,
            "sse_customer_algorithm": sse_customer_algorithm,
            "sse_customer_key": sse_customer_key,
            "sse_customer_key_md5": sse_customer_key_md5,
            "ssekms_key_id": ssekms_key_id,
            "ssekms_encryption_context": ssekms_encryption_context,
            "bucket_key_enabled": bucket_key_enabled,
            "copy_source_sse_customer_algorithm": copy_source_sse_customer_algorithm,
            "copy_source_sse_customer_key": copy_source_sse_customer_key,
            "copy_source_sse_customer_key_md5": copy_source_sse_customer_key_md5,
            "request_payer": request_payer,
            "tagging": tagging,
            "object_lock_mode": object_lock_mode,
            "object_lock_retain_until_date": object_lock_retain_until_date,
            "object_lock_legal_hold_status": object_lock_legal_hold_status,
            "object_lock_event_hold": object_lock_event_hold,
            "object_lock_event_hold_duration_days": object_lock_event_hold_duration_days,
            "object_lock_event_hold_duration_years": object_lock_event_hold_duration_years,
            "expected_bucket_owner": expected_bucket_owner,
            "expected_source_bucket_owner": expected_source_bucket_owner,
        }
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
        if self.total_bytes <= _MIN_PART_SIZE or (
            self.total_bytes < self._multipart_threshold
            and self.total_bytes <= _MAX_COPY_OBJECT_BYTES
        ):
            return self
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
        return self

    def __iter__(self) -> Iterator[Transferred]:
        if self.upload_id is None:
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

        transferred = 0
        for number in range(1, -(-self.total_bytes // self._part_size) + 1):
            start = transferred
            end = min(start + self._part_size, self.total_bytes) - 1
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
            transferred = end + 1
            yield Transferred(end + 1 - start, transferred, self.total_bytes)
        self._all_parts_sent = True

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        *_: object,
    ) -> None:
        if self.upload_id is None:
            return
        completed = False
        try:
            if exc_type is None and self._all_parts_sent:
                self.output = self._client.complete_multipart_upload(
                    bucket=self._bucket,
                    key=self._key,
                    upload_id=self.upload_id,
                    mpu_object_size=self.total_bytes,
                    multipart_upload={"parts": self._parts},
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
            if not completed:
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


class Download:
    """Publish a regular file only after successful iteration and exit."""

    def __init__(
        self,
        events: Iterator[Downloaded],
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
        self._complete = False
        self._total = 0

    def __enter__(self) -> Download:
        self._file = _StagedFile(
            Path(self.request["destination"]), self._root, self._checkpoint
        )
        self._file.open()
        return self

    def __iter__(self) -> Iterator[Downloaded]:
        if self._file is None:
            raise RuntimeError("Enter the download first")
        for event in self._events:
            self._file.write(event)
            self._total = event.total_bytes
            yield event
        if self._checkpoint is not None:
            # A retry after a failed rename may require no additional GETs.
            self._total = self._checkpoint.get("total_bytes", self._total)
        self._complete = True

    def __exit__(self, exc_type: type[BaseException] | None, *_: object) -> None:
        assert self._file is not None
        commit = False
        try:
            close = getattr(self._events, "close", None)
            if close is not None:
                close()
            commit = self._complete and exc_type is None
        finally:
            self._file.finish(commit, self._total)


class TransferManager:
    """Uploads, downloads and copies whole files and objects, in parts when they are large.

    Args:
        client: The client every request goes through, with its credentials, region and retries. The manager does not open or close it.
        target_part_size_bytes: Positive target of at most 5 GiB. Multipart uploads and copies raise it to at least 5 MiB and enough to stay within 10,000 parts. Range downloads use the exact target.
        multipart_upload_threshold_bytes: Nonnegative size at which to switch to multipart. Empty files always use PutObject. Files above 5 GiB always use multipart. Copies of at most 5 MiB always use CopyObject. Single PUTs buffer the file in memory.
        multipart_download_type: ``"part"`` downloads an object in the parts it was uploaded in, one ``get_object`` with a ``part_number`` each, and an object uploaded in a single request in a single request. ``"range"`` downloads byte ranges of ``target_part_size_bytes``, whatever the object was uploaded in.
    """

    def __init__(
        self,
        client: S3Client,
        *,
        target_part_size_bytes: int,
        multipart_upload_threshold_bytes: int,
        multipart_download_type: Literal["part", "range"],
    ):
        _validate_sizes(target_part_size_bytes, multipart_upload_threshold_bytes)
        if multipart_download_type not in ("part", "range"):
            raise ValueError("multipart_download_type must be 'part' or 'range'")
        self.client = client
        self.target_part_size_bytes = target_part_size_bytes
        self.multipart_upload_threshold_bytes = multipart_upload_threshold_bytes
        self.multipart_download_type: Literal["part", "range"] = multipart_download_type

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

    def abort_upload(
        self,
        checkpoint: UploadCheckpoint,
        *,
        config_overrides: Optional[S3ClientConfig] = None,
    ) -> None:
        """Give up on the upload ``checkpoint`` records: abort its multipart upload, so S3
        stops keeping, and billing for, its parts, and empty the checkpoint.
        """
        if "upload_id" in checkpoint:
            request = checkpoint["request"]
            self.client.abort_multipart_upload(
                bucket=request["bucket"],
                key=request["key"],
                upload_id=checkpoint["upload_id"],
                config_overrides=config_overrides,
                request_payer=request.get("request_payer"),
                expected_bucket_owner=request.get("expected_bucket_owner"),
            )
        checkpoint.clear()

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
    ) -> Iterator[Downloaded]:
        """Stream chunks. Wrap the iterator in contextlib.closing if stopping early."""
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
        _validate_sizes(part_size, self.multipart_upload_threshold_bytes)
        if download_type not in ("part", "range"):
            raise ValueError("multipart_download_type must be 'part' or 'range'")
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
        skipped = set(completed)
        total = state.get("total_bytes")
        e_tag = state.get("e_tag", if_match)
        transferred = state.get("transferred_bytes", 0)
        staged = "temporary_file" in state
        prefix_crc = state.get("prefix_crc32", 0)
        number = 0
        while total is None or transferred < total:
            number += 1
            if number in skipped:
                continue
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
            opened = False
            try:
                with response as out:
                    opened = True
                    offset, end, reported = _download_bounds(
                        out.get("content_range"),
                        out.get("content_length"),
                        number=number,
                        transferred=transferred,
                        total=total,
                        range_size=part_size if download_type == "range" else None,
                    )
                    if total is None:
                        total = state["total_bytes"] = reported
                        if "e_tag" in out:
                            e_tag = state["e_tag"] = out["e_tag"]
                    elif e_tag is not None and out.get("e_tag", e_tag) != e_tag:
                        raise OSError("S3 object changed during download")
                    for chunk in out["body"]:
                        if offset + len(chunk) > end:
                            raise OSError("S3 response exceeds its declared length")
                        transferred += len(chunk)
                        yield Downloaded(chunk, offset, transferred, total)
                        if staged:
                            prefix_crc = crc32(chunk, prefix_crc)
                        offset += len(chunk)
                    if offset != end:
                        raise OSError("Incomplete S3 response body")
            except Exception as error:
                # Only opening the first range can signal an empty object.
                # Never retry a failed read, write or close as an empty GET.
                if (
                    opened
                    or download_type != "range"
                    or number != 1
                    or total is not None
                    or not _is_invalid_range(error)
                ):
                    raise
                head = self.client.head_object(
                    bucket=bucket,
                    key=key,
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
                if head.get("content_length") != 0:
                    raise
                state["total_bytes"] = 0
                if "e_tag" in head:
                    state["e_tag"] = head["e_tag"]
                break
            # Publish the checksum only after the entire part was written
            # and its response closed. A saved checkpoint can lag the file.
            if staged:
                state["prefix_crc32"] = prefix_crc
            completed.append(number)
            state["transferred_bytes"] = transferred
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
        New regular files respect the umask. Replacements keep basic POSIX mode
        bits. Use abort_download() to discard completed partial data.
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
    ) -> Iterator[Downloaded]:
        """The download ``checkpoint`` records, with the arguments it was started with, as
        ``download_iter`` yields it: only the parts that had not arrived.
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

    def abort_download(self, checkpoint: DownloadCheckpoint) -> None:
        """Discard a stopped download's partial file and clear its checkpoint.

        No S3 request is made. An absent partial is fine. If a different file
        occupies its path, raise ValueError and preserve the checkpoint.
        """
        _abort_download(checkpoint)

    def resume_download(
        self,
        checkpoint: DownloadCheckpoint,
        *,
        config_overrides: Optional[S3ClientConfig] = None,
        sse_customer_key: Optional[
            capo_s3.types.sse_customer_key.SSECustomerKey
        ] = None,
    ) -> None:
        """Resume verified completed parts and fetch any unsaved tail again."""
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
        filter: Optional[Callable[[Path], bool]] = None,
        transform: Optional[Callable[[UploadRequest], UploadRequest]] = None,
        config_overrides: Optional[S3ClientConfig] = None,
        transfer_config_overrides: Optional[TransferConfig] = None,
    ) -> Iterator[Upload]:
        """An upload for each file under ``source``, to run as one from ``upload_iter``.

        A file's key is its path below ``source``, its parts joined by ``delimiter``, after
        ``prefix`` and a ``delimiter``. Symbolic links are skipped unless
        ``follow_symbolic_links``; ``max_depth`` 1 takes only the files directly in ``source``.
        ``filter`` picks the files, ``transform`` changes the arguments of one.
        """
        root = Path(source)
        if prefix and not prefix.endswith(delimiter):
            prefix += delimiter
        for path in _files(Path(source), follow_symbolic_links, max_depth):
            if filter is not None and not filter(path):
                continue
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
        filter: Optional[Callable[[Path], bool]] = None,
        transform: Optional[Callable[[UploadRequest], UploadRequest]] = None,
        config_overrides: Optional[S3ClientConfig] = None,
        transfer_config_overrides: Optional[TransferConfig] = None,
    ) -> list[FileUploadFailed]:
        """Upload every file under ``source`` to ``bucket``.

        A file's key is its path below ``source``, its parts joined by ``delimiter``, after
        ``prefix`` and a ``delimiter``. Symbolic links are skipped unless
        ``follow_symbolic_links``; ``max_depth`` 1 takes only the files directly in ``source``.
        ``filter`` picks the files, ``transform`` changes the arguments of one.

        Carries on past one that fails, as Java does, and returns those.
        """
        failed: list[FileUploadFailed] = []
        for upload in self.upload_directory_iter(
            source,
            bucket,
            prefix=prefix,
            delimiter=delimiter,
            follow_symbolic_links=follow_symbolic_links,
            max_depth=max_depth,
            filter=filter,
            transform=transform,
            config_overrides=config_overrides,
            transfer_config_overrides=transfer_config_overrides,
        ):
            try:
                with upload:
                    for _ in upload:
                        pass
            except Exception as error:
                _release_frames(error)
                failed.append(FileUploadFailed(upload.request, error))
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
        """
        if not delimiter:
            raise ValueError("delimiter cannot be empty")
        root = Path(os.path.abspath(destination))
        for page in self.client.iter_list_objects_v2(
            bucket=bucket, prefix=prefix or None, config_overrides=config_overrides
        ):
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
                        response_cache_control=request.get("response_cache_control"),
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
                        sse_customer_algorithm=request.get("sse_customer_algorithm"),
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

        Carries on past one that fails, as Java does, and returns those.
        """
        failed: list[FileDownloadFailed] = []
        for download in self.download_directory_iter(
            bucket,
            destination,
            prefix=prefix,
            delimiter=delimiter,
            filter=filter,
            transform=transform,
            config_overrides=config_overrides,
            transfer_config_overrides=transfer_config_overrides,
        ):
            try:
                with download:
                    for _ in download:
                        pass
            except Exception as error:
                _release_frames(error)
                failed.append(FileDownloadFailed(download.request, error))
        return failed

    def copy_directory_iter(
        self,
        source_bucket: capo_s3.types.bucket_name.BucketName,
        bucket: capo_s3.types.bucket_name.BucketName,
        *,
        source_prefix: str = "",
        prefix: str = "",
        filter: Optional[Callable[[capo_s3.types.object.Object], bool]] = None,
        transform: Optional[Callable[[CopyRequest], CopyRequest]] = None,
        config_overrides: Optional[S3ClientConfig] = None,
        transfer_config_overrides: Optional[TransferConfig] = None,
    ) -> Iterator[Copy]:
        """A copy for each object of ``source_bucket`` under ``source_prefix``, to run as one
        from ``copy_iter``.

        A copy's key is the source key with ``source_prefix`` swapped for ``prefix``. ``filter``
        picks the objects, ``transform`` changes the arguments of one.
        """
        for page in self.client.iter_list_objects_v2(
            bucket=source_bucket,
            prefix=source_prefix or None,
            config_overrides=config_overrides,
        ):
            for listed in page.get("contents", []):
                assert "key" in listed
                if filter is not None and not filter(listed):
                    continue
                request: CopyRequest = {
                    "source_bucket": source_bucket,
                    "source_key": listed["key"],
                    "bucket": bucket,
                    "key": prefix + listed["key"].removeprefix(source_prefix),
                }
                if transform is not None:
                    request = transform(request)
                yield self.copy_iter(
                    **request,
                    config_overrides=config_overrides,
                    transfer_config_overrides=transfer_config_overrides,
                )

    def copy_directory(
        self,
        source_bucket: capo_s3.types.bucket_name.BucketName,
        bucket: capo_s3.types.bucket_name.BucketName,
        *,
        source_prefix: str = "",
        prefix: str = "",
        filter: Optional[Callable[[capo_s3.types.object.Object], bool]] = None,
        transform: Optional[Callable[[CopyRequest], CopyRequest]] = None,
        config_overrides: Optional[S3ClientConfig] = None,
        transfer_config_overrides: Optional[TransferConfig] = None,
    ) -> list[ObjectCopyFailed]:
        """Copy every object of ``source_bucket`` under ``source_prefix`` to ``bucket``.

        A copy's key is the source key with ``source_prefix`` swapped for ``prefix``. ``filter``
        picks the objects, ``transform`` changes the arguments of one.

        Carries on past one that fails, as Java does, and returns those.
        """
        failed: list[ObjectCopyFailed] = []
        for copy in self.copy_directory_iter(
            source_bucket,
            bucket,
            source_prefix=source_prefix,
            prefix=prefix,
            filter=filter,
            transform=transform,
            config_overrides=config_overrides,
            transfer_config_overrides=transfer_config_overrides,
        ):
            try:
                with copy:
                    for _ in copy:
                        pass
            except Exception as error:
                _release_frames(error)
                failed.append(ObjectCopyFailed(copy.request, error))
        return failed


_T = TypeVar("_T")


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
    ):
        _validate_sizes(part_size, multipart_threshold)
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
                or checkpoint.get("source_inode", stat.st_ino) != stat.st_ino
            ):
                # the file changed since its parts were sent, so they are of no use;
                # the saved request stays, for the restart to be resumed or aborted
                await self._client.abort_multipart_upload(
                    bucket=self._bucket,
                    key=self._key,
                    upload_id=self.upload_id,
                    config_overrides=self._config_overrides,
                    request_payer=self._request_payer,
                    expected_bucket_owner=self._expected_bucket_owner,
                )
                self.upload_id = None
                checkpoint.pop("upload_id", None)
                checkpoint.pop("part_size", None)
                checkpoint.pop("source_size", None)
                checkpoint.pop("source_modified_ns", None)
                checkpoint.pop("source_changed_ns", None)
                checkpoint.pop("source_device", None)
                checkpoint.pop("source_inode", None)
                checkpoint.pop("parts", None)
            else:
                # Device numbers need not survive a remount. Live handles still
                # use samestat, and resume retains the inode, size and mtime checks.
                checkpoint.pop("source_changed_ns", None)
                checkpoint.pop("source_device", None)
                # the parts already sent fix the part size
                self._part_size = checkpoint["part_size"]
                _validate_sizes(self._part_size, self._multipart_threshold)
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
        for number in numbers:
            if number in sent:
                continue
            offset = (number - 1) * self._part_size
            expected = min(self._part_size, self.total_bytes - offset)
            await f.seek(offset)
            chunk = await f.read(expected)
            if len(chunk) != expected:
                raise SourceFileChangedError(
                    f"Short read from {self._path} at {offset}"
                )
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
            transferred += len(chunk)
            yield Transferred(len(chunk), transferred, self.total_bytes)
        # A suspended iterator from an earlier attempt cannot finish a later one.
        if self._file is f:
            self._all_parts_sent = True

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        *_: object,
    ) -> None:
        completed = False
        try:
            if self._file is not None:
                with anyio.CancelScope(shield=True):
                    await self._file.aclose()
            if self.upload_id is None:
                return
            if exc_type is None and self._all_parts_sent:
                self._check_source(await self._path.stat())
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
    ):
        _validate_sizes(part_size, multipart_threshold)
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
        # what the copy was asked for, as copy_directory hands it on
        self.request: CopyRequest = {
            "source_bucket": source_bucket,
            "source_key": source_key,
            "bucket": bucket,
            "key": key,
            "source_version_id": source_version_id,
            "acl": acl,
            "cache_control": cache_control,
            "checksum_algorithm": checksum_algorithm,
            "content_disposition": content_disposition,
            "content_encoding": content_encoding,
            "content_language": content_language,
            "content_type": content_type,
            "copy_source_if_match": copy_source_if_match,
            "copy_source_if_modified_since": copy_source_if_modified_since,
            "copy_source_if_none_match": copy_source_if_none_match,
            "copy_source_if_unmodified_since": copy_source_if_unmodified_since,
            "expires": expires,
            "grant_full_control": grant_full_control,
            "grant_read": grant_read,
            "grant_read_acp": grant_read_acp,
            "grant_write_acp": grant_write_acp,
            "if_match": if_match,
            "if_none_match": if_none_match,
            "metadata": metadata,
            "metadata_directive": metadata_directive,
            "tagging_directive": tagging_directive,
            "server_side_encryption": server_side_encryption,
            "storage_class": storage_class,
            "website_redirect_location": website_redirect_location,
            "sse_customer_algorithm": sse_customer_algorithm,
            "sse_customer_key": sse_customer_key,
            "sse_customer_key_md5": sse_customer_key_md5,
            "ssekms_key_id": ssekms_key_id,
            "ssekms_encryption_context": ssekms_encryption_context,
            "bucket_key_enabled": bucket_key_enabled,
            "copy_source_sse_customer_algorithm": copy_source_sse_customer_algorithm,
            "copy_source_sse_customer_key": copy_source_sse_customer_key,
            "copy_source_sse_customer_key_md5": copy_source_sse_customer_key_md5,
            "request_payer": request_payer,
            "tagging": tagging,
            "object_lock_mode": object_lock_mode,
            "object_lock_retain_until_date": object_lock_retain_until_date,
            "object_lock_legal_hold_status": object_lock_legal_hold_status,
            "object_lock_event_hold": object_lock_event_hold,
            "object_lock_event_hold_duration_days": object_lock_event_hold_duration_days,
            "object_lock_event_hold_duration_years": object_lock_event_hold_duration_years,
            "expected_bucket_owner": expected_bucket_owner,
            "expected_source_bucket_owner": expected_source_bucket_owner,
        }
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
        if self.total_bytes <= _MIN_PART_SIZE or (
            self.total_bytes < self._multipart_threshold
            and self.total_bytes <= _MAX_COPY_OBJECT_BYTES
        ):
            return self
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
        return self

    async def __aiter__(self) -> AsyncIterator[Transferred]:
        if self.upload_id is None:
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

        transferred = 0
        for number in range(1, -(-self.total_bytes // self._part_size) + 1):
            start = transferred
            end = min(start + self._part_size, self.total_bytes) - 1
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
            transferred = end + 1
            yield Transferred(end + 1 - start, transferred, self.total_bytes)
        self._all_parts_sent = True

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        *_: object,
    ) -> None:
        if self.upload_id is None:
            return
        completed = False
        try:
            if exc_type is None and self._all_parts_sent:
                self.output = await self._client.complete_multipart_upload(
                    bucket=self._bucket,
                    key=self._key,
                    upload_id=self.upload_id,
                    mpu_object_size=self.total_bytes,
                    multipart_upload={"parts": self._parts},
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
            if not completed:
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


class AsyncDownload:
    """Publish a regular file only after successful iteration and exit."""

    def __init__(
        self,
        events: AsyncIterator[Downloaded],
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
        self._complete = False
        self._total = 0

    async def __aenter__(self) -> AsyncDownload:
        self._file = _StagedFile(
            Path(self.request["destination"]), self._root, self._checkpoint
        )
        await anyio.to_thread.run_sync(self._file.open)
        return self

    async def __aiter__(self) -> AsyncIterator[Downloaded]:
        if self._file is None:
            raise RuntimeError("Enter the download first")
        async for event in self._events:
            await anyio.to_thread.run_sync(self._file.write, event)
            self._total = event.total_bytes
            yield event
        if self._checkpoint is not None:
            # A retry after a failed rename may require no additional GETs.
            self._total = self._checkpoint.get("total_bytes", self._total)
        self._complete = True

    async def __aexit__(self, exc_type: type[BaseException] | None, *_: object) -> None:
        assert self._file is not None
        with anyio.CancelScope(shield=True):
            commit = False
            try:
                close = getattr(self._events, "aclose", None)
                if close is not None:
                    await close()
                commit = self._complete and exc_type is None
            finally:
                await anyio.to_thread.run_sync(self._file.finish, commit, self._total)


class AsyncTransferManager:
    """Uploads, downloads and copies whole files and objects, in parts when they are large.

    Args:
        client: The client every request goes through, with its credentials, region and retries. The manager does not open or close it.
        target_part_size_bytes: Positive target of at most 5 GiB. Multipart uploads and copies raise it to at least 5 MiB and enough to stay within 10,000 parts. Range downloads use the exact target.
        multipart_upload_threshold_bytes: Nonnegative size at which to switch to multipart. Empty files always use PutObject. Files above 5 GiB always use multipart. Copies of at most 5 MiB always use CopyObject. Single PUTs buffer the file in memory.
        multipart_download_type: ``"part"`` downloads an object in the parts it was uploaded in, one ``get_object`` with a ``part_number`` each, and an object uploaded in a single request in a single request. ``"range"`` downloads byte ranges of ``target_part_size_bytes``, whatever the object was uploaded in.
    """

    def __init__(
        self,
        client: AsyncS3Client,
        *,
        target_part_size_bytes: int,
        multipart_upload_threshold_bytes: int,
        multipart_download_type: Literal["part", "range"],
    ):
        _validate_sizes(target_part_size_bytes, multipart_upload_threshold_bytes)
        if multipart_download_type not in ("part", "range"):
            raise ValueError("multipart_download_type must be 'part' or 'range'")
        self.client = client
        self.target_part_size_bytes = target_part_size_bytes
        self.multipart_upload_threshold_bytes = multipart_upload_threshold_bytes
        self.multipart_download_type: Literal["part", "range"] = multipart_download_type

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

    async def abort_upload(
        self,
        checkpoint: UploadCheckpoint,
        *,
        config_overrides: Optional[AsyncS3ClientConfig] = None,
    ) -> None:
        """Give up on the upload ``checkpoint`` records: abort its multipart upload, so S3
        stops keeping, and billing for, its parts, and empty the checkpoint.
        """
        if "upload_id" in checkpoint:
            request = checkpoint["request"]
            await self.client.abort_multipart_upload(
                bucket=request["bucket"],
                key=request["key"],
                upload_id=checkpoint["upload_id"],
                config_overrides=config_overrides,
                request_payer=request.get("request_payer"),
                expected_bucket_owner=request.get("expected_bucket_owner"),
            )
        checkpoint.clear()

    async def download_iter(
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
    ) -> AsyncIterator[Downloaded]:
        """Stream chunks. Wrap the iterator in contextlib.aclosing if stopping early."""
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
        _validate_sizes(part_size, self.multipart_upload_threshold_bytes)
        if download_type not in ("part", "range"):
            raise ValueError("multipart_download_type must be 'part' or 'range'")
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
        skipped = set(completed)
        total = state.get("total_bytes")
        e_tag = state.get("e_tag", if_match)
        transferred = state.get("transferred_bytes", 0)
        staged = "temporary_file" in state
        prefix_crc = state.get("prefix_crc32", 0)
        number = 0
        while total is None or transferred < total:
            number += 1
            if number in skipped:
                continue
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
            opened = False
            try:
                async with _shielded_response(response) as out:
                    opened = True
                    offset, end, reported = _download_bounds(
                        out.get("content_range"),
                        out.get("content_length"),
                        number=number,
                        transferred=transferred,
                        total=total,
                        range_size=part_size if download_type == "range" else None,
                    )
                    if total is None:
                        total = state["total_bytes"] = reported
                        if "e_tag" in out:
                            e_tag = state["e_tag"] = out["e_tag"]
                    elif e_tag is not None and out.get("e_tag", e_tag) != e_tag:
                        raise OSError("S3 object changed during download")
                    async for chunk in out["body"]:
                        if offset + len(chunk) > end:
                            raise OSError("S3 response exceeds its declared length")
                        transferred += len(chunk)
                        yield Downloaded(chunk, offset, transferred, total)
                        if staged:
                            prefix_crc = crc32(chunk, prefix_crc)
                        offset += len(chunk)
                    if offset != end:
                        raise OSError("Incomplete S3 response body")
            except Exception as error:
                # Only opening the first range can signal an empty object.
                # Never retry a failed read, write or close as an empty GET.
                if (
                    opened
                    or download_type != "range"
                    or number != 1
                    or total is not None
                    or not _is_invalid_range(error)
                ):
                    raise
                head = await self.client.head_object(
                    bucket=bucket,
                    key=key,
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
                if head.get("content_length") != 0:
                    raise
                state["total_bytes"] = 0
                if "e_tag" in head:
                    state["e_tag"] = head["e_tag"]
                break
            # Publish the checksum only after the entire part was written
            # and its response closed. A saved checkpoint can lag the file.
            if staged:
                state["prefix_crc32"] = prefix_crc
            completed.append(number)
            state["transferred_bytes"] = transferred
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
        New regular files respect the umask. Replacements keep basic POSIX mode
        bits. Use abort_download() to discard completed partial data.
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
    ) -> AsyncIterator[Downloaded]:
        """The download ``checkpoint`` records, with the arguments it was started with, as
        ``download_iter`` yields it: only the parts that had not arrived.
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

    async def abort_download(self, checkpoint: DownloadCheckpoint) -> None:
        """Discard a stopped download's partial file and clear its checkpoint.

        No S3 request is made. An absent partial is fine. If a different file
        occupies its path, raise ValueError and preserve the checkpoint.
        """
        with anyio.CancelScope(shield=True):
            await anyio.to_thread.run_sync(_abort_download, checkpoint)

    async def resume_download(
        self,
        checkpoint: DownloadCheckpoint,
        *,
        config_overrides: Optional[AsyncS3ClientConfig] = None,
        sse_customer_key: Optional[
            capo_s3.types.sse_customer_key.SSECustomerKey
        ] = None,
    ) -> None:
        """Resume verified completed parts and fetch any unsaved tail again."""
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
        filter: Optional[Callable[[Path], bool]] = None,
        transform: Optional[Callable[[UploadRequest], UploadRequest]] = None,
        config_overrides: Optional[AsyncS3ClientConfig] = None,
        transfer_config_overrides: Optional[TransferConfig] = None,
    ) -> AsyncIterator[AsyncUpload]:
        """An upload for each file under ``source``, to run as one from ``upload_iter``.

        A file's key is its path below ``source``, its parts joined by ``delimiter``, after
        ``prefix`` and a ``delimiter``. Symbolic links are skipped unless
        ``follow_symbolic_links``; ``max_depth`` 1 takes only the files directly in ``source``.
        ``filter`` picks the files, ``transform`` changes the arguments of one.
        """
        root = Path(source)
        if prefix and not prefix.endswith(delimiter):
            prefix += delimiter
        async for path in _async_files(
            anyio.Path(source), follow_symbolic_links, max_depth
        ):
            if filter is not None and not filter(path):
                continue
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
        filter: Optional[Callable[[Path], bool]] = None,
        transform: Optional[Callable[[UploadRequest], UploadRequest]] = None,
        config_overrides: Optional[AsyncS3ClientConfig] = None,
        transfer_config_overrides: Optional[TransferConfig] = None,
    ) -> list[FileUploadFailed]:
        """Upload every file under ``source`` to ``bucket``.

        A file's key is its path below ``source``, its parts joined by ``delimiter``, after
        ``prefix`` and a ``delimiter``. Symbolic links are skipped unless
        ``follow_symbolic_links``; ``max_depth`` 1 takes only the files directly in ``source``.
        ``filter`` picks the files, ``transform`` changes the arguments of one.

        Carries on past one that fails, as Java does, and returns those.
        """
        failed: list[FileUploadFailed] = []
        async for upload in self.upload_directory_iter(
            source,
            bucket,
            prefix=prefix,
            delimiter=delimiter,
            follow_symbolic_links=follow_symbolic_links,
            max_depth=max_depth,
            filter=filter,
            transform=transform,
            config_overrides=config_overrides,
            transfer_config_overrides=transfer_config_overrides,
        ):
            try:
                async with upload:
                    async for _ in upload:
                        pass
            except Exception as error:
                _release_frames(error)
                failed.append(FileUploadFailed(upload.request, error))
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
        """
        if not delimiter:
            raise ValueError("delimiter cannot be empty")
        root = Path(os.path.abspath(destination))
        async for page in self.client.iter_list_objects_v2(
            bucket=bucket, prefix=prefix or None, config_overrides=config_overrides
        ):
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
                        response_cache_control=request.get("response_cache_control"),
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
                        sse_customer_algorithm=request.get("sse_customer_algorithm"),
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

        Carries on past one that fails, as Java does, and returns those.
        """
        failed: list[FileDownloadFailed] = []
        async for download in self.download_directory_iter(
            bucket,
            destination,
            prefix=prefix,
            delimiter=delimiter,
            filter=filter,
            transform=transform,
            config_overrides=config_overrides,
            transfer_config_overrides=transfer_config_overrides,
        ):
            try:
                async with download:
                    async for _ in download:
                        pass
            except Exception as error:
                _release_frames(error)
                failed.append(FileDownloadFailed(download.request, error))
        return failed

    async def copy_directory_iter(
        self,
        source_bucket: capo_s3.types.bucket_name.BucketName,
        bucket: capo_s3.types.bucket_name.BucketName,
        *,
        source_prefix: str = "",
        prefix: str = "",
        filter: Optional[Callable[[capo_s3.types.object.Object], bool]] = None,
        transform: Optional[Callable[[CopyRequest], CopyRequest]] = None,
        config_overrides: Optional[AsyncS3ClientConfig] = None,
        transfer_config_overrides: Optional[TransferConfig] = None,
    ) -> AsyncIterator[AsyncCopy]:
        """A copy for each object of ``source_bucket`` under ``source_prefix``, to run as one
        from ``copy_iter``.

        A copy's key is the source key with ``source_prefix`` swapped for ``prefix``. ``filter``
        picks the objects, ``transform`` changes the arguments of one.
        """
        async for page in self.client.iter_list_objects_v2(
            bucket=source_bucket,
            prefix=source_prefix or None,
            config_overrides=config_overrides,
        ):
            for listed in page.get("contents", []):
                assert "key" in listed
                if filter is not None and not filter(listed):
                    continue
                request: CopyRequest = {
                    "source_bucket": source_bucket,
                    "source_key": listed["key"],
                    "bucket": bucket,
                    "key": prefix + listed["key"].removeprefix(source_prefix),
                }
                if transform is not None:
                    request = transform(request)
                yield self.copy_iter(
                    **request,
                    config_overrides=config_overrides,
                    transfer_config_overrides=transfer_config_overrides,
                )

    async def copy_directory(
        self,
        source_bucket: capo_s3.types.bucket_name.BucketName,
        bucket: capo_s3.types.bucket_name.BucketName,
        *,
        source_prefix: str = "",
        prefix: str = "",
        filter: Optional[Callable[[capo_s3.types.object.Object], bool]] = None,
        transform: Optional[Callable[[CopyRequest], CopyRequest]] = None,
        config_overrides: Optional[AsyncS3ClientConfig] = None,
        transfer_config_overrides: Optional[TransferConfig] = None,
    ) -> list[ObjectCopyFailed]:
        """Copy every object of ``source_bucket`` under ``source_prefix`` to ``bucket``.

        A copy's key is the source key with ``source_prefix`` swapped for ``prefix``. ``filter``
        picks the objects, ``transform`` changes the arguments of one.

        Carries on past one that fails, as Java does, and returns those.
        """
        failed: list[ObjectCopyFailed] = []
        async for copy in self.copy_directory_iter(
            source_bucket,
            bucket,
            source_prefix=source_prefix,
            prefix=prefix,
            filter=filter,
            transform=transform,
            config_overrides=config_overrides,
            transfer_config_overrides=transfer_config_overrides,
        ):
            try:
                async with copy:
                    async for _ in copy:
                        pass
            except Exception as error:
                _release_frames(error)
                failed.append(ObjectCopyFailed(copy.request, error))
        return failed
