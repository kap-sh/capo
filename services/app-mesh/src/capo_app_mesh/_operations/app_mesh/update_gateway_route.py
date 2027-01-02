"""Generated from Smithy shape ``com.amazonaws.appmesh#UpdateGatewayRoute``."""

from __future__ import annotations

import json
from typing import Any
from urllib.parse import quote

import zapros
from typing_extensions import Never

import capo_app_mesh._auth._signers
import capo_app_mesh._auth._sigv4
import capo_app_mesh._protocol.eventstream
import capo_app_mesh.errors.bad_request_exception
import capo_app_mesh.errors.conflict_exception
import capo_app_mesh.errors.forbidden_exception
import capo_app_mesh.errors.internal_server_error_exception
import capo_app_mesh.errors.limit_exceeded_exception
import capo_app_mesh.errors.not_found_exception
import capo_app_mesh.errors.service_unavailable_exception
import capo_app_mesh.errors.too_many_requests_exception
import capo_app_mesh.types.gateway_route_data
import capo_app_mesh.types.gateway_route_spec
import capo_app_mesh.types.update_gateway_route_input
import capo_app_mesh.types.update_gateway_route_output
from capo_app_mesh._protocol.errors import parse_error_metadata_json
from capo_app_mesh._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_app_mesh._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_app_mesh.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "BadRequestException":
            raise capo_app_mesh.errors.bad_request_exception.BadRequestException._from_json(
                data, message, response=response
            )
        case "ConflictException":
            raise capo_app_mesh.errors.conflict_exception.ConflictException._from_json(
                data, message, response=response
            )
        case "ForbiddenException":
            raise capo_app_mesh.errors.forbidden_exception.ForbiddenException._from_json(
                data, message, response=response
            )
        case "InternalServerErrorException":
            raise capo_app_mesh.errors.internal_server_error_exception.InternalServerErrorException._from_json(
                data, message, response=response
            )
        case "LimitExceededException":
            raise capo_app_mesh.errors.limit_exceeded_exception.LimitExceededException._from_json(
                data, message, response=response
            )
        case "NotFoundException":
            raise capo_app_mesh.errors.not_found_exception.NotFoundException._from_json(
                data, message, response=response
            )
        case "ServiceUnavailableException":
            raise capo_app_mesh.errors.service_unavailable_exception.ServiceUnavailableException._from_json(
                data, message, response=response
            )
        case "TooManyRequestsException":
            raise capo_app_mesh.errors.too_many_requests_exception.TooManyRequestsException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_app_mesh.types.update_gateway_route_output.UpdateGatewayRouteOutput:
    out: capo_app_mesh.types.update_gateway_route_output.UpdateGatewayRouteOutput = {
        "gateway_route": capo_app_mesh.types.gateway_route_data._deserialize_json(
            json.loads(response.read())
        )
    }  # type: ignore[typeddict-item]
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_app_mesh.types.update_gateway_route_output.UpdateGatewayRouteOutput:
    out: capo_app_mesh.types.update_gateway_route_output.UpdateGatewayRouteOutput = {
        "gateway_route": capo_app_mesh.types.gateway_route_data._deserialize_json(
            json.loads(await response.aread())
        )
    }  # type: ignore[typeddict-item]
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_app_mesh._auth._signers.Signer | None:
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
            sigv4_config = capo_app_mesh._auth._sigv4.build_sigv4_auth_scheme(
                "appmesh", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_app_mesh._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_app_mesh.types.update_gateway_route_input.UpdateGatewayRouteInput,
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
        + "/v20190125/meshes/{meshName}/virtualGateway/{virtualGatewayName}/gatewayRoutes/{gatewayRouteName}"
    )
    url = url.replace(
        "{gatewayRouteName}", quote(input_["gateway_route_name"], safe="")
    )
    url = url.replace("{meshName}", quote(input_["mesh_name"], safe=""))
    url = url.replace(
        "{virtualGatewayName}", quote(input_["virtual_gateway_name"], safe="")
    )
    params: list[tuple[str, str]] = []
    if "mesh_owner" in input_:
        params.append(("meshOwner", input_["mesh_owner"]))
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    body: bytes | None = json.dumps(
        capo_app_mesh.types.update_gateway_route_input._serialize_json(input_),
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
        normalized_url, "PUT", headers=headers, body=body, context={"signer": signer}
    )


def update_gateway_route(
    options: OperationOptions,
    input_: capo_app_mesh.types.update_gateway_route_input.UpdateGatewayRouteInput,
) -> tuple[
    capo_app_mesh.types.update_gateway_route_output.UpdateGatewayRouteOutput,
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


async def async_update_gateway_route(
    options: AsyncOperationOptions,
    input_: capo_app_mesh.types.update_gateway_route_input.UpdateGatewayRouteInput,
) -> tuple[
    capo_app_mesh.types.update_gateway_route_output.UpdateGatewayRouteOutput,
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
