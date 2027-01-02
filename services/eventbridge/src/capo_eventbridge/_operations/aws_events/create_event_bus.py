"""Generated from Smithy shape ``com.amazonaws.eventbridge#CreateEventBus``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_eventbridge._auth._signers
import capo_eventbridge._auth._sigv4
import capo_eventbridge._auth._sigv4a
import capo_eventbridge._protocol.eventstream
import capo_eventbridge.errors.concurrent_modification_exception
import capo_eventbridge.errors.internal_exception
import capo_eventbridge.errors.invalid_state_exception
import capo_eventbridge.errors.limit_exceeded_exception
import capo_eventbridge.errors.operation_disabled_exception
import capo_eventbridge.errors.resource_already_exists_exception
import capo_eventbridge.errors.resource_not_found_exception
import capo_eventbridge.types.create_event_bus_request
import capo_eventbridge.types.create_event_bus_response
import capo_eventbridge.types.dead_letter_config
import capo_eventbridge.types.log_config
import capo_eventbridge.types.tag_list
from capo_eventbridge._protocol.errors import parse_error_metadata_json
from capo_eventbridge._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_eventbridge._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_eventbridge.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "ConcurrentModificationException":
            raise capo_eventbridge.errors.concurrent_modification_exception.ConcurrentModificationException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InternalException":
            raise capo_eventbridge.errors.internal_exception.InternalException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidStateException":
            raise capo_eventbridge.errors.invalid_state_exception.InvalidStateException._from_aws_json_1_1(
                data, message, response=response
            )
        case "LimitExceededException":
            raise capo_eventbridge.errors.limit_exceeded_exception.LimitExceededException._from_aws_json_1_1(
                data, message, response=response
            )
        case "OperationDisabledException":
            raise capo_eventbridge.errors.operation_disabled_exception.OperationDisabledException._from_aws_json_1_1(
                data, message, response=response
            )
        case "ResourceAlreadyExistsException":
            raise capo_eventbridge.errors.resource_already_exists_exception.ResourceAlreadyExistsException._from_aws_json_1_1(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_eventbridge.errors.resource_not_found_exception.ResourceNotFoundException._from_aws_json_1_1(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_eventbridge.types.create_event_bus_response.CreateEventBusResponse:
    out: capo_eventbridge.types.create_event_bus_response.CreateEventBusResponse = (
        capo_eventbridge.types.create_event_bus_response._deserialize_aws_json_1_1(
            json.loads(response.read() or b"{}")
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_eventbridge.types.create_event_bus_response.CreateEventBusResponse:
    out: capo_eventbridge.types.create_event_bus_response.CreateEventBusResponse = (
        capo_eventbridge.types.create_event_bus_response._deserialize_aws_json_1_1(
            json.loads(await response.aread() or b"{}")
        )
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_eventbridge._auth._signers.Signer | None:
    name_to_schema = {s["name"]: s for s in (auth_schemes or [])}  # noqa: F841
    if (
        options.credentials_provider is not None
        and name_to_schema
        and not name_to_schema.keys() & {"sigv4", "sigv4-s3express", "sigv4a"}
    ):
        raise RuntimeError(
            "Endpoint requires an unsupported auth scheme: " + ", ".join(name_to_schema)
        )
    if options.credentials_provider is not None:
        endpoint_scheme = name_to_schema.get("sigv4") or name_to_schema.get(
            "sigv4-s3express"
        )
        if endpoint_scheme is not None or not name_to_schema:
            sigv4_config = capo_eventbridge._auth._sigv4.build_sigv4_auth_scheme(
                "events", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_eventbridge._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    if options.credentials_provider is not None:
        sigv4a_config = capo_eventbridge._auth._sigv4a.build_sigv4a_auth_scheme(
            "events", auth_schemes
        )
        if sigv4a_config is not None:
            return capo_eventbridge._auth._signers.SigV4ASigner(
                options.credentials_provider, auth_scheme=sigv4a_config
            )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_eventbridge.types.create_event_bus_request.CreateEventBusRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
            EndpointId=options.endpoint_id,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    headers["X-Amz-Target"] = "AWSEvents.CreateEventBus"
    body: bytes | None = json.dumps(
        capo_eventbridge.types.create_event_bus_request._serialize_aws_json_1_1(input_),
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


def create_event_bus(
    options: OperationOptions,
    input_: capo_eventbridge.types.create_event_bus_request.CreateEventBusRequest,
) -> tuple[
    capo_eventbridge.types.create_event_bus_response.CreateEventBusResponse,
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


async def async_create_event_bus(
    options: AsyncOperationOptions,
    input_: capo_eventbridge.types.create_event_bus_request.CreateEventBusRequest,
) -> tuple[
    capo_eventbridge.types.create_event_bus_response.CreateEventBusResponse,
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
