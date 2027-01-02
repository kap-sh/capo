"""Generated from Smithy shape ``com.amazonaws.route53#CreateHostedZone``."""

from __future__ import annotations

from typing import Any

import zapros
from typing_extensions import Never

import capo_route_53._auth._signers
import capo_route_53._auth._sigv4
import capo_route_53._protocol.eventstream
import capo_route_53.errors.conflicting_domain_exists
import capo_route_53.errors.delegation_set_not_available
import capo_route_53.errors.delegation_set_not_reusable
import capo_route_53.errors.hosted_zone_already_exists
import capo_route_53.errors.invalid_domain_name
import capo_route_53.errors.invalid_input
import capo_route_53.errors.invalid_vpc_id
import capo_route_53.errors.no_such_delegation_set
import capo_route_53.errors.too_many_hosted_zones
import capo_route_53.types.change_guardrails
import capo_route_53.types.change_info
import capo_route_53.types.create_hosted_zone_request
import capo_route_53.types.create_hosted_zone_response
import capo_route_53.types.delegation_set
import capo_route_53.types.hosted_zone
import capo_route_53.types.hosted_zone_config
import capo_route_53.types.vpc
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

STATUS_CODE_TO_CODE = {409: "HostedZoneAlreadyExists"}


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
        case "ConflictingDomainExists":
            raise capo_route_53.errors.conflicting_domain_exists.ConflictingDomainExists._from_xml(
                error_el, message, response=response
            )
        case "DelegationSetNotAvailable":
            raise capo_route_53.errors.delegation_set_not_available.DelegationSetNotAvailable._from_xml(
                error_el, message, response=response
            )
        case "DelegationSetNotReusable":
            raise capo_route_53.errors.delegation_set_not_reusable.DelegationSetNotReusable._from_xml(
                error_el, message, response=response
            )
        case "HostedZoneAlreadyExists":
            raise capo_route_53.errors.hosted_zone_already_exists.HostedZoneAlreadyExists._from_xml(
                error_el, message, response=response
            )
        case "InvalidDomainName":
            raise capo_route_53.errors.invalid_domain_name.InvalidDomainName._from_xml(
                error_el, message, response=response
            )
        case "InvalidInput":
            raise capo_route_53.errors.invalid_input.InvalidInput._from_xml(
                error_el, message, response=response
            )
        case "InvalidVPCId":
            raise capo_route_53.errors.invalid_vpc_id.InvalidVPCId._from_xml(
                error_el, message, response=response
            )
        case "NoSuchDelegationSet":
            raise capo_route_53.errors.no_such_delegation_set.NoSuchDelegationSet._from_xml(
                error_el, message, response=response
            )
        case "TooManyHostedZones":
            raise capo_route_53.errors.too_many_hosted_zones.TooManyHostedZones._from_xml(
                error_el, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_route_53.types.create_hosted_zone_response.CreateHostedZoneResponse:
    out: capo_route_53.types.create_hosted_zone_response.CreateHostedZoneResponse = (
        capo_route_53.types.create_hosted_zone_response._deserialize_xml(
            fromstring(response.read())
        )
    )
    if "Location" in response.headers:
        out["location"] = response.headers["Location"]
    else:
        out["location"] = ""
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_route_53.types.create_hosted_zone_response.CreateHostedZoneResponse:
    out: capo_route_53.types.create_hosted_zone_response.CreateHostedZoneResponse = (
        capo_route_53.types.create_hosted_zone_response._deserialize_xml(
            fromstring(await response.aread())
        )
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
    input_: capo_route_53.types.create_hosted_zone_request.CreateHostedZoneRequest,
) -> zapros.Request:
    if "delegation_set_id" in input_:
        input_["delegation_set_id"] = (
            input_["delegation_set_id"].split("/")[-1] or input_["delegation_set_id"]
        )
    endpoint = resolve(
        EndpointParams(
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
            Region=options.region,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/2013-04-01/hostedzone"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    import capo_route_53.types.change_guardrails
    import capo_route_53.types.hosted_zone_config
    import capo_route_53.types.vpc

    root = Element("CreateHostedZoneRequest")
    if "name" in input_:
        SubElement(root, "Name").text = input_["name"]
    if "vpc" in input_:
        capo_route_53.types.vpc._serialize_xml(input_["vpc"], root, "VPC")
    if "caller_reference" in input_:
        SubElement(root, "CallerReference").text = input_["caller_reference"]
    if "hosted_zone_config" in input_:
        capo_route_53.types.hosted_zone_config._serialize_xml(
            input_["hosted_zone_config"], root, "HostedZoneConfig"
        )
    if "delegation_set_id" in input_:
        SubElement(root, "DelegationSetId").text = input_["delegation_set_id"]
    if "enable_public_dns_fallback" in input_:
        SubElement(root, "EnablePublicDNSFallback").text = (
            "true" if input_["enable_public_dns_fallback"] else "false"
        )
    if "change_guardrails" in input_:
        capo_route_53.types.change_guardrails._serialize_xml(
            input_["change_guardrails"], root, "ChangeGuardrails"
        )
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


def create_hosted_zone(
    options: OperationOptions,
    input_: capo_route_53.types.create_hosted_zone_request.CreateHostedZoneRequest,
) -> tuple[
    capo_route_53.types.create_hosted_zone_response.CreateHostedZoneResponse,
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


async def async_create_hosted_zone(
    options: AsyncOperationOptions,
    input_: capo_route_53.types.create_hosted_zone_request.CreateHostedZoneRequest,
) -> tuple[
    capo_route_53.types.create_hosted_zone_response.CreateHostedZoneResponse,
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
