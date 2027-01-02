"""Generated from Smithy shape ``com.amazonaws.appintegrations#CreateApplication``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_appintegrations._auth._signers
import capo_appintegrations._auth._sigv4
import capo_appintegrations._protocol.eventstream
import capo_appintegrations.errors.access_denied_exception
import capo_appintegrations.errors.duplicate_resource_exception
import capo_appintegrations.errors.internal_service_error
import capo_appintegrations.errors.invalid_request_exception
import capo_appintegrations.errors.resource_quota_exceeded_exception
import capo_appintegrations.errors.throttling_exception
import capo_appintegrations.errors.unsupported_operation_exception
import capo_appintegrations.types.application_config
import capo_appintegrations.types.application_source_config
import capo_appintegrations.types.application_type
import capo_appintegrations.types.auth_config
import capo_appintegrations.types.create_application_request
import capo_appintegrations.types.create_application_response
import capo_appintegrations.types.iframe_config
import capo_appintegrations.types.permission_list
import capo_appintegrations.types.publication_list
import capo_appintegrations.types.subscription_list
import capo_appintegrations.types.tag_map
from capo_appintegrations._protocol.errors import parse_error_metadata_json
from capo_appintegrations._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_appintegrations._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_appintegrations.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_appintegrations.errors.access_denied_exception.AccessDeniedException._from_json(
                data, message, response=response
            )
        case "DuplicateResourceException":
            raise capo_appintegrations.errors.duplicate_resource_exception.DuplicateResourceException._from_json(
                data, message, response=response
            )
        case "InternalServiceError":
            raise capo_appintegrations.errors.internal_service_error.InternalServiceError._from_json(
                data, message, response=response
            )
        case "InvalidRequestException":
            raise capo_appintegrations.errors.invalid_request_exception.InvalidRequestException._from_json(
                data, message, response=response
            )
        case "ResourceQuotaExceededException":
            raise capo_appintegrations.errors.resource_quota_exceeded_exception.ResourceQuotaExceededException._from_json(
                data, message, response=response
            )
        case "ThrottlingException":
            raise capo_appintegrations.errors.throttling_exception.ThrottlingException._from_json(
                data, message, response=response
            )
        case "UnsupportedOperationException":
            raise capo_appintegrations.errors.unsupported_operation_exception.UnsupportedOperationException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_appintegrations.types.create_application_response.CreateApplicationResponse:
    out: capo_appintegrations.types.create_application_response.CreateApplicationResponse = capo_appintegrations.types.create_application_response._deserialize_json(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_appintegrations.types.create_application_response.CreateApplicationResponse:
    out: capo_appintegrations.types.create_application_response.CreateApplicationResponse = capo_appintegrations.types.create_application_response._deserialize_json(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_appintegrations._auth._signers.Signer | None:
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
            sigv4_config = capo_appintegrations._auth._sigv4.build_sigv4_auth_scheme(
                "app-integrations", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_appintegrations._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_appintegrations.types.create_application_request.CreateApplicationRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/applications"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    body: bytes | None = json.dumps(
        capo_appintegrations.types.create_application_request._serialize_json(input_),
        allow_nan=False,
    ).encode()
    headers["content-type"] = "application/json"
    signer = (
        None
        if options.anonymous
        else get_signer(options, auth_schemes=endpoint.properties.get("authSchemes"))
    )
    normalized_url = zapros.URL(url)
    for k, v in params:
        normalized_url.search_params.append(k, v)
    return zapros.Request(
        normalized_url, "POST", headers=headers, body=body, context={"signer": signer}
    )


def create_application(
    options: OperationOptions,
    input_: capo_appintegrations.types.create_application_request.CreateApplicationRequest,
) -> tuple[
    capo_appintegrations.types.create_application_response.CreateApplicationResponse,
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


async def async_create_application(
    options: AsyncOperationOptions,
    input_: capo_appintegrations.types.create_application_request.CreateApplicationRequest,
) -> tuple[
    capo_appintegrations.types.create_application_response.CreateApplicationResponse,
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
