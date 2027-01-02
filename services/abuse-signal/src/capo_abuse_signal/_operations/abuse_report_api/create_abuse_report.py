"""Generated from Smithy shape ``com.amazonaws.abusesignal#CreateAbuseReport``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_abuse_signal._auth._signers
import capo_abuse_signal._auth._sigv4
import capo_abuse_signal._auth._sigv4a
import capo_abuse_signal._protocol.eventstream
import capo_abuse_signal.errors.access_denied_exception
import capo_abuse_signal.errors.conflict_exception
import capo_abuse_signal.errors.internal_server_exception
import capo_abuse_signal.errors.submission_requirement_exception
import capo_abuse_signal.errors.throttling_exception
import capo_abuse_signal.errors.validation_exception
import capo_abuse_signal.types.create_abuse_report_request
import capo_abuse_signal.types.create_abuse_report_response
import capo_abuse_signal.types.report_data
from capo_abuse_signal._protocol.errors import parse_error_metadata_json
from capo_abuse_signal._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_abuse_signal._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_abuse_signal.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_abuse_signal.errors.access_denied_exception.AccessDeniedException._from_json(
                data, message, response=response
            )
        case "InternalServerException":
            raise capo_abuse_signal.errors.internal_server_exception.InternalServerException._from_json(
                data, message, response=response
            )
        case "ThrottlingException":
            raise capo_abuse_signal.errors.throttling_exception.ThrottlingException._from_json(
                data, message, response=response
            )
        case "ValidationException":
            raise capo_abuse_signal.errors.validation_exception.ValidationException._from_json(
                data, message, response=response
            )
        case "ConflictException":
            raise capo_abuse_signal.errors.conflict_exception.ConflictException._from_json(
                data, message, response=response
            )
        case "SubmissionRequirementException":
            raise capo_abuse_signal.errors.submission_requirement_exception.SubmissionRequirementException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_abuse_signal.types.create_abuse_report_response.CreateAbuseReportResponse:
    out: capo_abuse_signal.types.create_abuse_report_response.CreateAbuseReportResponse = capo_abuse_signal.types.create_abuse_report_response._deserialize_json(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_abuse_signal.types.create_abuse_report_response.CreateAbuseReportResponse:
    out: capo_abuse_signal.types.create_abuse_report_response.CreateAbuseReportResponse = capo_abuse_signal.types.create_abuse_report_response._deserialize_json(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_abuse_signal._auth._signers.Signer | None:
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
            sigv4_config = capo_abuse_signal._auth._sigv4.build_sigv4_auth_scheme(
                "abuse", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_abuse_signal._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    if options.credentials_provider is not None:
        sigv4a_config = capo_abuse_signal._auth._sigv4a.build_sigv4a_auth_scheme(
            "abuse", auth_schemes
        )
        if sigv4a_config is not None:
            return capo_abuse_signal._auth._signers.SigV4ASigner(
                options.credentials_provider, auth_scheme=sigv4a_config
            )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_abuse_signal.types.create_abuse_report_request.CreateAbuseReportRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
            Region=options.region,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/v1/abuse"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    body: bytes | None = json.dumps(
        capo_abuse_signal.types.create_abuse_report_request._serialize_json(input_),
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


def create_abuse_report(
    options: OperationOptions,
    input_: capo_abuse_signal.types.create_abuse_report_request.CreateAbuseReportRequest,
) -> tuple[
    capo_abuse_signal.types.create_abuse_report_response.CreateAbuseReportResponse,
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


async def async_create_abuse_report(
    options: AsyncOperationOptions,
    input_: capo_abuse_signal.types.create_abuse_report_request.CreateAbuseReportRequest,
) -> tuple[
    capo_abuse_signal.types.create_abuse_report_response.CreateAbuseReportResponse,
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
