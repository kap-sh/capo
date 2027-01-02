"""Generated from Smithy shape ``com.amazonaws.codestarconnections#DeleteRepositoryLink``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_codestar_connections._auth._signers
import capo_codestar_connections._auth._sigv4
import capo_codestar_connections._protocol.eventstream
import capo_codestar_connections.errors.access_denied_exception
import capo_codestar_connections.errors.concurrent_modification_exception
import capo_codestar_connections.errors.internal_server_exception
import capo_codestar_connections.errors.invalid_input_exception
import capo_codestar_connections.errors.resource_not_found_exception
import capo_codestar_connections.errors.sync_configuration_still_exists_exception
import capo_codestar_connections.errors.throttling_exception
import capo_codestar_connections.errors.unsupported_provider_type_exception
import capo_codestar_connections.types.delete_repository_link_input
import capo_codestar_connections.types.delete_repository_link_output
from capo_codestar_connections._protocol.errors import parse_error_metadata_json
from capo_codestar_connections._rule_engine._endpoint_rule_set import (
    EndpointParams,
    resolve,
)
from capo_codestar_connections._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_codestar_connections.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_codestar_connections.errors.access_denied_exception.AccessDeniedException._from_aws_json_1_0(
                data, message, response=response
            )
        case "ConcurrentModificationException":
            raise capo_codestar_connections.errors.concurrent_modification_exception.ConcurrentModificationException._from_aws_json_1_0(
                data, message, response=response
            )
        case "InternalServerException":
            raise capo_codestar_connections.errors.internal_server_exception.InternalServerException._from_aws_json_1_0(
                data, message, response=response
            )
        case "InvalidInputException":
            raise capo_codestar_connections.errors.invalid_input_exception.InvalidInputException._from_aws_json_1_0(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_codestar_connections.errors.resource_not_found_exception.ResourceNotFoundException._from_aws_json_1_0(
                data, message, response=response
            )
        case "SyncConfigurationStillExistsException":
            raise capo_codestar_connections.errors.sync_configuration_still_exists_exception.SyncConfigurationStillExistsException._from_aws_json_1_0(
                data, message, response=response
            )
        case "ThrottlingException":
            raise capo_codestar_connections.errors.throttling_exception.ThrottlingException._from_aws_json_1_0(
                data, message, response=response
            )
        case "UnsupportedProviderTypeException":
            raise capo_codestar_connections.errors.unsupported_provider_type_exception.UnsupportedProviderTypeException._from_aws_json_1_0(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_codestar_connections.types.delete_repository_link_output.DeleteRepositoryLinkOutput:
    out: capo_codestar_connections.types.delete_repository_link_output.DeleteRepositoryLinkOutput = {}  # type: ignore[typeddict-item]
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_codestar_connections.types.delete_repository_link_output.DeleteRepositoryLinkOutput:
    out: capo_codestar_connections.types.delete_repository_link_output.DeleteRepositoryLinkOutput = {}  # type: ignore[typeddict-item]
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_codestar_connections._auth._signers.Signer | None:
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
                capo_codestar_connections._auth._sigv4.build_sigv4_auth_scheme(
                    "codestar-connections", options.region, endpoint_scheme
                )
            )
            if sigv4_config is not None:
                return capo_codestar_connections._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_codestar_connections.types.delete_repository_link_input.DeleteRepositoryLinkInput,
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
    headers["X-Amz-Target"] = "CodeStar_connections_20191201.DeleteRepositoryLink"
    body: bytes | None = json.dumps(
        capo_codestar_connections.types.delete_repository_link_input._serialize_aws_json_1_0(
            input_
        ),
        allow_nan=False,
    ).encode()
    headers["content-type"] = "application/x-amz-json-1.0"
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


def delete_repository_link(
    options: OperationOptions,
    input_: capo_codestar_connections.types.delete_repository_link_input.DeleteRepositoryLinkInput,
) -> tuple[
    capo_codestar_connections.types.delete_repository_link_output.DeleteRepositoryLinkOutput,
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


async def async_delete_repository_link(
    options: AsyncOperationOptions,
    input_: capo_codestar_connections.types.delete_repository_link_input.DeleteRepositoryLinkInput,
) -> tuple[
    capo_codestar_connections.types.delete_repository_link_output.DeleteRepositoryLinkOutput,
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
