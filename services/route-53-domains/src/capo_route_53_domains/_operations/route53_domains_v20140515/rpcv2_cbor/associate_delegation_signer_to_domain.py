"""Generated from Smithy shape ``com.amazonaws.route53domains#AssociateDelegationSignerToDomain``."""

from __future__ import annotations

from typing import Any

import zapros
from typing_extensions import Never

import capo_route_53_domains._auth._signers
import capo_route_53_domains._auth._sigv4
import capo_route_53_domains._protocol.eventstream
import capo_route_53_domains.errors.dnssec_limit_exceeded
import capo_route_53_domains.errors.duplicate_request
import capo_route_53_domains.errors.invalid_input
import capo_route_53_domains.errors.operation_limit_exceeded
import capo_route_53_domains.errors.tld_rules_violation
import capo_route_53_domains.errors.unsupported_tld
import capo_route_53_domains.types.associate_delegation_signer_to_domain_request
import capo_route_53_domains.types.associate_delegation_signer_to_domain_response
import capo_route_53_domains.types.dnssec_signing_attributes
from capo_route_53_domains._protocol import cbor
from capo_route_53_domains._rule_engine._endpoint_rule_set import (
    EndpointParams,
    resolve,
)
from capo_route_53_domains._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_route_53_domains.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data, code, message = cbor.parse_error(response)
    match code:
        case "DnssecLimitExceeded":
            raise capo_route_53_domains.errors.dnssec_limit_exceeded.DnssecLimitExceeded._from_cbor(
                data, message, response=response
            )
        case "DuplicateRequest":
            raise capo_route_53_domains.errors.duplicate_request.DuplicateRequest._from_cbor(
                data, message, response=response
            )
        case "InvalidInput":
            raise capo_route_53_domains.errors.invalid_input.InvalidInput._from_cbor(
                data, message, response=response
            )
        case "OperationLimitExceeded":
            raise capo_route_53_domains.errors.operation_limit_exceeded.OperationLimitExceeded._from_cbor(
                data, message, response=response
            )
        case "TLDRulesViolation":
            raise capo_route_53_domains.errors.tld_rules_violation.TLDRulesViolation._from_cbor(
                data, message, response=response
            )
        case "UnsupportedTLD":
            raise capo_route_53_domains.errors.unsupported_tld.UnsupportedTLD._from_cbor(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_route_53_domains.types.associate_delegation_signer_to_domain_response.AssociateDelegationSignerToDomainResponse:
    out: capo_route_53_domains.types.associate_delegation_signer_to_domain_response.AssociateDelegationSignerToDomainResponse = capo_route_53_domains.types.associate_delegation_signer_to_domain_response._deserialize_cbor(
        cbor.loads(response.read())
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_route_53_domains.types.associate_delegation_signer_to_domain_response.AssociateDelegationSignerToDomainResponse:
    out: capo_route_53_domains.types.associate_delegation_signer_to_domain_response.AssociateDelegationSignerToDomainResponse = capo_route_53_domains.types.associate_delegation_signer_to_domain_response._deserialize_cbor(
        cbor.loads(await response.aread())
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_route_53_domains._auth._signers.Signer | None:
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
            sigv4_config = capo_route_53_domains._auth._sigv4.build_sigv4_auth_scheme(
                "route53domains", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_route_53_domains._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_route_53_domains.types.associate_delegation_signer_to_domain_request.AssociateDelegationSignerToDomainRequest,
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
        + "/service/Route53Domains_v20140515/operation/AssociateDelegationSignerToDomain"
    )
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    headers["smithy-protocol"] = "rpc-v2-cbor"
    headers["accept"] = "application/cbor"
    body: bytes | None = cbor.dumps(
        capo_route_53_domains.types.associate_delegation_signer_to_domain_request._serialize_cbor(
            input_
        )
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


def associate_delegation_signer_to_domain(
    options: OperationOptions,
    input_: capo_route_53_domains.types.associate_delegation_signer_to_domain_request.AssociateDelegationSignerToDomainRequest,
) -> tuple[
    capo_route_53_domains.types.associate_delegation_signer_to_domain_response.AssociateDelegationSignerToDomainResponse,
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


async def async_associate_delegation_signer_to_domain(
    options: AsyncOperationOptions,
    input_: capo_route_53_domains.types.associate_delegation_signer_to_domain_request.AssociateDelegationSignerToDomainRequest,
) -> tuple[
    capo_route_53_domains.types.associate_delegation_signer_to_domain_response.AssociateDelegationSignerToDomainResponse,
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
