"""Generated from Smithy shape ``com.amazonaws.imagebuilder#CreateInfrastructureConfiguration``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_imagebuilder._auth._signers
import capo_imagebuilder._auth._sigv4
import capo_imagebuilder._protocol.eventstream
import capo_imagebuilder.errors.call_rate_limit_exceeded_exception
import capo_imagebuilder.errors.client_exception
import capo_imagebuilder.errors.dry_run_operation_exception
import capo_imagebuilder.errors.forbidden_exception
import capo_imagebuilder.errors.idempotent_parameter_mismatch_exception
import capo_imagebuilder.errors.invalid_request_exception
import capo_imagebuilder.errors.resource_already_exists_exception
import capo_imagebuilder.errors.resource_in_use_exception
import capo_imagebuilder.errors.service_exception
import capo_imagebuilder.errors.service_quota_exceeded_exception
import capo_imagebuilder.errors.service_unavailable_exception
import capo_imagebuilder.types.create_infrastructure_configuration_request
import capo_imagebuilder.types.create_infrastructure_configuration_response
import capo_imagebuilder.types.instance_metadata_options
import capo_imagebuilder.types.instance_type_list
import capo_imagebuilder.types.logging
import capo_imagebuilder.types.parent_instance_configuration
import capo_imagebuilder.types.placement
import capo_imagebuilder.types.resource_tag_map
import capo_imagebuilder.types.security_group_ids
import capo_imagebuilder.types.tag_map
from capo_imagebuilder._protocol.errors import parse_error_metadata_json
from capo_imagebuilder._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_imagebuilder._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_imagebuilder.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "CallRateLimitExceededException":
            raise capo_imagebuilder.errors.call_rate_limit_exceeded_exception.CallRateLimitExceededException._from_json(
                data, message, response=response
            )
        case "ClientException":
            raise capo_imagebuilder.errors.client_exception.ClientException._from_json(
                data, message, response=response
            )
        case "DryRunOperationException":
            raise capo_imagebuilder.errors.dry_run_operation_exception.DryRunOperationException._from_json(
                data, message, response=response
            )
        case "ForbiddenException":
            raise capo_imagebuilder.errors.forbidden_exception.ForbiddenException._from_json(
                data, message, response=response
            )
        case "IdempotentParameterMismatchException":
            raise capo_imagebuilder.errors.idempotent_parameter_mismatch_exception.IdempotentParameterMismatchException._from_json(
                data, message, response=response
            )
        case "InvalidRequestException":
            raise capo_imagebuilder.errors.invalid_request_exception.InvalidRequestException._from_json(
                data, message, response=response
            )
        case "ResourceAlreadyExistsException":
            raise capo_imagebuilder.errors.resource_already_exists_exception.ResourceAlreadyExistsException._from_json(
                data, message, response=response
            )
        case "ResourceInUseException":
            raise capo_imagebuilder.errors.resource_in_use_exception.ResourceInUseException._from_json(
                data, message, response=response
            )
        case "ServiceException":
            raise capo_imagebuilder.errors.service_exception.ServiceException._from_json(
                data, message, response=response
            )
        case "ServiceQuotaExceededException":
            raise capo_imagebuilder.errors.service_quota_exceeded_exception.ServiceQuotaExceededException._from_json(
                data, message, response=response
            )
        case "ServiceUnavailableException":
            raise capo_imagebuilder.errors.service_unavailable_exception.ServiceUnavailableException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_imagebuilder.types.create_infrastructure_configuration_response.CreateInfrastructureConfigurationResponse:
    out: capo_imagebuilder.types.create_infrastructure_configuration_response.CreateInfrastructureConfigurationResponse = capo_imagebuilder.types.create_infrastructure_configuration_response._deserialize_json(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_imagebuilder.types.create_infrastructure_configuration_response.CreateInfrastructureConfigurationResponse:
    out: capo_imagebuilder.types.create_infrastructure_configuration_response.CreateInfrastructureConfigurationResponse = capo_imagebuilder.types.create_infrastructure_configuration_response._deserialize_json(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_imagebuilder._auth._signers.Signer | None:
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
            sigv4_config = capo_imagebuilder._auth._sigv4.build_sigv4_auth_scheme(
                "imagebuilder", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_imagebuilder._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_imagebuilder.types.create_infrastructure_configuration_request.CreateInfrastructureConfigurationRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/CreateInfrastructureConfiguration"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    body: bytes | None = json.dumps(
        capo_imagebuilder.types.create_infrastructure_configuration_request._serialize_json(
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
        normalized_url, "PUT", headers=headers, body=body, context={"signer": signer}
    )


def create_infrastructure_configuration(
    options: OperationOptions,
    input_: capo_imagebuilder.types.create_infrastructure_configuration_request.CreateInfrastructureConfigurationRequest,
) -> tuple[
    capo_imagebuilder.types.create_infrastructure_configuration_response.CreateInfrastructureConfigurationResponse,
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


async def async_create_infrastructure_configuration(
    options: AsyncOperationOptions,
    input_: capo_imagebuilder.types.create_infrastructure_configuration_request.CreateInfrastructureConfigurationRequest,
) -> tuple[
    capo_imagebuilder.types.create_infrastructure_configuration_response.CreateInfrastructureConfigurationResponse,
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
