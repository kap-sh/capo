"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#ConfirmForgotPassword``."""

from __future__ import annotations

import json

import zapros
from typing_extensions import Never

import capo_cognito_identity_provider._auth._signers
import capo_cognito_identity_provider._auth._sigv4
import capo_cognito_identity_provider._protocol.eventstream
import capo_cognito_identity_provider.errors.code_mismatch_exception
import capo_cognito_identity_provider.errors.expired_code_exception
import capo_cognito_identity_provider.errors.forbidden_exception
import capo_cognito_identity_provider.errors.internal_error_exception
import capo_cognito_identity_provider.errors.invalid_lambda_response_exception
import capo_cognito_identity_provider.errors.invalid_parameter_exception
import capo_cognito_identity_provider.errors.invalid_password_exception
import capo_cognito_identity_provider.errors.limit_exceeded_exception
import capo_cognito_identity_provider.errors.not_authorized_exception
import capo_cognito_identity_provider.errors.operation_not_enabled_exception
import capo_cognito_identity_provider.errors.password_history_policy_violation_exception
import capo_cognito_identity_provider.errors.resource_not_found_exception
import capo_cognito_identity_provider.errors.too_many_failed_attempts_exception
import capo_cognito_identity_provider.errors.too_many_requests_exception
import capo_cognito_identity_provider.errors.unexpected_lambda_exception
import capo_cognito_identity_provider.errors.user_lambda_validation_exception
import capo_cognito_identity_provider.errors.user_not_confirmed_exception
import capo_cognito_identity_provider.errors.user_not_found_exception
import capo_cognito_identity_provider.types.analytics_metadata_type
import capo_cognito_identity_provider.types.client_metadata_type
import capo_cognito_identity_provider.types.confirm_forgot_password_request
import capo_cognito_identity_provider.types.confirm_forgot_password_response
import capo_cognito_identity_provider.types.user_context_data_type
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
        case "ExpiredCodeException":
            raise capo_cognito_identity_provider.errors.expired_code_exception.ExpiredCodeException._from_aws_json_1_1(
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
        case "InvalidLambdaResponseException":
            raise capo_cognito_identity_provider.errors.invalid_lambda_response_exception.InvalidLambdaResponseException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidParameterException":
            raise capo_cognito_identity_provider.errors.invalid_parameter_exception.InvalidParameterException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidPasswordException":
            raise capo_cognito_identity_provider.errors.invalid_password_exception.InvalidPasswordException._from_aws_json_1_1(
                data, message, response=response
            )
        case "LimitExceededException":
            raise capo_cognito_identity_provider.errors.limit_exceeded_exception.LimitExceededException._from_aws_json_1_1(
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
        case "PasswordHistoryPolicyViolationException":
            raise capo_cognito_identity_provider.errors.password_history_policy_violation_exception.PasswordHistoryPolicyViolationException._from_aws_json_1_1(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_cognito_identity_provider.errors.resource_not_found_exception.ResourceNotFoundException._from_aws_json_1_1(
                data, message, response=response
            )
        case "TooManyFailedAttemptsException":
            raise capo_cognito_identity_provider.errors.too_many_failed_attempts_exception.TooManyFailedAttemptsException._from_aws_json_1_1(
                data, message, response=response
            )
        case "TooManyRequestsException":
            raise capo_cognito_identity_provider.errors.too_many_requests_exception.TooManyRequestsException._from_aws_json_1_1(
                data, message, response=response
            )
        case "UnexpectedLambdaException":
            raise capo_cognito_identity_provider.errors.unexpected_lambda_exception.UnexpectedLambdaException._from_aws_json_1_1(
                data, message, response=response
            )
        case "UserLambdaValidationException":
            raise capo_cognito_identity_provider.errors.user_lambda_validation_exception.UserLambdaValidationException._from_aws_json_1_1(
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
) -> capo_cognito_identity_provider.types.confirm_forgot_password_response.ConfirmForgotPasswordResponse:
    out: capo_cognito_identity_provider.types.confirm_forgot_password_response.ConfirmForgotPasswordResponse = {}  # type: ignore[typeddict-item]
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_cognito_identity_provider.types.confirm_forgot_password_response.ConfirmForgotPasswordResponse:
    out: capo_cognito_identity_provider.types.confirm_forgot_password_response.ConfirmForgotPasswordResponse = {}  # type: ignore[typeddict-item]
    return out


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_cognito_identity_provider.types.confirm_forgot_password_request.ConfirmForgotPasswordRequest,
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
    headers["X-Amz-Target"] = "AWSCognitoIdentityProviderService.ConfirmForgotPassword"
    body: bytes | None = json.dumps(
        capo_cognito_identity_provider.types.confirm_forgot_password_request._serialize_aws_json_1_1(
            input_
        ),
        allow_nan=False,
    ).encode()
    headers["content-type"] = "application/x-amz-json-1.1"
    normalized_url = zapros.URL(url)
    for k, v in params:
        normalized_url.search_params.append(k, v)
    return zapros.Request(normalized_url, "POST", headers=headers, body=body)


def confirm_forgot_password(
    options: OperationOptions,
    input_: capo_cognito_identity_provider.types.confirm_forgot_password_request.ConfirmForgotPasswordRequest,
) -> tuple[
    capo_cognito_identity_provider.types.confirm_forgot_password_response.ConfirmForgotPasswordResponse,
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


async def async_confirm_forgot_password(
    options: AsyncOperationOptions,
    input_: capo_cognito_identity_provider.types.confirm_forgot_password_request.ConfirmForgotPasswordRequest,
) -> tuple[
    capo_cognito_identity_provider.types.confirm_forgot_password_response.ConfirmForgotPasswordResponse,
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
