"""Generated from Smithy shape ``com.amazonaws.sfn#CreateStateMachine``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_sfn._auth._signers
import capo_sfn._auth._sigv4
import capo_sfn._protocol.eventstream
import capo_sfn.errors.conflict_exception
import capo_sfn.errors.invalid_arn
import capo_sfn.errors.invalid_definition
import capo_sfn.errors.invalid_encryption_configuration
import capo_sfn.errors.invalid_logging_configuration
import capo_sfn.errors.invalid_name
import capo_sfn.errors.invalid_tracing_configuration
import capo_sfn.errors.kms_access_denied_exception
import capo_sfn.errors.kms_throttling_exception
import capo_sfn.errors.state_machine_already_exists
import capo_sfn.errors.state_machine_deleting
import capo_sfn.errors.state_machine_limit_exceeded
import capo_sfn.errors.state_machine_type_not_supported
import capo_sfn.errors.too_many_tags
import capo_sfn.errors.validation_exception
import capo_sfn.types.create_state_machine_input
import capo_sfn.types.create_state_machine_output
import capo_sfn.types.encryption_configuration
import capo_sfn.types.logging_configuration
import capo_sfn.types.state_machine_type
import capo_sfn.types.tag_list
import capo_sfn.types.timestamp
import capo_sfn.types.tracing_configuration
from capo_sfn._protocol.errors import parse_error_metadata_json
from capo_sfn._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_sfn._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_sfn.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "ConflictException":
            raise capo_sfn.errors.conflict_exception.ConflictException._from_aws_json_1_0(
                data, message, response=response
            )
        case "InvalidArn":
            raise capo_sfn.errors.invalid_arn.InvalidArn._from_aws_json_1_0(
                data, message, response=response
            )
        case "InvalidDefinition":
            raise capo_sfn.errors.invalid_definition.InvalidDefinition._from_aws_json_1_0(
                data, message, response=response
            )
        case "InvalidEncryptionConfiguration":
            raise capo_sfn.errors.invalid_encryption_configuration.InvalidEncryptionConfiguration._from_aws_json_1_0(
                data, message, response=response
            )
        case "InvalidLoggingConfiguration":
            raise capo_sfn.errors.invalid_logging_configuration.InvalidLoggingConfiguration._from_aws_json_1_0(
                data, message, response=response
            )
        case "InvalidName":
            raise capo_sfn.errors.invalid_name.InvalidName._from_aws_json_1_0(
                data, message, response=response
            )
        case "InvalidTracingConfiguration":
            raise capo_sfn.errors.invalid_tracing_configuration.InvalidTracingConfiguration._from_aws_json_1_0(
                data, message, response=response
            )
        case "KmsAccessDeniedException":
            raise capo_sfn.errors.kms_access_denied_exception.KmsAccessDeniedException._from_aws_json_1_0(
                data, message, response=response
            )
        case "KmsThrottlingException":
            raise capo_sfn.errors.kms_throttling_exception.KmsThrottlingException._from_aws_json_1_0(
                data, message, response=response
            )
        case "StateMachineAlreadyExists":
            raise capo_sfn.errors.state_machine_already_exists.StateMachineAlreadyExists._from_aws_json_1_0(
                data, message, response=response
            )
        case "StateMachineDeleting":
            raise capo_sfn.errors.state_machine_deleting.StateMachineDeleting._from_aws_json_1_0(
                data, message, response=response
            )
        case "StateMachineLimitExceeded":
            raise capo_sfn.errors.state_machine_limit_exceeded.StateMachineLimitExceeded._from_aws_json_1_0(
                data, message, response=response
            )
        case "StateMachineTypeNotSupported":
            raise capo_sfn.errors.state_machine_type_not_supported.StateMachineTypeNotSupported._from_aws_json_1_0(
                data, message, response=response
            )
        case "TooManyTags":
            raise capo_sfn.errors.too_many_tags.TooManyTags._from_aws_json_1_0(
                data, message, response=response
            )
        case "ValidationException":
            raise capo_sfn.errors.validation_exception.ValidationException._from_aws_json_1_0(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_sfn.types.create_state_machine_output.CreateStateMachineOutput:
    out: capo_sfn.types.create_state_machine_output.CreateStateMachineOutput = (
        capo_sfn.types.create_state_machine_output._deserialize_aws_json_1_0(
            json.loads(response.read() or b"{}")
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_sfn.types.create_state_machine_output.CreateStateMachineOutput:
    out: capo_sfn.types.create_state_machine_output.CreateStateMachineOutput = (
        capo_sfn.types.create_state_machine_output._deserialize_aws_json_1_0(
            json.loads(await response.aread() or b"{}")
        )
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_sfn._auth._signers.Signer | None:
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
            sigv4_config = capo_sfn._auth._sigv4.build_sigv4_auth_scheme(
                "states", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_sfn._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_sfn.types.create_state_machine_input.CreateStateMachineInput,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
            Region=options.region,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    headers["X-Amz-Target"] = "AWSStepFunctions.CreateStateMachine"
    body: bytes | None = json.dumps(
        capo_sfn.types.create_state_machine_input._serialize_aws_json_1_0(input_),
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


def create_state_machine(
    options: OperationOptions,
    input_: capo_sfn.types.create_state_machine_input.CreateStateMachineInput,
) -> tuple[
    capo_sfn.types.create_state_machine_output.CreateStateMachineOutput, zapros.Response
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


async def async_create_state_machine(
    options: AsyncOperationOptions,
    input_: capo_sfn.types.create_state_machine_input.CreateStateMachineInput,
) -> tuple[
    capo_sfn.types.create_state_machine_output.CreateStateMachineOutput, zapros.Response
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
