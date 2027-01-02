"""Generated from Smithy shape ``com.amazonaws.iotsitewise#DescribeComputationModelExecutionSummary``."""

from __future__ import annotations

import json
from typing import Any
from urllib.parse import quote

import zapros
from typing_extensions import Never

import capo_iotsitewise._auth._signers
import capo_iotsitewise._auth._sigv4
import capo_iotsitewise._protocol.eventstream
import capo_iotsitewise.errors.internal_failure_exception
import capo_iotsitewise.errors.invalid_request_exception
import capo_iotsitewise.errors.resource_not_found_exception
import capo_iotsitewise.errors.throttling_exception
import capo_iotsitewise.types.computation_model_execution_summary
import capo_iotsitewise.types.describe_computation_model_execution_summary_request
import capo_iotsitewise.types.describe_computation_model_execution_summary_response
import capo_iotsitewise.types.resolve_to
import capo_iotsitewise.types.resolve_to_resource_type
from capo_iotsitewise._protocol.errors import parse_error_metadata_json
from capo_iotsitewise._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_iotsitewise._rule_engine._endpoint_runtime import add_host_prefix
from capo_iotsitewise._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_iotsitewise.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "InternalFailureException":
            raise capo_iotsitewise.errors.internal_failure_exception.InternalFailureException._from_json(
                data, message, response=response
            )
        case "InvalidRequestException":
            raise capo_iotsitewise.errors.invalid_request_exception.InvalidRequestException._from_json(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_iotsitewise.errors.resource_not_found_exception.ResourceNotFoundException._from_json(
                data, message, response=response
            )
        case "ThrottlingException":
            raise capo_iotsitewise.errors.throttling_exception.ThrottlingException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_iotsitewise.types.describe_computation_model_execution_summary_response.DescribeComputationModelExecutionSummaryResponse:
    out: capo_iotsitewise.types.describe_computation_model_execution_summary_response.DescribeComputationModelExecutionSummaryResponse = capo_iotsitewise.types.describe_computation_model_execution_summary_response._deserialize_json(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_iotsitewise.types.describe_computation_model_execution_summary_response.DescribeComputationModelExecutionSummaryResponse:
    out: capo_iotsitewise.types.describe_computation_model_execution_summary_response.DescribeComputationModelExecutionSummaryResponse = capo_iotsitewise.types.describe_computation_model_execution_summary_response._deserialize_json(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_iotsitewise._auth._signers.Signer | None:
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
            sigv4_config = capo_iotsitewise._auth._sigv4.build_sigv4_auth_scheme(
                "iotsitewise", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_iotsitewise._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_iotsitewise.types.describe_computation_model_execution_summary_request.DescribeComputationModelExecutionSummaryRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    import capo_iotsitewise.types.resolve_to_resource_type

    url = add_host_prefix(endpoint.url, "api.")
    url = url.rstrip("/") + "/computation-models/{computationModelId}/execution-summary"
    url = url.replace(
        "{computationModelId}", quote(input_["computation_model_id"], safe="")
    )
    params: list[tuple[str, str]] = []
    if "resolve_to_resource_type" in input_:
        params.append(
            (
                "resolveToResourceType",
                capo_iotsitewise.types.resolve_to_resource_type._serialize_json(
                    input_["resolve_to_resource_type"]
                ),
            )
        )
    if "resolve_to_resource_id" in input_:
        params.append(("resolveToResourceId", input_["resolve_to_resource_id"]))
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    body: bytes | None = None
    signer = (
        None
        if options.anonymous
        else get_signer(options, auth_schemes=endpoint.properties.get("authSchemes"))
    )
    normalized_url = zapros.URL(url)
    for k, v in params:
        normalized_url.search_params.append(k, v)
    return zapros.Request(
        normalized_url, "GET", headers=headers, body=body, context={"signer": signer}
    )


def describe_computation_model_execution_summary(
    options: OperationOptions,
    input_: capo_iotsitewise.types.describe_computation_model_execution_summary_request.DescribeComputationModelExecutionSummaryRequest,
) -> tuple[
    capo_iotsitewise.types.describe_computation_model_execution_summary_response.DescribeComputationModelExecutionSummaryResponse,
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


async def async_describe_computation_model_execution_summary(
    options: AsyncOperationOptions,
    input_: capo_iotsitewise.types.describe_computation_model_execution_summary_request.DescribeComputationModelExecutionSummaryRequest,
) -> tuple[
    capo_iotsitewise.types.describe_computation_model_execution_summary_response.DescribeComputationModelExecutionSummaryResponse,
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
