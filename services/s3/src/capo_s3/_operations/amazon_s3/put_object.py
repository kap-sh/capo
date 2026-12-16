"""Generated from Smithy shape ``com.amazonaws.s3#PutObject``."""

from __future__ import annotations

from collections.abc import AsyncIterator, Iterator
from typing import Any, cast
from urllib.parse import quote

import zapros
from typing_extensions import Never

import capo_s3._auth._signers
import capo_s3._auth._sigv4
import capo_s3._auth._sigv4a
import capo_s3._body
import capo_s3._checksums
import capo_s3._protocol.eventstream
import capo_s3.errors.encryption_type_mismatch
import capo_s3.errors.invalid_request
import capo_s3.errors.invalid_write_offset
import capo_s3.errors.too_many_parts
import capo_s3.types.checksum_algorithm
import capo_s3.types.checksum_type
import capo_s3.types.metadata
import capo_s3.types.object_canned_acl
import capo_s3.types.object_lock_event_hold
import capo_s3.types.object_lock_legal_hold_status
import capo_s3.types.object_lock_mode
import capo_s3.types.object_lock_retain_until_date
import capo_s3.types.put_object_output
import capo_s3.types.put_object_request
import capo_s3.types.request_charged
import capo_s3.types.request_payer
import capo_s3.types.server_side_encryption
import capo_s3.types.storage_class
import capo_s3.types.streaming_blob
from capo_s3._protocol.errors import find_error_element, parse_error_metadata
from capo_s3._protocol.xml import fromstring
from capo_s3._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_s3._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_s3.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    body = response.read()
    if not body:
        raise UnknownServiceError(code=None, message=None, response=response)
    root = fromstring(body)
    code, message = parse_error_metadata(root)
    error_el = find_error_element(root)
    match code:
        case "EncryptionTypeMismatch":
            raise capo_s3.errors.encryption_type_mismatch.EncryptionTypeMismatch.from_xml(
                error_el, message, response=response
            )
        case "InvalidRequest":
            raise capo_s3.errors.invalid_request.InvalidRequest.from_xml(
                error_el, message, response=response
            )
        case "InvalidWriteOffset":
            raise capo_s3.errors.invalid_write_offset.InvalidWriteOffset.from_xml(
                error_el, message, response=response
            )
        case "TooManyParts":
            raise capo_s3.errors.too_many_parts.TooManyParts.from_xml(
                error_el, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_s3.types.put_object_output.PutObjectOutput:
    out: capo_s3.types.put_object_output.PutObjectOutput = {}  # type: ignore[typeddict-item]
    if "x-amz-expiration" in response.headers:
        out["expiration"] = response.headers["x-amz-expiration"]
    if "ETag" in response.headers:
        out["e_tag"] = response.headers["ETag"]
    if "x-amz-checksum-crc32" in response.headers:
        out["checksum_crc32"] = response.headers["x-amz-checksum-crc32"]
    if "x-amz-checksum-crc32c" in response.headers:
        out["checksum_crc32_c"] = response.headers["x-amz-checksum-crc32c"]
    if "x-amz-checksum-crc64nvme" in response.headers:
        out["checksum_crc64_nvme"] = response.headers["x-amz-checksum-crc64nvme"]
    if "x-amz-checksum-sha1" in response.headers:
        out["checksum_sha1"] = response.headers["x-amz-checksum-sha1"]
    if "x-amz-checksum-sha256" in response.headers:
        out["checksum_sha256"] = response.headers["x-amz-checksum-sha256"]
    if "x-amz-checksum-sha512" in response.headers:
        out["checksum_sha512"] = response.headers["x-amz-checksum-sha512"]
    if "x-amz-checksum-md5" in response.headers:
        out["checksum_md5"] = response.headers["x-amz-checksum-md5"]
    if "x-amz-checksum-xxhash64" in response.headers:
        out["checksum_xxhash64"] = response.headers["x-amz-checksum-xxhash64"]
    if "x-amz-checksum-xxhash3" in response.headers:
        out["checksum_xxhash3"] = response.headers["x-amz-checksum-xxhash3"]
    if "x-amz-checksum-xxhash128" in response.headers:
        out["checksum_xxhash128"] = response.headers["x-amz-checksum-xxhash128"]
    if "x-amz-checksum-type" in response.headers:
        out["checksum_type"] = capo_s3.types.checksum_type.from_xml_text(
            response.headers["x-amz-checksum-type"]
        )
    if "x-amz-server-side-encryption" in response.headers:
        out["server_side_encryption"] = (
            capo_s3.types.server_side_encryption.from_xml_text(
                response.headers["x-amz-server-side-encryption"]
            )
        )
    if "x-amz-version-id" in response.headers:
        out["version_id"] = response.headers["x-amz-version-id"]
    if "x-amz-server-side-encryption-customer-algorithm" in response.headers:
        out["sse_customer_algorithm"] = response.headers[
            "x-amz-server-side-encryption-customer-algorithm"
        ]
    if "x-amz-server-side-encryption-customer-key-MD5" in response.headers:
        out["sse_customer_key_md5"] = response.headers[
            "x-amz-server-side-encryption-customer-key-MD5"
        ]
    if "x-amz-server-side-encryption-aws-kms-key-id" in response.headers:
        out["ssekms_key_id"] = response.headers[
            "x-amz-server-side-encryption-aws-kms-key-id"
        ]
    if "x-amz-server-side-encryption-context" in response.headers:
        out["ssekms_encryption_context"] = response.headers[
            "x-amz-server-side-encryption-context"
        ]
    if "x-amz-server-side-encryption-bucket-key-enabled" in response.headers:
        out["bucket_key_enabled"] = (
            response.headers["x-amz-server-side-encryption-bucket-key-enabled"].lower()
            == "true"
        )
    if "x-amz-object-size" in response.headers:
        out["size"] = int(response.headers["x-amz-object-size"])
    if "x-amz-request-charged" in response.headers:
        out["request_charged"] = capo_s3.types.request_charged.from_xml_text(
            response.headers["x-amz-request-charged"]
        )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_s3.types.put_object_output.PutObjectOutput:
    out: capo_s3.types.put_object_output.PutObjectOutput = {}  # type: ignore[typeddict-item]
    if "x-amz-expiration" in response.headers:
        out["expiration"] = response.headers["x-amz-expiration"]
    if "ETag" in response.headers:
        out["e_tag"] = response.headers["ETag"]
    if "x-amz-checksum-crc32" in response.headers:
        out["checksum_crc32"] = response.headers["x-amz-checksum-crc32"]
    if "x-amz-checksum-crc32c" in response.headers:
        out["checksum_crc32_c"] = response.headers["x-amz-checksum-crc32c"]
    if "x-amz-checksum-crc64nvme" in response.headers:
        out["checksum_crc64_nvme"] = response.headers["x-amz-checksum-crc64nvme"]
    if "x-amz-checksum-sha1" in response.headers:
        out["checksum_sha1"] = response.headers["x-amz-checksum-sha1"]
    if "x-amz-checksum-sha256" in response.headers:
        out["checksum_sha256"] = response.headers["x-amz-checksum-sha256"]
    if "x-amz-checksum-sha512" in response.headers:
        out["checksum_sha512"] = response.headers["x-amz-checksum-sha512"]
    if "x-amz-checksum-md5" in response.headers:
        out["checksum_md5"] = response.headers["x-amz-checksum-md5"]
    if "x-amz-checksum-xxhash64" in response.headers:
        out["checksum_xxhash64"] = response.headers["x-amz-checksum-xxhash64"]
    if "x-amz-checksum-xxhash3" in response.headers:
        out["checksum_xxhash3"] = response.headers["x-amz-checksum-xxhash3"]
    if "x-amz-checksum-xxhash128" in response.headers:
        out["checksum_xxhash128"] = response.headers["x-amz-checksum-xxhash128"]
    if "x-amz-checksum-type" in response.headers:
        out["checksum_type"] = capo_s3.types.checksum_type.from_xml_text(
            response.headers["x-amz-checksum-type"]
        )
    if "x-amz-server-side-encryption" in response.headers:
        out["server_side_encryption"] = (
            capo_s3.types.server_side_encryption.from_xml_text(
                response.headers["x-amz-server-side-encryption"]
            )
        )
    if "x-amz-version-id" in response.headers:
        out["version_id"] = response.headers["x-amz-version-id"]
    if "x-amz-server-side-encryption-customer-algorithm" in response.headers:
        out["sse_customer_algorithm"] = response.headers[
            "x-amz-server-side-encryption-customer-algorithm"
        ]
    if "x-amz-server-side-encryption-customer-key-MD5" in response.headers:
        out["sse_customer_key_md5"] = response.headers[
            "x-amz-server-side-encryption-customer-key-MD5"
        ]
    if "x-amz-server-side-encryption-aws-kms-key-id" in response.headers:
        out["ssekms_key_id"] = response.headers[
            "x-amz-server-side-encryption-aws-kms-key-id"
        ]
    if "x-amz-server-side-encryption-context" in response.headers:
        out["ssekms_encryption_context"] = response.headers[
            "x-amz-server-side-encryption-context"
        ]
    if "x-amz-server-side-encryption-bucket-key-enabled" in response.headers:
        out["bucket_key_enabled"] = (
            response.headers["x-amz-server-side-encryption-bucket-key-enabled"].lower()
            == "true"
        )
    if "x-amz-object-size" in response.headers:
        out["size"] = int(response.headers["x-amz-object-size"])
    if "x-amz-request-charged" in response.headers:
        out["request_charged"] = capo_s3.types.request_charged.from_xml_text(
            response.headers["x-amz-request-charged"]
        )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_s3._auth._signers.Signer | None:
    name_to_schema = {s["name"]: s for s in (auth_schemes or [])}  # noqa: F841
    if (
        options.credentials_provider is not None
        and name_to_schema
        and not name_to_schema.keys() & {"sigv4", "sigv4-s3express", "sigv4a"}
    ):
        raise RuntimeError(
            "Endpoint requires an unsupported auth scheme: " + ", ".join(name_to_schema)
        )
    if options.credentials_provider is not None:
        endpoint_scheme = name_to_schema.get("sigv4") or name_to_schema.get(
            "sigv4-s3express"
        )
        if endpoint_scheme is not None or not name_to_schema:
            sigv4_config = capo_s3._auth._sigv4.build_sigv4_auth_scheme(
                "s3", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_s3._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    if options.credentials_provider is not None:
        sigv4a_config = capo_s3._auth._sigv4a.build_sigv4a_auth_scheme(
            "s3", auth_schemes
        )
        if sigv4a_config is not None:
            return capo_s3._auth._signers.SigV4ASigner(
                options.credentials_provider, auth_scheme=sigv4a_config
            )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_s3.types.put_object_request.PutObjectRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Bucket=input_.get("bucket"),
            Region=options.region,
            UseFIPS=options.use_fips,
            UseDualStack=options.use_dual_stack,
            Endpoint=options.endpoint,
            ForcePathStyle=options.force_path_style,
            Accelerate=options.accelerate,
            UseGlobalEndpoint=options.use_global_endpoint,
            UseObjectLambdaEndpoint=options.use_object_lambda_endpoint,
            Key=input_.get("key"),
            Prefix=options.prefix,
            CopySource=options.copy_source,
            DisableAccessPoints=options.disable_access_points,
            DisableMultiRegionAccessPoints=options.disable_multi_region_access_points,
            UseArnRegion=options.use_arn_region,
            UseS3ExpressControlEndpoint=options.use_s3_express_control_endpoint,
            DisableS3ExpressSessionAuth=options.disable_s3_express_session_auth,
        )
    )  # noqa: F841
    import capo_s3._protocol.serialize
    import capo_s3.types.checksum_algorithm
    import capo_s3.types.object_canned_acl
    import capo_s3.types.object_lock_event_hold
    import capo_s3.types.object_lock_legal_hold_status
    import capo_s3.types.object_lock_mode
    import capo_s3.types.request_payer
    import capo_s3.types.server_side_encryption
    import capo_s3.types.storage_class

    url = endpoint.url.rstrip("/") + "/{Key+}?x-id=PutObject"
    url = url.replace("{Key+}", quote(input_["key"], safe="/"))
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    if "metadata" in input_:
        for k, v in input_["metadata"].items():
            headers["x-amz-meta-" + k] = v
    if "acl" in input_:
        headers["x-amz-acl"] = capo_s3.types.object_canned_acl.to_xml_text(
            input_["acl"]
        )
    if "cache_control" in input_:
        headers["Cache-Control"] = input_["cache_control"]
    if "content_disposition" in input_:
        headers["Content-Disposition"] = input_["content_disposition"]
    if "content_encoding" in input_:
        headers["Content-Encoding"] = input_["content_encoding"]
    if "content_language" in input_:
        headers["Content-Language"] = input_["content_language"]
    if "content_length" in input_:
        headers["Content-Length"] = str(input_["content_length"])
    if "content_md5" in input_:
        headers["Content-MD5"] = input_["content_md5"]
    if "content_type" in input_:
        headers["Content-Type"] = input_["content_type"]
    if "checksum_algorithm" in input_:
        headers["x-amz-sdk-checksum-algorithm"] = (
            capo_s3.types.checksum_algorithm.to_xml_text(input_["checksum_algorithm"])
        )
    if "checksum_crc32" in input_:
        headers["x-amz-checksum-crc32"] = input_["checksum_crc32"]
    if "checksum_crc32_c" in input_:
        headers["x-amz-checksum-crc32c"] = input_["checksum_crc32_c"]
    if "checksum_crc64_nvme" in input_:
        headers["x-amz-checksum-crc64nvme"] = input_["checksum_crc64_nvme"]
    if "checksum_sha1" in input_:
        headers["x-amz-checksum-sha1"] = input_["checksum_sha1"]
    if "checksum_sha256" in input_:
        headers["x-amz-checksum-sha256"] = input_["checksum_sha256"]
    if "checksum_sha512" in input_:
        headers["x-amz-checksum-sha512"] = input_["checksum_sha512"]
    if "checksum_md5" in input_:
        headers["x-amz-checksum-md5"] = input_["checksum_md5"]
    if "checksum_xxhash64" in input_:
        headers["x-amz-checksum-xxhash64"] = input_["checksum_xxhash64"]
    if "checksum_xxhash3" in input_:
        headers["x-amz-checksum-xxhash3"] = input_["checksum_xxhash3"]
    if "checksum_xxhash128" in input_:
        headers["x-amz-checksum-xxhash128"] = input_["checksum_xxhash128"]
    if "expires" in input_:
        headers["Expires"] = input_["expires"]
    if "if_match" in input_:
        headers["If-Match"] = input_["if_match"]
    if "if_none_match" in input_:
        headers["If-None-Match"] = input_["if_none_match"]
    if "grant_full_control" in input_:
        headers["x-amz-grant-full-control"] = input_["grant_full_control"]
    if "grant_read" in input_:
        headers["x-amz-grant-read"] = input_["grant_read"]
    if "grant_read_acp" in input_:
        headers["x-amz-grant-read-acp"] = input_["grant_read_acp"]
    if "grant_write_acp" in input_:
        headers["x-amz-grant-write-acp"] = input_["grant_write_acp"]
    if "write_offset_bytes" in input_:
        headers["x-amz-write-offset-bytes"] = str(input_["write_offset_bytes"])
    if "server_side_encryption" in input_:
        headers["x-amz-server-side-encryption"] = (
            capo_s3.types.server_side_encryption.to_xml_text(
                input_["server_side_encryption"]
            )
        )
    if "storage_class" in input_:
        headers["x-amz-storage-class"] = capo_s3.types.storage_class.to_xml_text(
            input_["storage_class"]
        )
    if "website_redirect_location" in input_:
        headers["x-amz-website-redirect-location"] = input_["website_redirect_location"]
    if "sse_customer_algorithm" in input_:
        headers["x-amz-server-side-encryption-customer-algorithm"] = input_[
            "sse_customer_algorithm"
        ]
    if "sse_customer_key" in input_:
        headers["x-amz-server-side-encryption-customer-key"] = input_[
            "sse_customer_key"
        ]
    if "sse_customer_key_md5" in input_:
        headers["x-amz-server-side-encryption-customer-key-MD5"] = input_[
            "sse_customer_key_md5"
        ]
    if "ssekms_key_id" in input_:
        headers["x-amz-server-side-encryption-aws-kms-key-id"] = input_["ssekms_key_id"]
    if "ssekms_encryption_context" in input_:
        headers["x-amz-server-side-encryption-context"] = input_[
            "ssekms_encryption_context"
        ]
    if "bucket_key_enabled" in input_:
        headers["x-amz-server-side-encryption-bucket-key-enabled"] = (
            "true" if input_["bucket_key_enabled"] else "false"
        )
    if "request_payer" in input_:
        headers["x-amz-request-payer"] = capo_s3.types.request_payer.to_xml_text(
            input_["request_payer"]
        )
    if "tagging" in input_:
        headers["x-amz-tagging"] = input_["tagging"]
    if "object_lock_mode" in input_:
        headers["x-amz-object-lock-mode"] = capo_s3.types.object_lock_mode.to_xml_text(
            input_["object_lock_mode"]
        )
    if "object_lock_retain_until_date" in input_:
        headers["x-amz-object-lock-retain-until-date"] = (
            capo_s3._protocol.serialize.fmt_date_time(
                input_["object_lock_retain_until_date"]
            )
        )
    if "object_lock_legal_hold_status" in input_:
        headers["x-amz-object-lock-legal-hold"] = (
            capo_s3.types.object_lock_legal_hold_status.to_xml_text(
                input_["object_lock_legal_hold_status"]
            )
        )
    if "object_lock_event_hold" in input_:
        headers["x-amz-object-lock-event-hold"] = (
            capo_s3.types.object_lock_event_hold.to_xml_text(
                input_["object_lock_event_hold"]
            )
        )
    if "object_lock_event_hold_duration_days" in input_:
        headers["x-amz-object-lock-event-hold-duration-days"] = str(
            input_["object_lock_event_hold_duration_days"]
        )
    if "object_lock_event_hold_duration_years" in input_:
        headers["x-amz-object-lock-event-hold-duration-years"] = str(
            input_["object_lock_event_hold_duration_years"]
        )
    if "expected_bucket_owner" in input_:
        headers["x-amz-expected-bucket-owner"] = input_["expected_bucket_owner"]
    body = input_.get("body", b"")
    if "content-type" not in [header.lower() for header in headers]:
        headers["content-type"] = "application/octet-stream"
    if isinstance(body, capo_s3._body.Body):
        body = cast(capo_s3._body.Body[Iterator[bytes]], body)
        stream = body.stream
        if stream is None:
            rebuilt = body.rebuild()
            if rebuilt is None:
                raise RuntimeError("streaming body could not be rebuilt")
            stream, _ = rebuilt
        if "content-length" not in [header.lower() for header in headers]:
            headers["Content-Length"] = str(body.length)
        body = stream
    if isinstance(body, capo_s3._iter.StaticAnyIterator):
        body = cast(bytes, body.content)
    if not isinstance(body, bytes) and "content-length" not in [
        header.lower() for header in headers
    ]:
        raise ValueError("Content-Length is required for streaming input")
    if "checksum_algorithm" in input_:
        if not capo_s3._checksums.set_request_checksum(
            headers, body, input_.get("checksum_algorithm")
        ):
            body = capo_s3._checksums.trailing_checksum(
                headers, cast(Iterator[bytes], body), input_.get("checksum_algorithm")
            )
    signer = (
        None
        if options.anonymous
        else get_signer(options, auth_schemes=endpoint.properties.get("authSchemes"))
    )
    normalized_url = zapros.URL(url)
    for k, v in params:
        normalized_url.search_params.append(k, v)
    return zapros.Request(
        normalized_url, "PUT", headers=headers, body=body, context={"signer": signer}
    )


async def async_build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_s3.types.put_object_request.PutObjectRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Bucket=input_.get("bucket"),
            Region=options.region,
            UseFIPS=options.use_fips,
            UseDualStack=options.use_dual_stack,
            Endpoint=options.endpoint,
            ForcePathStyle=options.force_path_style,
            Accelerate=options.accelerate,
            UseGlobalEndpoint=options.use_global_endpoint,
            UseObjectLambdaEndpoint=options.use_object_lambda_endpoint,
            Key=input_.get("key"),
            Prefix=options.prefix,
            CopySource=options.copy_source,
            DisableAccessPoints=options.disable_access_points,
            DisableMultiRegionAccessPoints=options.disable_multi_region_access_points,
            UseArnRegion=options.use_arn_region,
            UseS3ExpressControlEndpoint=options.use_s3_express_control_endpoint,
            DisableS3ExpressSessionAuth=options.disable_s3_express_session_auth,
        )
    )  # noqa: F841
    import capo_s3._protocol.serialize
    import capo_s3.types.checksum_algorithm
    import capo_s3.types.object_canned_acl
    import capo_s3.types.object_lock_event_hold
    import capo_s3.types.object_lock_legal_hold_status
    import capo_s3.types.object_lock_mode
    import capo_s3.types.request_payer
    import capo_s3.types.server_side_encryption
    import capo_s3.types.storage_class

    url = endpoint.url.rstrip("/") + "/{Key+}?x-id=PutObject"
    url = url.replace("{Key+}", quote(input_["key"], safe="/"))
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    if "metadata" in input_:
        for k, v in input_["metadata"].items():
            headers["x-amz-meta-" + k] = v
    if "acl" in input_:
        headers["x-amz-acl"] = capo_s3.types.object_canned_acl.to_xml_text(
            input_["acl"]
        )
    if "cache_control" in input_:
        headers["Cache-Control"] = input_["cache_control"]
    if "content_disposition" in input_:
        headers["Content-Disposition"] = input_["content_disposition"]
    if "content_encoding" in input_:
        headers["Content-Encoding"] = input_["content_encoding"]
    if "content_language" in input_:
        headers["Content-Language"] = input_["content_language"]
    if "content_length" in input_:
        headers["Content-Length"] = str(input_["content_length"])
    if "content_md5" in input_:
        headers["Content-MD5"] = input_["content_md5"]
    if "content_type" in input_:
        headers["Content-Type"] = input_["content_type"]
    if "checksum_algorithm" in input_:
        headers["x-amz-sdk-checksum-algorithm"] = (
            capo_s3.types.checksum_algorithm.to_xml_text(input_["checksum_algorithm"])
        )
    if "checksum_crc32" in input_:
        headers["x-amz-checksum-crc32"] = input_["checksum_crc32"]
    if "checksum_crc32_c" in input_:
        headers["x-amz-checksum-crc32c"] = input_["checksum_crc32_c"]
    if "checksum_crc64_nvme" in input_:
        headers["x-amz-checksum-crc64nvme"] = input_["checksum_crc64_nvme"]
    if "checksum_sha1" in input_:
        headers["x-amz-checksum-sha1"] = input_["checksum_sha1"]
    if "checksum_sha256" in input_:
        headers["x-amz-checksum-sha256"] = input_["checksum_sha256"]
    if "checksum_sha512" in input_:
        headers["x-amz-checksum-sha512"] = input_["checksum_sha512"]
    if "checksum_md5" in input_:
        headers["x-amz-checksum-md5"] = input_["checksum_md5"]
    if "checksum_xxhash64" in input_:
        headers["x-amz-checksum-xxhash64"] = input_["checksum_xxhash64"]
    if "checksum_xxhash3" in input_:
        headers["x-amz-checksum-xxhash3"] = input_["checksum_xxhash3"]
    if "checksum_xxhash128" in input_:
        headers["x-amz-checksum-xxhash128"] = input_["checksum_xxhash128"]
    if "expires" in input_:
        headers["Expires"] = input_["expires"]
    if "if_match" in input_:
        headers["If-Match"] = input_["if_match"]
    if "if_none_match" in input_:
        headers["If-None-Match"] = input_["if_none_match"]
    if "grant_full_control" in input_:
        headers["x-amz-grant-full-control"] = input_["grant_full_control"]
    if "grant_read" in input_:
        headers["x-amz-grant-read"] = input_["grant_read"]
    if "grant_read_acp" in input_:
        headers["x-amz-grant-read-acp"] = input_["grant_read_acp"]
    if "grant_write_acp" in input_:
        headers["x-amz-grant-write-acp"] = input_["grant_write_acp"]
    if "write_offset_bytes" in input_:
        headers["x-amz-write-offset-bytes"] = str(input_["write_offset_bytes"])
    if "server_side_encryption" in input_:
        headers["x-amz-server-side-encryption"] = (
            capo_s3.types.server_side_encryption.to_xml_text(
                input_["server_side_encryption"]
            )
        )
    if "storage_class" in input_:
        headers["x-amz-storage-class"] = capo_s3.types.storage_class.to_xml_text(
            input_["storage_class"]
        )
    if "website_redirect_location" in input_:
        headers["x-amz-website-redirect-location"] = input_["website_redirect_location"]
    if "sse_customer_algorithm" in input_:
        headers["x-amz-server-side-encryption-customer-algorithm"] = input_[
            "sse_customer_algorithm"
        ]
    if "sse_customer_key" in input_:
        headers["x-amz-server-side-encryption-customer-key"] = input_[
            "sse_customer_key"
        ]
    if "sse_customer_key_md5" in input_:
        headers["x-amz-server-side-encryption-customer-key-MD5"] = input_[
            "sse_customer_key_md5"
        ]
    if "ssekms_key_id" in input_:
        headers["x-amz-server-side-encryption-aws-kms-key-id"] = input_["ssekms_key_id"]
    if "ssekms_encryption_context" in input_:
        headers["x-amz-server-side-encryption-context"] = input_[
            "ssekms_encryption_context"
        ]
    if "bucket_key_enabled" in input_:
        headers["x-amz-server-side-encryption-bucket-key-enabled"] = (
            "true" if input_["bucket_key_enabled"] else "false"
        )
    if "request_payer" in input_:
        headers["x-amz-request-payer"] = capo_s3.types.request_payer.to_xml_text(
            input_["request_payer"]
        )
    if "tagging" in input_:
        headers["x-amz-tagging"] = input_["tagging"]
    if "object_lock_mode" in input_:
        headers["x-amz-object-lock-mode"] = capo_s3.types.object_lock_mode.to_xml_text(
            input_["object_lock_mode"]
        )
    if "object_lock_retain_until_date" in input_:
        headers["x-amz-object-lock-retain-until-date"] = (
            capo_s3._protocol.serialize.fmt_date_time(
                input_["object_lock_retain_until_date"]
            )
        )
    if "object_lock_legal_hold_status" in input_:
        headers["x-amz-object-lock-legal-hold"] = (
            capo_s3.types.object_lock_legal_hold_status.to_xml_text(
                input_["object_lock_legal_hold_status"]
            )
        )
    if "object_lock_event_hold" in input_:
        headers["x-amz-object-lock-event-hold"] = (
            capo_s3.types.object_lock_event_hold.to_xml_text(
                input_["object_lock_event_hold"]
            )
        )
    if "object_lock_event_hold_duration_days" in input_:
        headers["x-amz-object-lock-event-hold-duration-days"] = str(
            input_["object_lock_event_hold_duration_days"]
        )
    if "object_lock_event_hold_duration_years" in input_:
        headers["x-amz-object-lock-event-hold-duration-years"] = str(
            input_["object_lock_event_hold_duration_years"]
        )
    if "expected_bucket_owner" in input_:
        headers["x-amz-expected-bucket-owner"] = input_["expected_bucket_owner"]
    body = input_.get("body", b"")
    if "content-type" not in [header.lower() for header in headers]:
        headers["content-type"] = "application/octet-stream"
    if isinstance(body, capo_s3._body.Body):
        body = cast(capo_s3._body.Body[AsyncIterator[bytes]], body)
        stream = body.stream
        if stream is None:
            rebuilt = await body.arebuild()
            if rebuilt is None:
                raise RuntimeError("streaming body could not be rebuilt")
            stream, _ = rebuilt
        if "content-length" not in [header.lower() for header in headers]:
            headers["Content-Length"] = str(body.length)
        body = stream
    if isinstance(body, capo_s3._iter.StaticAnyIterator):
        body = cast(bytes, body.content)
    if not isinstance(body, bytes) and "content-length" not in [
        header.lower() for header in headers
    ]:
        raise ValueError("Content-Length is required for streaming input")
    if "checksum_algorithm" in input_:
        if not capo_s3._checksums.set_request_checksum(
            headers, body, input_.get("checksum_algorithm")
        ):
            body = capo_s3._checksums.trailing_checksum(
                headers,
                cast(AsyncIterator[bytes], body),
                input_.get("checksum_algorithm"),
            )
    signer = (
        None
        if options.anonymous
        else get_signer(options, auth_schemes=endpoint.properties.get("authSchemes"))
    )
    normalized_url = zapros.URL(url)
    for k, v in params:
        normalized_url.search_params.append(k, v)
    return zapros.Request(
        normalized_url, "PUT", headers=headers, body=body, context={"signer": signer}
    )


def put_object(
    options: OperationOptions, input_: capo_s3.types.put_object_request.PutObjectRequest
) -> tuple[capo_s3.types.put_object_output.PutObjectOutput, zapros.Response]:
    response = options.client.handler.handle(build_request(options, input_))
    try:
        if response.status >= 300:
            response.read()
            raise_error(response, handle_error)
        return handle_response(response), response
    except BaseException:
        response.close()
        raise


async def async_put_object(
    options: AsyncOperationOptions,
    input_: capo_s3.types.put_object_request.PutObjectRequest,
) -> tuple[capo_s3.types.put_object_output.PutObjectOutput, zapros.Response]:
    response = await options.client.handler.ahandle(
        await async_build_request(options, input_)
    )
    try:
        if response.status >= 300:
            await response.aread()
            raise_error(response, handle_error)
        return await async_handle_response(response), response
    except BaseException:
        await response.aclose()
        raise
