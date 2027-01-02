"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ListPlanViolations``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_amplifygen3._auth._signers
import capo_amplifygen3._auth._sigv4
import capo_amplifygen3._protocol.eventstream
import capo_amplifygen3.errors.access_denied_exception
import capo_amplifygen3.errors.internal_server_exception
import capo_amplifygen3.errors.throttling_exception
import capo_amplifygen3.errors.validation_exception
import capo_amplifygen3.types.list_plan_violations_request
import capo_amplifygen3.types.list_plan_violations_response
import capo_amplifygen3.types.plan_tier
import capo_amplifygen3.types.plan_violation_list
from capo_amplifygen3._protocol.errors import parse_error_metadata_json
from capo_amplifygen3._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_amplifygen3._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_amplifygen3.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_amplifygen3.errors.access_denied_exception.AccessDeniedException._from_json(
                data, message, response=response
            )
        case "InternalServerException":
            raise capo_amplifygen3.errors.internal_server_exception.InternalServerException._from_json(
                data, message, response=response
            )
        case "ThrottlingException":
            raise capo_amplifygen3.errors.throttling_exception.ThrottlingException._from_json(
                data, message, response=response
            )
        case "ValidationException":
            raise capo_amplifygen3.errors.validation_exception.ValidationException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_amplifygen3.types.list_plan_violations_response.ListPlanViolationsResponse:
    out: capo_amplifygen3.types.list_plan_violations_response.ListPlanViolationsResponse = capo_amplifygen3.types.list_plan_violations_response._deserialize_json(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_amplifygen3.types.list_plan_violations_response.ListPlanViolationsResponse:
    out: capo_amplifygen3.types.list_plan_violations_response.ListPlanViolationsResponse = capo_amplifygen3.types.list_plan_violations_response._deserialize_json(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_amplifygen3._auth._signers.Signer | None:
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
            sigv4_config = capo_amplifygen3._auth._sigv4.build_sigv4_auth_scheme(
                "amplifygen3", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_amplifygen3._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_amplifygen3.types.list_plan_violations_request.ListPlanViolationsRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            UseFIPS=options.use_fips, Endpoint=options.endpoint, Region=options.region
        )
    )  # noqa: F841
    import capo_amplifygen3.types.plan_tier

    url = endpoint.url.rstrip("/") + "/violations"
    params: list[tuple[str, str]] = []
    if "target_plan" in input_:
        params.append(
            (
                "targetPlan",
                capo_amplifygen3.types.plan_tier._serialize_json(input_["target_plan"]),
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


def list_plan_violations(
    options: OperationOptions,
    input_: capo_amplifygen3.types.list_plan_violations_request.ListPlanViolationsRequest,
) -> tuple[
    capo_amplifygen3.types.list_plan_violations_response.ListPlanViolationsResponse,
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


async def async_list_plan_violations(
    options: AsyncOperationOptions,
    input_: capo_amplifygen3.types.list_plan_violations_request.ListPlanViolationsRequest,
) -> tuple[
    capo_amplifygen3.types.list_plan_violations_response.ListPlanViolationsResponse,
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
