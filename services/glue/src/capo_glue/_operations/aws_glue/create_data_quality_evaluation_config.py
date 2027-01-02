"""Generated from Smithy shape ``com.amazonaws.glue#CreateDataQualityEvaluationConfig``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_glue._auth._signers
import capo_glue._auth._sigv4
import capo_glue._protocol.eventstream
import capo_glue.errors.access_denied_exception
import capo_glue.errors.already_exists_exception
import capo_glue.errors.entity_not_found_exception
import capo_glue.errors.idempotent_parameter_mismatch_exception
import capo_glue.errors.internal_service_exception
import capo_glue.errors.invalid_input_exception
import capo_glue.errors.operation_timeout_exception
import capo_glue.errors.resource_number_limit_exceeded_exception
import capo_glue.types.create_data_quality_evaluation_config_request
import capo_glue.types.create_data_quality_evaluation_config_response
import capo_glue.types.data_quality_evaluation_config_additional_run_options
import capo_glue.types.data_quality_evaluation_config_data_source
import capo_glue.types.data_quality_evaluation_config_level
import capo_glue.types.data_quality_evaluation_config_managed_ruleset
import capo_glue.types.data_quality_evaluation_config_triggers
import capo_glue.types.data_quality_evaluation_run_mode
import capo_glue.types.data_source_map
import capo_glue.types.tags_map
import capo_glue.types.timestamp
from capo_glue._protocol.errors import parse_error_metadata_json
from capo_glue._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_glue._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_glue.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_glue.errors.access_denied_exception.AccessDeniedException._from_aws_json_1_1(
                data, message, response=response
            )
        case "AlreadyExistsException":
            raise capo_glue.errors.already_exists_exception.AlreadyExistsException._from_aws_json_1_1(
                data, message, response=response
            )
        case "EntityNotFoundException":
            raise capo_glue.errors.entity_not_found_exception.EntityNotFoundException._from_aws_json_1_1(
                data, message, response=response
            )
        case "IdempotentParameterMismatchException":
            raise capo_glue.errors.idempotent_parameter_mismatch_exception.IdempotentParameterMismatchException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InternalServiceException":
            raise capo_glue.errors.internal_service_exception.InternalServiceException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidInputException":
            raise capo_glue.errors.invalid_input_exception.InvalidInputException._from_aws_json_1_1(
                data, message, response=response
            )
        case "OperationTimeoutException":
            raise capo_glue.errors.operation_timeout_exception.OperationTimeoutException._from_aws_json_1_1(
                data, message, response=response
            )
        case "ResourceNumberLimitExceededException":
            raise capo_glue.errors.resource_number_limit_exceeded_exception.ResourceNumberLimitExceededException._from_aws_json_1_1(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_glue.types.create_data_quality_evaluation_config_response.CreateDataQualityEvaluationConfigResponse:
    out: capo_glue.types.create_data_quality_evaluation_config_response.CreateDataQualityEvaluationConfigResponse = capo_glue.types.create_data_quality_evaluation_config_response._deserialize_aws_json_1_1(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_glue.types.create_data_quality_evaluation_config_response.CreateDataQualityEvaluationConfigResponse:
    out: capo_glue.types.create_data_quality_evaluation_config_response.CreateDataQualityEvaluationConfigResponse = capo_glue.types.create_data_quality_evaluation_config_response._deserialize_aws_json_1_1(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_glue._auth._signers.Signer | None:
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
            sigv4_config = capo_glue._auth._sigv4.build_sigv4_auth_scheme(
                "glue", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_glue._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_glue.types.create_data_quality_evaluation_config_request.CreateDataQualityEvaluationConfigRequest,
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
    headers["X-Amz-Target"] = "AWSGlue.CreateDataQualityEvaluationConfig"
    body: bytes | None = json.dumps(
        capo_glue.types.create_data_quality_evaluation_config_request._serialize_aws_json_1_1(
            input_
        ),
        allow_nan=False,
    ).encode()
    headers["content-type"] = "application/x-amz-json-1.1"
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


def create_data_quality_evaluation_config(
    options: OperationOptions,
    input_: capo_glue.types.create_data_quality_evaluation_config_request.CreateDataQualityEvaluationConfigRequest,
) -> tuple[
    capo_glue.types.create_data_quality_evaluation_config_response.CreateDataQualityEvaluationConfigResponse,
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


async def async_create_data_quality_evaluation_config(
    options: AsyncOperationOptions,
    input_: capo_glue.types.create_data_quality_evaluation_config_request.CreateDataQualityEvaluationConfigRequest,
) -> tuple[
    capo_glue.types.create_data_quality_evaluation_config_response.CreateDataQualityEvaluationConfigResponse,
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
