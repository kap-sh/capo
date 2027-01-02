"""Generated from Smithy shape ``com.amazonaws.omics#UploadReadSetPart``."""

from __future__ import annotations

import json
from collections.abc import AsyncIterator, Iterator
from typing import Any, cast
from urllib.parse import quote

import zapros
from typing_extensions import Never

import capo_omics._auth._signers
import capo_omics._auth._sigv4
import capo_omics._body
import capo_omics._protocol.eventstream
import capo_omics.errors.access_denied_exception
import capo_omics.errors.internal_server_exception
import capo_omics.errors.not_supported_operation_exception
import capo_omics.errors.request_timeout_exception
import capo_omics.errors.resource_not_found_exception
import capo_omics.errors.service_quota_exceeded_exception
import capo_omics.errors.throttling_exception
import capo_omics.errors.validation_exception
import capo_omics.types.read_set_part_streaming_blob
import capo_omics.types.upload_read_set_part_request
import capo_omics.types.upload_read_set_part_response
from capo_omics._protocol.errors import parse_error_metadata_json
from capo_omics._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_omics._rule_engine._endpoint_runtime import add_host_prefix
from capo_omics._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_omics.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_omics.errors.access_denied_exception.AccessDeniedException._from_json(
                data, message, response=response
            )
        case "InternalServerException":
            raise capo_omics.errors.internal_server_exception.InternalServerException._from_json(
                data, message, response=response
            )
        case "NotSupportedOperationException":
            raise capo_omics.errors.not_supported_operation_exception.NotSupportedOperationException._from_json(
                data, message, response=response
            )
        case "RequestTimeoutException":
            raise capo_omics.errors.request_timeout_exception.RequestTimeoutException._from_json(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_omics.errors.resource_not_found_exception.ResourceNotFoundException._from_json(
                data, message, response=response
            )
        case "ServiceQuotaExceededException":
            raise capo_omics.errors.service_quota_exceeded_exception.ServiceQuotaExceededException._from_json(
                data, message, response=response
            )
        case "ThrottlingException":
            raise capo_omics.errors.throttling_exception.ThrottlingException._from_json(
                data, message, response=response
            )
        case "ValidationException":
            raise capo_omics.errors.validation_exception.ValidationException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_omics.types.upload_read_set_part_response.UploadReadSetPartResponse:
    out: capo_omics.types.upload_read_set_part_response.UploadReadSetPartResponse = (
        capo_omics.types.upload_read_set_part_response._deserialize_json(
            json.loads(response.read() or b"{}")
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_omics.types.upload_read_set_part_response.UploadReadSetPartResponse:
    out: capo_omics.types.upload_read_set_part_response.UploadReadSetPartResponse = (
        capo_omics.types.upload_read_set_part_response._deserialize_json(
            json.loads(await response.aread() or b"{}")
        )
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_omics._auth._signers.Signer | None:
    name_to_schema = {s["name"]: s for s in (auth_schemes or [])}  # noqa: F841
    if (
        options.credentials_provider is not None
        and name_to_schema
        and not name_to_schema.keys() & {"sigv4", "sigv4-s3express"}
    ):
        raise RuntimeError(
            "Endpoint requires an unsupported auth scheme: " + ", ".join(name_to_schema)
        )
    if options.credentials_provider is not None:
        endpoint_scheme = name_to_schema.get("sigv4") or name_to_schema.get(
            "sigv4-s3express"
        )
        if endpoint_scheme is not None or not name_to_schema:
            sigv4_config = capo_omics._auth._sigv4.build_sigv4_auth_scheme(
                "omics", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_omics._auth._signers.SigV4Signer(
                    options.credentials_provider,
                    auth_scheme=sigv4_config,
                    unsigned_payload=True,
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_omics.types.upload_read_set_part_request.UploadReadSetPartRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    url = add_host_prefix(endpoint.url, "storage-")
    url = url.rstrip("/") + "/sequencestore/{sequenceStoreId}/upload/{uploadId}/part"
    url = url.replace("{sequenceStoreId}", quote(input_["sequence_store_id"], safe=""))
    url = url.replace("{uploadId}", quote(input_["upload_id"], safe=""))
    params: list[tuple[str, str]] = []
    if "part_source" in input_:
        params.append(("partSource", input_["part_source"]))
    if "part_number" in input_:
        params.append(("partNumber", str(input_["part_number"])))
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    body = input_["payload"]
    if "content-type" not in [header.lower() for header in headers]:
        headers["content-type"] = "application/octet-stream"
    if isinstance(body, capo_omics._body.Body):
        body = cast(capo_omics._body.Body[Iterator[bytes]], body)
        stream = body.stream
        if stream is None:
            rebuilt = body.rebuild()
            if rebuilt is None:
                raise RuntimeError("streaming body could not be rebuilt")
            stream, _ = rebuilt
        if "content-length" not in [header.lower() for header in headers]:
            headers["Content-Length"] = str(body.length)
        body = stream
    if isinstance(body, capo_omics._iter.StaticAnyIterator):
        body = cast(bytes, body.content)
    if not isinstance(body, bytes) and "content-length" not in [
        header.lower() for header in headers
    ]:
        raise ValueError("Content-Length is required for streaming input")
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
    input_: capo_omics.types.upload_read_set_part_request.UploadReadSetPartRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    url = add_host_prefix(endpoint.url, "storage-")
    url = url.rstrip("/") + "/sequencestore/{sequenceStoreId}/upload/{uploadId}/part"
    url = url.replace("{sequenceStoreId}", quote(input_["sequence_store_id"], safe=""))
    url = url.replace("{uploadId}", quote(input_["upload_id"], safe=""))
    params: list[tuple[str, str]] = []
    if "part_source" in input_:
        params.append(("partSource", input_["part_source"]))
    if "part_number" in input_:
        params.append(("partNumber", str(input_["part_number"])))
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    body = input_["payload"]
    if "content-type" not in [header.lower() for header in headers]:
        headers["content-type"] = "application/octet-stream"
    if isinstance(body, capo_omics._body.Body):
        body = cast(capo_omics._body.Body[AsyncIterator[bytes]], body)
        stream = body.stream
        if stream is None:
            rebuilt = await body.arebuild()
            if rebuilt is None:
                raise RuntimeError("streaming body could not be rebuilt")
            stream, _ = rebuilt
        if "content-length" not in [header.lower() for header in headers]:
            headers["Content-Length"] = str(body.length)
        body = stream
    if isinstance(body, capo_omics._iter.StaticAnyIterator):
        body = cast(bytes, body.content)
    if not isinstance(body, bytes) and "content-length" not in [
        header.lower() for header in headers
    ]:
        raise ValueError("Content-Length is required for streaming input")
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


def upload_read_set_part(
    options: OperationOptions,
    input_: capo_omics.types.upload_read_set_part_request.UploadReadSetPartRequest,
) -> tuple[
    capo_omics.types.upload_read_set_part_response.UploadReadSetPartResponse,
    zapros.Response,
]:
    response = options.client.handler.handle(build_request(options, input_))
    try:
        if response.status >= 300:
            response.read()
            raise_error(response, handle_error)
        return handle_response(response), response
    except BaseException:
        response.close()
        raise


async def async_upload_read_set_part(
    options: AsyncOperationOptions,
    input_: capo_omics.types.upload_read_set_part_request.UploadReadSetPartRequest,
) -> tuple[
    capo_omics.types.upload_read_set_part_response.UploadReadSetPartResponse,
    zapros.Response,
]:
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
