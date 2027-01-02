"""Generated from Smithy shape ``com.amazonaws.cloudfront#UpdateDistributionTenant``."""

from __future__ import annotations

from typing import Any
from urllib.parse import quote

import zapros
from typing_extensions import Never

import capo_cloudfront._auth._signers
import capo_cloudfront._auth._sigv4
import capo_cloudfront._protocol.eventstream
import capo_cloudfront.errors.access_denied
import capo_cloudfront.errors.cname_already_exists
import capo_cloudfront.errors.entity_already_exists
import capo_cloudfront.errors.entity_limit_exceeded
import capo_cloudfront.errors.entity_not_found
import capo_cloudfront.errors.invalid_argument
import capo_cloudfront.errors.invalid_association
import capo_cloudfront.errors.invalid_if_match_version
import capo_cloudfront.errors.precondition_failed
import capo_cloudfront.types.customizations
import capo_cloudfront.types.distribution_tenant
import capo_cloudfront.types.domain_list
import capo_cloudfront.types.managed_certificate_request
import capo_cloudfront.types.on_domain_takeover
import capo_cloudfront.types.parameters
import capo_cloudfront.types.update_distribution_tenant_request
import capo_cloudfront.types.update_distribution_tenant_result
from capo_cloudfront._protocol.xml import (
    Element,
    SubElement,
    find_error_element,
    fromstring,
    parse_error_metadata,
    tostring,
)
from capo_cloudfront._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_cloudfront._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_cloudfront.errors import UnknownServiceError

STATUS_CODE_TO_CODE = {
    403: "AccessDenied",
    404: "EntityNotFound",
    412: "PreconditionFailed",
}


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
        case "AccessDenied":
            raise capo_cloudfront.errors.access_denied.AccessDenied._from_xml(
                error_el, message, response=response
            )
        case "CNAMEAlreadyExists":
            raise capo_cloudfront.errors.cname_already_exists.CNAMEAlreadyExists._from_xml(
                error_el, message, response=response
            )
        case "EntityAlreadyExists":
            raise capo_cloudfront.errors.entity_already_exists.EntityAlreadyExists._from_xml(
                error_el, message, response=response
            )
        case "EntityLimitExceeded":
            raise capo_cloudfront.errors.entity_limit_exceeded.EntityLimitExceeded._from_xml(
                error_el, message, response=response
            )
        case "EntityNotFound":
            raise capo_cloudfront.errors.entity_not_found.EntityNotFound._from_xml(
                error_el, message, response=response
            )
        case "InvalidArgument":
            raise capo_cloudfront.errors.invalid_argument.InvalidArgument._from_xml(
                error_el, message, response=response
            )
        case "InvalidAssociation":
            raise capo_cloudfront.errors.invalid_association.InvalidAssociation._from_xml(
                error_el, message, response=response
            )
        case "InvalidIfMatchVersion":
            raise capo_cloudfront.errors.invalid_if_match_version.InvalidIfMatchVersion._from_xml(
                error_el, message, response=response
            )
        case "PreconditionFailed":
            raise capo_cloudfront.errors.precondition_failed.PreconditionFailed._from_xml(
                error_el, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_cloudfront.types.update_distribution_tenant_result.UpdateDistributionTenantResult:
    payload = response.read()
    out: capo_cloudfront.types.update_distribution_tenant_result.UpdateDistributionTenantResult = {}  # type: ignore[typeddict-item]
    if payload:
        out["distribution_tenant"] = (
            capo_cloudfront.types.distribution_tenant._deserialize_xml(
                fromstring(payload)
            )
        )
    if "ETag" in response.headers:
        out["e_tag"] = response.headers["ETag"]
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_cloudfront.types.update_distribution_tenant_result.UpdateDistributionTenantResult:
    payload = await response.aread()
    out: capo_cloudfront.types.update_distribution_tenant_result.UpdateDistributionTenantResult = {}  # type: ignore[typeddict-item]
    if payload:
        out["distribution_tenant"] = (
            capo_cloudfront.types.distribution_tenant._deserialize_xml(
                fromstring(payload)
            )
        )
    if "ETag" in response.headers:
        out["e_tag"] = response.headers["ETag"]
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_cloudfront._auth._signers.Signer | None:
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
            sigv4_config = capo_cloudfront._auth._sigv4.build_sigv4_auth_scheme(
                "cloudfront", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_cloudfront._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_cloudfront.types.update_distribution_tenant_request.UpdateDistributionTenantRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
            Region=options.region,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/2020-05-31/distribution-tenant/{Id}"
    url = url.replace("{Id}", quote(input_["id"], safe=""))
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    if "if_match" in input_:
        headers["If-Match"] = input_["if_match"]
    import capo_cloudfront.types.customizations
    import capo_cloudfront.types.domain_list
    import capo_cloudfront.types.managed_certificate_request
    import capo_cloudfront.types.on_domain_takeover
    import capo_cloudfront.types.parameters

    root = Element("UpdateDistributionTenantRequest")
    if "distribution_id" in input_:
        SubElement(root, "DistributionId").text = input_["distribution_id"]
    if "domains" in input_:
        capo_cloudfront.types.domain_list._serialize_xml(
            input_["domains"], root, "Domains"
        )
    if "customizations" in input_:
        capo_cloudfront.types.customizations._serialize_xml(
            input_["customizations"], root, "Customizations"
        )
    if "parameters" in input_:
        capo_cloudfront.types.parameters._serialize_xml(
            input_["parameters"], root, "Parameters"
        )
    if "connection_group_id" in input_:
        SubElement(root, "ConnectionGroupId").text = input_["connection_group_id"]
    if "managed_certificate_request" in input_:
        capo_cloudfront.types.managed_certificate_request._serialize_xml(
            input_["managed_certificate_request"], root, "ManagedCertificateRequest"
        )
    if "enabled" in input_:
        SubElement(root, "Enabled").text = "true" if input_["enabled"] else "false"
    if "on_domain_takeover" in input_:
        capo_cloudfront.types.on_domain_takeover._serialize_xml(
            input_["on_domain_takeover"], root, "OnDomainTakeover"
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
        normalized_url, "PUT", headers=headers, body=body, context={"signer": signer}
    )


def update_distribution_tenant(
    options: OperationOptions,
    input_: capo_cloudfront.types.update_distribution_tenant_request.UpdateDistributionTenantRequest,
) -> tuple[
    capo_cloudfront.types.update_distribution_tenant_result.UpdateDistributionTenantResult,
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


async def async_update_distribution_tenant(
    options: AsyncOperationOptions,
    input_: capo_cloudfront.types.update_distribution_tenant_request.UpdateDistributionTenantRequest,
) -> tuple[
    capo_cloudfront.types.update_distribution_tenant_result.UpdateDistributionTenantResult,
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
