"""Generated from Smithy shape ``com.amazonaws.sesv2#CreateDeliverabilityTestReport``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_sesv2._auth._signers
import capo_sesv2._auth._sigv4
import capo_sesv2._auth._sigv4a
import capo_sesv2._protocol.eventstream
import capo_sesv2.errors.account_suspended_exception
import capo_sesv2.errors.bad_request_exception
import capo_sesv2.errors.concurrent_modification_exception
import capo_sesv2.errors.limit_exceeded_exception
import capo_sesv2.errors.mail_from_domain_not_verified_exception
import capo_sesv2.errors.message_rejected
import capo_sesv2.errors.not_found_exception
import capo_sesv2.errors.sending_paused_exception
import capo_sesv2.errors.too_many_requests_exception
import capo_sesv2.types.create_deliverability_test_report_request
import capo_sesv2.types.create_deliverability_test_report_response
import capo_sesv2.types.deliverability_test_status
import capo_sesv2.types.email_content
import capo_sesv2.types.tag_list
from capo_sesv2._protocol.errors import parse_error_metadata_json
from capo_sesv2._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_sesv2._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_sesv2.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccountSuspendedException":
            raise capo_sesv2.errors.account_suspended_exception.AccountSuspendedException._from_json(
                data, message, response=response
            )
        case "BadRequestException":
            raise capo_sesv2.errors.bad_request_exception.BadRequestException._from_json(
                data, message, response=response
            )
        case "ConcurrentModificationException":
            raise capo_sesv2.errors.concurrent_modification_exception.ConcurrentModificationException._from_json(
                data, message, response=response
            )
        case "LimitExceededException":
            raise capo_sesv2.errors.limit_exceeded_exception.LimitExceededException._from_json(
                data, message, response=response
            )
        case "MailFromDomainNotVerifiedException":
            raise capo_sesv2.errors.mail_from_domain_not_verified_exception.MailFromDomainNotVerifiedException._from_json(
                data, message, response=response
            )
        case "MessageRejected":
            raise capo_sesv2.errors.message_rejected.MessageRejected._from_json(
                data, message, response=response
            )
        case "NotFoundException":
            raise capo_sesv2.errors.not_found_exception.NotFoundException._from_json(
                data, message, response=response
            )
        case "SendingPausedException":
            raise capo_sesv2.errors.sending_paused_exception.SendingPausedException._from_json(
                data, message, response=response
            )
        case "TooManyRequestsException":
            raise capo_sesv2.errors.too_many_requests_exception.TooManyRequestsException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_sesv2.types.create_deliverability_test_report_response.CreateDeliverabilityTestReportResponse:
    out: capo_sesv2.types.create_deliverability_test_report_response.CreateDeliverabilityTestReportResponse = capo_sesv2.types.create_deliverability_test_report_response._deserialize_json(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_sesv2.types.create_deliverability_test_report_response.CreateDeliverabilityTestReportResponse:
    out: capo_sesv2.types.create_deliverability_test_report_response.CreateDeliverabilityTestReportResponse = capo_sesv2.types.create_deliverability_test_report_response._deserialize_json(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_sesv2._auth._signers.Signer | None:
    name_to_schema = {s["name"]: s for s in (auth_schemes or [])}  # noqa: F841
    if (
        options.credentials_provider is not None
        and name_to_schema
        and not name_to_schema.keys() & {"sigv4", "sigv4-s3express", "sigv4a"}
    ):
        raise RuntimeError(
            "Endpoint requires an unsupported auth scheme: " + ", ".join(name_to_schema)
        )
    if options.credentials_provider is not None:
        endpoint_scheme = name_to_schema.get("sigv4") or name_to_schema.get(
            "sigv4-s3express"
        )
        if endpoint_scheme is not None or not name_to_schema:
            sigv4_config = capo_sesv2._auth._sigv4.build_sigv4_auth_scheme(
                "ses", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_sesv2._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    if options.credentials_provider is not None:
        sigv4a_config = capo_sesv2._auth._sigv4a.build_sigv4a_auth_scheme(
            "ses", auth_schemes
        )
        if sigv4a_config is not None:
            return capo_sesv2._auth._signers.SigV4ASigner(
                options.credentials_provider, auth_scheme=sigv4a_config
            )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_sesv2.types.create_deliverability_test_report_request.CreateDeliverabilityTestReportRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
            EndpointId=options.endpoint_id,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/v2/email/deliverability-dashboard/test"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    body: bytes | None = json.dumps(
        capo_sesv2.types.create_deliverability_test_report_request._serialize_json(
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


def create_deliverability_test_report(
    options: OperationOptions,
    input_: capo_sesv2.types.create_deliverability_test_report_request.CreateDeliverabilityTestReportRequest,
) -> tuple[
    capo_sesv2.types.create_deliverability_test_report_response.CreateDeliverabilityTestReportResponse,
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


async def async_create_deliverability_test_report(
    options: AsyncOperationOptions,
    input_: capo_sesv2.types.create_deliverability_test_report_request.CreateDeliverabilityTestReportRequest,
) -> tuple[
    capo_sesv2.types.create_deliverability_test_report_response.CreateDeliverabilityTestReportResponse,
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
