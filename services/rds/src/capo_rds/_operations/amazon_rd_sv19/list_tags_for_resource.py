"""Generated from Smithy shape ``com.amazonaws.rds#ListTagsForResource``."""

from __future__ import annotations

from typing import Any
from urllib.parse import urlencode

import zapros
from typing_extensions import Never

import capo_rds._auth._signers
import capo_rds._auth._sigv4
import capo_rds._protocol.eventstream
import capo_rds.errors.blue_green_deployment_not_found_fault
import capo_rds.errors.branch_not_found_fault
import capo_rds.errors.data_group_not_found_fault
import capo_rds.errors.db_capacity_reservation_not_found_fault
import capo_rds.errors.db_cluster_group_automated_backup_not_found_fault
import capo_rds.errors.db_cluster_group_not_found_fault
import capo_rds.errors.db_cluster_group_snapshot_not_found_fault
import capo_rds.errors.db_cluster_not_found_fault
import capo_rds.errors.db_instance_not_found_fault
import capo_rds.errors.db_proxy_endpoint_not_found_fault
import capo_rds.errors.db_proxy_not_found_fault
import capo_rds.errors.db_proxy_target_group_not_found_fault
import capo_rds.errors.db_shard_group_not_found_fault
import capo_rds.errors.db_snapshot_not_found_fault
import capo_rds.errors.db_snapshot_tenant_database_not_found_fault
import capo_rds.errors.integration_not_found_fault
import capo_rds.errors.tenant_database_not_found_fault
import capo_rds.types.filter_list
import capo_rds.types.list_tags_for_resource_message
import capo_rds.types.tag_list
import capo_rds.types.tag_list_message
from capo_rds._protocol.errors import find_error_element, parse_error_metadata
from capo_rds._protocol.xml import fromstring
from capo_rds._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_rds._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_rds.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    root = fromstring(response.read())
    code, message = parse_error_metadata(root)
    error_el = find_error_element(root)
    match code:
        case "BlueGreenDeploymentNotFoundFault":
            raise capo_rds.errors.blue_green_deployment_not_found_fault.BlueGreenDeploymentNotFoundFault.from_query(
                error_el, message, response=response
            )
        case "BranchNotFound":
            raise capo_rds.errors.branch_not_found_fault.BranchNotFoundFault.from_query(
                error_el, message, response=response
            )
        case "DataGroupNotFoundFault":
            raise capo_rds.errors.data_group_not_found_fault.DataGroupNotFoundFault.from_query(
                error_el, message, response=response
            )
        case "DBCapacityReservationNotFound":
            raise capo_rds.errors.db_capacity_reservation_not_found_fault.DBCapacityReservationNotFoundFault.from_query(
                error_el, message, response=response
            )
        case "DBClusterGroupAutomatedBackupNotFound":
            raise capo_rds.errors.db_cluster_group_automated_backup_not_found_fault.DBClusterGroupAutomatedBackupNotFoundFault.from_query(
                error_el, message, response=response
            )
        case "DBClusterGroupNotFound":
            raise capo_rds.errors.db_cluster_group_not_found_fault.DBClusterGroupNotFoundFault.from_query(
                error_el, message, response=response
            )
        case "DBClusterGroupSnapshotNotFound":
            raise capo_rds.errors.db_cluster_group_snapshot_not_found_fault.DBClusterGroupSnapshotNotFoundFault.from_query(
                error_el, message, response=response
            )
        case "DBClusterNotFoundFault":
            raise capo_rds.errors.db_cluster_not_found_fault.DBClusterNotFoundFault.from_query(
                error_el, message, response=response
            )
        case "DBInstanceNotFound":
            raise capo_rds.errors.db_instance_not_found_fault.DBInstanceNotFoundFault.from_query(
                error_el, message, response=response
            )
        case "DBProxyEndpointNotFoundFault":
            raise capo_rds.errors.db_proxy_endpoint_not_found_fault.DBProxyEndpointNotFoundFault.from_query(
                error_el, message, response=response
            )
        case "DBProxyNotFoundFault":
            raise capo_rds.errors.db_proxy_not_found_fault.DBProxyNotFoundFault.from_query(
                error_el, message, response=response
            )
        case "DBProxyTargetGroupNotFoundFault":
            raise capo_rds.errors.db_proxy_target_group_not_found_fault.DBProxyTargetGroupNotFoundFault.from_query(
                error_el, message, response=response
            )
        case "DBShardGroupNotFound":
            raise capo_rds.errors.db_shard_group_not_found_fault.DBShardGroupNotFoundFault.from_query(
                error_el, message, response=response
            )
        case "DBSnapshotNotFound":
            raise capo_rds.errors.db_snapshot_not_found_fault.DBSnapshotNotFoundFault.from_query(
                error_el, message, response=response
            )
        case "DBSnapshotTenantDatabaseNotFoundFault":
            raise capo_rds.errors.db_snapshot_tenant_database_not_found_fault.DBSnapshotTenantDatabaseNotFoundFault.from_query(
                error_el, message, response=response
            )
        case "IntegrationNotFoundFault":
            raise capo_rds.errors.integration_not_found_fault.IntegrationNotFoundFault.from_query(
                error_el, message, response=response
            )
        case "TenantDatabaseNotFound":
            raise capo_rds.errors.tenant_database_not_found_fault.TenantDatabaseNotFoundFault.from_query(
                error_el, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_rds.types.tag_list_message.TagListMessage:
    root = fromstring(response.read())
    result = root.find("ListTagsForResourceResult")
    out: capo_rds.types.tag_list_message.TagListMessage = (
        capo_rds.types.tag_list_message.deserialize_query(
            result if result is not None else root
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_rds.types.tag_list_message.TagListMessage:
    root = fromstring(await response.aread())
    result = root.find("ListTagsForResourceResult")
    out: capo_rds.types.tag_list_message.TagListMessage = (
        capo_rds.types.tag_list_message.deserialize_query(
            result if result is not None else root
        )
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_rds._auth._signers.Signer | None:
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
            sigv4_config = capo_rds._auth._sigv4.build_sigv4_auth_scheme(
                "rds", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_rds._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_rds.types.list_tags_for_resource_message.ListTagsForResourceMessage,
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
    pairs.append(("Action", "ListTagsForResource"))
    pairs.append(("Version", "2014-10-31"))
    capo_rds.types.list_tags_for_resource_message.serialize_query(input_, pairs, "")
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


def list_tags_for_resource(
    options: OperationOptions,
    input_: capo_rds.types.list_tags_for_resource_message.ListTagsForResourceMessage,
) -> tuple[capo_rds.types.tag_list_message.TagListMessage, zapros.Response]:
    response = options.client.handler.handle(build_request(options, input_))
    try:
        if response.status >= 300:
            response.read()
            raise_error(response, handle_error)
        return handle_response(response), response
    except BaseException:
        response.close()
        raise


async def async_list_tags_for_resource(
    options: AsyncOperationOptions,
    input_: capo_rds.types.list_tags_for_resource_message.ListTagsForResourceMessage,
) -> tuple[capo_rds.types.tag_list_message.TagListMessage, zapros.Response]:
    response = await options.client.handler.ahandle(build_request(options, input_))
    try:
        if response.status >= 300:
            await response.aread()
            raise_error(response, handle_error)
        return await async_handle_response(response), response
    except BaseException:
        await response.aclose()
        raise
