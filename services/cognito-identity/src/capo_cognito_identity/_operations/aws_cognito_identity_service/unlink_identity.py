"""Generated from Smithy shape ``com.amazonaws.cognitoidentity#UnlinkIdentity``."""

from __future__ import annotations

import json

import zapros
from typing_extensions import Never

import capo_cognito_identity._auth._signers
import capo_cognito_identity._auth._sigv4
import capo_cognito_identity._protocol.eventstream
import capo_cognito_identity.errors.external_service_exception
import capo_cognito_identity.errors.internal_error_exception
import capo_cognito_identity.errors.invalid_parameter_exception
import capo_cognito_identity.errors.not_authorized_exception
import capo_cognito_identity.errors.resource_conflict_exception
import capo_cognito_identity.errors.resource_not_found_exception
import capo_cognito_identity.errors.too_many_requests_exception
import capo_cognito_identity.types.logins_list
import capo_cognito_identity.types.logins_map
import capo_cognito_identity.types.unlink_identity_input
from capo_cognito_identity._protocol.errors import parse_error_metadata_json
from capo_cognito_identity._rule_engine._endpoint_rule_set import (
    EndpointParams,
    resolve,
)
from capo_cognito_identity._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_cognito_identity.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "ExternalServiceException":
            raise capo_cognito_identity.errors.external_service_exception.ExternalServiceException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InternalErrorException":
            raise capo_cognito_identity.errors.internal_error_exception.InternalErrorException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidParameterException":
            raise capo_cognito_identity.errors.invalid_parameter_exception.InvalidParameterException._from_aws_json_1_1(
                data, message, response=response
            )
        case "NotAuthorizedException":
            raise capo_cognito_identity.errors.not_authorized_exception.NotAuthorizedException._from_aws_json_1_1(
                data, message, response=response
            )
        case "ResourceConflictException":
            raise capo_cognito_identity.errors.resource_conflict_exception.ResourceConflictException._from_aws_json_1_1(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_cognito_identity.errors.resource_not_found_exception.ResourceNotFoundException._from_aws_json_1_1(
                data, message, response=response
            )
        case "TooManyRequestsException":
            raise capo_cognito_identity.errors.too_many_requests_exception.TooManyRequestsException._from_aws_json_1_1(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_cognito_identity.types.unlink_identity_input.UnlinkIdentityInput,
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
    headers["X-Amz-Target"] = "AWSCognitoIdentityService.UnlinkIdentity"
    body: bytes | None = json.dumps(
        capo_cognito_identity.types.unlink_identity_input._serialize_aws_json_1_1(
            input_
        ),
        allow_nan=False,
    ).encode()
    headers["content-type"] = "application/x-amz-json-1.1"
    normalized_url = zapros.URL(url)
    for k, v in params:
        normalized_url.search_params.append(k, v)
    return zapros.Request(normalized_url, "POST", headers=headers, body=body)


def unlink_identity(
    options: OperationOptions,
    input_: capo_cognito_identity.types.unlink_identity_input.UnlinkIdentityInput,
) -> tuple[None, zapros.Response]:
    response = options.client.handler.handle(build_request(options, input_))
    try:
        if response.status >= 300:
            response.read()
            raise_error(response, handle_error)
        return None, response
    except BaseException:
        response.close()
        raise


async def async_unlink_identity(
    options: AsyncOperationOptions,
    input_: capo_cognito_identity.types.unlink_identity_input.UnlinkIdentityInput,
) -> tuple[None, zapros.Response]:
    response = await options.client.handler.ahandle(build_request(options, input_))
    try:
        if response.status >= 300:
            await response.aread()
            raise_error(response, handle_error)
        return None, response
    except BaseException:
        await response.aclose()
        raise
