"""Generated from Smithy shape ``com.amazonaws.medialive#DescribeInputDeviceThumbnail``."""

from __future__ import annotations

import json
from email.utils import parsedate_to_datetime as _parse_http_date
from typing import Any, cast
from urllib.parse import quote

import zapros
from typing_extensions import Never

import capo_medialive._auth._signers
import capo_medialive._auth._sigv4
import capo_medialive._protocol.eventstream
import capo_medialive.errors.bad_gateway_exception
import capo_medialive.errors.bad_request_exception
import capo_medialive.errors.forbidden_exception
import capo_medialive.errors.gateway_timeout_exception
import capo_medialive.errors.internal_server_error_exception
import capo_medialive.errors.not_found_exception
import capo_medialive.errors.too_many_requests_exception
import capo_medialive.types.__timestamp
import capo_medialive.types.accept_header
import capo_medialive.types.content_type
import capo_medialive.types.describe_input_device_thumbnail_request
import capo_medialive.types.describe_input_device_thumbnail_response
import capo_medialive.types.input_device_thumbnail
from capo_medialive._protocol.errors import parse_error_metadata_json
from capo_medialive._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_medialive._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_medialive.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "BadGatewayException":
            raise capo_medialive.errors.bad_gateway_exception.BadGatewayException._from_json(
                data, message, response=response
            )
        case "BadRequestException":
            raise capo_medialive.errors.bad_request_exception.BadRequestException._from_json(
                data, message, response=response
            )
        case "ForbiddenException":
            raise capo_medialive.errors.forbidden_exception.ForbiddenException._from_json(
                data, message, response=response
            )
        case "GatewayTimeoutException":
            raise capo_medialive.errors.gateway_timeout_exception.GatewayTimeoutException._from_json(
                data, message, response=response
            )
        case "InternalServerErrorException":
            raise capo_medialive.errors.internal_server_error_exception.InternalServerErrorException._from_json(
                data, message, response=response
            )
        case "NotFoundException":
            raise capo_medialive.errors.not_found_exception.NotFoundException._from_json(
                data, message, response=response
            )
        case "TooManyRequestsException":
            raise capo_medialive.errors.too_many_requests_exception.TooManyRequestsException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_medialive.types.describe_input_device_thumbnail_response.DescribeInputDeviceThumbnailResponse:
    _iter = cast(Any, response.iter_raw())
    out: capo_medialive.types.describe_input_device_thumbnail_response.DescribeInputDeviceThumbnailResponse = {
        "body": _iter
    }  # type: ignore[reportAssignmentType]
    if "Content-Type" in response.headers:
        out["content_type"] = capo_medialive.types.content_type._deserialize_json(
            response.headers["Content-Type"]
        )
    if "Content-Length" in response.headers:
        out["content_length"] = int(response.headers["Content-Length"])
    if "ETag" in response.headers:
        out["e_tag"] = response.headers["ETag"]
    if "Last-Modified" in response.headers:
        out["last_modified"] = _parse_http_date(response.headers["Last-Modified"])
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_medialive.types.describe_input_device_thumbnail_response.DescribeInputDeviceThumbnailResponse:
    _iter = cast(Any, response.async_iter_raw())
    out: capo_medialive.types.describe_input_device_thumbnail_response.DescribeInputDeviceThumbnailResponse = {
        "body": _iter
    }  # type: ignore[reportAssignmentType]
    if "Content-Type" in response.headers:
        out["content_type"] = capo_medialive.types.content_type._deserialize_json(
            response.headers["Content-Type"]
        )
    if "Content-Length" in response.headers:
        out["content_length"] = int(response.headers["Content-Length"])
    if "ETag" in response.headers:
        out["e_tag"] = response.headers["ETag"]
    if "Last-Modified" in response.headers:
        out["last_modified"] = _parse_http_date(response.headers["Last-Modified"])
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_medialive._auth._signers.Signer | None:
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
            sigv4_config = capo_medialive._auth._sigv4.build_sigv4_auth_scheme(
                "medialive", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_medialive._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_medialive.types.describe_input_device_thumbnail_request.DescribeInputDeviceThumbnailRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    import capo_medialive.types.accept_header

    url = endpoint.url.rstrip("/") + "/prod/inputDevices/{InputDeviceId}/thumbnailData"
    url = url.replace("{InputDeviceId}", quote(input_["input_device_id"], safe=""))
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    if "accept" in input_:
        headers["accept"] = capo_medialive.types.accept_header._serialize_json(
            input_["accept"]
        )
    body: bytes | None = None
    signer = (
        None
        if options.anonymous
        else get_signer(options, auth_schemes=endpoint.properties.get("authSchemes"))
    )
    normalized_url = zapros.URL(url)
    for k, v in params:
        normalized_url.search_params.append(k, v)
    return zapros.Request(
        normalized_url, "GET", headers=headers, body=body, context={"signer": signer}
    )


def describe_input_device_thumbnail(
    options: OperationOptions,
    input_: capo_medialive.types.describe_input_device_thumbnail_request.DescribeInputDeviceThumbnailRequest,
) -> tuple[
    capo_medialive.types.describe_input_device_thumbnail_response.DescribeInputDeviceThumbnailResponse,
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


async def async_describe_input_device_thumbnail(
    options: AsyncOperationOptions,
    input_: capo_medialive.types.describe_input_device_thumbnail_request.DescribeInputDeviceThumbnailRequest,
) -> tuple[
    capo_medialive.types.describe_input_device_thumbnail_response.DescribeInputDeviceThumbnailResponse,
    zapros.Response,
]:
    response = await options.client.handler.ahandle(build_request(options, input_))
    try:
        if response.status >= 300:
            await response.aread()
            raise_error(response, handle_error)
        return await async_handle_response(response), response
    except BaseException:
        await response.aclose()
        raise
