"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#ModifyCapacityReservation``."""

from __future__ import annotations

from typing import Any
from urllib.parse import urlencode

import zapros
from typing_extensions import Never

import capo_elastic_load_balancing_v2._auth._signers
import capo_elastic_load_balancing_v2._auth._sigv4
import capo_elastic_load_balancing_v2._protocol.eventstream
import capo_elastic_load_balancing_v2.errors.capacity_decrease_requests_limit_exceeded_exception
import capo_elastic_load_balancing_v2.errors.capacity_reservation_pending_exception
import capo_elastic_load_balancing_v2.errors.capacity_units_limit_exceeded_exception
import capo_elastic_load_balancing_v2.errors.insufficient_capacity_exception
import capo_elastic_load_balancing_v2.errors.invalid_configuration_request_exception
import capo_elastic_load_balancing_v2.errors.load_balancer_not_found_exception
import capo_elastic_load_balancing_v2.errors.operation_not_permitted_exception
import capo_elastic_load_balancing_v2.errors.prior_request_not_complete_exception
import capo_elastic_load_balancing_v2.types.last_modified_time
import capo_elastic_load_balancing_v2.types.minimum_load_balancer_capacity
import capo_elastic_load_balancing_v2.types.modify_capacity_reservation_input
import capo_elastic_load_balancing_v2.types.modify_capacity_reservation_output
import capo_elastic_load_balancing_v2.types.zonal_capacity_reservation_states
from capo_elastic_load_balancing_v2._protocol.errors import (
    find_error_element,
    parse_error_metadata,
)
from capo_elastic_load_balancing_v2._protocol.xml import (
    fromstring,
)
from capo_elastic_load_balancing_v2._rule_engine._endpoint_rule_set import (
    EndpointParams,
    resolve,
)
from capo_elastic_load_balancing_v2._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_elastic_load_balancing_v2.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    root = fromstring(response.read())
    code, message = parse_error_metadata(root)
    error_el = find_error_element(root)
    match code:
        case "CapacityDecreaseRequestLimitExceeded":
            raise capo_elastic_load_balancing_v2.errors.capacity_decrease_requests_limit_exceeded_exception.CapacityDecreaseRequestsLimitExceededException.from_query(
                error_el, message, response=response
            )
        case "CapacityReservationPending":
            raise capo_elastic_load_balancing_v2.errors.capacity_reservation_pending_exception.CapacityReservationPendingException.from_query(
                error_el, message, response=response
            )
        case "CapacityUnitsLimitExceeded":
            raise capo_elastic_load_balancing_v2.errors.capacity_units_limit_exceeded_exception.CapacityUnitsLimitExceededException.from_query(
                error_el, message, response=response
            )
        case "InsufficientCapacity":
            raise capo_elastic_load_balancing_v2.errors.insufficient_capacity_exception.InsufficientCapacityException.from_query(
                error_el, message, response=response
            )
        case "InvalidConfigurationRequest":
            raise capo_elastic_load_balancing_v2.errors.invalid_configuration_request_exception.InvalidConfigurationRequestException.from_query(
                error_el, message, response=response
            )
        case "LoadBalancerNotFound":
            raise capo_elastic_load_balancing_v2.errors.load_balancer_not_found_exception.LoadBalancerNotFoundException.from_query(
                error_el, message, response=response
            )
        case "OperationNotPermitted":
            raise capo_elastic_load_balancing_v2.errors.operation_not_permitted_exception.OperationNotPermittedException.from_query(
                error_el, message, response=response
            )
        case "PriorRequestNotComplete":
            raise capo_elastic_load_balancing_v2.errors.prior_request_not_complete_exception.PriorRequestNotCompleteException.from_query(
                error_el, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_elastic_load_balancing_v2.types.modify_capacity_reservation_output.ModifyCapacityReservationOutput:
    root = fromstring(response.read())
    result = root.find("ModifyCapacityReservationResult")
    out: capo_elastic_load_balancing_v2.types.modify_capacity_reservation_output.ModifyCapacityReservationOutput = capo_elastic_load_balancing_v2.types.modify_capacity_reservation_output.deserialize_query(
        result if result is not None else root
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_elastic_load_balancing_v2.types.modify_capacity_reservation_output.ModifyCapacityReservationOutput:
    root = fromstring(await response.aread())
    result = root.find("ModifyCapacityReservationResult")
    out: capo_elastic_load_balancing_v2.types.modify_capacity_reservation_output.ModifyCapacityReservationOutput = capo_elastic_load_balancing_v2.types.modify_capacity_reservation_output.deserialize_query(
        result if result is not None else root
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_elastic_load_balancing_v2._auth._signers.Signer | None:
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
                capo_elastic_load_balancing_v2._auth._sigv4.build_sigv4_auth_scheme(
                    "elasticloadbalancing", options.region, endpoint_scheme
                )
            )
            if sigv4_config is not None:
                return capo_elastic_load_balancing_v2._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_elastic_load_balancing_v2.types.modify_capacity_reservation_input.ModifyCapacityReservationInput,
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
    pairs: list[tuple[str, str]] = []
    pairs.append(("Action", "ModifyCapacityReservation"))
    pairs.append(("Version", "2015-12-01"))
    capo_elastic_load_balancing_v2.types.modify_capacity_reservation_input.serialize_query(
        input_, pairs, ""
    )
    body: bytes | None = urlencode(pairs).encode()
    headers["content-type"] = "application/x-www-form-urlencoded"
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


def modify_capacity_reservation(
    options: OperationOptions,
    input_: capo_elastic_load_balancing_v2.types.modify_capacity_reservation_input.ModifyCapacityReservationInput,
) -> tuple[
    capo_elastic_load_balancing_v2.types.modify_capacity_reservation_output.ModifyCapacityReservationOutput,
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


async def async_modify_capacity_reservation(
    options: AsyncOperationOptions,
    input_: capo_elastic_load_balancing_v2.types.modify_capacity_reservation_input.ModifyCapacityReservationInput,
) -> tuple[
    capo_elastic_load_balancing_v2.types.modify_capacity_reservation_output.ModifyCapacityReservationOutput,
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
