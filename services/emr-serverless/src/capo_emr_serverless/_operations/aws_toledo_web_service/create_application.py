"""Generated from Smithy shape ``com.amazonaws.emrserverless#CreateApplication``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_emr_serverless._auth._signers
import capo_emr_serverless._auth._sigv4
import capo_emr_serverless._protocol.eventstream
import capo_emr_serverless.errors.conflict_exception
import capo_emr_serverless.errors.internal_server_exception
import capo_emr_serverless.errors.resource_not_found_exception
import capo_emr_serverless.errors.validation_exception
import capo_emr_serverless.types.auto_start_config
import capo_emr_serverless.types.auto_stop_config
import capo_emr_serverless.types.configuration_list
import capo_emr_serverless.types.create_application_request
import capo_emr_serverless.types.create_application_response
import capo_emr_serverless.types.disk_encryption_configuration
import capo_emr_serverless.types.identity_center_configuration_input
import capo_emr_serverless.types.image_configuration_input
import capo_emr_serverless.types.initial_capacity_config_map
import capo_emr_serverless.types.interactive_configuration
import capo_emr_serverless.types.job_level_cost_allocation_configuration
import capo_emr_serverless.types.maximum_allowed_resources
import capo_emr_serverless.types.monitoring_configuration
import capo_emr_serverless.types.network_configuration
import capo_emr_serverless.types.scheduler_configuration
import capo_emr_serverless.types.tag_map
import capo_emr_serverless.types.worker_type_specification_input_map
from capo_emr_serverless._protocol.errors import parse_error_metadata_json
from capo_emr_serverless._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_emr_serverless._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_emr_serverless.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "ConflictException":
            raise capo_emr_serverless.errors.conflict_exception.ConflictException._from_json(
                data, message, response=response
            )
        case "InternalServerException":
            raise capo_emr_serverless.errors.internal_server_exception.InternalServerException._from_json(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_emr_serverless.errors.resource_not_found_exception.ResourceNotFoundException._from_json(
                data, message, response=response
            )
        case "ValidationException":
            raise capo_emr_serverless.errors.validation_exception.ValidationException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_emr_serverless.types.create_application_response.CreateApplicationResponse:
    out: capo_emr_serverless.types.create_application_response.CreateApplicationResponse = capo_emr_serverless.types.create_application_response._deserialize_json(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_emr_serverless.types.create_application_response.CreateApplicationResponse:
    out: capo_emr_serverless.types.create_application_response.CreateApplicationResponse = capo_emr_serverless.types.create_application_response._deserialize_json(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_emr_serverless._auth._signers.Signer | None:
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
            sigv4_config = capo_emr_serverless._auth._sigv4.build_sigv4_auth_scheme(
                "emr-serverless", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_emr_serverless._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_emr_serverless.types.create_application_request.CreateApplicationRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/applications"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    body: bytes | None = json.dumps(
        capo_emr_serverless.types.create_application_request._serialize_json(input_),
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


def create_application(
    options: OperationOptions,
    input_: capo_emr_serverless.types.create_application_request.CreateApplicationRequest,
) -> tuple[
    capo_emr_serverless.types.create_application_response.CreateApplicationResponse,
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


async def async_create_application(
    options: AsyncOperationOptions,
    input_: capo_emr_serverless.types.create_application_request.CreateApplicationRequest,
) -> tuple[
    capo_emr_serverless.types.create_application_response.CreateApplicationResponse,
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
