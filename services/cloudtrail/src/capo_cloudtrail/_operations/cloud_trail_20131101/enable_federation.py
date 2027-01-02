"""Generated from Smithy shape ``com.amazonaws.cloudtrail#EnableFederation``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_cloudtrail._auth._signers
import capo_cloudtrail._auth._sigv4
import capo_cloudtrail._protocol.eventstream
import capo_cloudtrail.errors.access_denied_exception
import capo_cloudtrail.errors.cloud_trail_access_not_enabled_exception
import capo_cloudtrail.errors.concurrent_modification_exception
import capo_cloudtrail.errors.event_data_store_arn_invalid_exception
import capo_cloudtrail.errors.event_data_store_federation_enabled_exception
import capo_cloudtrail.errors.event_data_store_not_found_exception
import capo_cloudtrail.errors.inactive_event_data_store_exception
import capo_cloudtrail.errors.insufficient_dependency_service_access_permission_exception
import capo_cloudtrail.errors.invalid_parameter_exception
import capo_cloudtrail.errors.no_management_account_slr_exists_exception
import capo_cloudtrail.errors.not_organization_master_account_exception
import capo_cloudtrail.errors.operation_not_permitted_exception
import capo_cloudtrail.errors.organization_not_in_all_features_mode_exception
import capo_cloudtrail.errors.organizations_not_in_use_exception
import capo_cloudtrail.errors.unsupported_operation_exception
import capo_cloudtrail.types.enable_federation_request
import capo_cloudtrail.types.enable_federation_response
import capo_cloudtrail.types.federation_status
from capo_cloudtrail._protocol.errors import parse_error_metadata_json
from capo_cloudtrail._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_cloudtrail._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_cloudtrail.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_cloudtrail.errors.access_denied_exception.AccessDeniedException._from_aws_json_1_1(
                data, message, response=response
            )
        case "CloudTrailAccessNotEnabledException":
            raise capo_cloudtrail.errors.cloud_trail_access_not_enabled_exception.CloudTrailAccessNotEnabledException._from_aws_json_1_1(
                data, message, response=response
            )
        case "ConcurrentModificationException":
            raise capo_cloudtrail.errors.concurrent_modification_exception.ConcurrentModificationException._from_aws_json_1_1(
                data, message, response=response
            )
        case "EventDataStoreARNInvalidException":
            raise capo_cloudtrail.errors.event_data_store_arn_invalid_exception.EventDataStoreARNInvalidException._from_aws_json_1_1(
                data, message, response=response
            )
        case "EventDataStoreFederationEnabledException":
            raise capo_cloudtrail.errors.event_data_store_federation_enabled_exception.EventDataStoreFederationEnabledException._from_aws_json_1_1(
                data, message, response=response
            )
        case "EventDataStoreNotFoundException":
            raise capo_cloudtrail.errors.event_data_store_not_found_exception.EventDataStoreNotFoundException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InactiveEventDataStoreException":
            raise capo_cloudtrail.errors.inactive_event_data_store_exception.InactiveEventDataStoreException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InsufficientDependencyServiceAccessPermissionException":
            raise capo_cloudtrail.errors.insufficient_dependency_service_access_permission_exception.InsufficientDependencyServiceAccessPermissionException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidParameterException":
            raise capo_cloudtrail.errors.invalid_parameter_exception.InvalidParameterException._from_aws_json_1_1(
                data, message, response=response
            )
        case "NoManagementAccountSLRExistsException":
            raise capo_cloudtrail.errors.no_management_account_slr_exists_exception.NoManagementAccountSLRExistsException._from_aws_json_1_1(
                data, message, response=response
            )
        case "NotOrganizationMasterAccountException":
            raise capo_cloudtrail.errors.not_organization_master_account_exception.NotOrganizationMasterAccountException._from_aws_json_1_1(
                data, message, response=response
            )
        case "OperationNotPermittedException":
            raise capo_cloudtrail.errors.operation_not_permitted_exception.OperationNotPermittedException._from_aws_json_1_1(
                data, message, response=response
            )
        case "OrganizationNotInAllFeaturesModeException":
            raise capo_cloudtrail.errors.organization_not_in_all_features_mode_exception.OrganizationNotInAllFeaturesModeException._from_aws_json_1_1(
                data, message, response=response
            )
        case "OrganizationsNotInUseException":
            raise capo_cloudtrail.errors.organizations_not_in_use_exception.OrganizationsNotInUseException._from_aws_json_1_1(
                data, message, response=response
            )
        case "UnsupportedOperationException":
            raise capo_cloudtrail.errors.unsupported_operation_exception.UnsupportedOperationException._from_aws_json_1_1(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_cloudtrail.types.enable_federation_response.EnableFederationResponse:
    out: capo_cloudtrail.types.enable_federation_response.EnableFederationResponse = (
        capo_cloudtrail.types.enable_federation_response._deserialize_aws_json_1_1(
            json.loads(response.read() or b"{}")
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_cloudtrail.types.enable_federation_response.EnableFederationResponse:
    out: capo_cloudtrail.types.enable_federation_response.EnableFederationResponse = (
        capo_cloudtrail.types.enable_federation_response._deserialize_aws_json_1_1(
            json.loads(await response.aread() or b"{}")
        )
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_cloudtrail._auth._signers.Signer | None:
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
            sigv4_config = capo_cloudtrail._auth._sigv4.build_sigv4_auth_scheme(
                "cloudtrail", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_cloudtrail._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_cloudtrail.types.enable_federation_request.EnableFederationRequest,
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
    headers["X-Amz-Target"] = "CloudTrail_20131101.EnableFederation"
    body: bytes | None = json.dumps(
        capo_cloudtrail.types.enable_federation_request._serialize_aws_json_1_1(input_),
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


def enable_federation(
    options: OperationOptions,
    input_: capo_cloudtrail.types.enable_federation_request.EnableFederationRequest,
) -> tuple[
    capo_cloudtrail.types.enable_federation_response.EnableFederationResponse,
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


async def async_enable_federation(
    options: AsyncOperationOptions,
    input_: capo_cloudtrail.types.enable_federation_request.EnableFederationRequest,
) -> tuple[
    capo_cloudtrail.types.enable_federation_response.EnableFederationResponse,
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
