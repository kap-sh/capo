"""Generated from Smithy shape ``com.amazonaws.notifications#ListManagedNotificationChildEvents``."""

from __future__ import annotations

import json
from typing import Any
from urllib.parse import quote

import zapros
from typing_extensions import Never

import capo_notifications._auth._signers
import capo_notifications._auth._sigv4
import capo_notifications._protocol.eventstream
import capo_notifications.errors.access_denied_exception
import capo_notifications.errors.internal_server_exception
import capo_notifications.errors.throttling_exception
import capo_notifications.errors.validation_exception
import capo_notifications.types.list_managed_notification_child_events_request
import capo_notifications.types.list_managed_notification_child_events_response
import capo_notifications.types.managed_notification_child_events
from capo_notifications._protocol.errors import parse_error_metadata_json
from capo_notifications._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_notifications._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_notifications.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_notifications.errors.access_denied_exception.AccessDeniedException._from_json(
                data, message, response=response
            )
        case "InternalServerException":
            raise capo_notifications.errors.internal_server_exception.InternalServerException._from_json(
                data, message, response=response
            )
        case "ThrottlingException":
            raise capo_notifications.errors.throttling_exception.ThrottlingException._from_json(
                data, message, response=response
            )
        case "ValidationException":
            raise capo_notifications.errors.validation_exception.ValidationException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_notifications.types.list_managed_notification_child_events_response.ListManagedNotificationChildEventsResponse:
    out: capo_notifications.types.list_managed_notification_child_events_response.ListManagedNotificationChildEventsResponse = capo_notifications.types.list_managed_notification_child_events_response._deserialize_json(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_notifications.types.list_managed_notification_child_events_response.ListManagedNotificationChildEventsResponse:
    out: capo_notifications.types.list_managed_notification_child_events_response.ListManagedNotificationChildEventsResponse = capo_notifications.types.list_managed_notification_child_events_response._deserialize_json(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_notifications._auth._signers.Signer | None:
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
            sigv4_config = capo_notifications._auth._sigv4.build_sigv4_auth_scheme(
                "notifications", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_notifications._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_notifications.types.list_managed_notification_child_events_request.ListManagedNotificationChildEventsRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            UseFIPS=options.use_fips, Endpoint=options.endpoint, Region=options.region
        )
    )  # noqa: F841
    import capo_notifications._protocol.serialize

    url = (
        endpoint.url.rstrip("/")
        + "/list-managed-notification-child-events/{aggregateManagedNotificationEventArn}"
    )
    url = url.replace(
        "{aggregateManagedNotificationEventArn}",
        quote(input_["aggregate_managed_notification_event_arn"], safe=""),
    )
    params: list[tuple[str, str]] = []
    if "start_time" in input_:
        params.append(
            (
                "startTime",
                capo_notifications._protocol.serialize.fmt_date_time(
                    input_["start_time"]
                ),
            )
        )
    if "end_time" in input_:
        params.append(
            (
                "endTime",
                capo_notifications._protocol.serialize.fmt_date_time(
                    input_["end_time"]
                ),
            )
        )
    if "locale" in input_:
        params.append(("locale", input_["locale"]))
    if "max_results" in input_:
        params.append(("maxResults", str(input_["max_results"])))
    if "related_account" in input_:
        params.append(("relatedAccount", input_["related_account"]))
    if "organizational_unit_id" in input_:
        params.append(("organizationalUnitId", input_["organizational_unit_id"]))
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


def list_managed_notification_child_events(
    options: OperationOptions,
    input_: capo_notifications.types.list_managed_notification_child_events_request.ListManagedNotificationChildEventsRequest,
) -> tuple[
    capo_notifications.types.list_managed_notification_child_events_response.ListManagedNotificationChildEventsResponse,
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


async def async_list_managed_notification_child_events(
    options: AsyncOperationOptions,
    input_: capo_notifications.types.list_managed_notification_child_events_request.ListManagedNotificationChildEventsRequest,
) -> tuple[
    capo_notifications.types.list_managed_notification_child_events_response.ListManagedNotificationChildEventsResponse,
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
