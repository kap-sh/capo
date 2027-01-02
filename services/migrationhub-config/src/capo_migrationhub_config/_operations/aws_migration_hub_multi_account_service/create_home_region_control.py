"""Generated from Smithy shape ``com.amazonaws.migrationhubconfig#CreateHomeRegionControl``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_migrationhub_config._auth._signers
import capo_migrationhub_config._auth._sigv4
import capo_migrationhub_config._protocol.eventstream
import capo_migrationhub_config.errors.access_denied_exception
import capo_migrationhub_config.errors.dry_run_operation
import capo_migrationhub_config.errors.internal_server_error
import capo_migrationhub_config.errors.invalid_input_exception
import capo_migrationhub_config.errors.service_unavailable_exception
import capo_migrationhub_config.errors.throttling_exception
import capo_migrationhub_config.types.create_home_region_control_request
import capo_migrationhub_config.types.create_home_region_control_result
import capo_migrationhub_config.types.home_region_control
import capo_migrationhub_config.types.target
from capo_migrationhub_config._protocol.errors import parse_error_metadata_json
from capo_migrationhub_config._rule_engine._endpoint_rule_set import (
    EndpointParams,
    resolve,
)
from capo_migrationhub_config._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_migrationhub_config.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_migrationhub_config.errors.access_denied_exception.AccessDeniedException._from_aws_json_1_1(
                data, message, response=response
            )
        case "DryRunOperation":
            raise capo_migrationhub_config.errors.dry_run_operation.DryRunOperation._from_aws_json_1_1(
                data, message, response=response
            )
        case "InternalServerError":
            raise capo_migrationhub_config.errors.internal_server_error.InternalServerError._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidInputException":
            raise capo_migrationhub_config.errors.invalid_input_exception.InvalidInputException._from_aws_json_1_1(
                data, message, response=response
            )
        case "ServiceUnavailableException":
            raise capo_migrationhub_config.errors.service_unavailable_exception.ServiceUnavailableException._from_aws_json_1_1(
                data, message, response=response
            )
        case "ThrottlingException":
            raise capo_migrationhub_config.errors.throttling_exception.ThrottlingException._from_aws_json_1_1(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_migrationhub_config.types.create_home_region_control_result.CreateHomeRegionControlResult:
    out: capo_migrationhub_config.types.create_home_region_control_result.CreateHomeRegionControlResult = capo_migrationhub_config.types.create_home_region_control_result._deserialize_aws_json_1_1(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_migrationhub_config.types.create_home_region_control_result.CreateHomeRegionControlResult:
    out: capo_migrationhub_config.types.create_home_region_control_result.CreateHomeRegionControlResult = capo_migrationhub_config.types.create_home_region_control_result._deserialize_aws_json_1_1(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_migrationhub_config._auth._signers.Signer | None:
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
                capo_migrationhub_config._auth._sigv4.build_sigv4_auth_scheme(
                    "mgh", options.region, endpoint_scheme
                )
            )
            if sigv4_config is not None:
                return capo_migrationhub_config._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_migrationhub_config.types.create_home_region_control_request.CreateHomeRegionControlRequest,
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
        "AWSMigrationHubMultiAccountService.CreateHomeRegionControl"
    )
    body: bytes | None = json.dumps(
        capo_migrationhub_config.types.create_home_region_control_request._serialize_aws_json_1_1(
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


def create_home_region_control(
    options: OperationOptions,
    input_: capo_migrationhub_config.types.create_home_region_control_request.CreateHomeRegionControlRequest,
) -> tuple[
    capo_migrationhub_config.types.create_home_region_control_result.CreateHomeRegionControlResult,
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


async def async_create_home_region_control(
    options: AsyncOperationOptions,
    input_: capo_migrationhub_config.types.create_home_region_control_request.CreateHomeRegionControlRequest,
) -> tuple[
    capo_migrationhub_config.types.create_home_region_control_result.CreateHomeRegionControlResult,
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
