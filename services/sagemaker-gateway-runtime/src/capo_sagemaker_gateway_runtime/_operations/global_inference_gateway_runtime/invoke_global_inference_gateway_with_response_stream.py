"""Generated from Smithy shape ``com.amazonaws.sagemakergatewayruntime#InvokeGlobalInferenceGatewayWithResponseStream``."""

from __future__ import annotations

import functools
import json
from typing import Any, cast
from urllib.parse import quote

import zapros
from typing_extensions import Never

import capo_sagemaker_gateway_runtime._auth._signers
import capo_sagemaker_gateway_runtime._auth._sigv4
import capo_sagemaker_gateway_runtime._protocol.eventstream
import capo_sagemaker_gateway_runtime.errors.access_denied_exception
import capo_sagemaker_gateway_runtime.errors.bad_gateway_exception
import capo_sagemaker_gateway_runtime.errors.gateway_timeout_exception
import capo_sagemaker_gateway_runtime.errors.internal_server_exception
import capo_sagemaker_gateway_runtime.errors.internal_stream_failure
import capo_sagemaker_gateway_runtime.errors.model_stream_error
import capo_sagemaker_gateway_runtime.errors.payload_too_large_exception
import capo_sagemaker_gateway_runtime.errors.resource_not_found_exception
import capo_sagemaker_gateway_runtime.errors.service_unavailable_exception
import capo_sagemaker_gateway_runtime.errors.throttling_exception
import capo_sagemaker_gateway_runtime.types.invoke_global_inference_gateway_with_response_stream_input
import capo_sagemaker_gateway_runtime.types.invoke_global_inference_gateway_with_response_stream_output
import capo_sagemaker_gateway_runtime.types.request_payload_blob
import capo_sagemaker_gateway_runtime.types.response_stream
from capo_sagemaker_gateway_runtime._protocol.errors import parse_error_metadata_json
from capo_sagemaker_gateway_runtime._protocol.eventstream import (
    MessageDecoder,
    async_raw_stream_to_events,
    raw_stream_to_events,
)
from capo_sagemaker_gateway_runtime._rule_engine._endpoint_rule_set import (
    EndpointParams,
    resolve,
)
from capo_sagemaker_gateway_runtime._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_sagemaker_gateway_runtime.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_sagemaker_gateway_runtime.errors.access_denied_exception.AccessDeniedException._from_json(
                data, message, response=response
            )
        case "BadGatewayException":
            raise capo_sagemaker_gateway_runtime.errors.bad_gateway_exception.BadGatewayException._from_json(
                data, message, response=response
            )
        case "GatewayTimeoutException":
            raise capo_sagemaker_gateway_runtime.errors.gateway_timeout_exception.GatewayTimeoutException._from_json(
                data, message, response=response
            )
        case "InternalServerException":
            raise capo_sagemaker_gateway_runtime.errors.internal_server_exception.InternalServerException._from_json(
                data, message, response=response
            )
        case "InternalStreamFailure":
            raise capo_sagemaker_gateway_runtime.errors.internal_stream_failure.InternalStreamFailure._from_json(
                data, message, response=response
            )
        case "ModelStreamError":
            raise capo_sagemaker_gateway_runtime.errors.model_stream_error.ModelStreamError._from_json(
                data, message, response=response
            )
        case "PayloadTooLargeException":
            raise capo_sagemaker_gateway_runtime.errors.payload_too_large_exception.PayloadTooLargeException._from_json(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_sagemaker_gateway_runtime.errors.resource_not_found_exception.ResourceNotFoundException._from_json(
                data, message, response=response
            )
        case "ServiceUnavailableException":
            raise capo_sagemaker_gateway_runtime.errors.service_unavailable_exception.ServiceUnavailableException._from_json(
                data, message, response=response
            )
        case "ThrottlingException":
            raise capo_sagemaker_gateway_runtime.errors.throttling_exception.ThrottlingException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_sagemaker_gateway_runtime.types.invoke_global_inference_gateway_with_response_stream_output.InvokeGlobalInferenceGatewayWithResponseStreamOutput:
    _message_decoder = MessageDecoder()
    _union_deser = functools.partial(
        capo_sagemaker_gateway_runtime.types.response_stream._deserialize_event_json,
        response=response,
    )
    _iter = cast(Any, response.iter_bytes())
    out: capo_sagemaker_gateway_runtime.types.invoke_global_inference_gateway_with_response_stream_output.InvokeGlobalInferenceGatewayWithResponseStreamOutput = {
        "body": cast(Any, raw_stream_to_events(_iter, _message_decoder, _union_deser))
    }  # type: ignore[reportAssignmentType]
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_sagemaker_gateway_runtime.types.invoke_global_inference_gateway_with_response_stream_output.InvokeGlobalInferenceGatewayWithResponseStreamOutput:
    _message_decoder = MessageDecoder()
    _union_deser = functools.partial(
        capo_sagemaker_gateway_runtime.types.response_stream._deserialize_event_json,
        response=response,
    )
    _iter = cast(Any, response.async_iter_bytes())
    out: capo_sagemaker_gateway_runtime.types.invoke_global_inference_gateway_with_response_stream_output.InvokeGlobalInferenceGatewayWithResponseStreamOutput = {
        "body": cast(
            Any, async_raw_stream_to_events(_iter, _message_decoder, _union_deser)
        )
    }  # type: ignore[reportAssignmentType]
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_sagemaker_gateway_runtime._auth._signers.Signer | None:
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
                capo_sagemaker_gateway_runtime._auth._sigv4.build_sigv4_auth_scheme(
                    "sagemaker", options.region, endpoint_scheme
                )
            )
            if sigv4_config is not None:
                return capo_sagemaker_gateway_runtime._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_sagemaker_gateway_runtime.types.invoke_global_inference_gateway_with_response_stream_input.InvokeGlobalInferenceGatewayWithResponseStreamInput,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    url = (
        endpoint.url.rstrip("/")
        + "/global-inference-gateway/{GatewayId}/invocations-response-stream"
    )
    url = url.replace("{GatewayId}", quote(input_["gateway_id"], safe=""))
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    if "accept" in input_:
        headers["Accept"] = input_["accept"]
    if "content_type" in input_:
        headers["Content-Type"] = input_["content_type"]
    if "customer_identity_token" in input_:
        headers["X-Amzn-SageMaker-Customer-Identity-Token"] = input_[
            "customer_identity_token"
        ]
    body: bytes | None = input_["body"]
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


def invoke_global_inference_gateway_with_response_stream(
    options: OperationOptions,
    input_: capo_sagemaker_gateway_runtime.types.invoke_global_inference_gateway_with_response_stream_input.InvokeGlobalInferenceGatewayWithResponseStreamInput,
) -> tuple[
    capo_sagemaker_gateway_runtime.types.invoke_global_inference_gateway_with_response_stream_output.InvokeGlobalInferenceGatewayWithResponseStreamOutput,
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


async def async_invoke_global_inference_gateway_with_response_stream(
    options: AsyncOperationOptions,
    input_: capo_sagemaker_gateway_runtime.types.invoke_global_inference_gateway_with_response_stream_input.InvokeGlobalInferenceGatewayWithResponseStreamInput,
) -> tuple[
    capo_sagemaker_gateway_runtime.types.invoke_global_inference_gateway_with_response_stream_output.InvokeGlobalInferenceGatewayWithResponseStreamOutput,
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
