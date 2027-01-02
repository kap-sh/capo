"""Generated from Smithy shape ``com.amazonaws.servicequotas#PutServiceQuotaIncreaseRequestIntoTemplate``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_service_quotas._auth._signers
import capo_service_quotas._auth._sigv4
import capo_service_quotas._protocol.eventstream
import capo_service_quotas.errors.access_denied_exception
import capo_service_quotas.errors.aws_service_access_not_enabled_exception
import capo_service_quotas.errors.dependency_access_denied_exception
import capo_service_quotas.errors.illegal_argument_exception
import capo_service_quotas.errors.no_available_organization_exception
import capo_service_quotas.errors.no_such_resource_exception
import capo_service_quotas.errors.quota_exceeded_exception
import capo_service_quotas.errors.service_exception
import capo_service_quotas.errors.templates_not_available_in_region_exception
import capo_service_quotas.errors.too_many_requests_exception
import capo_service_quotas.types.put_service_quota_increase_request_into_template_request
import capo_service_quotas.types.put_service_quota_increase_request_into_template_response
import capo_service_quotas.types.service_quota_increase_request_in_template
from capo_service_quotas._protocol.errors import parse_error_metadata_json
from capo_service_quotas._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_service_quotas._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_service_quotas.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_service_quotas.errors.access_denied_exception.AccessDeniedException._from_aws_json_1_1(
                data, message, response=response
            )
        case "AWSServiceAccessNotEnabledException":
            raise capo_service_quotas.errors.aws_service_access_not_enabled_exception.AWSServiceAccessNotEnabledException._from_aws_json_1_1(
                data, message, response=response
            )
        case "DependencyAccessDeniedException":
            raise capo_service_quotas.errors.dependency_access_denied_exception.DependencyAccessDeniedException._from_aws_json_1_1(
                data, message, response=response
            )
        case "IllegalArgumentException":
            raise capo_service_quotas.errors.illegal_argument_exception.IllegalArgumentException._from_aws_json_1_1(
                data, message, response=response
            )
        case "NoAvailableOrganizationException":
            raise capo_service_quotas.errors.no_available_organization_exception.NoAvailableOrganizationException._from_aws_json_1_1(
                data, message, response=response
            )
        case "NoSuchResourceException":
            raise capo_service_quotas.errors.no_such_resource_exception.NoSuchResourceException._from_aws_json_1_1(
                data, message, response=response
            )
        case "QuotaExceededException":
            raise capo_service_quotas.errors.quota_exceeded_exception.QuotaExceededException._from_aws_json_1_1(
                data, message, response=response
            )
        case "ServiceException":
            raise capo_service_quotas.errors.service_exception.ServiceException._from_aws_json_1_1(
                data, message, response=response
            )
        case "TemplatesNotAvailableInRegionException":
            raise capo_service_quotas.errors.templates_not_available_in_region_exception.TemplatesNotAvailableInRegionException._from_aws_json_1_1(
                data, message, response=response
            )
        case "TooManyRequestsException":
            raise capo_service_quotas.errors.too_many_requests_exception.TooManyRequestsException._from_aws_json_1_1(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_service_quotas.types.put_service_quota_increase_request_into_template_response.PutServiceQuotaIncreaseRequestIntoTemplateResponse:
    out: capo_service_quotas.types.put_service_quota_increase_request_into_template_response.PutServiceQuotaIncreaseRequestIntoTemplateResponse = capo_service_quotas.types.put_service_quota_increase_request_into_template_response._deserialize_aws_json_1_1(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_service_quotas.types.put_service_quota_increase_request_into_template_response.PutServiceQuotaIncreaseRequestIntoTemplateResponse:
    out: capo_service_quotas.types.put_service_quota_increase_request_into_template_response.PutServiceQuotaIncreaseRequestIntoTemplateResponse = capo_service_quotas.types.put_service_quota_increase_request_into_template_response._deserialize_aws_json_1_1(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_service_quotas._auth._signers.Signer | None:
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
            sigv4_config = capo_service_quotas._auth._sigv4.build_sigv4_auth_scheme(
                "servicequotas", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_service_quotas._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_service_quotas.types.put_service_quota_increase_request_into_template_request.PutServiceQuotaIncreaseRequestIntoTemplateRequest,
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
    headers["X-Amz-Target"] = (
        "ServiceQuotasV20190624.PutServiceQuotaIncreaseRequestIntoTemplate"
    )
    body: bytes | None = json.dumps(
        capo_service_quotas.types.put_service_quota_increase_request_into_template_request._serialize_aws_json_1_1(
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


def put_service_quota_increase_request_into_template(
    options: OperationOptions,
    input_: capo_service_quotas.types.put_service_quota_increase_request_into_template_request.PutServiceQuotaIncreaseRequestIntoTemplateRequest,
) -> tuple[
    capo_service_quotas.types.put_service_quota_increase_request_into_template_response.PutServiceQuotaIncreaseRequestIntoTemplateResponse,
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


async def async_put_service_quota_increase_request_into_template(
    options: AsyncOperationOptions,
    input_: capo_service_quotas.types.put_service_quota_increase_request_into_template_request.PutServiceQuotaIncreaseRequestIntoTemplateRequest,
) -> tuple[
    capo_service_quotas.types.put_service_quota_increase_request_into_template_response.PutServiceQuotaIncreaseRequestIntoTemplateResponse,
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
