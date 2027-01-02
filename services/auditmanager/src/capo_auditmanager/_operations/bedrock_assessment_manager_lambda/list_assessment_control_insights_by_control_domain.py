"""Generated from Smithy shape ``com.amazonaws.auditmanager#ListAssessmentControlInsightsByControlDomain``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_auditmanager._auth._signers
import capo_auditmanager._auth._sigv4
import capo_auditmanager._protocol.eventstream
import capo_auditmanager.errors.access_denied_exception
import capo_auditmanager.errors.internal_server_exception
import capo_auditmanager.errors.resource_not_found_exception
import capo_auditmanager.errors.validation_exception
import capo_auditmanager.types.control_insights_metadata_by_assessment
import capo_auditmanager.types.list_assessment_control_insights_by_control_domain_request
import capo_auditmanager.types.list_assessment_control_insights_by_control_domain_response
from capo_auditmanager._protocol.errors import parse_error_metadata_json
from capo_auditmanager._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_auditmanager._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_auditmanager.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_auditmanager.errors.access_denied_exception.AccessDeniedException._from_json(
                data, message, response=response
            )
        case "InternalServerException":
            raise capo_auditmanager.errors.internal_server_exception.InternalServerException._from_json(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_auditmanager.errors.resource_not_found_exception.ResourceNotFoundException._from_json(
                data, message, response=response
            )
        case "ValidationException":
            raise capo_auditmanager.errors.validation_exception.ValidationException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_auditmanager.types.list_assessment_control_insights_by_control_domain_response.ListAssessmentControlInsightsByControlDomainResponse:
    out: capo_auditmanager.types.list_assessment_control_insights_by_control_domain_response.ListAssessmentControlInsightsByControlDomainResponse = capo_auditmanager.types.list_assessment_control_insights_by_control_domain_response._deserialize_json(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_auditmanager.types.list_assessment_control_insights_by_control_domain_response.ListAssessmentControlInsightsByControlDomainResponse:
    out: capo_auditmanager.types.list_assessment_control_insights_by_control_domain_response.ListAssessmentControlInsightsByControlDomainResponse = capo_auditmanager.types.list_assessment_control_insights_by_control_domain_response._deserialize_json(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_auditmanager._auth._signers.Signer | None:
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
            sigv4_config = capo_auditmanager._auth._sigv4.build_sigv4_auth_scheme(
                "auditmanager", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_auditmanager._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_auditmanager.types.list_assessment_control_insights_by_control_domain_request.ListAssessmentControlInsightsByControlDomainRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/insights/controls-by-assessment"
    params: list[tuple[str, str]] = []
    if "control_domain_id" in input_:
        params.append(("controlDomainId", input_["control_domain_id"]))
    if "assessment_id" in input_:
        params.append(("assessmentId", input_["assessment_id"]))
    if "next_token" in input_:
        params.append(("nextToken", input_["next_token"]))
    if "max_results" in input_:
        params.append(("maxResults", str(input_["max_results"])))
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


def list_assessment_control_insights_by_control_domain(
    options: OperationOptions,
    input_: capo_auditmanager.types.list_assessment_control_insights_by_control_domain_request.ListAssessmentControlInsightsByControlDomainRequest,
) -> tuple[
    capo_auditmanager.types.list_assessment_control_insights_by_control_domain_response.ListAssessmentControlInsightsByControlDomainResponse,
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


async def async_list_assessment_control_insights_by_control_domain(
    options: AsyncOperationOptions,
    input_: capo_auditmanager.types.list_assessment_control_insights_by_control_domain_request.ListAssessmentControlInsightsByControlDomainRequest,
) -> tuple[
    capo_auditmanager.types.list_assessment_control_insights_by_control_domain_response.ListAssessmentControlInsightsByControlDomainResponse,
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
