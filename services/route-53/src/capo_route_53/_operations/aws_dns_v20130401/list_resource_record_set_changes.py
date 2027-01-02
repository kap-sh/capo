"""Generated from Smithy shape ``com.amazonaws.route53#ListResourceRecordSetChanges``."""

from __future__ import annotations

from typing import Any
from urllib.parse import quote

import zapros
from typing_extensions import Never

import capo_route_53._auth._signers
import capo_route_53._auth._sigv4
import capo_route_53._protocol.eventstream
import capo_route_53.errors.feature_not_enabled
import capo_route_53.errors.invalid_input
import capo_route_53.errors.invalid_pagination_token
import capo_route_53.errors.no_such_hosted_zone
import capo_route_53.types.change_history_sort_order
import capo_route_53.types.list_resource_record_set_changes_request
import capo_route_53.types.list_resource_record_set_changes_response
import capo_route_53.types.resource_record_set_changes
import capo_route_53.types.rr_type
from capo_route_53._protocol.xml import (
    Element,
    find_error_element,
    fromstring,
    parse_error_metadata,
)
from capo_route_53._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_route_53._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_route_53.errors import UnknownServiceError

STATUS_CODE_TO_CODE = {403: "FeatureNotEnabled", 404: "NoSuchHostedZone"}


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
        case "FeatureNotEnabled":
            raise capo_route_53.errors.feature_not_enabled.FeatureNotEnabled._from_xml(
                error_el, message, response=response
            )
        case "InvalidInput":
            raise capo_route_53.errors.invalid_input.InvalidInput._from_xml(
                error_el, message, response=response
            )
        case "InvalidPaginationToken":
            raise capo_route_53.errors.invalid_pagination_token.InvalidPaginationToken._from_xml(
                error_el, message, response=response
            )
        case "NoSuchHostedZone":
            raise capo_route_53.errors.no_such_hosted_zone.NoSuchHostedZone._from_xml(
                error_el, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_route_53.types.list_resource_record_set_changes_response.ListResourceRecordSetChangesResponse:
    out: capo_route_53.types.list_resource_record_set_changes_response.ListResourceRecordSetChangesResponse = capo_route_53.types.list_resource_record_set_changes_response._deserialize_xml(
        fromstring(response.read())
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_route_53.types.list_resource_record_set_changes_response.ListResourceRecordSetChangesResponse:
    out: capo_route_53.types.list_resource_record_set_changes_response.ListResourceRecordSetChangesResponse = capo_route_53.types.list_resource_record_set_changes_response._deserialize_xml(
        fromstring(await response.aread())
    )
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
    input_: capo_route_53.types.list_resource_record_set_changes_request.ListResourceRecordSetChangesRequest,
) -> zapros.Request:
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
    import capo_route_53.types.change_history_sort_order
    import capo_route_53.types.rr_type

    url = (
        endpoint.url.rstrip("/") + "/2013-04-01/hostedzone/{HostedZoneId}/rrsetchanges"
    )
    url = url.replace("{HostedZoneId}", quote(input_["hosted_zone_id"], safe=""))
    params: list[tuple[str, str]] = []
    if "record_name" in input_:
        params.append(("recordname", input_["record_name"]))
    if "record_type" in input_:
        params.append(
            (
                "recordtype",
                capo_route_53.types.rr_type._to_xml_text(input_["record_type"]),
            )
        )
    if "submitted_after" in input_:
        params.append(("submittedafter", input_["submitted_after"]))
    if "submitted_before" in input_:
        params.append(("submittedbefore", input_["submitted_before"]))
    if "sort_order" in input_:
        params.append(
            (
                "sortorder",
                capo_route_53.types.change_history_sort_order._to_xml_text(
                    input_["sort_order"]
                ),
            )
        )
    if "max_results" in input_:
        params.append(("maxresults", str(input_["max_results"])))
    if "next_token" in input_:
        params.append(("nexttoken", input_["next_token"]))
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


def list_resource_record_set_changes(
    options: OperationOptions,
    input_: capo_route_53.types.list_resource_record_set_changes_request.ListResourceRecordSetChangesRequest,
) -> tuple[
    capo_route_53.types.list_resource_record_set_changes_response.ListResourceRecordSetChangesResponse,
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


async def async_list_resource_record_set_changes(
    options: AsyncOperationOptions,
    input_: capo_route_53.types.list_resource_record_set_changes_request.ListResourceRecordSetChangesRequest,
) -> tuple[
    capo_route_53.types.list_resource_record_set_changes_response.ListResourceRecordSetChangesResponse,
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
