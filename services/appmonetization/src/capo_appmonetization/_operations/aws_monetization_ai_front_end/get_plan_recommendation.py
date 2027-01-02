"""Generated from Smithy shape ``com.amazonaws.appmonetization#GetPlanRecommendation``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_appmonetization._auth._signers
import capo_appmonetization._auth._sigv4
import capo_appmonetization._protocol.eventstream
import capo_appmonetization.errors.access_denied_exception
import capo_appmonetization.errors.internal_server_exception
import capo_appmonetization.errors.throttling_exception
import capo_appmonetization.errors.validation_exception
import capo_appmonetization.types.alternative_inputs
import capo_appmonetization.types.alternatives_outcome
import capo_appmonetization.types.billable_action_list
import capo_appmonetization.types.cost_inputs
import capo_appmonetization.types.cost_outcome
import capo_appmonetization.types.customer_segment
import capo_appmonetization.types.feature_scores
import capo_appmonetization.types.get_plan_recommendation_request
import capo_appmonetization.types.get_plan_recommendation_response
import capo_appmonetization.types.market_inputs
import capo_appmonetization.types.plan_options
import capo_appmonetization.types.plan_options_outcome
import capo_appmonetization.types.plan_recommendation_app_type
import capo_appmonetization.types.price
import capo_appmonetization.types.price_range
import capo_appmonetization.types.pricing_analysis
import capo_appmonetization.types.pricing_model
import capo_appmonetization.types.recommendation_confidence
import capo_appmonetization.types.recommendation_verdict
import capo_appmonetization.types.recommended_credit_pack_list
import capo_appmonetization.types.recommended_plan_list
import capo_appmonetization.types.request_context
import capo_appmonetization.types.unit_price_list
import capo_appmonetization.types.value_kind
from capo_appmonetization._protocol.errors import parse_error_metadata_json
from capo_appmonetization._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_appmonetization._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_appmonetization.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_appmonetization.errors.access_denied_exception.AccessDeniedException._from_json(
                data, message, response=response
            )
        case "InternalServerException":
            raise capo_appmonetization.errors.internal_server_exception.InternalServerException._from_json(
                data, message, response=response
            )
        case "ThrottlingException":
            raise capo_appmonetization.errors.throttling_exception.ThrottlingException._from_json(
                data, message, response=response
            )
        case "ValidationException":
            raise capo_appmonetization.errors.validation_exception.ValidationException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_appmonetization.types.get_plan_recommendation_response.GetPlanRecommendationResponse:
    out: capo_appmonetization.types.get_plan_recommendation_response.GetPlanRecommendationResponse = capo_appmonetization.types.get_plan_recommendation_response._deserialize_json(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_appmonetization.types.get_plan_recommendation_response.GetPlanRecommendationResponse:
    out: capo_appmonetization.types.get_plan_recommendation_response.GetPlanRecommendationResponse = capo_appmonetization.types.get_plan_recommendation_response._deserialize_json(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_appmonetization._auth._signers.Signer | None:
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
            sigv4_config = capo_appmonetization._auth._sigv4.build_sigv4_auth_scheme(
                "appmonetization", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_appmonetization._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_appmonetization.types.get_plan_recommendation_request.GetPlanRecommendationRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            UseFIPS=options.use_fips, Endpoint=options.endpoint, Region=options.region
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/plan-recommendation"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    body: bytes | None = json.dumps(
        capo_appmonetization.types.get_plan_recommendation_request._serialize_json(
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


def get_plan_recommendation(
    options: OperationOptions,
    input_: capo_appmonetization.types.get_plan_recommendation_request.GetPlanRecommendationRequest,
) -> tuple[
    capo_appmonetization.types.get_plan_recommendation_response.GetPlanRecommendationResponse,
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


async def async_get_plan_recommendation(
    options: AsyncOperationOptions,
    input_: capo_appmonetization.types.get_plan_recommendation_request.GetPlanRecommendationRequest,
) -> tuple[
    capo_appmonetization.types.get_plan_recommendation_response.GetPlanRecommendationResponse,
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
