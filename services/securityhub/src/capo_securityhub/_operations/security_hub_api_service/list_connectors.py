"""Generated from Smithy shape ``com.amazonaws.securityhub#ListConnectors``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_securityhub._auth._signers
import capo_securityhub._auth._sigv4
import capo_securityhub._protocol.eventstream
import capo_securityhub.errors.access_denied_exception
import capo_securityhub.errors.conflict_exception
import capo_securityhub.errors.internal_server_exception
import capo_securityhub.errors.invalid_access_exception
import capo_securityhub.errors.resource_not_found_exception
import capo_securityhub.errors.throttling_exception
import capo_securityhub.errors.validation_exception
import capo_securityhub.types.cspm_connector_provider_name
import capo_securityhub.types.cspm_connector_status
import capo_securityhub.types.cspm_connector_summary_list
import capo_securityhub.types.cspm_enablement_status
import capo_securityhub.types.list_connectors_request
import capo_securityhub.types.list_connectors_response
from capo_securityhub._protocol.errors import parse_error_metadata_json
from capo_securityhub._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_securityhub._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_securityhub.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_securityhub.errors.access_denied_exception.AccessDeniedException._from_json(
                data, message, response=response
            )
        case "ConflictException":
            raise capo_securityhub.errors.conflict_exception.ConflictException._from_json(
                data, message, response=response
            )
        case "InternalServerException":
            raise capo_securityhub.errors.internal_server_exception.InternalServerException._from_json(
                data, message, response=response
            )
        case "InvalidAccessException":
            raise capo_securityhub.errors.invalid_access_exception.InvalidAccessException._from_json(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_securityhub.errors.resource_not_found_exception.ResourceNotFoundException._from_json(
                data, message, response=response
            )
        case "ThrottlingException":
            raise capo_securityhub.errors.throttling_exception.ThrottlingException._from_json(
                data, message, response=response
            )
        case "ValidationException":
            raise capo_securityhub.errors.validation_exception.ValidationException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_securityhub.types.list_connectors_response.ListConnectorsResponse:
    out: capo_securityhub.types.list_connectors_response.ListConnectorsResponse = (
        capo_securityhub.types.list_connectors_response._deserialize_json(
            json.loads(response.read() or b"{}")
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_securityhub.types.list_connectors_response.ListConnectorsResponse:
    out: capo_securityhub.types.list_connectors_response.ListConnectorsResponse = (
        capo_securityhub.types.list_connectors_response._deserialize_json(
            json.loads(await response.aread() or b"{}")
        )
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_securityhub._auth._signers.Signer | None:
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
            sigv4_config = capo_securityhub._auth._sigv4.build_sigv4_auth_scheme(
                "securityhub", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_securityhub._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_securityhub.types.list_connectors_request.ListConnectorsRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    import capo_securityhub.types.cspm_connector_provider_name
    import capo_securityhub.types.cspm_connector_status
    import capo_securityhub.types.cspm_enablement_status

    url = endpoint.url.rstrip("/") + "/connectors"
    params: list[tuple[str, str]] = []
    if "next_token" in input_:
        params.append(("NextToken", input_["next_token"]))
    if "max_results" in input_:
        params.append(("MaxResults", str(input_["max_results"])))
    if "provider_name" in input_:
        params.append(
            (
                "ProviderName",
                capo_securityhub.types.cspm_connector_provider_name._serialize_json(
                    input_["provider_name"]
                ),
            )
        )
    if "connector_status" in input_:
        params.append(
            (
                "ConnectorStatus",
                capo_securityhub.types.cspm_connector_status._serialize_json(
                    input_["connector_status"]
                ),
            )
        )
    if "enablement_status" in input_:
        params.append(
            (
                "EnablementStatus",
                capo_securityhub.types.cspm_enablement_status._serialize_json(
                    input_["enablement_status"]
                ),
            )
        )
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


def list_connectors(
    options: OperationOptions,
    input_: capo_securityhub.types.list_connectors_request.ListConnectorsRequest,
) -> tuple[
    capo_securityhub.types.list_connectors_response.ListConnectorsResponse,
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


async def async_list_connectors(
    options: AsyncOperationOptions,
    input_: capo_securityhub.types.list_connectors_request.ListConnectorsRequest,
) -> tuple[
    capo_securityhub.types.list_connectors_response.ListConnectorsResponse,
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
