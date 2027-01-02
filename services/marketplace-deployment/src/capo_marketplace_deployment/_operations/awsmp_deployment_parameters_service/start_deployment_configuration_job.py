"""Generated from Smithy shape ``com.amazonaws.marketplacedeployment#StartDeploymentConfigurationJob``."""

from __future__ import annotations

import json
from typing import Any
from urllib.parse import quote

import zapros
from typing_extensions import Never

import capo_marketplace_deployment._auth._signers
import capo_marketplace_deployment._auth._sigv4
import capo_marketplace_deployment._protocol.eventstream
import capo_marketplace_deployment.errors.access_denied_exception
import capo_marketplace_deployment.errors.conflict_exception
import capo_marketplace_deployment.errors.internal_server_exception
import capo_marketplace_deployment.errors.resource_not_found_exception
import capo_marketplace_deployment.errors.throttling_exception
import capo_marketplace_deployment.errors.validation_exception
import capo_marketplace_deployment.types.delivery_option_type
import capo_marketplace_deployment.types.deployment_configuration_detail
import capo_marketplace_deployment.types.deployment_configuration_job_status
import capo_marketplace_deployment.types.start_deployment_configuration_job_request
import capo_marketplace_deployment.types.start_deployment_configuration_job_response
import capo_marketplace_deployment.types.tags_map
from capo_marketplace_deployment._protocol.errors import parse_error_metadata_json
from capo_marketplace_deployment._rule_engine._endpoint_rule_set import (
    EndpointParams,
    resolve,
)
from capo_marketplace_deployment._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_marketplace_deployment.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_marketplace_deployment.errors.access_denied_exception.AccessDeniedException._from_json(
                data, message, response=response
            )
        case "ConflictException":
            raise capo_marketplace_deployment.errors.conflict_exception.ConflictException._from_json(
                data, message, response=response
            )
        case "InternalServerException":
            raise capo_marketplace_deployment.errors.internal_server_exception.InternalServerException._from_json(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_marketplace_deployment.errors.resource_not_found_exception.ResourceNotFoundException._from_json(
                data, message, response=response
            )
        case "ThrottlingException":
            raise capo_marketplace_deployment.errors.throttling_exception.ThrottlingException._from_json(
                data, message, response=response
            )
        case "ValidationException":
            raise capo_marketplace_deployment.errors.validation_exception.ValidationException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_marketplace_deployment.types.start_deployment_configuration_job_response.StartDeploymentConfigurationJobResponse:
    out: capo_marketplace_deployment.types.start_deployment_configuration_job_response.StartDeploymentConfigurationJobResponse = capo_marketplace_deployment.types.start_deployment_configuration_job_response._deserialize_json(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_marketplace_deployment.types.start_deployment_configuration_job_response.StartDeploymentConfigurationJobResponse:
    out: capo_marketplace_deployment.types.start_deployment_configuration_job_response.StartDeploymentConfigurationJobResponse = capo_marketplace_deployment.types.start_deployment_configuration_job_response._deserialize_json(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_marketplace_deployment._auth._signers.Signer | None:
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
                capo_marketplace_deployment._auth._sigv4.build_sigv4_auth_scheme(
                    "aws-marketplace", options.region, endpoint_scheme
                )
            )
            if sigv4_config is not None:
                return capo_marketplace_deployment._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_marketplace_deployment.types.start_deployment_configuration_job_request.StartDeploymentConfigurationJobRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    import capo_marketplace_deployment.types.delivery_option_type

    url = (
        endpoint.url.rstrip("/")
        + "/catalogs/{catalog}/products/{productId}/delivery-options/{deliveryOptionType}/deployment-configuration/jobs"
    )
    url = url.replace("{catalog}", quote(input_["catalog"], safe=""))
    url = url.replace("{productId}", quote(input_["product_id"], safe=""))
    url = url.replace(
        "{deliveryOptionType}",
        quote(
            capo_marketplace_deployment.types.delivery_option_type._serialize_json(
                input_["delivery_option_type"]
            ),
            safe="",
        ),
    )
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    body: bytes | None = json.dumps(
        capo_marketplace_deployment.types.start_deployment_configuration_job_request._serialize_json(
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


def start_deployment_configuration_job(
    options: OperationOptions,
    input_: capo_marketplace_deployment.types.start_deployment_configuration_job_request.StartDeploymentConfigurationJobRequest,
) -> tuple[
    capo_marketplace_deployment.types.start_deployment_configuration_job_response.StartDeploymentConfigurationJobResponse,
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


async def async_start_deployment_configuration_job(
    options: AsyncOperationOptions,
    input_: capo_marketplace_deployment.types.start_deployment_configuration_job_request.StartDeploymentConfigurationJobRequest,
) -> tuple[
    capo_marketplace_deployment.types.start_deployment_configuration_job_response.StartDeploymentConfigurationJobResponse,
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
