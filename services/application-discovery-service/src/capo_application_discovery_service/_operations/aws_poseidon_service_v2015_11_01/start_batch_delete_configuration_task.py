"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#StartBatchDeleteConfigurationTask``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_application_discovery_service._auth._signers
import capo_application_discovery_service._auth._sigv4
import capo_application_discovery_service._protocol.eventstream
import capo_application_discovery_service.errors.authorization_error_exception
import capo_application_discovery_service.errors.home_region_not_set_exception
import capo_application_discovery_service.errors.invalid_parameter_exception
import capo_application_discovery_service.errors.invalid_parameter_value_exception
import capo_application_discovery_service.errors.limit_exceeded_exception
import capo_application_discovery_service.errors.operation_not_permitted_exception
import capo_application_discovery_service.errors.server_internal_error_exception
import capo_application_discovery_service.types.configuration_id_list
import capo_application_discovery_service.types.deletion_configuration_item_type
import capo_application_discovery_service.types.start_batch_delete_configuration_task_request
import capo_application_discovery_service.types.start_batch_delete_configuration_task_response
from capo_application_discovery_service._protocol.errors import (
    parse_error_metadata_json,
)
from capo_application_discovery_service._rule_engine._endpoint_rule_set import (
    EndpointParams,
    resolve,
)
from capo_application_discovery_service._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_application_discovery_service.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AuthorizationErrorException":
            raise capo_application_discovery_service.errors.authorization_error_exception.AuthorizationErrorException._from_aws_json_1_1(
                data, message, response=response
            )
        case "HomeRegionNotSetException":
            raise capo_application_discovery_service.errors.home_region_not_set_exception.HomeRegionNotSetException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidParameterException":
            raise capo_application_discovery_service.errors.invalid_parameter_exception.InvalidParameterException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidParameterValueException":
            raise capo_application_discovery_service.errors.invalid_parameter_value_exception.InvalidParameterValueException._from_aws_json_1_1(
                data, message, response=response
            )
        case "LimitExceededException":
            raise capo_application_discovery_service.errors.limit_exceeded_exception.LimitExceededException._from_aws_json_1_1(
                data, message, response=response
            )
        case "OperationNotPermittedException":
            raise capo_application_discovery_service.errors.operation_not_permitted_exception.OperationNotPermittedException._from_aws_json_1_1(
                data, message, response=response
            )
        case "ServerInternalErrorException":
            raise capo_application_discovery_service.errors.server_internal_error_exception.ServerInternalErrorException._from_aws_json_1_1(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_application_discovery_service.types.start_batch_delete_configuration_task_response.StartBatchDeleteConfigurationTaskResponse:
    out: capo_application_discovery_service.types.start_batch_delete_configuration_task_response.StartBatchDeleteConfigurationTaskResponse = capo_application_discovery_service.types.start_batch_delete_configuration_task_response._deserialize_aws_json_1_1(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_application_discovery_service.types.start_batch_delete_configuration_task_response.StartBatchDeleteConfigurationTaskResponse:
    out: capo_application_discovery_service.types.start_batch_delete_configuration_task_response.StartBatchDeleteConfigurationTaskResponse = capo_application_discovery_service.types.start_batch_delete_configuration_task_response._deserialize_aws_json_1_1(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_application_discovery_service._auth._signers.Signer | None:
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
                capo_application_discovery_service._auth._sigv4.build_sigv4_auth_scheme(
                    "discovery", options.region, endpoint_scheme
                )
            )
            if sigv4_config is not None:
                return capo_application_discovery_service._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_application_discovery_service.types.start_batch_delete_configuration_task_request.StartBatchDeleteConfigurationTaskRequest,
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
        "AWSPoseidonService_V2015_11_01.StartBatchDeleteConfigurationTask"
    )
    body: bytes | None = json.dumps(
        capo_application_discovery_service.types.start_batch_delete_configuration_task_request._serialize_aws_json_1_1(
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


def start_batch_delete_configuration_task(
    options: OperationOptions,
    input_: capo_application_discovery_service.types.start_batch_delete_configuration_task_request.StartBatchDeleteConfigurationTaskRequest,
) -> tuple[
    capo_application_discovery_service.types.start_batch_delete_configuration_task_response.StartBatchDeleteConfigurationTaskResponse,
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


async def async_start_batch_delete_configuration_task(
    options: AsyncOperationOptions,
    input_: capo_application_discovery_service.types.start_batch_delete_configuration_task_request.StartBatchDeleteConfigurationTaskRequest,
) -> tuple[
    capo_application_discovery_service.types.start_batch_delete_configuration_task_response.StartBatchDeleteConfigurationTaskResponse,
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
