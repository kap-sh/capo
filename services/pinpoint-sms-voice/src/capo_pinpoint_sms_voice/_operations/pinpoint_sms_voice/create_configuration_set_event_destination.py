"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoice#CreateConfigurationSetEventDestination``."""

from __future__ import annotations

import json
from typing import Any
from urllib.parse import quote

import zapros
from typing_extensions import Never

import capo_pinpoint_sms_voice._auth._signers
import capo_pinpoint_sms_voice._auth._sigv4
import capo_pinpoint_sms_voice._protocol.eventstream
import capo_pinpoint_sms_voice.errors.already_exists_exception
import capo_pinpoint_sms_voice.errors.bad_request_exception
import capo_pinpoint_sms_voice.errors.internal_service_error_exception
import capo_pinpoint_sms_voice.errors.limit_exceeded_exception
import capo_pinpoint_sms_voice.errors.not_found_exception
import capo_pinpoint_sms_voice.errors.too_many_requests_exception
import capo_pinpoint_sms_voice.types.create_configuration_set_event_destination_request
import capo_pinpoint_sms_voice.types.create_configuration_set_event_destination_response
import capo_pinpoint_sms_voice.types.event_destination_definition
from capo_pinpoint_sms_voice._protocol.errors import parse_error_metadata_json
from capo_pinpoint_sms_voice._rule_engine._endpoint_rule_set import (
    EndpointParams,
    resolve,
)
from capo_pinpoint_sms_voice._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_pinpoint_sms_voice.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AlreadyExistsException":
            raise capo_pinpoint_sms_voice.errors.already_exists_exception.AlreadyExistsException._from_json(
                data, message, response=response
            )
        case "BadRequestException":
            raise capo_pinpoint_sms_voice.errors.bad_request_exception.BadRequestException._from_json(
                data, message, response=response
            )
        case "InternalServiceErrorException":
            raise capo_pinpoint_sms_voice.errors.internal_service_error_exception.InternalServiceErrorException._from_json(
                data, message, response=response
            )
        case "LimitExceededException":
            raise capo_pinpoint_sms_voice.errors.limit_exceeded_exception.LimitExceededException._from_json(
                data, message, response=response
            )
        case "NotFoundException":
            raise capo_pinpoint_sms_voice.errors.not_found_exception.NotFoundException._from_json(
                data, message, response=response
            )
        case "TooManyRequestsException":
            raise capo_pinpoint_sms_voice.errors.too_many_requests_exception.TooManyRequestsException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_pinpoint_sms_voice.types.create_configuration_set_event_destination_response.CreateConfigurationSetEventDestinationResponse:
    out: capo_pinpoint_sms_voice.types.create_configuration_set_event_destination_response.CreateConfigurationSetEventDestinationResponse = {}  # type: ignore[typeddict-item]
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_pinpoint_sms_voice.types.create_configuration_set_event_destination_response.CreateConfigurationSetEventDestinationResponse:
    out: capo_pinpoint_sms_voice.types.create_configuration_set_event_destination_response.CreateConfigurationSetEventDestinationResponse = {}  # type: ignore[typeddict-item]
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_pinpoint_sms_voice._auth._signers.Signer | None:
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
            sigv4_config = capo_pinpoint_sms_voice._auth._sigv4.build_sigv4_auth_scheme(
                "sms-voice", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_pinpoint_sms_voice._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_pinpoint_sms_voice.types.create_configuration_set_event_destination_request.CreateConfigurationSetEventDestinationRequest,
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
        + "/v1/sms-voice/configuration-sets/{ConfigurationSetName}/event-destinations"
    )
    url = url.replace(
        "{ConfigurationSetName}", quote(input_["configuration_set_name"], safe="")
    )
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    body: bytes | None = json.dumps(
        capo_pinpoint_sms_voice.types.create_configuration_set_event_destination_request._serialize_json(
            input_
        ),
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


def create_configuration_set_event_destination(
    options: OperationOptions,
    input_: capo_pinpoint_sms_voice.types.create_configuration_set_event_destination_request.CreateConfigurationSetEventDestinationRequest,
) -> tuple[
    capo_pinpoint_sms_voice.types.create_configuration_set_event_destination_response.CreateConfigurationSetEventDestinationResponse,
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


async def async_create_configuration_set_event_destination(
    options: AsyncOperationOptions,
    input_: capo_pinpoint_sms_voice.types.create_configuration_set_event_destination_request.CreateConfigurationSetEventDestinationRequest,
) -> tuple[
    capo_pinpoint_sms_voice.types.create_configuration_set_event_destination_response.CreateConfigurationSetEventDestinationResponse,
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
