"""Generated from Smithy shape ``com.amazonaws.gamelift#CreateGameSession``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_gamelift._auth._signers
import capo_gamelift._auth._sigv4
import capo_gamelift._protocol.eventstream
import capo_gamelift.errors.conflict_exception
import capo_gamelift.errors.fleet_capacity_exceeded_exception
import capo_gamelift.errors.idempotent_parameter_mismatch_exception
import capo_gamelift.errors.internal_service_exception
import capo_gamelift.errors.invalid_fleet_status_exception
import capo_gamelift.errors.invalid_request_exception
import capo_gamelift.errors.limit_exceeded_exception
import capo_gamelift.errors.not_found_exception
import capo_gamelift.errors.terminal_routing_strategy_exception
import capo_gamelift.errors.unauthorized_exception
import capo_gamelift.errors.unsupported_region_exception
import capo_gamelift.types.create_game_session_input
import capo_gamelift.types.create_game_session_output
import capo_gamelift.types.game_property_list
import capo_gamelift.types.game_session
from capo_gamelift._protocol.errors import parse_error_metadata_json
from capo_gamelift._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_gamelift._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_gamelift.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "ConflictException":
            raise capo_gamelift.errors.conflict_exception.ConflictException._from_aws_json_1_1(
                data, message, response=response
            )
        case "FleetCapacityExceededException":
            raise capo_gamelift.errors.fleet_capacity_exceeded_exception.FleetCapacityExceededException._from_aws_json_1_1(
                data, message, response=response
            )
        case "IdempotentParameterMismatchException":
            raise capo_gamelift.errors.idempotent_parameter_mismatch_exception.IdempotentParameterMismatchException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InternalServiceException":
            raise capo_gamelift.errors.internal_service_exception.InternalServiceException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidFleetStatusException":
            raise capo_gamelift.errors.invalid_fleet_status_exception.InvalidFleetStatusException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidRequestException":
            raise capo_gamelift.errors.invalid_request_exception.InvalidRequestException._from_aws_json_1_1(
                data, message, response=response
            )
        case "LimitExceededException":
            raise capo_gamelift.errors.limit_exceeded_exception.LimitExceededException._from_aws_json_1_1(
                data, message, response=response
            )
        case "NotFoundException":
            raise capo_gamelift.errors.not_found_exception.NotFoundException._from_aws_json_1_1(
                data, message, response=response
            )
        case "TerminalRoutingStrategyException":
            raise capo_gamelift.errors.terminal_routing_strategy_exception.TerminalRoutingStrategyException._from_aws_json_1_1(
                data, message, response=response
            )
        case "UnauthorizedException":
            raise capo_gamelift.errors.unauthorized_exception.UnauthorizedException._from_aws_json_1_1(
                data, message, response=response
            )
        case "UnsupportedRegionException":
            raise capo_gamelift.errors.unsupported_region_exception.UnsupportedRegionException._from_aws_json_1_1(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_gamelift.types.create_game_session_output.CreateGameSessionOutput:
    out: capo_gamelift.types.create_game_session_output.CreateGameSessionOutput = (
        capo_gamelift.types.create_game_session_output._deserialize_aws_json_1_1(
            json.loads(response.read() or b"{}")
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_gamelift.types.create_game_session_output.CreateGameSessionOutput:
    out: capo_gamelift.types.create_game_session_output.CreateGameSessionOutput = (
        capo_gamelift.types.create_game_session_output._deserialize_aws_json_1_1(
            json.loads(await response.aread() or b"{}")
        )
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_gamelift._auth._signers.Signer | None:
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
            sigv4_config = capo_gamelift._auth._sigv4.build_sigv4_auth_scheme(
                "gamelift", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_gamelift._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_gamelift.types.create_game_session_input.CreateGameSessionInput,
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
    headers["X-Amz-Target"] = "GameLift.CreateGameSession"
    body: bytes | None = json.dumps(
        capo_gamelift.types.create_game_session_input._serialize_aws_json_1_1(input_),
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


def create_game_session(
    options: OperationOptions,
    input_: capo_gamelift.types.create_game_session_input.CreateGameSessionInput,
) -> tuple[
    capo_gamelift.types.create_game_session_output.CreateGameSessionOutput,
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


async def async_create_game_session(
    options: AsyncOperationOptions,
    input_: capo_gamelift.types.create_game_session_input.CreateGameSessionInput,
) -> tuple[
    capo_gamelift.types.create_game_session_output.CreateGameSessionOutput,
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
