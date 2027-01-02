"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#ListSchemaVersions``."""

from __future__ import annotations

import json
from typing import Any
from urllib.parse import quote

import zapros
from typing_extensions import Never

import capo_iot_managed_integrations._auth._signers
import capo_iot_managed_integrations._auth._sigv4
import capo_iot_managed_integrations._protocol.eventstream
import capo_iot_managed_integrations.errors.access_denied_exception
import capo_iot_managed_integrations.errors.conflict_exception
import capo_iot_managed_integrations.errors.internal_server_exception
import capo_iot_managed_integrations.errors.service_unavailable_exception
import capo_iot_managed_integrations.errors.throttling_exception
import capo_iot_managed_integrations.errors.validation_exception
import capo_iot_managed_integrations.types.list_schema_versions_request
import capo_iot_managed_integrations.types.list_schema_versions_response
import capo_iot_managed_integrations.types.schema_version_list
import capo_iot_managed_integrations.types.schema_version_type
import capo_iot_managed_integrations.types.schema_version_visibility
from capo_iot_managed_integrations._protocol.errors import parse_error_metadata_json
from capo_iot_managed_integrations._rule_engine._endpoint_rule_set import (
    EndpointParams,
    resolve,
)
from capo_iot_managed_integrations._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_iot_managed_integrations.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_iot_managed_integrations.errors.access_denied_exception.AccessDeniedException._from_json(
                data, message, response=response
            )
        case "ConflictException":
            raise capo_iot_managed_integrations.errors.conflict_exception.ConflictException._from_json(
                data, message, response=response
            )
        case "InternalServerException":
            raise capo_iot_managed_integrations.errors.internal_server_exception.InternalServerException._from_json(
                data, message, response=response
            )
        case "ServiceUnavailableException":
            raise capo_iot_managed_integrations.errors.service_unavailable_exception.ServiceUnavailableException._from_json(
                data, message, response=response
            )
        case "ThrottlingException":
            raise capo_iot_managed_integrations.errors.throttling_exception.ThrottlingException._from_json(
                data, message, response=response
            )
        case "ValidationException":
            raise capo_iot_managed_integrations.errors.validation_exception.ValidationException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_iot_managed_integrations.types.list_schema_versions_response.ListSchemaVersionsResponse:
    out: capo_iot_managed_integrations.types.list_schema_versions_response.ListSchemaVersionsResponse = capo_iot_managed_integrations.types.list_schema_versions_response._deserialize_json(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_iot_managed_integrations.types.list_schema_versions_response.ListSchemaVersionsResponse:
    out: capo_iot_managed_integrations.types.list_schema_versions_response.ListSchemaVersionsResponse = capo_iot_managed_integrations.types.list_schema_versions_response._deserialize_json(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_iot_managed_integrations._auth._signers.Signer | None:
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
            sigv4_config = (
                capo_iot_managed_integrations._auth._sigv4.build_sigv4_auth_scheme(
                    "iotmanagedintegrations", options.region, endpoint_scheme
                )
            )
            if sigv4_config is not None:
                return capo_iot_managed_integrations._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_iot_managed_integrations.types.list_schema_versions_request.ListSchemaVersionsRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            UseFIPS=options.use_fips, Endpoint=options.endpoint, Region=options.region
        )
    )  # noqa: F841
    import capo_iot_managed_integrations.types.schema_version_type
    import capo_iot_managed_integrations.types.schema_version_visibility

    url = endpoint.url.rstrip("/") + "/schema-versions/{Type}"
    url = url.replace(
        "{Type}",
        quote(
            capo_iot_managed_integrations.types.schema_version_type._serialize_json(
                input_["type"]
            ),
            safe="",
        ),
    )
    params: list[tuple[str, str]] = []
    if "max_results" in input_:
        params.append(("MaxResults", str(input_["max_results"])))
    if "next_token" in input_:
        params.append(("NextToken", input_["next_token"]))
    if "schema_id" in input_:
        params.append(("SchemaIdFilter", input_["schema_id"]))
    if "namespace" in input_:
        params.append(("NamespaceFilter", input_["namespace"]))
    if "visibility" in input_:
        params.append(
            (
                "VisibilityFilter",
                capo_iot_managed_integrations.types.schema_version_visibility._serialize_json(
                    input_["visibility"]
                ),
            )
        )
    if "semantic_version" in input_:
        params.append(("SemanticVersionFilter", input_["semantic_version"]))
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


def list_schema_versions(
    options: OperationOptions,
    input_: capo_iot_managed_integrations.types.list_schema_versions_request.ListSchemaVersionsRequest,
) -> tuple[
    capo_iot_managed_integrations.types.list_schema_versions_response.ListSchemaVersionsResponse,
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


async def async_list_schema_versions(
    options: AsyncOperationOptions,
    input_: capo_iot_managed_integrations.types.list_schema_versions_request.ListSchemaVersionsRequest,
) -> tuple[
    capo_iot_managed_integrations.types.list_schema_versions_response.ListSchemaVersionsResponse,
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
