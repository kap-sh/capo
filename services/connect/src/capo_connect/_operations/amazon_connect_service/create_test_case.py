"""Generated from Smithy shape ``com.amazonaws.connect#CreateTestCase``."""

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
import capo_connect.errors.duplicate_resource_exception
import capo_connect.errors.idempotency_exception
import capo_connect.errors.internal_service_exception
import capo_connect.errors.invalid_parameter_exception
import capo_connect.errors.invalid_request_exception
import capo_connect.errors.invalid_test_case_exception
import capo_connect.errors.limit_exceeded_exception
import capo_connect.errors.resource_not_found_exception
import capo_connect.errors.service_quota_exceeded_exception
import capo_connect.errors.throttling_exception
import capo_connect.types.create_test_case_request
import capo_connect.types.create_test_case_response
import capo_connect.types.synthetic_customer_configuration
import capo_connect.types.tag_map
import capo_connect.types.test_case_entry_point
import capo_connect.types.test_case_status
import capo_connect.types.timestamp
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
        case "DuplicateResourceException":
            raise capo_connect.errors.duplicate_resource_exception.DuplicateResourceException._from_json(
                data, message, response=response
            )
        case "IdempotencyException":
            raise capo_connect.errors.idempotency_exception.IdempotencyException._from_json(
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
        case "InvalidTestCaseException":
            raise capo_connect.errors.invalid_test_case_exception.InvalidTestCaseException._from_json(
                data, message, response=response
            )
        case "LimitExceededException":
            raise capo_connect.errors.limit_exceeded_exception.LimitExceededException._from_json(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_connect.errors.resource_not_found_exception.ResourceNotFoundException._from_json(
                data, message, response=response
            )
        case "ServiceQuotaExceededException":
            raise capo_connect.errors.service_quota_exceeded_exception.ServiceQuotaExceededException._from_json(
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
) -> capo_connect.types.create_test_case_response.CreateTestCaseResponse:
    out: capo_connect.types.create_test_case_response.CreateTestCaseResponse = (
        capo_connect.types.create_test_case_response._deserialize_json(
            json.loads(response.read() or b"{}")
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_connect.types.create_test_case_response.CreateTestCaseResponse:
    out: capo_connect.types.create_test_case_response.CreateTestCaseResponse = (
        capo_connect.types.create_test_case_response._deserialize_json(
            json.loads(await response.aread() or b"{}")
        )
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
    input_: capo_connect.types.create_test_case_request.CreateTestCaseRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    import capo_connect._protocol.serialize

    url = endpoint.url.rstrip("/") + "/test-cases/{InstanceId}"
    url = url.replace("{InstanceId}", quote(input_["instance_id"], safe=""))
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    if "test_case_id" in input_:
        headers["x-amz-resource-id"] = input_["test_case_id"]
    if "last_modified_time" in input_:
        headers["x-amz-last-modified-time"] = (
            capo_connect._protocol.serialize.fmt_http_date(input_["last_modified_time"])
        )
    if "last_modified_region" in input_:
        headers["x-amz-last-modified-region"] = input_["last_modified_region"]
    body: bytes | None = json.dumps(
        capo_connect.types.create_test_case_request._serialize_json(input_),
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
        normalized_url, "PUT", headers=headers, body=body, context={"signer": signer}
    )


def create_test_case(
    options: OperationOptions,
    input_: capo_connect.types.create_test_case_request.CreateTestCaseRequest,
) -> tuple[
    capo_connect.types.create_test_case_response.CreateTestCaseResponse, zapros.Response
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


async def async_create_test_case(
    options: AsyncOperationOptions,
    input_: capo_connect.types.create_test_case_request.CreateTestCaseRequest,
) -> tuple[
    capo_connect.types.create_test_case_response.CreateTestCaseResponse, zapros.Response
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
