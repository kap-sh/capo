"""Generated from Smithy shape ``com.amazonaws.resiliencehub#ListAppAssessments``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_resiliencehub._auth._signers
import capo_resiliencehub._auth._sigv4
import capo_resiliencehub._protocol.eventstream
import capo_resiliencehub.errors.access_denied_exception
import capo_resiliencehub.errors.internal_server_exception
import capo_resiliencehub.errors.resource_not_found_exception
import capo_resiliencehub.errors.throttling_exception
import capo_resiliencehub.errors.validation_exception
import capo_resiliencehub.types.app_assessment_summary_list
import capo_resiliencehub.types.assessment_invoker
import capo_resiliencehub.types.assessment_status_list
import capo_resiliencehub.types.compliance_status
import capo_resiliencehub.types.list_app_assessments_request
import capo_resiliencehub.types.list_app_assessments_response
from capo_resiliencehub._protocol.errors import parse_error_metadata_json
from capo_resiliencehub._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_resiliencehub._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_resiliencehub.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_resiliencehub.errors.access_denied_exception.AccessDeniedException._from_json(
                data, message, response=response
            )
        case "InternalServerException":
            raise capo_resiliencehub.errors.internal_server_exception.InternalServerException._from_json(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_resiliencehub.errors.resource_not_found_exception.ResourceNotFoundException._from_json(
                data, message, response=response
            )
        case "ThrottlingException":
            raise capo_resiliencehub.errors.throttling_exception.ThrottlingException._from_json(
                data, message, response=response
            )
        case "ValidationException":
            raise capo_resiliencehub.errors.validation_exception.ValidationException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_resiliencehub.types.list_app_assessments_response.ListAppAssessmentsResponse:
    out: capo_resiliencehub.types.list_app_assessments_response.ListAppAssessmentsResponse = capo_resiliencehub.types.list_app_assessments_response._deserialize_json(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_resiliencehub.types.list_app_assessments_response.ListAppAssessmentsResponse:
    out: capo_resiliencehub.types.list_app_assessments_response.ListAppAssessmentsResponse = capo_resiliencehub.types.list_app_assessments_response._deserialize_json(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_resiliencehub._auth._signers.Signer | None:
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
            sigv4_config = capo_resiliencehub._auth._sigv4.build_sigv4_auth_scheme(
                "resiliencehub", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_resiliencehub._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_resiliencehub.types.list_app_assessments_request.ListAppAssessmentsRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    import capo_resiliencehub.types.assessment_invoker
    import capo_resiliencehub.types.assessment_status
    import capo_resiliencehub.types.compliance_status

    url = endpoint.url.rstrip("/") + "/list-app-assessments"
    params: list[tuple[str, str]] = []
    if "app_arn" in input_:
        params.append(("appArn", input_["app_arn"]))
    if "assessment_name" in input_:
        params.append(("assessmentName", input_["assessment_name"]))
    if "assessment_status" in input_:
        for item in input_["assessment_status"]:
            params.append(
                (
                    "assessmentStatus",
                    capo_resiliencehub.types.assessment_status._serialize_json(item),
                )
            )
    if "compliance_status" in input_:
        params.append(
            (
                "complianceStatus",
                capo_resiliencehub.types.compliance_status._serialize_json(
                    input_["compliance_status"]
                ),
            )
        )
    if "invoker" in input_:
        params.append(
            (
                "invoker",
                capo_resiliencehub.types.assessment_invoker._serialize_json(
                    input_["invoker"]
                ),
            )
        )
    if "reverse_order" in input_:
        params.append(("reverseOrder", "true" if input_["reverse_order"] else "false"))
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


def list_app_assessments(
    options: OperationOptions,
    input_: capo_resiliencehub.types.list_app_assessments_request.ListAppAssessmentsRequest,
) -> tuple[
    capo_resiliencehub.types.list_app_assessments_response.ListAppAssessmentsResponse,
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


async def async_list_app_assessments(
    options: AsyncOperationOptions,
    input_: capo_resiliencehub.types.list_app_assessments_request.ListAppAssessmentsRequest,
) -> tuple[
    capo_resiliencehub.types.list_app_assessments_response.ListAppAssessmentsResponse,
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
