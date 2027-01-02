"""Generated from Smithy shape ``com.amazonaws.emrcontainers#ListVirtualClusters``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_emr_containers._auth._signers
import capo_emr_containers._auth._sigv4
import capo_emr_containers._protocol.eventstream
import capo_emr_containers.errors.internal_server_exception
import capo_emr_containers.errors.validation_exception
import capo_emr_containers.types.container_provider_type
import capo_emr_containers.types.date
import capo_emr_containers.types.list_virtual_clusters_request
import capo_emr_containers.types.list_virtual_clusters_response
import capo_emr_containers.types.virtual_cluster_states
import capo_emr_containers.types.virtual_clusters
from capo_emr_containers._protocol.errors import parse_error_metadata_json
from capo_emr_containers._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_emr_containers._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_emr_containers.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "InternalServerException":
            raise capo_emr_containers.errors.internal_server_exception.InternalServerException._from_json(
                data, message, response=response
            )
        case "ValidationException":
            raise capo_emr_containers.errors.validation_exception.ValidationException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> (
    capo_emr_containers.types.list_virtual_clusters_response.ListVirtualClustersResponse
):
    out: capo_emr_containers.types.list_virtual_clusters_response.ListVirtualClustersResponse = capo_emr_containers.types.list_virtual_clusters_response._deserialize_json(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> (
    capo_emr_containers.types.list_virtual_clusters_response.ListVirtualClustersResponse
):
    out: capo_emr_containers.types.list_virtual_clusters_response.ListVirtualClustersResponse = capo_emr_containers.types.list_virtual_clusters_response._deserialize_json(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_emr_containers._auth._signers.Signer | None:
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
            sigv4_config = capo_emr_containers._auth._sigv4.build_sigv4_auth_scheme(
                "emr-containers", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_emr_containers._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_emr_containers.types.list_virtual_clusters_request.ListVirtualClustersRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    import capo_emr_containers._protocol.serialize
    import capo_emr_containers.types.container_provider_type
    import capo_emr_containers.types.virtual_cluster_state

    url = endpoint.url.rstrip("/") + "/virtualclusters"
    params: list[tuple[str, str]] = []
    if "container_provider_id" in input_:
        params.append(("containerProviderId", input_["container_provider_id"]))
    if "container_provider_type" in input_:
        params.append(
            (
                "containerProviderType",
                capo_emr_containers.types.container_provider_type._serialize_json(
                    input_["container_provider_type"]
                ),
            )
        )
    if "created_after" in input_:
        params.append(
            (
                "createdAfter",
                capo_emr_containers._protocol.serialize.fmt_date_time(
                    input_["created_after"]
                ),
            )
        )
    if "created_before" in input_:
        params.append(
            (
                "createdBefore",
                capo_emr_containers._protocol.serialize.fmt_date_time(
                    input_["created_before"]
                ),
            )
        )
    if "states" in input_:
        for item in input_["states"]:
            params.append(
                (
                    "states",
                    capo_emr_containers.types.virtual_cluster_state._serialize_json(
                        item
                    ),
                )
            )
    if "max_results" in input_:
        params.append(("maxResults", str(input_["max_results"])))
    if "next_token" in input_:
        params.append(("nextToken", input_["next_token"]))
    if "eks_access_entry_integrated" in input_:
        params.append(
            (
                "eksAccessEntryIntegrated",
                "true" if input_["eks_access_entry_integrated"] else "false",
            )
        )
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


def list_virtual_clusters(
    options: OperationOptions,
    input_: capo_emr_containers.types.list_virtual_clusters_request.ListVirtualClustersRequest,
) -> tuple[
    capo_emr_containers.types.list_virtual_clusters_response.ListVirtualClustersResponse,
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


async def async_list_virtual_clusters(
    options: AsyncOperationOptions,
    input_: capo_emr_containers.types.list_virtual_clusters_request.ListVirtualClustersRequest,
) -> tuple[
    capo_emr_containers.types.list_virtual_clusters_response.ListVirtualClustersResponse,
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
