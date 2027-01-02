"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#CreateSubscriber``."""

from __future__ import annotations

from typing import Any

import zapros
from typing_extensions import Never

import capo_eventbridgev2._auth._signers
import capo_eventbridgev2._auth._sigv4
import capo_eventbridgev2._protocol.eventstream
import capo_eventbridgev2.errors.access_denied_exception
import capo_eventbridgev2.errors.concurrent_modification_exception
import capo_eventbridgev2.errors.idempotent_parameter_mismatch_exception
import capo_eventbridgev2.errors.internal_exception
import capo_eventbridgev2.errors.invalid_input_exception
import capo_eventbridgev2.errors.invalid_state_exception
import capo_eventbridgev2.errors.limit_exceeded_exception
import capo_eventbridgev2.errors.resource_already_exists_exception
import capo_eventbridgev2.errors.resource_not_found_exception
import capo_eventbridgev2.errors.throttling_exception
import capo_eventbridgev2.types.batch_configuration
import capo_eventbridgev2.types.create_subscriber_request
import capo_eventbridgev2.types.create_subscriber_response
import capo_eventbridgev2.types.filter_configuration
import capo_eventbridgev2.types.invoke_configuration
import capo_eventbridgev2.types.log_configuration
import capo_eventbridgev2.types.on_failure_configuration
import capo_eventbridgev2.types.ordering_type
import capo_eventbridgev2.types.point_in_time_configuration
import capo_eventbridgev2.types.retry_policy
import capo_eventbridgev2.types.starting_position
import capo_eventbridgev2.types.subscriber_details
import capo_eventbridgev2.types.subscriber_state
import capo_eventbridgev2.types.tag_map
import capo_eventbridgev2.types.timestamp
import capo_eventbridgev2.types.transformer
from capo_eventbridgev2._protocol import cbor
from capo_eventbridgev2._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_eventbridgev2._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_eventbridgev2.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data, code, message = cbor.parse_error(response)
    match code:
        case "AccessDeniedException":
            raise capo_eventbridgev2.errors.access_denied_exception.AccessDeniedException._from_cbor(
                data, message, response=response
            )
        case "InternalException":
            raise capo_eventbridgev2.errors.internal_exception.InternalException._from_cbor(
                data, message, response=response
            )
        case "InvalidInputException":
            raise capo_eventbridgev2.errors.invalid_input_exception.InvalidInputException._from_cbor(
                data, message, response=response
            )
        case "ThrottlingException":
            raise capo_eventbridgev2.errors.throttling_exception.ThrottlingException._from_cbor(
                data, message, response=response
            )
        case "ConcurrentModificationException":
            raise capo_eventbridgev2.errors.concurrent_modification_exception.ConcurrentModificationException._from_cbor(
                data, message, response=response
            )
        case "IdempotentParameterMismatchException":
            raise capo_eventbridgev2.errors.idempotent_parameter_mismatch_exception.IdempotentParameterMismatchException._from_cbor(
                data, message, response=response
            )
        case "InvalidStateException":
            raise capo_eventbridgev2.errors.invalid_state_exception.InvalidStateException._from_cbor(
                data, message, response=response
            )
        case "LimitExceededException":
            raise capo_eventbridgev2.errors.limit_exceeded_exception.LimitExceededException._from_cbor(
                data, message, response=response
            )
        case "ResourceAlreadyExistsException":
            raise capo_eventbridgev2.errors.resource_already_exists_exception.ResourceAlreadyExistsException._from_cbor(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_eventbridgev2.errors.resource_not_found_exception.ResourceNotFoundException._from_cbor(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_eventbridgev2.types.create_subscriber_response.CreateSubscriberResponse:
    out: capo_eventbridgev2.types.create_subscriber_response.CreateSubscriberResponse = capo_eventbridgev2.types.create_subscriber_response._deserialize_cbor(
        cbor.loads(response.read())
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_eventbridgev2.types.create_subscriber_response.CreateSubscriberResponse:
    out: capo_eventbridgev2.types.create_subscriber_response.CreateSubscriberResponse = capo_eventbridgev2.types.create_subscriber_response._deserialize_cbor(
        cbor.loads(await response.aread())
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_eventbridgev2._auth._signers.Signer | None:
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
            sigv4_config = capo_eventbridgev2._auth._sigv4.build_sigv4_auth_scheme(
                "events", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_eventbridgev2._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_eventbridgev2.types.create_subscriber_request.CreateSubscriberRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            Endpoint=options.endpoint,
            UseFIPS=options.use_fips,
            UseDualStack=options.use_dual_stack,
            AccountId=options.account_id,
            EventBusArn=input_.get("event_bus_arn"),
            AccountIdEndpointMode=options.account_id_endpoint_mode,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/service/AWSEventsV2/operation/CreateSubscriber"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    headers["smithy-protocol"] = "rpc-v2-cbor"
    headers["accept"] = "application/cbor"
    body: bytes | None = cbor.dumps(
        capo_eventbridgev2.types.create_subscriber_request._serialize_cbor(input_)
    )
    headers["content-type"] = "application/cbor"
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


def create_subscriber(
    options: OperationOptions,
    input_: capo_eventbridgev2.types.create_subscriber_request.CreateSubscriberRequest,
) -> tuple[
    capo_eventbridgev2.types.create_subscriber_response.CreateSubscriberResponse,
    zapros.Response,
]:
    response = options.client.handler.handle(build_request(options, input_))
    try:
        if (
            response.status != 200
            or response.headers.get("smithy-protocol") != "rpc-v2-cbor"
        ):
            response.read()
            raise_error(response, handle_error)
        return handle_response(response), response
    except BaseException:
        response.close()
        raise


async def async_create_subscriber(
    options: AsyncOperationOptions,
    input_: capo_eventbridgev2.types.create_subscriber_request.CreateSubscriberRequest,
) -> tuple[
    capo_eventbridgev2.types.create_subscriber_response.CreateSubscriberResponse,
    zapros.Response,
]:
    response = await options.client.handler.ahandle(build_request(options, input_))
    try:
        if (
            response.status != 200
            or response.headers.get("smithy-protocol") != "rpc-v2-cbor"
        ):
            await response.aread()
            raise_error(response, handle_error)
        return await async_handle_response(response), response
    except BaseException:
        await response.aclose()
        raise
