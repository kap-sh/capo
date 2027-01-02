"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeTrainingJob``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_sagemaker._auth._signers
import capo_sagemaker._auth._sigv4
import capo_sagemaker._protocol.eventstream
import capo_sagemaker.errors.resource_not_found
import capo_sagemaker.types.algorithm_specification
import capo_sagemaker.types.checkpoint_config
import capo_sagemaker.types.debug_hook_config
import capo_sagemaker.types.debug_rule_configurations
import capo_sagemaker.types.debug_rule_evaluation_statuses
import capo_sagemaker.types.describe_training_job_request
import capo_sagemaker.types.describe_training_job_response
import capo_sagemaker.types.detailed_observability_config
import capo_sagemaker.types.experiment_config
import capo_sagemaker.types.final_metric_data_list
import capo_sagemaker.types.hyper_parameters
import capo_sagemaker.types.infra_check_config
import capo_sagemaker.types.input_data_config
import capo_sagemaker.types.mlflow_config
import capo_sagemaker.types.mlflow_details
import capo_sagemaker.types.model_artifacts
import capo_sagemaker.types.model_package_config
import capo_sagemaker.types.output_data_config
import capo_sagemaker.types.profiler_config
import capo_sagemaker.types.profiler_rule_configurations
import capo_sagemaker.types.profiler_rule_evaluation_statuses
import capo_sagemaker.types.profiling_status
import capo_sagemaker.types.remote_debug_config
import capo_sagemaker.types.resource_config
import capo_sagemaker.types.retry_strategy
import capo_sagemaker.types.secondary_status
import capo_sagemaker.types.secondary_status_transitions
import capo_sagemaker.types.serverless_job_config
import capo_sagemaker.types.stopping_condition
import capo_sagemaker.types.tensor_board_output_config
import capo_sagemaker.types.timestamp
import capo_sagemaker.types.training_environment_map
import capo_sagemaker.types.training_job_status
import capo_sagemaker.types.training_progress_info
import capo_sagemaker.types.vpc_config
import capo_sagemaker.types.warm_pool_status
from capo_sagemaker._protocol.errors import parse_error_metadata_json
from capo_sagemaker._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_sagemaker._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_sagemaker.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "ResourceNotFound":
            raise capo_sagemaker.errors.resource_not_found.ResourceNotFound._from_aws_json_1_1(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_sagemaker.types.describe_training_job_response.DescribeTrainingJobResponse:
    out: capo_sagemaker.types.describe_training_job_response.DescribeTrainingJobResponse = capo_sagemaker.types.describe_training_job_response._deserialize_aws_json_1_1(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_sagemaker.types.describe_training_job_response.DescribeTrainingJobResponse:
    out: capo_sagemaker.types.describe_training_job_response.DescribeTrainingJobResponse = capo_sagemaker.types.describe_training_job_response._deserialize_aws_json_1_1(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_sagemaker._auth._signers.Signer | None:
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
            sigv4_config = capo_sagemaker._auth._sigv4.build_sigv4_auth_scheme(
                "sagemaker", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_sagemaker._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_sagemaker.types.describe_training_job_request.DescribeTrainingJobRequest,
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
    headers["X-Amz-Target"] = "SageMaker.DescribeTrainingJob"
    body: bytes | None = json.dumps(
        capo_sagemaker.types.describe_training_job_request._serialize_aws_json_1_1(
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


def describe_training_job(
    options: OperationOptions,
    input_: capo_sagemaker.types.describe_training_job_request.DescribeTrainingJobRequest,
) -> tuple[
    capo_sagemaker.types.describe_training_job_response.DescribeTrainingJobResponse,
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


async def async_describe_training_job(
    options: AsyncOperationOptions,
    input_: capo_sagemaker.types.describe_training_job_request.DescribeTrainingJobRequest,
) -> tuple[
    capo_sagemaker.types.describe_training_job_response.DescribeTrainingJobResponse,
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
