"""Generated from Smithy shape ``com.amazonaws.datazone#ListSubscriptionRequests``."""

from __future__ import annotations

import json
from typing import Any
from urllib.parse import quote

import zapros
from typing_extensions import Never

import capo_datazone._auth._signers
import capo_datazone._auth._sigv4
import capo_datazone._protocol.eventstream
import capo_datazone.errors.access_denied_exception
import capo_datazone.errors.internal_server_exception
import capo_datazone.errors.resource_not_found_exception
import capo_datazone.errors.throttling_exception
import capo_datazone.errors.unauthorized_exception
import capo_datazone.errors.validation_exception
import capo_datazone.types.list_subscription_requests_input
import capo_datazone.types.list_subscription_requests_output
import capo_datazone.types.sort_key
import capo_datazone.types.sort_order
import capo_datazone.types.subscription_request_status
import capo_datazone.types.subscription_requests
from capo_datazone._protocol.errors import parse_error_metadata_json
from capo_datazone._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_datazone._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_datazone.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_datazone.errors.access_denied_exception.AccessDeniedException._from_json(
                data, message, response=response
            )
        case "ThrottlingException":
            raise capo_datazone.errors.throttling_exception.ThrottlingException._from_json(
                data, message, response=response
            )
        case "UnauthorizedException":
            raise capo_datazone.errors.unauthorized_exception.UnauthorizedException._from_json(
                data, message, response=response
            )
        case "InternalServerException":
            raise capo_datazone.errors.internal_server_exception.InternalServerException._from_json(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_datazone.errors.resource_not_found_exception.ResourceNotFoundException._from_json(
                data, message, response=response
            )
        case "ValidationException":
            raise capo_datazone.errors.validation_exception.ValidationException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> (
    capo_datazone.types.list_subscription_requests_output.ListSubscriptionRequestsOutput
):
    out: capo_datazone.types.list_subscription_requests_output.ListSubscriptionRequestsOutput = capo_datazone.types.list_subscription_requests_output._deserialize_json(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> (
    capo_datazone.types.list_subscription_requests_output.ListSubscriptionRequestsOutput
):
    out: capo_datazone.types.list_subscription_requests_output.ListSubscriptionRequestsOutput = capo_datazone.types.list_subscription_requests_output._deserialize_json(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_datazone._auth._signers.Signer | None:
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
            sigv4_config = capo_datazone._auth._sigv4.build_sigv4_auth_scheme(
                "datazone", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_datazone._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_datazone.types.list_subscription_requests_input.ListSubscriptionRequestsInput,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region, UseFIPS=options.use_fips, Endpoint=options.endpoint
        )
    )  # noqa: F841
    import capo_datazone.types.sort_key
    import capo_datazone.types.sort_order
    import capo_datazone.types.subscription_request_status

    url = (
        endpoint.url.rstrip("/")
        + "/v2/domains/{domainIdentifier}/subscription-requests"
    )
    url = url.replace("{domainIdentifier}", quote(input_["domain_identifier"], safe=""))
    params: list[tuple[str, str]] = []
    if "status" in input_:
        params.append(
            (
                "status",
                capo_datazone.types.subscription_request_status._serialize_json(
                    input_["status"]
                ),
            )
        )
    if "subscribed_listing_id" in input_:
        params.append(("subscribedListingId", input_["subscribed_listing_id"]))
    if "owning_project_id" in input_:
        params.append(("owningProjectId", input_["owning_project_id"]))
    if "owning_iam_principal_arn" in input_:
        params.append(("owningIamPrincipalArn", input_["owning_iam_principal_arn"]))
    if "approver_project_id" in input_:
        params.append(("approverProjectId", input_["approver_project_id"]))
    if "owning_user_id" in input_:
        params.append(("owningUserId", input_["owning_user_id"]))
    if "owning_group_id" in input_:
        params.append(("owningGroupId", input_["owning_group_id"]))
    if "requester_id" in input_:
        params.append(("requesterId", input_["requester_id"]))
    if "sort_by" in input_:
        params.append(
            ("sortBy", capo_datazone.types.sort_key._serialize_json(input_["sort_by"]))
        )
    if "sort_order" in input_:
        params.append(
            (
                "sortOrder",
                capo_datazone.types.sort_order._serialize_json(input_["sort_order"]),
            )
        )
    if "max_results" in input_:
        params.append(("maxResults", str(input_["max_results"])))
    if "next_token" in input_:
        params.append(("nextToken", input_["next_token"]))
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


def list_subscription_requests(
    options: OperationOptions,
    input_: capo_datazone.types.list_subscription_requests_input.ListSubscriptionRequestsInput,
) -> tuple[
    capo_datazone.types.list_subscription_requests_output.ListSubscriptionRequestsOutput,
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


async def async_list_subscription_requests(
    options: AsyncOperationOptions,
    input_: capo_datazone.types.list_subscription_requests_input.ListSubscriptionRequestsInput,
) -> tuple[
    capo_datazone.types.list_subscription_requests_output.ListSubscriptionRequestsOutput,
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
