"""Generated from Smithy shape ``com.amazonaws.devopsagent#SendMessage``."""

from __future__ import annotations

import functools
import json
from typing import Any, cast
from urllib.parse import quote

import zapros
from typing_extensions import Never

import capo_devops_agent._auth._signers
import capo_devops_agent._auth._sigv4
import capo_devops_agent._protocol.eventstream
import capo_devops_agent.errors.access_denied_exception
import capo_devops_agent.errors.conflict_exception
import capo_devops_agent.errors.content_size_exceeded_exception
import capo_devops_agent.errors.internal_server_exception
import capo_devops_agent.errors.invalid_parameter_exception
import capo_devops_agent.errors.resource_not_found_exception
import capo_devops_agent.errors.service_quota_exceeded_exception
import capo_devops_agent.errors.throttling_exception
import capo_devops_agent.errors.validation_exception
import capo_devops_agent.types.asset_id_list
import capo_devops_agent.types.send_message_context
import capo_devops_agent.types.send_message_events
import capo_devops_agent.types.send_message_request
import capo_devops_agent.types.send_message_response
from capo_devops_agent._protocol.errors import parse_error_metadata_json
from capo_devops_agent._protocol.eventstream import (
    MessageDecoder,
    async_raw_stream_to_events,
    raw_stream_to_events,
)
from capo_devops_agent._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_devops_agent._rule_engine._endpoint_runtime import add_host_prefix
from capo_devops_agent._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_devops_agent.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_devops_agent.errors.access_denied_exception.AccessDeniedException._from_json(
                data, message, response=response
            )
        case "ConflictException":
            raise capo_devops_agent.errors.conflict_exception.ConflictException._from_json(
                data, message, response=response
            )
        case "ContentSizeExceededException":
            raise capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException._from_json(
                data, message, response=response
            )
        case "InternalServerException":
            raise capo_devops_agent.errors.internal_server_exception.InternalServerException._from_json(
                data, message, response=response
            )
        case "InvalidParameterException":
            raise capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException._from_json(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException._from_json(
                data, message, response=response
            )
        case "ServiceQuotaExceededException":
            raise capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException._from_json(
                data, message, response=response
            )
        case "ThrottlingException":
            raise capo_devops_agent.errors.throttling_exception.ThrottlingException._from_json(
                data, message, response=response
            )
        case "ValidationException":
            raise capo_devops_agent.errors.validation_exception.ValidationException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_devops_agent.types.send_message_response.SendMessageResponse:
    _message_decoder = MessageDecoder()
    _union_deser = functools.partial(
        capo_devops_agent.types.send_message_events._deserialize_event_json,
        response=response,
    )
    _iter = cast(Any, response.iter_bytes())
    out: capo_devops_agent.types.send_message_response.SendMessageResponse = {
        "events": cast(Any, raw_stream_to_events(_iter, _message_decoder, _union_deser))
    }  # type: ignore[reportAssignmentType]
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_devops_agent.types.send_message_response.SendMessageResponse:
    _message_decoder = MessageDecoder()
    _union_deser = functools.partial(
        capo_devops_agent.types.send_message_events._deserialize_event_json,
        response=response,
    )
    _iter = cast(Any, response.async_iter_bytes())
    out: capo_devops_agent.types.send_message_response.SendMessageResponse = {
        "events": cast(
            Any, async_raw_stream_to_events(_iter, _message_decoder, _union_deser)
        )
    }  # type: ignore[reportAssignmentType]
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_devops_agent._auth._signers.Signer | None:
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
            sigv4_config = capo_devops_agent._auth._sigv4.build_sigv4_auth_scheme(
                "aidevops", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_devops_agent._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_devops_agent.types.send_message_request.SendMessageRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            UseFIPS=options.use_fips, Endpoint=options.endpoint, Region=options.region
        )
    )  # noqa: F841
    url = add_host_prefix(endpoint.url, "dp.")
    url = url.rstrip("/") + "/agents/agent-space/{agentSpaceId}/chat/sendMessage"
    url = url.replace("{agentSpaceId}", quote(input_["agent_space_id"], safe=""))
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    body: bytes | None = json.dumps(
        capo_devops_agent.types.send_message_request._serialize_json(input_),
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


def send_message(
    options: OperationOptions,
    input_: capo_devops_agent.types.send_message_request.SendMessageRequest,
) -> tuple[
    capo_devops_agent.types.send_message_response.SendMessageResponse, zapros.Response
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


async def async_send_message(
    options: AsyncOperationOptions,
    input_: capo_devops_agent.types.send_message_request.SendMessageRequest,
) -> tuple[
    capo_devops_agent.types.send_message_response.SendMessageResponse, zapros.Response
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
