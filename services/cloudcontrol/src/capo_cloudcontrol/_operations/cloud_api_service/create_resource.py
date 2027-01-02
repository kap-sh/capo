"""Generated from Smithy shape ``com.amazonaws.cloudcontrol#CreateResource``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_cloudcontrol._auth._signers
import capo_cloudcontrol._auth._sigv4
import capo_cloudcontrol._protocol.eventstream
import capo_cloudcontrol.errors.already_exists_exception
import capo_cloudcontrol.errors.client_token_conflict_exception
import capo_cloudcontrol.errors.concurrent_operation_exception
import capo_cloudcontrol.errors.general_service_exception
import capo_cloudcontrol.errors.handler_failure_exception
import capo_cloudcontrol.errors.handler_internal_failure_exception
import capo_cloudcontrol.errors.invalid_credentials_exception
import capo_cloudcontrol.errors.invalid_request_exception
import capo_cloudcontrol.errors.network_failure_exception
import capo_cloudcontrol.errors.not_stabilized_exception
import capo_cloudcontrol.errors.not_updatable_exception
import capo_cloudcontrol.errors.private_type_exception
import capo_cloudcontrol.errors.resource_conflict_exception
import capo_cloudcontrol.errors.resource_not_found_exception
import capo_cloudcontrol.errors.service_internal_error_exception
import capo_cloudcontrol.errors.service_limit_exceeded_exception
import capo_cloudcontrol.errors.throttling_exception
import capo_cloudcontrol.errors.type_not_found_exception
import capo_cloudcontrol.errors.unsupported_action_exception
import capo_cloudcontrol.types.create_resource_input
import capo_cloudcontrol.types.create_resource_output
import capo_cloudcontrol.types.progress_event
from capo_cloudcontrol._protocol.errors import parse_error_metadata_json
from capo_cloudcontrol._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_cloudcontrol._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_cloudcontrol.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AlreadyExistsException":
            raise capo_cloudcontrol.errors.already_exists_exception.AlreadyExistsException._from_aws_json_1_0(
                data, message, response=response
            )
        case "ClientTokenConflictException":
            raise capo_cloudcontrol.errors.client_token_conflict_exception.ClientTokenConflictException._from_aws_json_1_0(
                data, message, response=response
            )
        case "ConcurrentOperationException":
            raise capo_cloudcontrol.errors.concurrent_operation_exception.ConcurrentOperationException._from_aws_json_1_0(
                data, message, response=response
            )
        case "GeneralServiceException":
            raise capo_cloudcontrol.errors.general_service_exception.GeneralServiceException._from_aws_json_1_0(
                data, message, response=response
            )
        case "HandlerFailureException":
            raise capo_cloudcontrol.errors.handler_failure_exception.HandlerFailureException._from_aws_json_1_0(
                data, message, response=response
            )
        case "HandlerInternalFailureException":
            raise capo_cloudcontrol.errors.handler_internal_failure_exception.HandlerInternalFailureException._from_aws_json_1_0(
                data, message, response=response
            )
        case "InvalidCredentialsException":
            raise capo_cloudcontrol.errors.invalid_credentials_exception.InvalidCredentialsException._from_aws_json_1_0(
                data, message, response=response
            )
        case "InvalidRequestException":
            raise capo_cloudcontrol.errors.invalid_request_exception.InvalidRequestException._from_aws_json_1_0(
                data, message, response=response
            )
        case "NetworkFailureException":
            raise capo_cloudcontrol.errors.network_failure_exception.NetworkFailureException._from_aws_json_1_0(
                data, message, response=response
            )
        case "NotStabilizedException":
            raise capo_cloudcontrol.errors.not_stabilized_exception.NotStabilizedException._from_aws_json_1_0(
                data, message, response=response
            )
        case "NotUpdatableException":
            raise capo_cloudcontrol.errors.not_updatable_exception.NotUpdatableException._from_aws_json_1_0(
                data, message, response=response
            )
        case "PrivateTypeException":
            raise capo_cloudcontrol.errors.private_type_exception.PrivateTypeException._from_aws_json_1_0(
                data, message, response=response
            )
        case "ResourceConflictException":
            raise capo_cloudcontrol.errors.resource_conflict_exception.ResourceConflictException._from_aws_json_1_0(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_cloudcontrol.errors.resource_not_found_exception.ResourceNotFoundException._from_aws_json_1_0(
                data, message, response=response
            )
        case "ServiceInternalErrorException":
            raise capo_cloudcontrol.errors.service_internal_error_exception.ServiceInternalErrorException._from_aws_json_1_0(
                data, message, response=response
            )
        case "ServiceLimitExceededException":
            raise capo_cloudcontrol.errors.service_limit_exceeded_exception.ServiceLimitExceededException._from_aws_json_1_0(
                data, message, response=response
            )
        case "ThrottlingException":
            raise capo_cloudcontrol.errors.throttling_exception.ThrottlingException._from_aws_json_1_0(
                data, message, response=response
            )
        case "TypeNotFoundException":
            raise capo_cloudcontrol.errors.type_not_found_exception.TypeNotFoundException._from_aws_json_1_0(
                data, message, response=response
            )
        case "UnsupportedActionException":
            raise capo_cloudcontrol.errors.unsupported_action_exception.UnsupportedActionException._from_aws_json_1_0(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_cloudcontrol.types.create_resource_output.CreateResourceOutput:
    out: capo_cloudcontrol.types.create_resource_output.CreateResourceOutput = (
        capo_cloudcontrol.types.create_resource_output._deserialize_aws_json_1_0(
            json.loads(response.read() or b"{}")
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_cloudcontrol.types.create_resource_output.CreateResourceOutput:
    out: capo_cloudcontrol.types.create_resource_output.CreateResourceOutput = (
        capo_cloudcontrol.types.create_resource_output._deserialize_aws_json_1_0(
            json.loads(await response.aread() or b"{}")
        )
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_cloudcontrol._auth._signers.Signer | None:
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
            sigv4_config = capo_cloudcontrol._auth._sigv4.build_sigv4_auth_scheme(
                "cloudcontrolapi", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_cloudcontrol._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_cloudcontrol.types.create_resource_input.CreateResourceInput,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    headers["X-Amz-Target"] = "CloudApiService.CreateResource"
    body: bytes | None = json.dumps(
        capo_cloudcontrol.types.create_resource_input._serialize_aws_json_1_0(input_),
        allow_nan=False,
    ).encode()
    headers["content-type"] = "application/x-amz-json-1.0"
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


def create_resource(
    options: OperationOptions,
    input_: capo_cloudcontrol.types.create_resource_input.CreateResourceInput,
) -> tuple[
    capo_cloudcontrol.types.create_resource_output.CreateResourceOutput, zapros.Response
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


async def async_create_resource(
    options: AsyncOperationOptions,
    input_: capo_cloudcontrol.types.create_resource_input.CreateResourceInput,
) -> tuple[
    capo_cloudcontrol.types.create_resource_output.CreateResourceOutput, zapros.Response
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
