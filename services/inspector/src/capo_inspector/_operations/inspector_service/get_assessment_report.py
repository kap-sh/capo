"""Generated from Smithy shape ``com.amazonaws.inspector#GetAssessmentReport``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_inspector._auth._signers
import capo_inspector._auth._sigv4
import capo_inspector._protocol.eventstream
import capo_inspector.errors.access_denied_exception
import capo_inspector.errors.assessment_run_in_progress_exception
import capo_inspector.errors.internal_exception
import capo_inspector.errors.invalid_input_exception
import capo_inspector.errors.no_such_entity_exception
import capo_inspector.errors.service_temporarily_unavailable_exception
import capo_inspector.errors.unsupported_feature_exception
import capo_inspector.types.get_assessment_report_request
import capo_inspector.types.get_assessment_report_response
import capo_inspector.types.report_file_format
import capo_inspector.types.report_status
import capo_inspector.types.report_type
from capo_inspector._protocol.errors import parse_error_metadata_json
from capo_inspector._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_inspector._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_inspector.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_inspector.errors.access_denied_exception.AccessDeniedException._from_aws_json_1_1(
                data, message, response=response
            )
        case "AssessmentRunInProgressException":
            raise capo_inspector.errors.assessment_run_in_progress_exception.AssessmentRunInProgressException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InternalException":
            raise capo_inspector.errors.internal_exception.InternalException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidInputException":
            raise capo_inspector.errors.invalid_input_exception.InvalidInputException._from_aws_json_1_1(
                data, message, response=response
            )
        case "NoSuchEntityException":
            raise capo_inspector.errors.no_such_entity_exception.NoSuchEntityException._from_aws_json_1_1(
                data, message, response=response
            )
        case "ServiceTemporarilyUnavailableException":
            raise capo_inspector.errors.service_temporarily_unavailable_exception.ServiceTemporarilyUnavailableException._from_aws_json_1_1(
                data, message, response=response
            )
        case "UnsupportedFeatureException":
            raise capo_inspector.errors.unsupported_feature_exception.UnsupportedFeatureException._from_aws_json_1_1(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_inspector.types.get_assessment_report_response.GetAssessmentReportResponse:
    out: capo_inspector.types.get_assessment_report_response.GetAssessmentReportResponse = capo_inspector.types.get_assessment_report_response._deserialize_aws_json_1_1(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_inspector.types.get_assessment_report_response.GetAssessmentReportResponse:
    out: capo_inspector.types.get_assessment_report_response.GetAssessmentReportResponse = capo_inspector.types.get_assessment_report_response._deserialize_aws_json_1_1(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_inspector._auth._signers.Signer | None:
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
            sigv4_config = capo_inspector._auth._sigv4.build_sigv4_auth_scheme(
                "inspector", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_inspector._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_inspector.types.get_assessment_report_request.GetAssessmentReportRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    headers["X-Amz-Target"] = "InspectorService.GetAssessmentReport"
    body: bytes | None = json.dumps(
        capo_inspector.types.get_assessment_report_request._serialize_aws_json_1_1(
            input_
        ),
        allow_nan=False,
    ).encode()
    headers["content-type"] = "application/x-amz-json-1.1"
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


def get_assessment_report(
    options: OperationOptions,
    input_: capo_inspector.types.get_assessment_report_request.GetAssessmentReportRequest,
) -> tuple[
    capo_inspector.types.get_assessment_report_response.GetAssessmentReportResponse,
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


async def async_get_assessment_report(
    options: AsyncOperationOptions,
    input_: capo_inspector.types.get_assessment_report_request.GetAssessmentReportRequest,
) -> tuple[
    capo_inspector.types.get_assessment_report_response.GetAssessmentReportResponse,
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
