"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#ExportApi``."""

from __future__ import annotations

import json
from typing import Any
from urllib.parse import quote

import zapros
from typing_extensions import Never

import capo_apigatewayv2._auth._signers
import capo_apigatewayv2._auth._sigv4
import capo_apigatewayv2._protocol.eventstream
import capo_apigatewayv2.errors.bad_request_exception
import capo_apigatewayv2.errors.not_found_exception
import capo_apigatewayv2.errors.too_many_requests_exception
import capo_apigatewayv2.types.export_api_request
import capo_apigatewayv2.types.export_api_response
import capo_apigatewayv2.types.exported_api
from capo_apigatewayv2._protocol.errors import parse_error_metadata_json
from capo_apigatewayv2._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_apigatewayv2._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_apigatewayv2.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "BadRequestException":
            raise capo_apigatewayv2.errors.bad_request_exception.BadRequestException._from_json(
                data, message, response=response
            )
        case "NotFoundException":
            raise capo_apigatewayv2.errors.not_found_exception.NotFoundException._from_json(
                data, message, response=response
            )
        case "TooManyRequestsException":
            raise capo_apigatewayv2.errors.too_many_requests_exception.TooManyRequestsException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_apigatewayv2.types.export_api_response.ExportApiResponse:
    payload = b"".join(response.iter_raw())
    out: capo_apigatewayv2.types.export_api_response.ExportApiResponse = {}  # type: ignore[typeddict-item]
    if payload:
        out["body"] = payload
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_apigatewayv2.types.export_api_response.ExportApiResponse:
    payload = b"".join([chunk async for chunk in response.async_iter_raw()])
    out: capo_apigatewayv2.types.export_api_response.ExportApiResponse = {}  # type: ignore[typeddict-item]
    if payload:
        out["body"] = payload
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_apigatewayv2._auth._signers.Signer | None:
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
            sigv4_config = capo_apigatewayv2._auth._sigv4.build_sigv4_auth_scheme(
                "apigateway", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_apigatewayv2._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_apigatewayv2.types.export_api_request.ExportApiRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/v2/apis/{ApiId}/exports/{Specification}"
    url = url.replace("{ApiId}", quote(input_["api_id"], safe=""))
    url = url.replace("{Specification}", quote(input_["specification"], safe=""))
    params: list[tuple[str, str]] = []
    if "export_version" in input_:
        params.append(("exportVersion", input_["export_version"]))
    if "include_extensions" in input_:
        params.append(
            ("includeExtensions", "true" if input_["include_extensions"] else "false")
        )
    if "output_type" in input_:
        params.append(("outputType", input_["output_type"]))
    if "stage_name" in input_:
        params.append(("stageName", input_["stage_name"]))
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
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


def export_api(
    options: OperationOptions,
    input_: capo_apigatewayv2.types.export_api_request.ExportApiRequest,
) -> tuple[
    capo_apigatewayv2.types.export_api_response.ExportApiResponse, zapros.Response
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


async def async_export_api(
    options: AsyncOperationOptions,
    input_: capo_apigatewayv2.types.export_api_request.ExportApiRequest,
) -> tuple[
    capo_apigatewayv2.types.export_api_response.ExportApiResponse, zapros.Response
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
