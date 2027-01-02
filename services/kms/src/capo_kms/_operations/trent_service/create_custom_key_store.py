"""Generated from Smithy shape ``com.amazonaws.kms#CreateCustomKeyStore``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_kms._auth._signers
import capo_kms._auth._sigv4
import capo_kms._protocol.eventstream
import capo_kms.errors.cloud_hsm_cluster_in_use_exception
import capo_kms.errors.cloud_hsm_cluster_invalid_configuration_exception
import capo_kms.errors.cloud_hsm_cluster_not_active_exception
import capo_kms.errors.cloud_hsm_cluster_not_found_exception
import capo_kms.errors.custom_key_store_name_in_use_exception
import capo_kms.errors.incorrect_trust_anchor_exception
import capo_kms.errors.kms_internal_exception
import capo_kms.errors.limit_exceeded_exception
import capo_kms.errors.xks_proxy_incorrect_authentication_credential_exception
import capo_kms.errors.xks_proxy_invalid_configuration_exception
import capo_kms.errors.xks_proxy_invalid_response_exception
import capo_kms.errors.xks_proxy_uri_endpoint_in_use_exception
import capo_kms.errors.xks_proxy_uri_in_use_exception
import capo_kms.errors.xks_proxy_uri_unreachable_exception
import capo_kms.errors.xks_proxy_vpc_endpoint_service_in_use_exception
import capo_kms.errors.xks_proxy_vpc_endpoint_service_invalid_configuration_exception
import capo_kms.errors.xks_proxy_vpc_endpoint_service_not_found_exception
import capo_kms.types.create_custom_key_store_request
import capo_kms.types.create_custom_key_store_response
import capo_kms.types.custom_key_store_type
import capo_kms.types.xks_proxy_authentication_credential_type
import capo_kms.types.xks_proxy_connectivity_type
from capo_kms._protocol.errors import parse_error_metadata_json
from capo_kms._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_kms._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_kms.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "CloudHsmClusterInUseException":
            raise capo_kms.errors.cloud_hsm_cluster_in_use_exception.CloudHsmClusterInUseException._from_aws_json_1_1(
                data, message, response=response
            )
        case "CloudHsmClusterInvalidConfigurationException":
            raise capo_kms.errors.cloud_hsm_cluster_invalid_configuration_exception.CloudHsmClusterInvalidConfigurationException._from_aws_json_1_1(
                data, message, response=response
            )
        case "CloudHsmClusterNotActiveException":
            raise capo_kms.errors.cloud_hsm_cluster_not_active_exception.CloudHsmClusterNotActiveException._from_aws_json_1_1(
                data, message, response=response
            )
        case "CloudHsmClusterNotFoundException":
            raise capo_kms.errors.cloud_hsm_cluster_not_found_exception.CloudHsmClusterNotFoundException._from_aws_json_1_1(
                data, message, response=response
            )
        case "CustomKeyStoreNameInUseException":
            raise capo_kms.errors.custom_key_store_name_in_use_exception.CustomKeyStoreNameInUseException._from_aws_json_1_1(
                data, message, response=response
            )
        case "IncorrectTrustAnchorException":
            raise capo_kms.errors.incorrect_trust_anchor_exception.IncorrectTrustAnchorException._from_aws_json_1_1(
                data, message, response=response
            )
        case "KMSInternalException":
            raise capo_kms.errors.kms_internal_exception.KMSInternalException._from_aws_json_1_1(
                data, message, response=response
            )
        case "LimitExceededException":
            raise capo_kms.errors.limit_exceeded_exception.LimitExceededException._from_aws_json_1_1(
                data, message, response=response
            )
        case "XksProxyIncorrectAuthenticationCredentialException":
            raise capo_kms.errors.xks_proxy_incorrect_authentication_credential_exception.XksProxyIncorrectAuthenticationCredentialException._from_aws_json_1_1(
                data, message, response=response
            )
        case "XksProxyInvalidConfigurationException":
            raise capo_kms.errors.xks_proxy_invalid_configuration_exception.XksProxyInvalidConfigurationException._from_aws_json_1_1(
                data, message, response=response
            )
        case "XksProxyInvalidResponseException":
            raise capo_kms.errors.xks_proxy_invalid_response_exception.XksProxyInvalidResponseException._from_aws_json_1_1(
                data, message, response=response
            )
        case "XksProxyUriEndpointInUseException":
            raise capo_kms.errors.xks_proxy_uri_endpoint_in_use_exception.XksProxyUriEndpointInUseException._from_aws_json_1_1(
                data, message, response=response
            )
        case "XksProxyUriInUseException":
            raise capo_kms.errors.xks_proxy_uri_in_use_exception.XksProxyUriInUseException._from_aws_json_1_1(
                data, message, response=response
            )
        case "XksProxyUriUnreachableException":
            raise capo_kms.errors.xks_proxy_uri_unreachable_exception.XksProxyUriUnreachableException._from_aws_json_1_1(
                data, message, response=response
            )
        case "XksProxyVpcEndpointServiceInUseException":
            raise capo_kms.errors.xks_proxy_vpc_endpoint_service_in_use_exception.XksProxyVpcEndpointServiceInUseException._from_aws_json_1_1(
                data, message, response=response
            )
        case "XksProxyVpcEndpointServiceInvalidConfigurationException":
            raise capo_kms.errors.xks_proxy_vpc_endpoint_service_invalid_configuration_exception.XksProxyVpcEndpointServiceInvalidConfigurationException._from_aws_json_1_1(
                data, message, response=response
            )
        case "XksProxyVpcEndpointServiceNotFoundException":
            raise capo_kms.errors.xks_proxy_vpc_endpoint_service_not_found_exception.XksProxyVpcEndpointServiceNotFoundException._from_aws_json_1_1(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_kms.types.create_custom_key_store_response.CreateCustomKeyStoreResponse:
    out: capo_kms.types.create_custom_key_store_response.CreateCustomKeyStoreResponse = capo_kms.types.create_custom_key_store_response._deserialize_aws_json_1_1(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_kms.types.create_custom_key_store_response.CreateCustomKeyStoreResponse:
    out: capo_kms.types.create_custom_key_store_response.CreateCustomKeyStoreResponse = capo_kms.types.create_custom_key_store_response._deserialize_aws_json_1_1(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_kms._auth._signers.Signer | None:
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
            sigv4_config = capo_kms._auth._sigv4.build_sigv4_auth_scheme(
                "kms", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_kms._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_kms.types.create_custom_key_store_request.CreateCustomKeyStoreRequest,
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
    headers["X-Amz-Target"] = "TrentService.CreateCustomKeyStore"
    body: bytes | None = json.dumps(
        capo_kms.types.create_custom_key_store_request._serialize_aws_json_1_1(input_),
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


def create_custom_key_store(
    options: OperationOptions,
    input_: capo_kms.types.create_custom_key_store_request.CreateCustomKeyStoreRequest,
) -> tuple[
    capo_kms.types.create_custom_key_store_response.CreateCustomKeyStoreResponse,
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


async def async_create_custom_key_store(
    options: AsyncOperationOptions,
    input_: capo_kms.types.create_custom_key_store_request.CreateCustomKeyStoreRequest,
) -> tuple[
    capo_kms.types.create_custom_key_store_response.CreateCustomKeyStoreResponse,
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
