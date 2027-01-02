"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#InvokeModelWithBidirectionalStream``."""

from __future__ import annotations

import functools
import json
from typing import Any, cast
from urllib.parse import quote

import zapros
from typing_extensions import Never

import capo_bedrock_runtime._auth._signers
import capo_bedrock_runtime._auth._sigv4
import capo_bedrock_runtime._iter
import capo_bedrock_runtime._protocol.eventstream
import capo_bedrock_runtime.errors.access_denied_exception
import capo_bedrock_runtime.errors.internal_server_exception
import capo_bedrock_runtime.errors.model_error_exception
import capo_bedrock_runtime.errors.model_not_ready_exception
import capo_bedrock_runtime.errors.model_stream_error_exception
import capo_bedrock_runtime.errors.model_timeout_exception
import capo_bedrock_runtime.errors.resource_not_found_exception
import capo_bedrock_runtime.errors.service_quota_exceeded_exception
import capo_bedrock_runtime.errors.service_unavailable_exception
import capo_bedrock_runtime.errors.throttling_exception
import capo_bedrock_runtime.errors.validation_exception
import capo_bedrock_runtime.types.invoke_model_with_bidirectional_stream_input
import capo_bedrock_runtime.types.invoke_model_with_bidirectional_stream_output
import capo_bedrock_runtime.types.invoke_model_with_bidirectional_stream_request
import capo_bedrock_runtime.types.invoke_model_with_bidirectional_stream_response
from capo_bedrock_runtime._protocol.errors import parse_error_metadata_json
from capo_bedrock_runtime._protocol.eventstream import (
    MessageDecoder,
    async_raw_stream_to_events,
    raw_stream_to_events,
)
from capo_bedrock_runtime._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_bedrock_runtime._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_bedrock_runtime.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_bedrock_runtime.errors.access_denied_exception.AccessDeniedException._from_json(
                data, message, response=response
            )
        case "InternalServerException":
            raise capo_bedrock_runtime.errors.internal_server_exception.InternalServerException._from_json(
                data, message, response=response
            )
        case "ModelErrorException":
            raise capo_bedrock_runtime.errors.model_error_exception.ModelErrorException._from_json(
                data, message, response=response
            )
        case "ModelNotReadyException":
            raise capo_bedrock_runtime.errors.model_not_ready_exception.ModelNotReadyException._from_json(
                data, message, response=response
            )
        case "ModelStreamErrorException":
            raise capo_bedrock_runtime.errors.model_stream_error_exception.ModelStreamErrorException._from_json(
                data, message, response=response
            )
        case "ModelTimeoutException":
            raise capo_bedrock_runtime.errors.model_timeout_exception.ModelTimeoutException._from_json(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_bedrock_runtime.errors.resource_not_found_exception.ResourceNotFoundException._from_json(
                data, message, response=response
            )
        case "ServiceQuotaExceededException":
            raise capo_bedrock_runtime.errors.service_quota_exceeded_exception.ServiceQuotaExceededException._from_json(
                data, message, response=response
            )
        case "ServiceUnavailableException":
            raise capo_bedrock_runtime.errors.service_unavailable_exception.ServiceUnavailableException._from_json(
                data, message, response=response
            )
        case "ThrottlingException":
            raise capo_bedrock_runtime.errors.throttling_exception.ThrottlingException._from_json(
                data, message, response=response
            )
        case "ValidationException":
            raise capo_bedrock_runtime.errors.validation_exception.ValidationException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_bedrock_runtime.types.invoke_model_with_bidirectional_stream_response.InvokeModelWithBidirectionalStreamResponse:
    _message_decoder = MessageDecoder()
    _union_deser = functools.partial(
        capo_bedrock_runtime.types.invoke_model_with_bidirectional_stream_output._deserialize_event_json,
        response=response,
    )
    _iter = cast(Any, response.iter_bytes())
    out: capo_bedrock_runtime.types.invoke_model_with_bidirectional_stream_response.InvokeModelWithBidirectionalStreamResponse = {
        "body": cast(Any, raw_stream_to_events(_iter, _message_decoder, _union_deser))
    }  # type: ignore[reportAssignmentType]
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_bedrock_runtime.types.invoke_model_with_bidirectional_stream_response.InvokeModelWithBidirectionalStreamResponse:
    _message_decoder = MessageDecoder()
    _union_deser = functools.partial(
        capo_bedrock_runtime.types.invoke_model_with_bidirectional_stream_output._deserialize_event_json,
        response=response,
    )
    _iter = cast(Any, response.async_iter_bytes())
    out: capo_bedrock_runtime.types.invoke_model_with_bidirectional_stream_response.InvokeModelWithBidirectionalStreamResponse = {
        "body": cast(
            Any, async_raw_stream_to_events(_iter, _message_decoder, _union_deser)
        )
    }  # type: ignore[reportAssignmentType]
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_bedrock_runtime._auth._signers.Signer | None:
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
            sigv4_config = capo_bedrock_runtime._auth._sigv4.build_sigv4_auth_scheme(
                "bedrock", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_bedrock_runtime._auth._signers.SigV4Signer(
                    options.credentials_provider,
                    auth_scheme=sigv4_config,
                    event_stream=True,
                )
    if options.bearer_provider is not None:
        return capo_bedrock_runtime._auth._signers.HttpBearerSigner(
            options.bearer_provider
        )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_bedrock_runtime.types.invoke_model_with_bidirectional_stream_request.InvokeModelWithBidirectionalStreamRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/model/{modelId}/invoke-with-bidirectional-stream"
    url = url.replace("{modelId}", quote(input_["model_id"], safe=""))
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}

    body = capo_bedrock_runtime._iter.map_sync_iterator(
        input_["body"],
        capo_bedrock_runtime.types.invoke_model_with_bidirectional_stream_input._serialize_event_json,
    )

    headers["content-type"] = "application/vnd.amazon-eventstream"
    signer = (
        None
        if options.anonymous
        else get_signer(options, auth_schemes=endpoint.properties.get("authSchemes"))
    )
    normalized_url = zapros.URL(url)
    for k, v in params:
        normalized_url.search_params.append(k, v)
    return zapros.Request(
        normalized_url,
        "POST",
        headers=headers,
        body=body,
        context={
            "signer": signer,
            "handler_overrides": {
                "network": {
                    "http1": False,
                    "http2": True,
                    "http2_bidirectional_experimental": True,
                }
            },
        },
    )


def async_build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_bedrock_runtime.types.invoke_model_with_bidirectional_stream_request.InvokeModelWithBidirectionalStreamRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/model/{modelId}/invoke-with-bidirectional-stream"
    url = url.replace("{modelId}", quote(input_["model_id"], safe=""))
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}

    body = capo_bedrock_runtime._iter.map_async_iterator(
        input_["body"],
        capo_bedrock_runtime.types.invoke_model_with_bidirectional_stream_input._serialize_event_json,
    )

    headers["content-type"] = "application/vnd.amazon-eventstream"
    signer = (
        None
        if options.anonymous
        else get_signer(options, auth_schemes=endpoint.properties.get("authSchemes"))
    )
    normalized_url = zapros.URL(url)
    for k, v in params:
        normalized_url.search_params.append(k, v)
    return zapros.Request(
        normalized_url,
        "POST",
        headers=headers,
        body=body,
        context={
            "signer": signer,
            "handler_overrides": {
                "network": {
                    "http1": False,
                    "http2": True,
                    "http2_bidirectional_experimental": True,
                }
            },
        },
    )


def invoke_model_with_bidirectional_stream(
    options: OperationOptions,
    input_: capo_bedrock_runtime.types.invoke_model_with_bidirectional_stream_request.InvokeModelWithBidirectionalStreamRequest,
) -> tuple[
    capo_bedrock_runtime.types.invoke_model_with_bidirectional_stream_response.InvokeModelWithBidirectionalStreamResponse,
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


async def async_invoke_model_with_bidirectional_stream(
    options: AsyncOperationOptions,
    input_: capo_bedrock_runtime.types.invoke_model_with_bidirectional_stream_request.InvokeModelWithBidirectionalStreamRequest,
) -> tuple[
    capo_bedrock_runtime.types.invoke_model_with_bidirectional_stream_response.InvokeModelWithBidirectionalStreamResponse,
    zapros.Response,
]:
    response = await options.client.handler.ahandle(
        async_build_request(options, input_)
    )
    try:
        if response.status >= 300:
            await response.aread()
            raise_error(response, handle_error)
        return await async_handle_response(response), response
    except BaseException:
        await response.aclose()
        raise
