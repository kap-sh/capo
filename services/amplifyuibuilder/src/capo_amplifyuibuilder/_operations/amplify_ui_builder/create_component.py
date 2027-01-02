"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#CreateComponent``."""

from __future__ import annotations

import json
from typing import Any
from urllib.parse import quote

import zapros
from typing_extensions import Never

import capo_amplifyuibuilder._auth._signers
import capo_amplifyuibuilder._auth._sigv4
import capo_amplifyuibuilder._protocol.eventstream
import capo_amplifyuibuilder.errors.internal_server_exception
import capo_amplifyuibuilder.errors.invalid_parameter_exception
import capo_amplifyuibuilder.errors.resource_conflict_exception
import capo_amplifyuibuilder.errors.service_quota_exceeded_exception
import capo_amplifyuibuilder.types.component
import capo_amplifyuibuilder.types.create_component_data
import capo_amplifyuibuilder.types.create_component_request
import capo_amplifyuibuilder.types.create_component_response
from capo_amplifyuibuilder._protocol.errors import parse_error_metadata_json
from capo_amplifyuibuilder._rule_engine._endpoint_rule_set import (
    EndpointParams,
    resolve,
)
from capo_amplifyuibuilder._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_amplifyuibuilder.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "InternalServerException":
            raise capo_amplifyuibuilder.errors.internal_server_exception.InternalServerException._from_json(
                data, message, response=response
            )
        case "InvalidParameterException":
            raise capo_amplifyuibuilder.errors.invalid_parameter_exception.InvalidParameterException._from_json(
                data, message, response=response
            )
        case "ResourceConflictException":
            raise capo_amplifyuibuilder.errors.resource_conflict_exception.ResourceConflictException._from_json(
                data, message, response=response
            )
        case "ServiceQuotaExceededException":
            raise capo_amplifyuibuilder.errors.service_quota_exceeded_exception.ServiceQuotaExceededException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_amplifyuibuilder.types.create_component_response.CreateComponentResponse:
    payload = response.read()
    out: capo_amplifyuibuilder.types.create_component_response.CreateComponentResponse = {}  # type: ignore[typeddict-item]
    if payload:
        out["entity"] = capo_amplifyuibuilder.types.component._deserialize_json(
            json.loads(payload)
        )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_amplifyuibuilder.types.create_component_response.CreateComponentResponse:
    payload = await response.aread()
    out: capo_amplifyuibuilder.types.create_component_response.CreateComponentResponse = {}  # type: ignore[typeddict-item]
    if payload:
        out["entity"] = capo_amplifyuibuilder.types.component._deserialize_json(
            json.loads(payload)
        )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_amplifyuibuilder._auth._signers.Signer | None:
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
            sigv4_config = capo_amplifyuibuilder._auth._sigv4.build_sigv4_auth_scheme(
                "amplifyuibuilder", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_amplifyuibuilder._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_amplifyuibuilder.types.create_component_request.CreateComponentRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    url = (
        endpoint.url.rstrip("/")
        + "/app/{appId}/environment/{environmentName}/components"
    )
    url = url.replace("{appId}", quote(input_["app_id"], safe=""))
    url = url.replace("{environmentName}", quote(input_["environment_name"], safe=""))
    params: list[tuple[str, str]] = []
    if "client_token" in input_:
        params.append(("clientToken", input_["client_token"]))
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    body: bytes | None = json.dumps(
        capo_amplifyuibuilder.types.create_component_data._serialize_json(
            input_["component_to_create"]
        ),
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


def create_component(
    options: OperationOptions,
    input_: capo_amplifyuibuilder.types.create_component_request.CreateComponentRequest,
) -> tuple[
    capo_amplifyuibuilder.types.create_component_response.CreateComponentResponse,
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


async def async_create_component(
    options: AsyncOperationOptions,
    input_: capo_amplifyuibuilder.types.create_component_request.CreateComponentRequest,
) -> tuple[
    capo_amplifyuibuilder.types.create_component_response.CreateComponentResponse,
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
