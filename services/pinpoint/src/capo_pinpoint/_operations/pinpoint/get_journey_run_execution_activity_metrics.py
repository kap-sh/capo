"""Generated from Smithy shape ``com.amazonaws.pinpoint#GetJourneyRunExecutionActivityMetrics``."""

from __future__ import annotations

import json
from typing import Any
from urllib.parse import quote

import zapros
from typing_extensions import Never

import capo_pinpoint._auth._signers
import capo_pinpoint._auth._sigv4
import capo_pinpoint._protocol.eventstream
import capo_pinpoint.errors.bad_request_exception
import capo_pinpoint.errors.forbidden_exception
import capo_pinpoint.errors.internal_server_error_exception
import capo_pinpoint.errors.method_not_allowed_exception
import capo_pinpoint.errors.not_found_exception
import capo_pinpoint.errors.payload_too_large_exception
import capo_pinpoint.errors.too_many_requests_exception
import capo_pinpoint.types.get_journey_run_execution_activity_metrics_request
import capo_pinpoint.types.get_journey_run_execution_activity_metrics_response
import capo_pinpoint.types.journey_run_execution_activity_metrics_response
from capo_pinpoint._protocol.errors import parse_error_metadata_json
from capo_pinpoint._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_pinpoint._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_pinpoint.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "BadRequestException":
            raise capo_pinpoint.errors.bad_request_exception.BadRequestException._from_json(
                data, message, response=response
            )
        case "ForbiddenException":
            raise capo_pinpoint.errors.forbidden_exception.ForbiddenException._from_json(
                data, message, response=response
            )
        case "InternalServerErrorException":
            raise capo_pinpoint.errors.internal_server_error_exception.InternalServerErrorException._from_json(
                data, message, response=response
            )
        case "MethodNotAllowedException":
            raise capo_pinpoint.errors.method_not_allowed_exception.MethodNotAllowedException._from_json(
                data, message, response=response
            )
        case "NotFoundException":
            raise capo_pinpoint.errors.not_found_exception.NotFoundException._from_json(
                data, message, response=response
            )
        case "PayloadTooLargeException":
            raise capo_pinpoint.errors.payload_too_large_exception.PayloadTooLargeException._from_json(
                data, message, response=response
            )
        case "TooManyRequestsException":
            raise capo_pinpoint.errors.too_many_requests_exception.TooManyRequestsException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_pinpoint.types.get_journey_run_execution_activity_metrics_response.GetJourneyRunExecutionActivityMetricsResponse:
    payload = response.read()
    out: capo_pinpoint.types.get_journey_run_execution_activity_metrics_response.GetJourneyRunExecutionActivityMetricsResponse = {}  # type: ignore[typeddict-item]
    if payload:
        out["journey_run_execution_activity_metrics_response"] = (
            capo_pinpoint.types.journey_run_execution_activity_metrics_response._deserialize_json(
                json.loads(payload)
            )
        )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_pinpoint.types.get_journey_run_execution_activity_metrics_response.GetJourneyRunExecutionActivityMetricsResponse:
    payload = await response.aread()
    out: capo_pinpoint.types.get_journey_run_execution_activity_metrics_response.GetJourneyRunExecutionActivityMetricsResponse = {}  # type: ignore[typeddict-item]
    if payload:
        out["journey_run_execution_activity_metrics_response"] = (
            capo_pinpoint.types.journey_run_execution_activity_metrics_response._deserialize_json(
                json.loads(payload)
            )
        )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_pinpoint._auth._signers.Signer | None:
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
            sigv4_config = capo_pinpoint._auth._sigv4.build_sigv4_auth_scheme(
                "mobiletargeting", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_pinpoint._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_pinpoint.types.get_journey_run_execution_activity_metrics_request.GetJourneyRunExecutionActivityMetricsRequest,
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
        + "/v1/apps/{ApplicationId}/journeys/{JourneyId}/runs/{RunId}/activities/{JourneyActivityId}/execution-metrics"
    )
    url = url.replace("{ApplicationId}", quote(input_["application_id"], safe=""))
    url = url.replace(
        "{JourneyActivityId}", quote(input_["journey_activity_id"], safe="")
    )
    url = url.replace("{JourneyId}", quote(input_["journey_id"], safe=""))
    url = url.replace("{RunId}", quote(input_["run_id"], safe=""))
    params: list[tuple[str, str]] = []
    if "next_token" in input_:
        params.append(("next-token", input_["next_token"]))
    if "page_size" in input_:
        params.append(("page-size", input_["page_size"]))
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


def get_journey_run_execution_activity_metrics(
    options: OperationOptions,
    input_: capo_pinpoint.types.get_journey_run_execution_activity_metrics_request.GetJourneyRunExecutionActivityMetricsRequest,
) -> tuple[
    capo_pinpoint.types.get_journey_run_execution_activity_metrics_response.GetJourneyRunExecutionActivityMetricsResponse,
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


async def async_get_journey_run_execution_activity_metrics(
    options: AsyncOperationOptions,
    input_: capo_pinpoint.types.get_journey_run_execution_activity_metrics_request.GetJourneyRunExecutionActivityMetricsRequest,
) -> tuple[
    capo_pinpoint.types.get_journey_run_execution_activity_metrics_response.GetJourneyRunExecutionActivityMetricsResponse,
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
