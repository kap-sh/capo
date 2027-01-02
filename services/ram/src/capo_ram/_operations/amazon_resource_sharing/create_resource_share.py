"""Generated from Smithy shape ``com.amazonaws.ram#CreateResourceShare``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_ram._auth._signers
import capo_ram._auth._sigv4
import capo_ram._protocol.eventstream
import capo_ram.errors.idempotent_parameter_mismatch_exception
import capo_ram.errors.invalid_client_token_exception
import capo_ram.errors.invalid_parameter_exception
import capo_ram.errors.invalid_state_transition_exception
import capo_ram.errors.malformed_arn_exception
import capo_ram.errors.operation_not_permitted_exception
import capo_ram.errors.resource_share_limit_exceeded_exception
import capo_ram.errors.server_internal_exception
import capo_ram.errors.service_unavailable_exception
import capo_ram.errors.tag_limit_exceeded_exception
import capo_ram.errors.tag_policy_violation_exception
import capo_ram.errors.throttling_exception
import capo_ram.errors.unknown_resource_exception
import capo_ram.types.create_resource_share_request
import capo_ram.types.create_resource_share_response
import capo_ram.types.permission_arn_and_template_parameters_list
import capo_ram.types.permission_arn_list
import capo_ram.types.principal_arn_or_id_list
import capo_ram.types.resource_arn_list
import capo_ram.types.resource_share
import capo_ram.types.resource_share_configuration
import capo_ram.types.source_arn_or_account_list
import capo_ram.types.tag_list
from capo_ram._protocol.errors import parse_error_metadata_json
from capo_ram._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_ram._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_ram.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "IdempotentParameterMismatchException":
            raise capo_ram.errors.idempotent_parameter_mismatch_exception.IdempotentParameterMismatchException._from_json(
                data, message, response=response
            )
        case "InvalidClientTokenException":
            raise capo_ram.errors.invalid_client_token_exception.InvalidClientTokenException._from_json(
                data, message, response=response
            )
        case "InvalidParameterException":
            raise capo_ram.errors.invalid_parameter_exception.InvalidParameterException._from_json(
                data, message, response=response
            )
        case "InvalidStateTransitionException":
            raise capo_ram.errors.invalid_state_transition_exception.InvalidStateTransitionException._from_json(
                data, message, response=response
            )
        case "MalformedArnException":
            raise capo_ram.errors.malformed_arn_exception.MalformedArnException._from_json(
                data, message, response=response
            )
        case "OperationNotPermittedException":
            raise capo_ram.errors.operation_not_permitted_exception.OperationNotPermittedException._from_json(
                data, message, response=response
            )
        case "ResourceShareLimitExceededException":
            raise capo_ram.errors.resource_share_limit_exceeded_exception.ResourceShareLimitExceededException._from_json(
                data, message, response=response
            )
        case "ServerInternalException":
            raise capo_ram.errors.server_internal_exception.ServerInternalException._from_json(
                data, message, response=response
            )
        case "ServiceUnavailableException":
            raise capo_ram.errors.service_unavailable_exception.ServiceUnavailableException._from_json(
                data, message, response=response
            )
        case "TagLimitExceededException":
            raise capo_ram.errors.tag_limit_exceeded_exception.TagLimitExceededException._from_json(
                data, message, response=response
            )
        case "TagPolicyViolationException":
            raise capo_ram.errors.tag_policy_violation_exception.TagPolicyViolationException._from_json(
                data, message, response=response
            )
        case "ThrottlingException":
            raise capo_ram.errors.throttling_exception.ThrottlingException._from_json(
                data, message, response=response
            )
        case "UnknownResourceException":
            raise capo_ram.errors.unknown_resource_exception.UnknownResourceException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_ram.types.create_resource_share_response.CreateResourceShareResponse:
    out: capo_ram.types.create_resource_share_response.CreateResourceShareResponse = (
        capo_ram.types.create_resource_share_response._deserialize_json(
            json.loads(response.read() or b"{}")
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_ram.types.create_resource_share_response.CreateResourceShareResponse:
    out: capo_ram.types.create_resource_share_response.CreateResourceShareResponse = (
        capo_ram.types.create_resource_share_response._deserialize_json(
            json.loads(await response.aread() or b"{}")
        )
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_ram._auth._signers.Signer | None:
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
            sigv4_config = capo_ram._auth._sigv4.build_sigv4_auth_scheme(
                "ram", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_ram._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_ram.types.create_resource_share_request.CreateResourceShareRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/createresourceshare"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    body: bytes | None = json.dumps(
        capo_ram.types.create_resource_share_request._serialize_json(input_),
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


def create_resource_share(
    options: OperationOptions,
    input_: capo_ram.types.create_resource_share_request.CreateResourceShareRequest,
) -> tuple[
    capo_ram.types.create_resource_share_response.CreateResourceShareResponse,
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


async def async_create_resource_share(
    options: AsyncOperationOptions,
    input_: capo_ram.types.create_resource_share_request.CreateResourceShareRequest,
) -> tuple[
    capo_ram.types.create_resource_share_response.CreateResourceShareResponse,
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
