"""Generated from Smithy shape ``com.amazonaws.mwaaserverless#UpdateWorkflow``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_mwaa_serverless._auth._signers
import capo_mwaa_serverless._auth._sigv4
import capo_mwaa_serverless._protocol.eventstream
import capo_mwaa_serverless.errors.access_denied_exception
import capo_mwaa_serverless.errors.conflict_exception
import capo_mwaa_serverless.errors.internal_server_exception
import capo_mwaa_serverless.errors.operation_timeout_exception
import capo_mwaa_serverless.errors.resource_not_found_exception
import capo_mwaa_serverless.errors.service_quota_exceeded_exception
import capo_mwaa_serverless.errors.throttling_exception
import capo_mwaa_serverless.errors.validation_exception
import capo_mwaa_serverless.types.code
import capo_mwaa_serverless.types.definition_s3_location
import capo_mwaa_serverless.types.engine_version
import capo_mwaa_serverless.types.environment
import capo_mwaa_serverless.types.logging_configuration
import capo_mwaa_serverless.types.network_configuration
import capo_mwaa_serverless.types.on_behalf_of_identity
import capo_mwaa_serverless.types.timestamp_value
import capo_mwaa_serverless.types.update_workflow_request
import capo_mwaa_serverless.types.update_workflow_response
import capo_mwaa_serverless.types.warning_messages
from capo_mwaa_serverless._protocol.errors import parse_error_metadata_json
from capo_mwaa_serverless._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_mwaa_serverless._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_mwaa_serverless.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_mwaa_serverless.errors.access_denied_exception.AccessDeniedException._from_aws_json_1_0(
                data, message, response=response
            )
        case "ConflictException":
            raise capo_mwaa_serverless.errors.conflict_exception.ConflictException._from_aws_json_1_0(
                data, message, response=response
            )
        case "InternalServerException":
            raise capo_mwaa_serverless.errors.internal_server_exception.InternalServerException._from_aws_json_1_0(
                data, message, response=response
            )
        case "OperationTimeoutException":
            raise capo_mwaa_serverless.errors.operation_timeout_exception.OperationTimeoutException._from_aws_json_1_0(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_mwaa_serverless.errors.resource_not_found_exception.ResourceNotFoundException._from_aws_json_1_0(
                data, message, response=response
            )
        case "ServiceQuotaExceededException":
            raise capo_mwaa_serverless.errors.service_quota_exceeded_exception.ServiceQuotaExceededException._from_aws_json_1_0(
                data, message, response=response
            )
        case "ThrottlingException":
            raise capo_mwaa_serverless.errors.throttling_exception.ThrottlingException._from_aws_json_1_0(
                data, message, response=response
            )
        case "ValidationException":
            raise capo_mwaa_serverless.errors.validation_exception.ValidationException._from_aws_json_1_0(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_mwaa_serverless.types.update_workflow_response.UpdateWorkflowResponse:
    out: capo_mwaa_serverless.types.update_workflow_response.UpdateWorkflowResponse = (
        capo_mwaa_serverless.types.update_workflow_response._deserialize_aws_json_1_0(
            json.loads(response.read() or b"{}")
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_mwaa_serverless.types.update_workflow_response.UpdateWorkflowResponse:
    out: capo_mwaa_serverless.types.update_workflow_response.UpdateWorkflowResponse = (
        capo_mwaa_serverless.types.update_workflow_response._deserialize_aws_json_1_0(
            json.loads(await response.aread() or b"{}")
        )
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_mwaa_serverless._auth._signers.Signer | None:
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
            sigv4_config = capo_mwaa_serverless._auth._sigv4.build_sigv4_auth_scheme(
                "airflow-serverless", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_mwaa_serverless._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_mwaa_serverless.types.update_workflow_request.UpdateWorkflowRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            UseFIPS=options.use_fips, Endpoint=options.endpoint, Region=options.region
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/workflows/{WorkflowArn}"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    headers["X-Amz-Target"] = "AmazonMWAAServerless.UpdateWorkflow"
    body: bytes | None = json.dumps(
        capo_mwaa_serverless.types.update_workflow_request._serialize_aws_json_1_0(
            input_
        ),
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
        normalized_url, "PUT", headers=headers, body=body, context={"signer": signer}
    )


def update_workflow(
    options: OperationOptions,
    input_: capo_mwaa_serverless.types.update_workflow_request.UpdateWorkflowRequest,
) -> tuple[
    capo_mwaa_serverless.types.update_workflow_response.UpdateWorkflowResponse,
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


async def async_update_workflow(
    options: AsyncOperationOptions,
    input_: capo_mwaa_serverless.types.update_workflow_request.UpdateWorkflowRequest,
) -> tuple[
    capo_mwaa_serverless.types.update_workflow_response.UpdateWorkflowResponse,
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
