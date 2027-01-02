"""Generated from Smithy shape ``com.amazonaws.securitylake#DeleteDataLakeOrganizationConfiguration``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_securitylake._auth._signers
import capo_securitylake._auth._sigv4
import capo_securitylake._protocol.eventstream
import capo_securitylake.errors.access_denied_exception
import capo_securitylake.errors.bad_request_exception
import capo_securitylake.errors.conflict_exception
import capo_securitylake.errors.internal_server_exception
import capo_securitylake.errors.resource_not_found_exception
import capo_securitylake.errors.throttling_exception
import capo_securitylake.types.data_lake_auto_enable_new_account_configuration_list
import capo_securitylake.types.delete_data_lake_organization_configuration_request
import capo_securitylake.types.delete_data_lake_organization_configuration_response
from capo_securitylake._protocol.errors import parse_error_metadata_json
from capo_securitylake._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_securitylake._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_securitylake.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_securitylake.errors.access_denied_exception.AccessDeniedException._from_json(
                data, message, response=response
            )
        case "BadRequestException":
            raise capo_securitylake.errors.bad_request_exception.BadRequestException._from_json(
                data, message, response=response
            )
        case "ConflictException":
            raise capo_securitylake.errors.conflict_exception.ConflictException._from_json(
                data, message, response=response
            )
        case "InternalServerException":
            raise capo_securitylake.errors.internal_server_exception.InternalServerException._from_json(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_securitylake.errors.resource_not_found_exception.ResourceNotFoundException._from_json(
                data, message, response=response
            )
        case "ThrottlingException":
            raise capo_securitylake.errors.throttling_exception.ThrottlingException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_securitylake.types.delete_data_lake_organization_configuration_response.DeleteDataLakeOrganizationConfigurationResponse:
    out: capo_securitylake.types.delete_data_lake_organization_configuration_response.DeleteDataLakeOrganizationConfigurationResponse = {}  # type: ignore[typeddict-item]
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_securitylake.types.delete_data_lake_organization_configuration_response.DeleteDataLakeOrganizationConfigurationResponse:
    out: capo_securitylake.types.delete_data_lake_organization_configuration_response.DeleteDataLakeOrganizationConfigurationResponse = {}  # type: ignore[typeddict-item]
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_securitylake._auth._signers.Signer | None:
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
            sigv4_config = capo_securitylake._auth._sigv4.build_sigv4_auth_scheme(
                "securitylake", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_securitylake._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_securitylake.types.delete_data_lake_organization_configuration_request.DeleteDataLakeOrganizationConfigurationRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/v1/datalake/organization/configuration/delete"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    body: bytes | None = json.dumps(
        capo_securitylake.types.delete_data_lake_organization_configuration_request._serialize_json(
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


def delete_data_lake_organization_configuration(
    options: OperationOptions,
    input_: capo_securitylake.types.delete_data_lake_organization_configuration_request.DeleteDataLakeOrganizationConfigurationRequest,
) -> tuple[
    capo_securitylake.types.delete_data_lake_organization_configuration_response.DeleteDataLakeOrganizationConfigurationResponse,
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


async def async_delete_data_lake_organization_configuration(
    options: AsyncOperationOptions,
    input_: capo_securitylake.types.delete_data_lake_organization_configuration_request.DeleteDataLakeOrganizationConfigurationRequest,
) -> tuple[
    capo_securitylake.types.delete_data_lake_organization_configuration_response.DeleteDataLakeOrganizationConfigurationResponse,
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
