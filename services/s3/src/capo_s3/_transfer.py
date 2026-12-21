"""Multipart upload, download and copy. Generated from Smithy shape ``com.amazonaws.s3#AmazonS3``."""

from __future__ import annotations

import os
from collections.abc import AsyncIterator, Callable, Iterator
from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING, BinaryIO, Literal, Optional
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
    target_part_size_bytes: int
    multipart_upload_threshold_bytes: int
    multipart_download_type: Literal["part", "range"]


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

    request: UploadRequest
    error: Exception


@dataclass(frozen=True, slots=True)
class FileDownloadFailed:
    """An object that did not download."""

    request: DownloadRequest
    error: Exception


@dataclass(frozen=True, slots=True)
class ObjectCopyFailed:
    """An object that was not copied."""

    request: CopyRequest
    error: Exception


_MAX_PARTS = 10_000
_MAX_COPY_OBJECT_BYTES = 5 * 1024**3  # a larger object only copies in parts


def _copy_source(bucket: str, key: str, version_id: str | None) -> str:
    # through an access point, the source is the ARN of the object
    separator = "/object/" if bucket.startswith("arn:") else "/"
    source = quote(f"{bucket}{separator}{key}")
    return source if version_id is None else f"{source}?versionId={quote(version_id)}"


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
    ):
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
        self._parts: list[capo_s3.types.completed_part.CompletedPart] = []
        self._all_parts_sent = False
        self.upload_id: str | None = None  # stays None for a single put_object
        # set once the upload is complete
        self.output: (
            capo_s3.types.put_object_output.PutObjectOutput
            | capo_s3.types.complete_multipart_upload_output.CompleteMultipartUploadOutput
            | None
        ) = None

    def __enter__(self) -> Upload:
        self.total_bytes = self._path.stat().st_size
        if self.total_bytes >= self._multipart_threshold:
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
        return self

    def __iter__(self) -> Iterator[Transferred]:
        if self.upload_id is None:
            self.output = self._client.put_object(
                bucket=self._bucket,
                key=self._key,
                body=self._path.read_bytes(),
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
            yield Transferred(self.total_bytes, self.total_bytes, self.total_bytes)
            return

        number = 0
        transferred = 0
        with self._path.open("rb") as f:
            while chunk := f.read(self._part_size):
                number += 1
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
        self._all_parts_sent = True

    def __exit__(self, exc_type: type[BaseException] | None, *_: object) -> None:
        if self.upload_id is None:
            return
        completed = False
        try:
            if exc_type is None and self._all_parts_sent:
                self.output = self._client.complete_multipart_upload(
                    bucket=self._bucket,
                    key=self._key,
                    upload_id=self.upload_id,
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
        finally:
            if not completed:
                self._client.abort_multipart_upload(
                    bucket=self._bucket,
                    key=self._key,
                    upload_id=self.upload_id,
                    config_overrides=self._config_overrides,
                    request_payer=self._request_payer,
                    expected_bucket_owner=self._expected_bucket_owner,
                )


class Copy:
    """Entering reads the source and creates the upload, iterating copies the bytes, exiting
    completes or aborts it.

    The metadata is copied too, unless ``metadata_directive`` is ``REPLACE``. The tags of an
    object copied in parts are copied only when ``tagging_directive`` is ``COPY``, and its
    annotations are not copied.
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
        if self.total_bytes == 0 or (
            self.total_bytes < self._multipart_threshold
            and self.total_bytes <= _MAX_COPY_OBJECT_BYTES
        ):
            return self

        # CopyObject copies these by itself, a multipart upload starts without them
        if self._metadata_directive != "REPLACE":
            self._cache_control = head.get("cache_control")
            self._content_disposition = head.get("content_disposition")
            self._content_encoding = head.get("content_encoding")
            self._content_language = head.get("content_language")
            self._content_type = head.get("content_type")
            self._expires = head.get("expires")
            self._metadata = head.get("metadata")
        if self._tagging_directive == "COPY":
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
        self._part_size = max(self._part_size, -(-self.total_bytes // _MAX_PARTS))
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

    def __exit__(self, exc_type: type[BaseException] | None, *_: object) -> None:
        if self.upload_id is None:
            return
        completed = False
        try:
            if exc_type is None and self._all_parts_sent:
                self.output = self._client.complete_multipart_upload(
                    bucket=self._bucket,
                    key=self._key,
                    upload_id=self.upload_id,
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
        finally:
            if not completed:
                self._client.abort_multipart_upload(
                    bucket=self._bucket,
                    key=self._key,
                    upload_id=self.upload_id,
                    config_overrides=self._config_overrides,
                    request_payer=self._request_payer,
                    expected_bucket_owner=self._expected_bucket_owner,
                )


class Download:
    """One object of ``download_directory_iter``: entering opens its file, iterating
    downloads the object into it, exiting closes it.

    As in Java, a destination outside the directory fails on enter, and a download
    that fails or is left early leaves no file behind.
    """

    def __init__(
        self, events: Iterator[Downloaded], request: DownloadRequest, root: Path
    ):
        self._events = events
        self.request = request
        self._root = root
        self._file: BinaryIO | None = None
        self._complete = False

    def __enter__(self) -> Download:
        destination = Path(os.path.normpath(self.request["destination"]))
        if self._root not in destination.parents:
            raise ValueError(
                f"{self.request['key']!r} would download outside {self._root}"
            )
        Path(destination.parent).mkdir(parents=True, exist_ok=True)
        self._file = open(destination, "wb")
        return self

    def __iter__(self) -> Iterator[Downloaded]:
        assert self._file is not None, "enter the download first"
        for event in self._events:
            self._file.seek(event.offset)
            self._file.write(event.data)
            yield event
        self._complete = True

    def __exit__(self, exc_type: type[BaseException] | None, *_: object) -> None:
        assert self._file is not None
        self._file.close()
        if not self._complete:
            Path(self.request["destination"]).unlink(missing_ok=True)


class TransferManager:
    def __init__(
        self,
        client: S3Client,
        *,
        target_part_size_bytes: int,
        multipart_upload_threshold_bytes: int,
        multipart_download_type: Literal["part", "range"],
    ):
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
    ) -> Iterator[Downloaded]:
        overrides: TransferConfig = transfer_config_overrides or {}
        part_size = overrides.get("target_part_size_bytes", self.target_part_size_bytes)
        download_type = overrides.get(
            "multipart_download_type", self.multipart_download_type
        )
        total: int | None = None
        e_tag = if_match
        transferred = 0
        number = 0
        while total is None or transferred < total:
            number += 1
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
                end = transferred + part_size - 1
                response = self.client.get_object(
                    bucket=bucket,
                    key=key,
                    range=f"bytes={transferred}-{end}",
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
                if total is None:
                    # later requests are pinned to the first response's ETag
                    e_tag = out["e_tag"] if "e_tag" in out else None
                    if "content_length" in out and out["content_length"] == 0:
                        total = 0
                    else:
                        assert "content_range" in out
                        total = int(out["content_range"].rsplit("/", 1)[1])
                for chunk in out["body"]:
                    offset = transferred
                    transferred += len(chunk)
                    yield Downloaded(chunk, offset, transferred, total)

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
    ) -> None:
        with open(destination, "wb") as f:
            for event in self.download_iter(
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
            ):
                f.seek(event.offset)
                f.write(event.data)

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

        The metadata is copied too, unless ``metadata_directive`` is ``REPLACE``. The tags of an
        object copied in parts are copied only when ``tagging_directive`` is ``COPY``, and its
        annotations are not copied.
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

        The metadata is copied too, unless ``metadata_directive`` is ``REPLACE``. The tags of an
        object copied in parts are copied only when ``tagging_directive`` is ``COPY``, and its
        annotations are not copied.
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
        root = Path(os.path.normpath(destination))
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
                failed.append(ObjectCopyFailed(copy.request, error))
        return failed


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
    ):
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
        self._parts: list[capo_s3.types.completed_part.CompletedPart] = []
        self._all_parts_sent = False
        self.upload_id: str | None = None  # stays None for a single put_object
        # set once the upload is complete
        self.output: (
            capo_s3.types.put_object_output.PutObjectOutput
            | capo_s3.types.complete_multipart_upload_output.CompleteMultipartUploadOutput
            | None
        ) = None

    async def __aenter__(self) -> AsyncUpload:
        self.total_bytes = (await self._path.stat()).st_size
        if self.total_bytes >= self._multipart_threshold:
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
        return self

    async def __aiter__(self) -> AsyncIterator[Transferred]:
        if self.upload_id is None:
            self.output = await self._client.put_object(
                bucket=self._bucket,
                key=self._key,
                body=await self._path.read_bytes(),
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
            yield Transferred(self.total_bytes, self.total_bytes, self.total_bytes)
            return

        number = 0
        transferred = 0
        async with await self._path.open("rb") as f:
            while chunk := await f.read(self._part_size):
                number += 1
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
        self._all_parts_sent = True

    async def __aexit__(self, exc_type: type[BaseException] | None, *_: object) -> None:
        if self.upload_id is None:
            return
        completed = False
        try:
            if exc_type is None and self._all_parts_sent:
                self.output = await self._client.complete_multipart_upload(
                    bucket=self._bucket,
                    key=self._key,
                    upload_id=self.upload_id,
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
        finally:
            if not completed:
                await self._client.abort_multipart_upload(
                    bucket=self._bucket,
                    key=self._key,
                    upload_id=self.upload_id,
                    config_overrides=self._config_overrides,
                    request_payer=self._request_payer,
                    expected_bucket_owner=self._expected_bucket_owner,
                )


class AsyncCopy:
    """Entering reads the source and creates the upload, iterating copies the bytes, exiting
    completes or aborts it.

    The metadata is copied too, unless ``metadata_directive`` is ``REPLACE``. The tags of an
    object copied in parts are copied only when ``tagging_directive`` is ``COPY``, and its
    annotations are not copied.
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
        if self.total_bytes == 0 or (
            self.total_bytes < self._multipart_threshold
            and self.total_bytes <= _MAX_COPY_OBJECT_BYTES
        ):
            return self

        # CopyObject copies these by itself, a multipart upload starts without them
        if self._metadata_directive != "REPLACE":
            self._cache_control = head.get("cache_control")
            self._content_disposition = head.get("content_disposition")
            self._content_encoding = head.get("content_encoding")
            self._content_language = head.get("content_language")
            self._content_type = head.get("content_type")
            self._expires = head.get("expires")
            self._metadata = head.get("metadata")
        if self._tagging_directive == "COPY":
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
        self._part_size = max(self._part_size, -(-self.total_bytes // _MAX_PARTS))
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

    async def __aexit__(self, exc_type: type[BaseException] | None, *_: object) -> None:
        if self.upload_id is None:
            return
        completed = False
        try:
            if exc_type is None and self._all_parts_sent:
                self.output = await self._client.complete_multipart_upload(
                    bucket=self._bucket,
                    key=self._key,
                    upload_id=self.upload_id,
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
        finally:
            if not completed:
                with anyio.CancelScope(shield=True):
                    await self._client.abort_multipart_upload(
                        bucket=self._bucket,
                        key=self._key,
                        upload_id=self.upload_id,
                        config_overrides=self._config_overrides,
                        request_payer=self._request_payer,
                        expected_bucket_owner=self._expected_bucket_owner,
                    )


class AsyncDownload:
    """One object of ``download_directory_iter``: entering opens its file, iterating
    downloads the object into it, exiting closes it.

    As in Java, a destination outside the directory fails on enter, and a download
    that fails or is left early leaves no file behind.
    """

    def __init__(
        self, events: AsyncIterator[Downloaded], request: DownloadRequest, root: Path
    ):
        self._events = events
        self.request = request
        self._root = root
        self._file: anyio.AsyncFile[bytes] | None = None
        self._complete = False

    async def __aenter__(self) -> AsyncDownload:
        destination = Path(os.path.normpath(self.request["destination"]))
        if self._root not in destination.parents:
            raise ValueError(
                f"{self.request['key']!r} would download outside {self._root}"
            )
        await anyio.Path(destination.parent).mkdir(parents=True, exist_ok=True)
        self._file = await anyio.open_file(destination, "wb")
        return self

    async def __aiter__(self) -> AsyncIterator[Downloaded]:
        assert self._file is not None, "enter the download first"
        async for event in self._events:
            await self._file.seek(event.offset)
            await self._file.write(event.data)
            yield event
        self._complete = True

    async def __aexit__(self, exc_type: type[BaseException] | None, *_: object) -> None:
        with anyio.CancelScope(shield=True):
            assert self._file is not None
            await self._file.aclose()
            if not self._complete:
                await anyio.Path(self.request["destination"]).unlink(missing_ok=True)


class AsyncTransferManager:
    def __init__(
        self,
        client: AsyncS3Client,
        *,
        target_part_size_bytes: int,
        multipart_upload_threshold_bytes: int,
        multipart_download_type: Literal["part", "range"],
    ):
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
        ) as upload:
            async for _ in upload:
                pass
        assert upload.output is not None
        return upload.output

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
    ) -> AsyncIterator[Downloaded]:
        overrides: TransferConfig = transfer_config_overrides or {}
        part_size = overrides.get("target_part_size_bytes", self.target_part_size_bytes)
        download_type = overrides.get(
            "multipart_download_type", self.multipart_download_type
        )
        total: int | None = None
        e_tag = if_match
        transferred = 0
        number = 0
        while total is None or transferred < total:
            number += 1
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
                end = transferred + part_size - 1
                response = self.client.get_object(
                    bucket=bucket,
                    key=key,
                    range=f"bytes={transferred}-{end}",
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
            async with response as out:
                if total is None:
                    # later requests are pinned to the first response's ETag
                    e_tag = out["e_tag"] if "e_tag" in out else None
                    if "content_length" in out and out["content_length"] == 0:
                        total = 0
                    else:
                        assert "content_range" in out
                        total = int(out["content_range"].rsplit("/", 1)[1])
                async for chunk in out["body"]:
                    offset = transferred
                    transferred += len(chunk)
                    yield Downloaded(chunk, offset, transferred, total)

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
    ) -> None:
        async with await anyio.open_file(destination, "wb") as f:
            async for event in self.download_iter(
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
            ):
                await f.seek(event.offset)
                await f.write(event.data)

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

        The metadata is copied too, unless ``metadata_directive`` is ``REPLACE``. The tags of an
        object copied in parts are copied only when ``tagging_directive`` is ``COPY``, and its
        annotations are not copied.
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

        The metadata is copied too, unless ``metadata_directive`` is ``REPLACE``. The tags of an
        object copied in parts are copied only when ``tagging_directive`` is ``COPY``, and its
        annotations are not copied.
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
        root = Path(os.path.normpath(destination))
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
                failed.append(ObjectCopyFailed(copy.request, error))
        return failed
