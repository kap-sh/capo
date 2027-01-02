"""Generated from Smithy shape ``com.amazonaws.route53#CreateReusableDelegationSet``."""

from __future__ import annotations

from typing import Any

import zapros
from typing_extensions import Never

import capo_route_53._auth._signers
import capo_route_53._auth._sigv4
import capo_route_53._protocol.eventstream
import capo_route_53.errors.delegation_set_already_created
import capo_route_53.errors.delegation_set_already_reusable
import capo_route_53.errors.delegation_set_not_available
import capo_route_53.errors.hosted_zone_not_found
import capo_route_53.errors.invalid_argument
import capo_route_53.errors.invalid_input
import capo_route_53.errors.limits_exceeded
import capo_route_53.types.create_reusable_delegation_set_request
import capo_route_53.types.create_reusable_delegation_set_response
import capo_route_53.types.delegation_set
from capo_route_53._protocol.xml import (
    Element,
    SubElement,
    find_error_element,
    fromstring,
    parse_error_metadata,
    tostring,
)
from capo_route_53._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_route_53._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_route_53.errors import UnknownServiceError

STATUS_CODE_TO_CODE = {400: "InvalidInput"}


def handle_error(response: zapros.Response) -> Never:
    body = response.read()
    if body:
        root = fromstring(body)
        code, message = parse_error_metadata(root)
        error_el = find_error_element(root)
    else:
        code = STATUS_CODE_TO_CODE.get(response.status)
        message = None
        error_el = Element("Error")
    match code:
        case "DelegationSetAlreadyCreated":
            raise capo_route_53.errors.delegation_set_already_created.DelegationSetAlreadyCreated._from_xml(
                error_el, message, response=response
            )
        case "DelegationSetAlreadyReusable":
            raise capo_route_53.errors.delegation_set_already_reusable.DelegationSetAlreadyReusable._from_xml(
                error_el, message, response=response
            )
        case "DelegationSetNotAvailable":
            raise capo_route_53.errors.delegation_set_not_available.DelegationSetNotAvailable._from_xml(
                error_el, message, response=response
            )
        case "HostedZoneNotFound":
            raise capo_route_53.errors.hosted_zone_not_found.HostedZoneNotFound._from_xml(
                error_el, message, response=response
            )
        case "InvalidArgument":
            raise capo_route_53.errors.invalid_argument.InvalidArgument._from_xml(
                error_el, message, response=response
            )
        case "InvalidInput":
            raise capo_route_53.errors.invalid_input.InvalidInput._from_xml(
                error_el, message, response=response
            )
        case "LimitsExceeded":
            raise capo_route_53.errors.limits_exceeded.LimitsExceeded._from_xml(
                error_el, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_route_53.types.create_reusable_delegation_set_response.CreateReusableDelegationSetResponse:
    out: capo_route_53.types.create_reusable_delegation_set_response.CreateReusableDelegationSetResponse = capo_route_53.types.create_reusable_delegation_set_response._deserialize_xml(
        fromstring(response.read())
    )
    if "Location" in response.headers:
        out["location"] = response.headers["Location"]
    else:
        out["location"] = ""
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_route_53.types.create_reusable_delegation_set_response.CreateReusableDelegationSetResponse:
    out: capo_route_53.types.create_reusable_delegation_set_response.CreateReusableDelegationSetResponse = capo_route_53.types.create_reusable_delegation_set_response._deserialize_xml(
        fromstring(await response.aread())
    )
    if "Location" in response.headers:
        out["location"] = response.headers["Location"]
    else:
        out["location"] = ""
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_route_53._auth._signers.Signer | None:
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
            sigv4_config = capo_route_53._auth._sigv4.build_sigv4_auth_scheme(
                "route53", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_route_53._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_route_53.types.create_reusable_delegation_set_request.CreateReusableDelegationSetRequest,
) -> zapros.Request:
    if "hosted_zone_id" in input_:
        input_["hosted_zone_id"] = (
            input_["hosted_zone_id"].split("/")[-1] or input_["hosted_zone_id"]
        )
    endpoint = resolve(
        EndpointParams(
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
            Region=options.region,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/2013-04-01/delegationset"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    root = Element("CreateReusableDelegationSetRequest")
    if "caller_reference" in input_:
        SubElement(root, "CallerReference").text = input_["caller_reference"]
    if "hosted_zone_id" in input_:
        SubElement(root, "HostedZoneId").text = input_["hosted_zone_id"]
    body: bytes | None = tostring(root)
    headers["content-type"] = "application/xml"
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


def create_reusable_delegation_set(
    options: OperationOptions,
    input_: capo_route_53.types.create_reusable_delegation_set_request.CreateReusableDelegationSetRequest,
) -> tuple[
    capo_route_53.types.create_reusable_delegation_set_response.CreateReusableDelegationSetResponse,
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


async def async_create_reusable_delegation_set(
    options: AsyncOperationOptions,
    input_: capo_route_53.types.create_reusable_delegation_set_request.CreateReusableDelegationSetRequest,
) -> tuple[
    capo_route_53.types.create_reusable_delegation_set_response.CreateReusableDelegationSetResponse,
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
