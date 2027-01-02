"""Generated from Smithy shape ``com.amazonaws.eks#CreateCluster``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_eks._auth._signers
import capo_eks._auth._sigv4
import capo_eks._protocol.eventstream
import capo_eks.errors.client_exception
import capo_eks.errors.invalid_parameter_exception
import capo_eks.errors.resource_in_use_exception
import capo_eks.errors.resource_limit_exceeded_exception
import capo_eks.errors.server_exception
import capo_eks.errors.service_unavailable_exception
import capo_eks.errors.unsupported_availability_zone_exception
import capo_eks.types.cluster
import capo_eks.types.compute_config_request
import capo_eks.types.control_plane_scaling_config
import capo_eks.types.create_access_config_request
import capo_eks.types.create_cluster_request
import capo_eks.types.create_cluster_response
import capo_eks.types.encryption_config_list
import capo_eks.types.kube_api_server_config_request
import capo_eks.types.kube_controller_manager_config_request
import capo_eks.types.kube_scheduler_config_request
import capo_eks.types.kubernetes_network_config_request
import capo_eks.types.logging
import capo_eks.types.outpost_config_request
import capo_eks.types.remote_network_config_request
import capo_eks.types.storage_config_request
import capo_eks.types.tag_map
import capo_eks.types.upgrade_policy_request
import capo_eks.types.vpc_config_request
import capo_eks.types.zonal_shift_config_request
from capo_eks._protocol.errors import parse_error_metadata_json
from capo_eks._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_eks._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_eks.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "ClientException":
            raise capo_eks.errors.client_exception.ClientException._from_json(
                data, message, response=response
            )
        case "InvalidParameterException":
            raise capo_eks.errors.invalid_parameter_exception.InvalidParameterException._from_json(
                data, message, response=response
            )
        case "ResourceInUseException":
            raise capo_eks.errors.resource_in_use_exception.ResourceInUseException._from_json(
                data, message, response=response
            )
        case "ResourceLimitExceededException":
            raise capo_eks.errors.resource_limit_exceeded_exception.ResourceLimitExceededException._from_json(
                data, message, response=response
            )
        case "ServerException":
            raise capo_eks.errors.server_exception.ServerException._from_json(
                data, message, response=response
            )
        case "ServiceUnavailableException":
            raise capo_eks.errors.service_unavailable_exception.ServiceUnavailableException._from_json(
                data, message, response=response
            )
        case "UnsupportedAvailabilityZoneException":
            raise capo_eks.errors.unsupported_availability_zone_exception.UnsupportedAvailabilityZoneException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_eks.types.create_cluster_response.CreateClusterResponse:
    out: capo_eks.types.create_cluster_response.CreateClusterResponse = (
        capo_eks.types.create_cluster_response._deserialize_json(
            json.loads(response.read() or b"{}")
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_eks.types.create_cluster_response.CreateClusterResponse:
    out: capo_eks.types.create_cluster_response.CreateClusterResponse = (
        capo_eks.types.create_cluster_response._deserialize_json(
            json.loads(await response.aread() or b"{}")
        )
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_eks._auth._signers.Signer | None:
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
            sigv4_config = capo_eks._auth._sigv4.build_sigv4_auth_scheme(
                "eks", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_eks._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_eks.types.create_cluster_request.CreateClusterRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/clusters"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    body: bytes | None = json.dumps(
        capo_eks.types.create_cluster_request._serialize_json(input_), allow_nan=False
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


def create_cluster(
    options: OperationOptions,
    input_: capo_eks.types.create_cluster_request.CreateClusterRequest,
) -> tuple[
    capo_eks.types.create_cluster_response.CreateClusterResponse, zapros.Response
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


async def async_create_cluster(
    options: AsyncOperationOptions,
    input_: capo_eks.types.create_cluster_request.CreateClusterRequest,
) -> tuple[
    capo_eks.types.create_cluster_response.CreateClusterResponse, zapros.Response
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
