"""Generated from Smithy shape ``com.amazonaws.sagemaker#UpdateDomain``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_sagemaker._auth._signers
import capo_sagemaker._auth._sigv4
import capo_sagemaker._protocol.eventstream
import capo_sagemaker.errors.resource_in_use
import capo_sagemaker.errors.resource_limit_exceeded
import capo_sagemaker.errors.resource_not_found
import capo_sagemaker.types.app_network_access_type
import capo_sagemaker.types.app_security_group_management
import capo_sagemaker.types.default_space_settings
import capo_sagemaker.types.domain_settings_for_update
import capo_sagemaker.types.home_efs_file_system_creation
import capo_sagemaker.types.subnets
import capo_sagemaker.types.tag_propagation
import capo_sagemaker.types.update_domain_request
import capo_sagemaker.types.update_domain_response
import capo_sagemaker.types.user_settings
from capo_sagemaker._protocol.errors import parse_error_metadata_json
from capo_sagemaker._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_sagemaker._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_sagemaker.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "ResourceInUse":
            raise capo_sagemaker.errors.resource_in_use.ResourceInUse._from_aws_json_1_1(
                data, message, response=response
            )
        case "ResourceLimitExceeded":
            raise capo_sagemaker.errors.resource_limit_exceeded.ResourceLimitExceeded._from_aws_json_1_1(
                data, message, response=response
            )
        case "ResourceNotFound":
            raise capo_sagemaker.errors.resource_not_found.ResourceNotFound._from_aws_json_1_1(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_sagemaker.types.update_domain_response.UpdateDomainResponse:
    out: capo_sagemaker.types.update_domain_response.UpdateDomainResponse = (
        capo_sagemaker.types.update_domain_response._deserialize_aws_json_1_1(
            json.loads(response.read() or b"{}")
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_sagemaker.types.update_domain_response.UpdateDomainResponse:
    out: capo_sagemaker.types.update_domain_response.UpdateDomainResponse = (
        capo_sagemaker.types.update_domain_response._deserialize_aws_json_1_1(
            json.loads(await response.aread() or b"{}")
        )
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_sagemaker._auth._signers.Signer | None:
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
            sigv4_config = capo_sagemaker._auth._sigv4.build_sigv4_auth_scheme(
                "sagemaker", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_sagemaker._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_sagemaker.types.update_domain_request.UpdateDomainRequest,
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
    headers["X-Amz-Target"] = "SageMaker.UpdateDomain"
    body: bytes | None = json.dumps(
        capo_sagemaker.types.update_domain_request._serialize_aws_json_1_1(input_),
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


def update_domain(
    options: OperationOptions,
    input_: capo_sagemaker.types.update_domain_request.UpdateDomainRequest,
) -> tuple[
    capo_sagemaker.types.update_domain_response.UpdateDomainResponse, zapros.Response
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


async def async_update_domain(
    options: AsyncOperationOptions,
    input_: capo_sagemaker.types.update_domain_request.UpdateDomainRequest,
) -> tuple[
    capo_sagemaker.types.update_domain_response.UpdateDomainResponse, zapros.Response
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
