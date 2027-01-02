"""Generated from Smithy shape ``com.amazonaws.gamelift#CreateFleet``."""

from __future__ import annotations

from typing import Any

import zapros
from typing_extensions import Never

import capo_gamelift._auth._signers
import capo_gamelift._auth._sigv4
import capo_gamelift._protocol.eventstream
import capo_gamelift.errors.conflict_exception
import capo_gamelift.errors.internal_service_exception
import capo_gamelift.errors.invalid_request_exception
import capo_gamelift.errors.limit_exceeded_exception
import capo_gamelift.errors.not_found_exception
import capo_gamelift.errors.not_ready_exception
import capo_gamelift.errors.tagging_failed_exception
import capo_gamelift.errors.unauthorized_exception
import capo_gamelift.errors.unsupported_region_exception
import capo_gamelift.types.anywhere_configuration
import capo_gamelift.types.certificate_configuration
import capo_gamelift.types.compute_type
import capo_gamelift.types.create_fleet_input
import capo_gamelift.types.create_fleet_output
import capo_gamelift.types.ec2_instance_type
import capo_gamelift.types.fleet_attributes
import capo_gamelift.types.fleet_type
import capo_gamelift.types.instance_role_credentials_provider
import capo_gamelift.types.ip_permissions_list
import capo_gamelift.types.location_configuration_list
import capo_gamelift.types.location_state_list
import capo_gamelift.types.metric_group_list
import capo_gamelift.types.player_gateway_configuration
import capo_gamelift.types.player_gateway_mode
import capo_gamelift.types.protection_policy
import capo_gamelift.types.resource_creation_limit_policy
import capo_gamelift.types.runtime_configuration
import capo_gamelift.types.string_list
import capo_gamelift.types.tag_list
from capo_gamelift._protocol import cbor
from capo_gamelift._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_gamelift._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_gamelift.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data, code, message = cbor.parse_error(response)
    match code:
        case "ConflictException":
            raise capo_gamelift.errors.conflict_exception.ConflictException._from_cbor(
                data, message, response=response
            )
        case "InternalServiceException":
            raise capo_gamelift.errors.internal_service_exception.InternalServiceException._from_cbor(
                data, message, response=response
            )
        case "InvalidRequestException":
            raise capo_gamelift.errors.invalid_request_exception.InvalidRequestException._from_cbor(
                data, message, response=response
            )
        case "LimitExceededException":
            raise capo_gamelift.errors.limit_exceeded_exception.LimitExceededException._from_cbor(
                data, message, response=response
            )
        case "NotFoundException":
            raise capo_gamelift.errors.not_found_exception.NotFoundException._from_cbor(
                data, message, response=response
            )
        case "NotReadyException":
            raise capo_gamelift.errors.not_ready_exception.NotReadyException._from_cbor(
                data, message, response=response
            )
        case "TaggingFailedException":
            raise capo_gamelift.errors.tagging_failed_exception.TaggingFailedException._from_cbor(
                data, message, response=response
            )
        case "UnauthorizedException":
            raise capo_gamelift.errors.unauthorized_exception.UnauthorizedException._from_cbor(
                data, message, response=response
            )
        case "UnsupportedRegionException":
            raise capo_gamelift.errors.unsupported_region_exception.UnsupportedRegionException._from_cbor(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_gamelift.types.create_fleet_output.CreateFleetOutput:
    out: capo_gamelift.types.create_fleet_output.CreateFleetOutput = (
        capo_gamelift.types.create_fleet_output._deserialize_cbor(
            cbor.loads(response.read())
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_gamelift.types.create_fleet_output.CreateFleetOutput:
    out: capo_gamelift.types.create_fleet_output.CreateFleetOutput = (
        capo_gamelift.types.create_fleet_output._deserialize_cbor(
            cbor.loads(await response.aread())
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
    input_: capo_gamelift.types.create_fleet_input.CreateFleetInput,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/service/GameLift/operation/CreateFleet"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    headers["smithy-protocol"] = "rpc-v2-cbor"
    headers["accept"] = "application/cbor"
    body: bytes | None = cbor.dumps(
        capo_gamelift.types.create_fleet_input._serialize_cbor(input_)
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


def create_fleet(
    options: OperationOptions,
    input_: capo_gamelift.types.create_fleet_input.CreateFleetInput,
) -> tuple[capo_gamelift.types.create_fleet_output.CreateFleetOutput, zapros.Response]:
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


async def async_create_fleet(
    options: AsyncOperationOptions,
    input_: capo_gamelift.types.create_fleet_input.CreateFleetInput,
) -> tuple[capo_gamelift.types.create_fleet_output.CreateFleetOutput, zapros.Response]:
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
