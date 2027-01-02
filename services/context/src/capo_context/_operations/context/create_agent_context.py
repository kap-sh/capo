"""Generated from Smithy shape ``com.amazonaws.context#CreateAgentContext``."""

from __future__ import annotations

from typing import Any

import zapros
from typing_extensions import Never

import capo_context._auth._signers
import capo_context._auth._sigv4
import capo_context._protocol.eventstream
import capo_context.errors.access_denied_exception
import capo_context.errors.conflict_exception
import capo_context.errors.internal_server_exception
import capo_context.errors.resource_not_found_exception
import capo_context.errors.service_quota_exceeded_exception
import capo_context.errors.throttling_exception
import capo_context.errors.validation_exception
import capo_context.types.agent_context_status
import capo_context.types.connection_mapping_list
import capo_context.types.create_agent_context_request
import capo_context.types.create_agent_context_response
import capo_context.types.curation_policy_identifier_list
import capo_context.types.encryption_config
import capo_context.types.entity_resolution_config
import capo_context.types.tag_map
import capo_context.types.trace_analysis_config
import capo_context.types.trusted_identity_source_list
import capo_context.types.workforce_sign_in_config
from capo_context._protocol import cbor
from capo_context._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_context._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_context.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data, code, message = cbor.parse_error(response)
    match code:
        case "AccessDeniedException":
            raise capo_context.errors.access_denied_exception.AccessDeniedException._from_cbor(
                data, message, response=response
            )
        case "InternalServerException":
            raise capo_context.errors.internal_server_exception.InternalServerException._from_cbor(
                data, message, response=response
            )
        case "ThrottlingException":
            raise capo_context.errors.throttling_exception.ThrottlingException._from_cbor(
                data, message, response=response
            )
        case "ValidationException":
            raise capo_context.errors.validation_exception.ValidationException._from_cbor(
                data, message, response=response
            )
        case "ConflictException":
            raise capo_context.errors.conflict_exception.ConflictException._from_cbor(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_context.errors.resource_not_found_exception.ResourceNotFoundException._from_cbor(
                data, message, response=response
            )
        case "ServiceQuotaExceededException":
            raise capo_context.errors.service_quota_exceeded_exception.ServiceQuotaExceededException._from_cbor(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_context.types.create_agent_context_response.CreateAgentContextResponse:
    out: capo_context.types.create_agent_context_response.CreateAgentContextResponse = (
        capo_context.types.create_agent_context_response._deserialize_cbor(
            cbor.loads(response.read())
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_context.types.create_agent_context_response.CreateAgentContextResponse:
    out: capo_context.types.create_agent_context_response.CreateAgentContextResponse = (
        capo_context.types.create_agent_context_response._deserialize_cbor(
            cbor.loads(await response.aread())
        )
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_context._auth._signers.Signer | None:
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
            sigv4_config = capo_context._auth._sigv4.build_sigv4_auth_scheme(
                "context", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_context._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_context.types.create_agent_context_request.CreateAgentContextRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            UseFIPS=options.use_fips, Endpoint=options.endpoint, Region=options.region
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/service/Context/operation/CreateAgentContext"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    headers["smithy-protocol"] = "rpc-v2-cbor"
    headers["accept"] = "application/cbor"
    body: bytes | None = cbor.dumps(
        capo_context.types.create_agent_context_request._serialize_cbor(input_)
    )
    headers["content-type"] = "application/cbor"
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


def create_agent_context(
    options: OperationOptions,
    input_: capo_context.types.create_agent_context_request.CreateAgentContextRequest,
) -> tuple[
    capo_context.types.create_agent_context_response.CreateAgentContextResponse,
    zapros.Response,
]:
    response = options.client.handler.handle(build_request(options, input_))
    try:
        if (
            response.status != 200
            or response.headers.get("smithy-protocol") != "rpc-v2-cbor"
        ):
            response.read()
            raise_error(response, handle_error)
        return handle_response(response), response
    except BaseException:
        response.close()
        raise


async def async_create_agent_context(
    options: AsyncOperationOptions,
    input_: capo_context.types.create_agent_context_request.CreateAgentContextRequest,
) -> tuple[
    capo_context.types.create_agent_context_response.CreateAgentContextResponse,
    zapros.Response,
]:
    response = await options.client.handler.ahandle(build_request(options, input_))
    try:
        if (
            response.status != 200
            or response.headers.get("smithy-protocol") != "rpc-v2-cbor"
        ):
            await response.aread()
            raise_error(response, handle_error)
        return await async_handle_response(response), response
    except BaseException:
        await response.aclose()
        raise
