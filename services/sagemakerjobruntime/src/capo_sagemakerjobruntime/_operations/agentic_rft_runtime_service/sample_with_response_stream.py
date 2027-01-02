"""Generated from Smithy shape ``com.amazonaws.sagemakerjobruntime#SampleWithResponseStream``."""

from __future__ import annotations

import json
from typing import Any, cast

import zapros
from typing_extensions import Never

import capo_sagemakerjobruntime._auth._signers
import capo_sagemakerjobruntime._auth._sigv4
import capo_sagemakerjobruntime._protocol.eventstream
import capo_sagemakerjobruntime.errors.access_denied_exception
import capo_sagemakerjobruntime.errors.internal_service_error
import capo_sagemakerjobruntime.errors.resource_not_found_exception
import capo_sagemakerjobruntime.errors.service_quota_exceeded_exception
import capo_sagemakerjobruntime.errors.throttling_exception
import capo_sagemakerjobruntime.errors.validation_exception
import capo_sagemakerjobruntime.types.inference_request_body
import capo_sagemakerjobruntime.types.response_stream
import capo_sagemakerjobruntime.types.sample_with_response_stream_request
import capo_sagemakerjobruntime.types.sample_with_response_stream_response
from capo_sagemakerjobruntime._protocol.errors import parse_error_metadata_json
from capo_sagemakerjobruntime._rule_engine._endpoint_rule_set import (
    EndpointParams,
    resolve,
)
from capo_sagemakerjobruntime._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_sagemakerjobruntime.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_sagemakerjobruntime.errors.access_denied_exception.AccessDeniedException._from_json(
                data, message, response=response
            )
        case "InternalServiceError":
            raise capo_sagemakerjobruntime.errors.internal_service_error.InternalServiceError._from_json(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_sagemakerjobruntime.errors.resource_not_found_exception.ResourceNotFoundException._from_json(
                data, message, response=response
            )
        case "ServiceQuotaExceededException":
            raise capo_sagemakerjobruntime.errors.service_quota_exceeded_exception.ServiceQuotaExceededException._from_json(
                data, message, response=response
            )
        case "ThrottlingException":
            raise capo_sagemakerjobruntime.errors.throttling_exception.ThrottlingException._from_json(
                data, message, response=response
            )
        case "ValidationException":
            raise capo_sagemakerjobruntime.errors.validation_exception.ValidationException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_sagemakerjobruntime.types.sample_with_response_stream_response.SampleWithResponseStreamResponse:
    _iter = cast(Any, response.iter_raw())
    out: capo_sagemakerjobruntime.types.sample_with_response_stream_response.SampleWithResponseStreamResponse = {
        "body": _iter
    }  # type: ignore[reportAssignmentType]
    if "Content-Type" in response.headers:
        out["content_type"] = response.headers["Content-Type"]
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_sagemakerjobruntime.types.sample_with_response_stream_response.SampleWithResponseStreamResponse:
    _iter = cast(Any, response.async_iter_raw())
    out: capo_sagemakerjobruntime.types.sample_with_response_stream_response.SampleWithResponseStreamResponse = {
        "body": _iter
    }  # type: ignore[reportAssignmentType]
    if "Content-Type" in response.headers:
        out["content_type"] = response.headers["Content-Type"]
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_sagemakerjobruntime._auth._signers.Signer | None:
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
            sigv4_config = (
                capo_sagemakerjobruntime._auth._sigv4.build_sigv4_auth_scheme(
                    "sagemaker", options.region, endpoint_scheme
                )
            )
            if sigv4_config is not None:
                return capo_sagemakerjobruntime._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_sagemakerjobruntime.types.sample_with_response_stream_request.SampleWithResponseStreamRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            UseFIPS=options.use_fips, Endpoint=options.endpoint, Region=options.region
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/sample-with-response-stream"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    if "job_arn" in input_:
        headers["X-Amzn-SageMaker-Job-Arn"] = input_["job_arn"]
    if "trajectory_id" in input_:
        headers["X-Amzn-SageMaker-Trajectory-Id"] = input_["trajectory_id"]
    body: bytes | None = input_["body"]
    headers["content-type"] = "application/octet-stream"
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


def sample_with_response_stream(
    options: OperationOptions,
    input_: capo_sagemakerjobruntime.types.sample_with_response_stream_request.SampleWithResponseStreamRequest,
) -> tuple[
    capo_sagemakerjobruntime.types.sample_with_response_stream_response.SampleWithResponseStreamResponse,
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


async def async_sample_with_response_stream(
    options: AsyncOperationOptions,
    input_: capo_sagemakerjobruntime.types.sample_with_response_stream_request.SampleWithResponseStreamRequest,
) -> tuple[
    capo_sagemakerjobruntime.types.sample_with_response_stream_response.SampleWithResponseStreamResponse,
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
