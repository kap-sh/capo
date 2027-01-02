"""Generated from Smithy shape ``com.amazonaws.codestarnotifications#CreateNotificationRule``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_codestar_notifications._auth._signers
import capo_codestar_notifications._auth._sigv4
import capo_codestar_notifications._protocol.eventstream
import capo_codestar_notifications.errors.access_denied_exception
import capo_codestar_notifications.errors.concurrent_modification_exception
import capo_codestar_notifications.errors.configuration_exception
import capo_codestar_notifications.errors.limit_exceeded_exception
import capo_codestar_notifications.errors.resource_already_exists_exception
import capo_codestar_notifications.errors.validation_exception
import capo_codestar_notifications.types.create_notification_rule_request
import capo_codestar_notifications.types.create_notification_rule_result
import capo_codestar_notifications.types.detail_type
import capo_codestar_notifications.types.event_type_ids
import capo_codestar_notifications.types.notification_rule_status
import capo_codestar_notifications.types.tags
import capo_codestar_notifications.types.targets
from capo_codestar_notifications._protocol.errors import parse_error_metadata_json
from capo_codestar_notifications._rule_engine._endpoint_rule_set import (
    EndpointParams,
    resolve,
)
from capo_codestar_notifications._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_codestar_notifications.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_codestar_notifications.errors.access_denied_exception.AccessDeniedException._from_json(
                data, message, response=response
            )
        case "ConcurrentModificationException":
            raise capo_codestar_notifications.errors.concurrent_modification_exception.ConcurrentModificationException._from_json(
                data, message, response=response
            )
        case "ConfigurationException":
            raise capo_codestar_notifications.errors.configuration_exception.ConfigurationException._from_json(
                data, message, response=response
            )
        case "LimitExceededException":
            raise capo_codestar_notifications.errors.limit_exceeded_exception.LimitExceededException._from_json(
                data, message, response=response
            )
        case "ResourceAlreadyExistsException":
            raise capo_codestar_notifications.errors.resource_already_exists_exception.ResourceAlreadyExistsException._from_json(
                data, message, response=response
            )
        case "ValidationException":
            raise capo_codestar_notifications.errors.validation_exception.ValidationException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_codestar_notifications.types.create_notification_rule_result.CreateNotificationRuleResult:
    out: capo_codestar_notifications.types.create_notification_rule_result.CreateNotificationRuleResult = capo_codestar_notifications.types.create_notification_rule_result._deserialize_json(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_codestar_notifications.types.create_notification_rule_result.CreateNotificationRuleResult:
    out: capo_codestar_notifications.types.create_notification_rule_result.CreateNotificationRuleResult = capo_codestar_notifications.types.create_notification_rule_result._deserialize_json(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_codestar_notifications._auth._signers.Signer | None:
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
                capo_codestar_notifications._auth._sigv4.build_sigv4_auth_scheme(
                    "codestar-notifications", options.region, endpoint_scheme
                )
            )
            if sigv4_config is not None:
                return capo_codestar_notifications._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_codestar_notifications.types.create_notification_rule_request.CreateNotificationRuleRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/createNotificationRule"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    body: bytes | None = json.dumps(
        capo_codestar_notifications.types.create_notification_rule_request._serialize_json(
            input_
        ),
        allow_nan=False,
    ).encode()
    headers["content-type"] = "application/json"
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


def create_notification_rule(
    options: OperationOptions,
    input_: capo_codestar_notifications.types.create_notification_rule_request.CreateNotificationRuleRequest,
) -> tuple[
    capo_codestar_notifications.types.create_notification_rule_result.CreateNotificationRuleResult,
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


async def async_create_notification_rule(
    options: AsyncOperationOptions,
    input_: capo_codestar_notifications.types.create_notification_rule_request.CreateNotificationRuleRequest,
) -> tuple[
    capo_codestar_notifications.types.create_notification_rule_result.CreateNotificationRuleResult,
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
