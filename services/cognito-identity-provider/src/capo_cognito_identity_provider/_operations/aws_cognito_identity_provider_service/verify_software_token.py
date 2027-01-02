"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#VerifySoftwareToken``."""

from __future__ import annotations

import json

import zapros
from typing_extensions import Never

import capo_cognito_identity_provider._auth._signers
import capo_cognito_identity_provider._auth._sigv4
import capo_cognito_identity_provider._protocol.eventstream
import capo_cognito_identity_provider.errors.code_mismatch_exception
import capo_cognito_identity_provider.errors.enable_software_token_mfa_exception
import capo_cognito_identity_provider.errors.forbidden_exception
import capo_cognito_identity_provider.errors.internal_error_exception
import capo_cognito_identity_provider.errors.invalid_parameter_exception
import capo_cognito_identity_provider.errors.invalid_user_pool_configuration_exception
import capo_cognito_identity_provider.errors.not_authorized_exception
import capo_cognito_identity_provider.errors.operation_not_enabled_exception
import capo_cognito_identity_provider.errors.password_reset_required_exception
import capo_cognito_identity_provider.errors.resource_not_found_exception
import capo_cognito_identity_provider.errors.software_token_mfa_not_found_exception
import capo_cognito_identity_provider.errors.too_many_requests_exception
import capo_cognito_identity_provider.errors.user_not_confirmed_exception
import capo_cognito_identity_provider.errors.user_not_found_exception
import capo_cognito_identity_provider.types.verify_software_token_request
import capo_cognito_identity_provider.types.verify_software_token_response
import capo_cognito_identity_provider.types.verify_software_token_response_type
from capo_cognito_identity_provider._protocol.errors import parse_error_metadata_json
from capo_cognito_identity_provider._rule_engine._endpoint_rule_set import (
    EndpointParams,
    resolve,
)
from capo_cognito_identity_provider._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_cognito_identity_provider.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "CodeMismatchException":
            raise capo_cognito_identity_provider.errors.code_mismatch_exception.CodeMismatchException._from_aws_json_1_1(
                data, message, response=response
            )
        case "EnableSoftwareTokenMFAException":
            raise capo_cognito_identity_provider.errors.enable_software_token_mfa_exception.EnableSoftwareTokenMFAException._from_aws_json_1_1(
                data, message, response=response
            )
        case "ForbiddenException":
            raise capo_cognito_identity_provider.errors.forbidden_exception.ForbiddenException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InternalErrorException":
            raise capo_cognito_identity_provider.errors.internal_error_exception.InternalErrorException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidParameterException":
            raise capo_cognito_identity_provider.errors.invalid_parameter_exception.InvalidParameterException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidUserPoolConfigurationException":
            raise capo_cognito_identity_provider.errors.invalid_user_pool_configuration_exception.InvalidUserPoolConfigurationException._from_aws_json_1_1(
                data, message, response=response
            )
        case "NotAuthorizedException":
            raise capo_cognito_identity_provider.errors.not_authorized_exception.NotAuthorizedException._from_aws_json_1_1(
                data, message, response=response
            )
        case "OperationNotEnabledException":
            raise capo_cognito_identity_provider.errors.operation_not_enabled_exception.OperationNotEnabledException._from_aws_json_1_1(
                data, message, response=response
            )
        case "PasswordResetRequiredException":
            raise capo_cognito_identity_provider.errors.password_reset_required_exception.PasswordResetRequiredException._from_aws_json_1_1(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_cognito_identity_provider.errors.resource_not_found_exception.ResourceNotFoundException._from_aws_json_1_1(
                data, message, response=response
            )
        case "SoftwareTokenMFANotFoundException":
            raise capo_cognito_identity_provider.errors.software_token_mfa_not_found_exception.SoftwareTokenMFANotFoundException._from_aws_json_1_1(
                data, message, response=response
            )
        case "TooManyRequestsException":
            raise capo_cognito_identity_provider.errors.too_many_requests_exception.TooManyRequestsException._from_aws_json_1_1(
                data, message, response=response
            )
        case "UserNotConfirmedException":
            raise capo_cognito_identity_provider.errors.user_not_confirmed_exception.UserNotConfirmedException._from_aws_json_1_1(
                data, message, response=response
            )
        case "UserNotFoundException":
            raise capo_cognito_identity_provider.errors.user_not_found_exception.UserNotFoundException._from_aws_json_1_1(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_cognito_identity_provider.types.verify_software_token_response.VerifySoftwareTokenResponse:
    out: capo_cognito_identity_provider.types.verify_software_token_response.VerifySoftwareTokenResponse = capo_cognito_identity_provider.types.verify_software_token_response._deserialize_aws_json_1_1(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_cognito_identity_provider.types.verify_software_token_response.VerifySoftwareTokenResponse:
    out: capo_cognito_identity_provider.types.verify_software_token_response.VerifySoftwareTokenResponse = capo_cognito_identity_provider.types.verify_software_token_response._deserialize_aws_json_1_1(
        json.loads(await response.aread() or b"{}")
    )
    return out


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_cognito_identity_provider.types.verify_software_token_request.VerifySoftwareTokenRequest,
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
    headers["X-Amz-Target"] = "AWSCognitoIdentityProviderService.VerifySoftwareToken"
    body: bytes | None = json.dumps(
        capo_cognito_identity_provider.types.verify_software_token_request._serialize_aws_json_1_1(
            input_
        ),
        allow_nan=False,
    ).encode()
    headers["content-type"] = "application/x-amz-json-1.1"
    normalized_url = zapros.URL(url)
    for k, v in params:
        normalized_url.search_params.append(k, v)
    return zapros.Request(normalized_url, "POST", headers=headers, body=body)


def verify_software_token(
    options: OperationOptions,
    input_: capo_cognito_identity_provider.types.verify_software_token_request.VerifySoftwareTokenRequest,
) -> tuple[
    capo_cognito_identity_provider.types.verify_software_token_response.VerifySoftwareTokenResponse,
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


async def async_verify_software_token(
    options: AsyncOperationOptions,
    input_: capo_cognito_identity_provider.types.verify_software_token_request.VerifySoftwareTokenRequest,
) -> tuple[
    capo_cognito_identity_provider.types.verify_software_token_response.VerifySoftwareTokenResponse,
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
