"""Generated from Smithy shape ``com.amazonaws.apigateway#GetDocumentationParts``."""

from __future__ import annotations

import json
from typing import Any
from urllib.parse import quote

import zapros
from typing_extensions import Never

import capo_api_gateway._auth._signers
import capo_api_gateway._auth._sigv4
import capo_api_gateway._protocol.eventstream
import capo_api_gateway.errors.bad_request_exception
import capo_api_gateway.errors.not_found_exception
import capo_api_gateway.errors.too_many_requests_exception
import capo_api_gateway.errors.unauthorized_exception
import capo_api_gateway.types.documentation_part_type
import capo_api_gateway.types.documentation_parts
import capo_api_gateway.types.get_documentation_parts_request
import capo_api_gateway.types.list_of_documentation_part
import capo_api_gateway.types.location_status_type
from capo_api_gateway._protocol.errors import parse_error_metadata_json
from capo_api_gateway._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_api_gateway._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_api_gateway.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "BadRequestException":
            raise capo_api_gateway.errors.bad_request_exception.BadRequestException._from_json(
                data, message, response=response
            )
        case "NotFoundException":
            raise capo_api_gateway.errors.not_found_exception.NotFoundException._from_json(
                data, message, response=response
            )
        case "TooManyRequestsException":
            raise capo_api_gateway.errors.too_many_requests_exception.TooManyRequestsException._from_json(
                data, message, response=response
            )
        case "UnauthorizedException":
            raise capo_api_gateway.errors.unauthorized_exception.UnauthorizedException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_api_gateway.types.documentation_parts.DocumentationParts:
    out: capo_api_gateway.types.documentation_parts.DocumentationParts = (
        capo_api_gateway.types.documentation_parts._deserialize_json(
            json.loads(response.read() or b"{}")
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_api_gateway.types.documentation_parts.DocumentationParts:
    out: capo_api_gateway.types.documentation_parts.DocumentationParts = (
        capo_api_gateway.types.documentation_parts._deserialize_json(
            json.loads(await response.aread() or b"{}")
        )
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_api_gateway._auth._signers.Signer | None:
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
            sigv4_config = capo_api_gateway._auth._sigv4.build_sigv4_auth_scheme(
                "apigateway", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_api_gateway._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_api_gateway.types.get_documentation_parts_request.GetDocumentationPartsRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    import capo_api_gateway.types.documentation_part_type
    import capo_api_gateway.types.location_status_type

    url = endpoint.url.rstrip("/") + "/restapis/{restApiId}/documentation/parts"
    url = url.replace("{restApiId}", quote(input_["rest_api_id"], safe=""))
    params: list[tuple[str, str]] = []
    if "type" in input_:
        params.append(
            (
                "type",
                capo_api_gateway.types.documentation_part_type._serialize_json(
                    input_["type"]
                ),
            )
        )
    if "name_query" in input_:
        params.append(("name", input_["name_query"]))
    if "path" in input_:
        params.append(("path", input_["path"]))
    if "position" in input_:
        params.append(("position", input_["position"]))
    if "limit" in input_:
        params.append(("limit", str(input_["limit"])))
    if "location_status" in input_:
        params.append(
            (
                "locationStatus",
                capo_api_gateway.types.location_status_type._serialize_json(
                    input_["location_status"]
                ),
            )
        )
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    headers["Accept"] = "application/json"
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


def get_documentation_parts(
    options: OperationOptions,
    input_: capo_api_gateway.types.get_documentation_parts_request.GetDocumentationPartsRequest,
) -> tuple[
    capo_api_gateway.types.documentation_parts.DocumentationParts, zapros.Response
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


async def async_get_documentation_parts(
    options: AsyncOperationOptions,
    input_: capo_api_gateway.types.get_documentation_parts_request.GetDocumentationPartsRequest,
) -> tuple[
    capo_api_gateway.types.documentation_parts.DocumentationParts, zapros.Response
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
