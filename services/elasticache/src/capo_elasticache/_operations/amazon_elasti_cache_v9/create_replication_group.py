"""Generated from Smithy shape ``com.amazonaws.elasticache#CreateReplicationGroup``."""

from __future__ import annotations

from typing import Any
from urllib.parse import urlencode

import zapros
from typing_extensions import Never

import capo_elasticache._auth._signers
import capo_elasticache._auth._sigv4
import capo_elasticache._protocol.eventstream
import capo_elasticache.errors.cache_cluster_not_found_fault
import capo_elasticache.errors.cache_parameter_group_not_found_fault
import capo_elasticache.errors.cache_security_group_not_found_fault
import capo_elasticache.errors.cache_subnet_group_not_found_fault
import capo_elasticache.errors.cluster_quota_for_customer_exceeded_fault
import capo_elasticache.errors.global_replication_group_not_found_fault
import capo_elasticache.errors.insufficient_cache_cluster_capacity_fault
import capo_elasticache.errors.invalid_cache_cluster_state_fault
import capo_elasticache.errors.invalid_global_replication_group_state_fault
import capo_elasticache.errors.invalid_parameter_combination_exception
import capo_elasticache.errors.invalid_parameter_value_exception
import capo_elasticache.errors.invalid_user_group_state_fault
import capo_elasticache.errors.invalid_vpc_network_state_fault
import capo_elasticache.errors.node_groups_per_replication_group_quota_exceeded_fault
import capo_elasticache.errors.node_quota_for_cluster_exceeded_fault
import capo_elasticache.errors.node_quota_for_customer_exceeded_fault
import capo_elasticache.errors.replication_group_already_exists_fault
import capo_elasticache.errors.tag_quota_per_resource_exceeded
import capo_elasticache.errors.user_group_not_found_fault
import capo_elasticache.types.availability_zones_list
import capo_elasticache.types.cache_security_group_name_list
import capo_elasticache.types.cluster_mode
import capo_elasticache.types.create_replication_group_message
import capo_elasticache.types.create_replication_group_result
import capo_elasticache.types.durability
import capo_elasticache.types.ip_discovery
import capo_elasticache.types.log_delivery_configuration_request_list
import capo_elasticache.types.network_type
import capo_elasticache.types.node_group_configuration_list
import capo_elasticache.types.replication_group
import capo_elasticache.types.security_group_ids_list
import capo_elasticache.types.snapshot_arns_list
import capo_elasticache.types.tag_list
import capo_elasticache.types.transit_encryption_mode
import capo_elasticache.types.user_group_id_list_input
from capo_elasticache._protocol.errors import find_error_element, parse_error_metadata
from capo_elasticache._protocol.xml import fromstring
from capo_elasticache._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_elasticache._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_elasticache.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    root = fromstring(response.read())
    code, message = parse_error_metadata(root)
    error_el = find_error_element(root)
    match code:
        case "CacheClusterNotFound":
            raise capo_elasticache.errors.cache_cluster_not_found_fault.CacheClusterNotFoundFault.from_query(
                error_el, message, response=response
            )
        case "CacheParameterGroupNotFound":
            raise capo_elasticache.errors.cache_parameter_group_not_found_fault.CacheParameterGroupNotFoundFault.from_query(
                error_el, message, response=response
            )
        case "CacheSecurityGroupNotFound":
            raise capo_elasticache.errors.cache_security_group_not_found_fault.CacheSecurityGroupNotFoundFault.from_query(
                error_el, message, response=response
            )
        case "CacheSubnetGroupNotFoundFault":
            raise capo_elasticache.errors.cache_subnet_group_not_found_fault.CacheSubnetGroupNotFoundFault.from_query(
                error_el, message, response=response
            )
        case "ClusterQuotaForCustomerExceeded":
            raise capo_elasticache.errors.cluster_quota_for_customer_exceeded_fault.ClusterQuotaForCustomerExceededFault.from_query(
                error_el, message, response=response
            )
        case "GlobalReplicationGroupNotFoundFault":
            raise capo_elasticache.errors.global_replication_group_not_found_fault.GlobalReplicationGroupNotFoundFault.from_query(
                error_el, message, response=response
            )
        case "InsufficientCacheClusterCapacity":
            raise capo_elasticache.errors.insufficient_cache_cluster_capacity_fault.InsufficientCacheClusterCapacityFault.from_query(
                error_el, message, response=response
            )
        case "InvalidCacheClusterState":
            raise capo_elasticache.errors.invalid_cache_cluster_state_fault.InvalidCacheClusterStateFault.from_query(
                error_el, message, response=response
            )
        case "InvalidGlobalReplicationGroupState":
            raise capo_elasticache.errors.invalid_global_replication_group_state_fault.InvalidGlobalReplicationGroupStateFault.from_query(
                error_el, message, response=response
            )
        case "InvalidParameterCombination":
            raise capo_elasticache.errors.invalid_parameter_combination_exception.InvalidParameterCombinationException.from_query(
                error_el, message, response=response
            )
        case "InvalidParameterValue":
            raise capo_elasticache.errors.invalid_parameter_value_exception.InvalidParameterValueException.from_query(
                error_el, message, response=response
            )
        case "InvalidUserGroupState":
            raise capo_elasticache.errors.invalid_user_group_state_fault.InvalidUserGroupStateFault.from_query(
                error_el, message, response=response
            )
        case "InvalidVPCNetworkStateFault":
            raise capo_elasticache.errors.invalid_vpc_network_state_fault.InvalidVPCNetworkStateFault.from_query(
                error_el, message, response=response
            )
        case "NodeGroupsPerReplicationGroupQuotaExceeded":
            raise capo_elasticache.errors.node_groups_per_replication_group_quota_exceeded_fault.NodeGroupsPerReplicationGroupQuotaExceededFault.from_query(
                error_el, message, response=response
            )
        case "NodeQuotaForClusterExceeded":
            raise capo_elasticache.errors.node_quota_for_cluster_exceeded_fault.NodeQuotaForClusterExceededFault.from_query(
                error_el, message, response=response
            )
        case "NodeQuotaForCustomerExceeded":
            raise capo_elasticache.errors.node_quota_for_customer_exceeded_fault.NodeQuotaForCustomerExceededFault.from_query(
                error_el, message, response=response
            )
        case "ReplicationGroupAlreadyExists":
            raise capo_elasticache.errors.replication_group_already_exists_fault.ReplicationGroupAlreadyExistsFault.from_query(
                error_el, message, response=response
            )
        case "TagQuotaPerResourceExceeded":
            raise capo_elasticache.errors.tag_quota_per_resource_exceeded.TagQuotaPerResourceExceeded.from_query(
                error_el, message, response=response
            )
        case "UserGroupNotFound":
            raise capo_elasticache.errors.user_group_not_found_fault.UserGroupNotFoundFault.from_query(
                error_el, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> (
    capo_elasticache.types.create_replication_group_result.CreateReplicationGroupResult
):
    root = fromstring(response.read())
    result = root.find("CreateReplicationGroupResult")
    out: capo_elasticache.types.create_replication_group_result.CreateReplicationGroupResult = capo_elasticache.types.create_replication_group_result.deserialize_query(
        result if result is not None else root
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> (
    capo_elasticache.types.create_replication_group_result.CreateReplicationGroupResult
):
    root = fromstring(await response.aread())
    result = root.find("CreateReplicationGroupResult")
    out: capo_elasticache.types.create_replication_group_result.CreateReplicationGroupResult = capo_elasticache.types.create_replication_group_result.deserialize_query(
        result if result is not None else root
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_elasticache._auth._signers.Signer | None:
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
            sigv4_config = capo_elasticache._auth._sigv4.build_sigv4_auth_scheme(
                "elasticache", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_elasticache._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_elasticache.types.create_replication_group_message.CreateReplicationGroupMessage,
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
    pairs: list[tuple[str, str]] = []
    pairs.append(("Action", "CreateReplicationGroup"))
    pairs.append(("Version", "2015-02-02"))
    capo_elasticache.types.create_replication_group_message.serialize_query(
        input_, pairs, ""
    )
    body: bytes | None = urlencode(pairs).encode()
    headers["content-type"] = "application/x-www-form-urlencoded"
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


def create_replication_group(
    options: OperationOptions,
    input_: capo_elasticache.types.create_replication_group_message.CreateReplicationGroupMessage,
) -> tuple[
    capo_elasticache.types.create_replication_group_result.CreateReplicationGroupResult,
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


async def async_create_replication_group(
    options: AsyncOperationOptions,
    input_: capo_elasticache.types.create_replication_group_message.CreateReplicationGroupMessage,
) -> tuple[
    capo_elasticache.types.create_replication_group_result.CreateReplicationGroupResult,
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
