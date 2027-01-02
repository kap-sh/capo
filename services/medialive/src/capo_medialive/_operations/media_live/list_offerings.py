"""Generated from Smithy shape ``com.amazonaws.medialive#ListOfferings``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_medialive._auth._signers
import capo_medialive._auth._sigv4
import capo_medialive._protocol.eventstream
import capo_medialive.errors.bad_gateway_exception
import capo_medialive.errors.bad_request_exception
import capo_medialive.errors.forbidden_exception
import capo_medialive.errors.gateway_timeout_exception
import capo_medialive.errors.internal_server_error_exception
import capo_medialive.errors.too_many_requests_exception
import capo_medialive.types.__list_of_offering
import capo_medialive.types.list_offerings_request
import capo_medialive.types.list_offerings_response
from capo_medialive._protocol.errors import parse_error_metadata_json
from capo_medialive._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_medialive._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_medialive.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "BadGatewayException":
            raise capo_medialive.errors.bad_gateway_exception.BadGatewayException._from_json(
                data, message, response=response
            )
        case "BadRequestException":
            raise capo_medialive.errors.bad_request_exception.BadRequestException._from_json(
                data, message, response=response
            )
        case "ForbiddenException":
            raise capo_medialive.errors.forbidden_exception.ForbiddenException._from_json(
                data, message, response=response
            )
        case "GatewayTimeoutException":
            raise capo_medialive.errors.gateway_timeout_exception.GatewayTimeoutException._from_json(
                data, message, response=response
            )
        case "InternalServerErrorException":
            raise capo_medialive.errors.internal_server_error_exception.InternalServerErrorException._from_json(
                data, message, response=response
            )
        case "TooManyRequestsException":
            raise capo_medialive.errors.too_many_requests_exception.TooManyRequestsException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_medialive.types.list_offerings_response.ListOfferingsResponse:
    out: capo_medialive.types.list_offerings_response.ListOfferingsResponse = (
        capo_medialive.types.list_offerings_response._deserialize_json(
            json.loads(response.read() or b"{}")
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_medialive.types.list_offerings_response.ListOfferingsResponse:
    out: capo_medialive.types.list_offerings_response.ListOfferingsResponse = (
        capo_medialive.types.list_offerings_response._deserialize_json(
            json.loads(await response.aread() or b"{}")
        )
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_medialive._auth._signers.Signer | None:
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
            sigv4_config = capo_medialive._auth._sigv4.build_sigv4_auth_scheme(
                "medialive", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_medialive._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_medialive.types.list_offerings_request.ListOfferingsRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/prod/offerings"
    params: list[tuple[str, str]] = []
    if "channel_class" in input_:
        params.append(("channelClass", input_["channel_class"]))
    if "channel_configuration" in input_:
        params.append(("channelConfiguration", input_["channel_configuration"]))
    if "codec" in input_:
        params.append(("codec", input_["codec"]))
    if "duration" in input_:
        params.append(("duration", input_["duration"]))
    if "max_results" in input_:
        params.append(("maxResults", str(input_["max_results"])))
    if "maximum_bitrate" in input_:
        params.append(("maximumBitrate", input_["maximum_bitrate"]))
    if "maximum_framerate" in input_:
        params.append(("maximumFramerate", input_["maximum_framerate"]))
    if "next_token" in input_:
        params.append(("nextToken", input_["next_token"]))
    if "resolution" in input_:
        params.append(("resolution", input_["resolution"]))
    if "resource_type" in input_:
        params.append(("resourceType", input_["resource_type"]))
    if "special_feature" in input_:
        params.append(("specialFeature", input_["special_feature"]))
    if "video_quality" in input_:
        params.append(("videoQuality", input_["video_quality"]))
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


def list_offerings(
    options: OperationOptions,
    input_: capo_medialive.types.list_offerings_request.ListOfferingsRequest,
) -> tuple[
    capo_medialive.types.list_offerings_response.ListOfferingsResponse, zapros.Response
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


async def async_list_offerings(
    options: AsyncOperationOptions,
    input_: capo_medialive.types.list_offerings_request.ListOfferingsRequest,
) -> tuple[
    capo_medialive.types.list_offerings_response.ListOfferingsResponse, zapros.Response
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
