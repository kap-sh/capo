"""Generated from Smithy shape ``com.amazonaws.schemas#PutCodeBinding``."""

from __future__ import annotations

import json
from typing import Any
from urllib.parse import quote

import zapros
from typing_extensions import Never

import capo_schemas._auth._signers
import capo_schemas._auth._sigv4
import capo_schemas._protocol.eventstream
import capo_schemas.errors.bad_request_exception
import capo_schemas.errors.forbidden_exception
import capo_schemas.errors.gone_exception
import capo_schemas.errors.internal_server_error_exception
import capo_schemas.errors.not_found_exception
import capo_schemas.errors.too_many_requests_exception
import capo_schemas.errors.unauthorized_exception
import capo_schemas.types.__timestamp_iso8601
import capo_schemas.types.code_generation_status
import capo_schemas.types.put_code_binding_request
import capo_schemas.types.put_code_binding_response
from capo_schemas._protocol.errors import parse_error_metadata_json
from capo_schemas._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_schemas._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_schemas.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "BadRequestException":
            raise capo_schemas.errors.bad_request_exception.BadRequestException._from_json(
                data, message, response=response
            )
        case "ForbiddenException":
            raise capo_schemas.errors.forbidden_exception.ForbiddenException._from_json(
                data, message, response=response
            )
        case "GoneException":
            raise capo_schemas.errors.gone_exception.GoneException._from_json(
                data, message, response=response
            )
        case "InternalServerErrorException":
            raise capo_schemas.errors.internal_server_error_exception.InternalServerErrorException._from_json(
                data, message, response=response
            )
        case "NotFoundException":
            raise capo_schemas.errors.not_found_exception.NotFoundException._from_json(
                data, message, response=response
            )
        case "TooManyRequestsException":
            raise capo_schemas.errors.too_many_requests_exception.TooManyRequestsException._from_json(
                data, message, response=response
            )
        case "UnauthorizedException":
            raise capo_schemas.errors.unauthorized_exception.UnauthorizedException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_schemas.types.put_code_binding_response.PutCodeBindingResponse:
    out: capo_schemas.types.put_code_binding_response.PutCodeBindingResponse = (
        capo_schemas.types.put_code_binding_response._deserialize_json(
            json.loads(response.read() or b"{}")
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_schemas.types.put_code_binding_response.PutCodeBindingResponse:
    out: capo_schemas.types.put_code_binding_response.PutCodeBindingResponse = (
        capo_schemas.types.put_code_binding_response._deserialize_json(
            json.loads(await response.aread() or b"{}")
        )
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_schemas._auth._signers.Signer | None:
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
            sigv4_config = capo_schemas._auth._sigv4.build_sigv4_auth_scheme(
                "schemas", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_schemas._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_schemas.types.put_code_binding_request.PutCodeBindingRequest,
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
        + "/v1/registries/name/{RegistryName}/schemas/name/{SchemaName}/language/{Language}"
    )
    url = url.replace("{Language}", quote(input_["language"], safe=""))
    url = url.replace("{RegistryName}", quote(input_["registry_name"], safe=""))
    url = url.replace("{SchemaName}", quote(input_["schema_name"], safe=""))
    params: list[tuple[str, str]] = []
    if "schema_version" in input_:
        params.append(("schemaVersion", input_["schema_version"]))
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    body: bytes | None = b""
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


def put_code_binding(
    options: OperationOptions,
    input_: capo_schemas.types.put_code_binding_request.PutCodeBindingRequest,
) -> tuple[
    capo_schemas.types.put_code_binding_response.PutCodeBindingResponse, zapros.Response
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


async def async_put_code_binding(
    options: AsyncOperationOptions,
    input_: capo_schemas.types.put_code_binding_request.PutCodeBindingRequest,
) -> tuple[
    capo_schemas.types.put_code_binding_response.PutCodeBindingResponse, zapros.Response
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
