"""Generated from Smithy shape ``com.amazonaws.lambda#CreateFunction``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_lambda._auth._signers
import capo_lambda._auth._sigv4
import capo_lambda._protocol.eventstream
import capo_lambda.errors.code_signing_config_not_found_exception
import capo_lambda.errors.code_storage_exceeded_exception
import capo_lambda.errors.code_verification_failed_exception
import capo_lambda.errors.function_versions_per_capacity_provider_limit_exceeded_exception
import capo_lambda.errors.invalid_code_signature_exception
import capo_lambda.errors.invalid_parameter_value_exception
import capo_lambda.errors.resource_conflict_exception
import capo_lambda.errors.resource_not_found_exception
import capo_lambda.errors.service_exception
import capo_lambda.errors.too_many_requests_exception
import capo_lambda.types.accelerator_config
import capo_lambda.types.architectures_list
import capo_lambda.types.capacity_provider_config
import capo_lambda.types.create_function_request
import capo_lambda.types.dead_letter_config
import capo_lambda.types.durable_config
import capo_lambda.types.environment
import capo_lambda.types.environment_response
import capo_lambda.types.ephemeral_storage
import capo_lambda.types.file_system_config_list
import capo_lambda.types.function_code
import capo_lambda.types.function_configuration
import capo_lambda.types.function_runtime_config
import capo_lambda.types.function_version_latest_published
import capo_lambda.types.image_config
import capo_lambda.types.image_config_response
import capo_lambda.types.last_update_status
import capo_lambda.types.last_update_status_reason_code
import capo_lambda.types.layer_list
import capo_lambda.types.layers_reference_list
import capo_lambda.types.logging_config
import capo_lambda.types.package_type
import capo_lambda.types.runtime
import capo_lambda.types.runtime_version_config
import capo_lambda.types.snap_start
import capo_lambda.types.snap_start_response
import capo_lambda.types.state
import capo_lambda.types.state_reason_code
import capo_lambda.types.tags
import capo_lambda.types.tenancy_config
import capo_lambda.types.tracing_config
import capo_lambda.types.tracing_config_response
import capo_lambda.types.vpc_config
import capo_lambda.types.vpc_config_response
from capo_lambda._protocol.errors import parse_error_metadata_json
from capo_lambda._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_lambda._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_lambda.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "CodeSigningConfigNotFoundException":
            raise capo_lambda.errors.code_signing_config_not_found_exception.CodeSigningConfigNotFoundException._from_json(
                data, message, response=response
            )
        case "CodeStorageExceededException":
            raise capo_lambda.errors.code_storage_exceeded_exception.CodeStorageExceededException._from_json(
                data, message, response=response
            )
        case "CodeVerificationFailedException":
            raise capo_lambda.errors.code_verification_failed_exception.CodeVerificationFailedException._from_json(
                data, message, response=response
            )
        case "FunctionVersionsPerCapacityProviderLimitExceededException":
            raise capo_lambda.errors.function_versions_per_capacity_provider_limit_exceeded_exception.FunctionVersionsPerCapacityProviderLimitExceededException._from_json(
                data, message, response=response
            )
        case "InvalidCodeSignatureException":
            raise capo_lambda.errors.invalid_code_signature_exception.InvalidCodeSignatureException._from_json(
                data, message, response=response
            )
        case "InvalidParameterValueException":
            raise capo_lambda.errors.invalid_parameter_value_exception.InvalidParameterValueException._from_json(
                data, message, response=response
            )
        case "ResourceConflictException":
            raise capo_lambda.errors.resource_conflict_exception.ResourceConflictException._from_json(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_lambda.errors.resource_not_found_exception.ResourceNotFoundException._from_json(
                data, message, response=response
            )
        case "ServiceException":
            raise capo_lambda.errors.service_exception.ServiceException._from_json(
                data, message, response=response
            )
        case "TooManyRequestsException":
            raise capo_lambda.errors.too_many_requests_exception.TooManyRequestsException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_lambda.types.function_configuration.FunctionConfiguration:
    out: capo_lambda.types.function_configuration.FunctionConfiguration = (
        capo_lambda.types.function_configuration._deserialize_json(
            json.loads(response.read() or b"{}")
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_lambda.types.function_configuration.FunctionConfiguration:
    out: capo_lambda.types.function_configuration.FunctionConfiguration = (
        capo_lambda.types.function_configuration._deserialize_json(
            json.loads(await response.aread() or b"{}")
        )
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_lambda._auth._signers.Signer | None:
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
            sigv4_config = capo_lambda._auth._sigv4.build_sigv4_auth_scheme(
                "lambda", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_lambda._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_lambda.types.create_function_request.CreateFunctionRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/2015-03-31/functions"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    body: bytes | None = json.dumps(
        capo_lambda.types.create_function_request._serialize_json(input_),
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


def create_function(
    options: OperationOptions,
    input_: capo_lambda.types.create_function_request.CreateFunctionRequest,
) -> tuple[
    capo_lambda.types.function_configuration.FunctionConfiguration, zapros.Response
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


async def async_create_function(
    options: AsyncOperationOptions,
    input_: capo_lambda.types.create_function_request.CreateFunctionRequest,
) -> tuple[
    capo_lambda.types.function_configuration.FunctionConfiguration, zapros.Response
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
