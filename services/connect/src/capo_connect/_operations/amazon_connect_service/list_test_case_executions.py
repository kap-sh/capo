"""Generated from Smithy shape ``com.amazonaws.connect#ListTestCaseExecutions``."""

from __future__ import annotations

import json
from typing import Any
from urllib.parse import quote

import zapros
from typing_extensions import Never

import capo_connect._auth._signers
import capo_connect._auth._sigv4
import capo_connect._protocol.eventstream
import capo_connect.errors.access_denied_exception
import capo_connect.errors.internal_service_exception
import capo_connect.errors.invalid_parameter_exception
import capo_connect.errors.invalid_request_exception
import capo_connect.errors.resource_not_found_exception
import capo_connect.errors.throttling_exception
import capo_connect.types.list_test_case_executions_request
import capo_connect.types.list_test_case_executions_response
import capo_connect.types.test_case_execution_list
import capo_connect.types.test_case_execution_status
from capo_connect._protocol.errors import parse_error_metadata_json
from capo_connect._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_connect._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_connect.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_connect.errors.access_denied_exception.AccessDeniedException._from_json(
                data, message, response=response
            )
        case "InternalServiceException":
            raise capo_connect.errors.internal_service_exception.InternalServiceException._from_json(
                data, message, response=response
            )
        case "InvalidParameterException":
            raise capo_connect.errors.invalid_parameter_exception.InvalidParameterException._from_json(
                data, message, response=response
            )
        case "InvalidRequestException":
            raise capo_connect.errors.invalid_request_exception.InvalidRequestException._from_json(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_connect.errors.resource_not_found_exception.ResourceNotFoundException._from_json(
                data, message, response=response
            )
        case "ThrottlingException":
            raise capo_connect.errors.throttling_exception.ThrottlingException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> (
    capo_connect.types.list_test_case_executions_response.ListTestCaseExecutionsResponse
):
    out: capo_connect.types.list_test_case_executions_response.ListTestCaseExecutionsResponse = capo_connect.types.list_test_case_executions_response._deserialize_json(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> (
    capo_connect.types.list_test_case_executions_response.ListTestCaseExecutionsResponse
):
    out: capo_connect.types.list_test_case_executions_response.ListTestCaseExecutionsResponse = capo_connect.types.list_test_case_executions_response._deserialize_json(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_connect._auth._signers.Signer | None:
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
            sigv4_config = capo_connect._auth._sigv4.build_sigv4_auth_scheme(
                "connect", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_connect._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_connect.types.list_test_case_executions_request.ListTestCaseExecutionsRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    import capo_connect.types.test_case_execution_status

    url = endpoint.url.rstrip("/") + "/test-case-executions/{InstanceId}"
    url = url.replace("{InstanceId}", quote(input_["instance_id"], safe=""))
    params: list[tuple[str, str]] = []
    if "test_case_id" in input_:
        params.append(("testCaseId", input_["test_case_id"]))
    if "test_case_name" in input_:
        params.append(("testCaseName", input_["test_case_name"]))
    if "start_time" in input_:
        params.append(("startTime", str(input_["start_time"])))
    if "end_time" in input_:
        params.append(("endTime", str(input_["end_time"])))
    if "status" in input_:
        params.append(
            (
                "status",
                capo_connect.types.test_case_execution_status._serialize_json(
                    input_["status"]
                ),
            )
        )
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


def list_test_case_executions(
    options: OperationOptions,
    input_: capo_connect.types.list_test_case_executions_request.ListTestCaseExecutionsRequest,
) -> tuple[
    capo_connect.types.list_test_case_executions_response.ListTestCaseExecutionsResponse,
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


async def async_list_test_case_executions(
    options: AsyncOperationOptions,
    input_: capo_connect.types.list_test_case_executions_request.ListTestCaseExecutionsRequest,
) -> tuple[
    capo_connect.types.list_test_case_executions_response.ListTestCaseExecutionsResponse,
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
