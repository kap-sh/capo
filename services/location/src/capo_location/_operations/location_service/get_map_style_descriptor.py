"""Generated from Smithy shape ``com.amazonaws.location#GetMapStyleDescriptor``."""

from __future__ import annotations

import json
from typing import Any
from urllib.parse import quote

import zapros
from typing_extensions import Never

import capo_location._auth._signers
import capo_location._auth._sigv4
import capo_location._protocol.eventstream
import capo_location.errors.access_denied_exception
import capo_location.errors.internal_server_exception
import capo_location.errors.resource_not_found_exception
import capo_location.errors.throttling_exception
import capo_location.errors.validation_exception
import capo_location.types.get_map_style_descriptor_request
import capo_location.types.get_map_style_descriptor_response
from capo_location._protocol.errors import parse_error_metadata_json
from capo_location._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_location._rule_engine._endpoint_runtime import add_host_prefix
from capo_location._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_location.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_location.errors.access_denied_exception.AccessDeniedException._from_json(
                data, message, response=response
            )
        case "InternalServerException":
            raise capo_location.errors.internal_server_exception.InternalServerException._from_json(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_location.errors.resource_not_found_exception.ResourceNotFoundException._from_json(
                data, message, response=response
            )
        case "ThrottlingException":
            raise capo_location.errors.throttling_exception.ThrottlingException._from_json(
                data, message, response=response
            )
        case "ValidationException":
            raise capo_location.errors.validation_exception.ValidationException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> (
    capo_location.types.get_map_style_descriptor_response.GetMapStyleDescriptorResponse
):
    payload = b"".join(response.iter_raw())
    out: capo_location.types.get_map_style_descriptor_response.GetMapStyleDescriptorResponse = {}  # type: ignore[typeddict-item]
    if payload:
        out["blob"] = payload
    if "Content-Type" in response.headers:
        out["content_type"] = response.headers["Content-Type"]
    if "Cache-Control" in response.headers:
        out["cache_control"] = response.headers["Cache-Control"]
    return out


async def async_handle_response(
    response: zapros.Response,
) -> (
    capo_location.types.get_map_style_descriptor_response.GetMapStyleDescriptorResponse
):
    payload = b"".join([chunk async for chunk in response.async_iter_raw()])
    out: capo_location.types.get_map_style_descriptor_response.GetMapStyleDescriptorResponse = {}  # type: ignore[typeddict-item]
    if payload:
        out["blob"] = payload
    if "Content-Type" in response.headers:
        out["content_type"] = response.headers["Content-Type"]
    if "Cache-Control" in response.headers:
        out["cache_control"] = response.headers["Cache-Control"]
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_location._auth._signers.Signer | None:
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
            sigv4_config = capo_location._auth._sigv4.build_sigv4_auth_scheme(
                "geo", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_location._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_location.types.get_map_style_descriptor_request.GetMapStyleDescriptorRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    url = add_host_prefix(endpoint.url, "maps.")
    url = url.rstrip("/") + "/maps/v0/maps/{MapName}/style-descriptor"
    url = url.replace("{MapName}", quote(input_["map_name"], safe=""))
    params: list[tuple[str, str]] = []
    if "key" in input_:
        params.append(("key", input_["key"]))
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


def get_map_style_descriptor(
    options: OperationOptions,
    input_: capo_location.types.get_map_style_descriptor_request.GetMapStyleDescriptorRequest,
) -> tuple[
    capo_location.types.get_map_style_descriptor_response.GetMapStyleDescriptorResponse,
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


async def async_get_map_style_descriptor(
    options: AsyncOperationOptions,
    input_: capo_location.types.get_map_style_descriptor_request.GetMapStyleDescriptorRequest,
) -> tuple[
    capo_location.types.get_map_style_descriptor_response.GetMapStyleDescriptorResponse,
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
