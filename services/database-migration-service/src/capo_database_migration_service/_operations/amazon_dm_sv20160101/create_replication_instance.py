"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#CreateReplicationInstance``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_database_migration_service._auth._signers
import capo_database_migration_service._auth._sigv4
import capo_database_migration_service._protocol.eventstream
import capo_database_migration_service.errors.access_denied_fault
import capo_database_migration_service.errors.insufficient_resource_capacity_fault
import capo_database_migration_service.errors.invalid_resource_state_fault
import capo_database_migration_service.errors.invalid_subnet
import capo_database_migration_service.errors.kms_key_not_accessible_fault
import capo_database_migration_service.errors.replication_subnet_group_does_not_cover_enough_a_zs
import capo_database_migration_service.errors.resource_already_exists_fault
import capo_database_migration_service.errors.resource_not_found_fault
import capo_database_migration_service.errors.resource_quota_exceeded_fault
import capo_database_migration_service.errors.storage_quota_exceeded_fault
import capo_database_migration_service.types.create_replication_instance_message
import capo_database_migration_service.types.create_replication_instance_response
import capo_database_migration_service.types.kerberos_authentication_settings
import capo_database_migration_service.types.replication_instance
import capo_database_migration_service.types.tag_list
import capo_database_migration_service.types.vpc_security_group_id_list
from capo_database_migration_service._protocol.errors import parse_error_metadata_json
from capo_database_migration_service._rule_engine._endpoint_rule_set import (
    EndpointParams,
    resolve,
)
from capo_database_migration_service._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_database_migration_service.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedFault":
            raise capo_database_migration_service.errors.access_denied_fault.AccessDeniedFault._from_aws_json_1_1(
                data, message, response=response
            )
        case "InsufficientResourceCapacityFault":
            raise capo_database_migration_service.errors.insufficient_resource_capacity_fault.InsufficientResourceCapacityFault._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidResourceStateFault":
            raise capo_database_migration_service.errors.invalid_resource_state_fault.InvalidResourceStateFault._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidSubnet":
            raise capo_database_migration_service.errors.invalid_subnet.InvalidSubnet._from_aws_json_1_1(
                data, message, response=response
            )
        case "KMSKeyNotAccessibleFault":
            raise capo_database_migration_service.errors.kms_key_not_accessible_fault.KMSKeyNotAccessibleFault._from_aws_json_1_1(
                data, message, response=response
            )
        case "ReplicationSubnetGroupDoesNotCoverEnoughAZs":
            raise capo_database_migration_service.errors.replication_subnet_group_does_not_cover_enough_a_zs.ReplicationSubnetGroupDoesNotCoverEnoughAZs._from_aws_json_1_1(
                data, message, response=response
            )
        case "ResourceAlreadyExistsFault":
            raise capo_database_migration_service.errors.resource_already_exists_fault.ResourceAlreadyExistsFault._from_aws_json_1_1(
                data, message, response=response
            )
        case "ResourceNotFoundFault":
            raise capo_database_migration_service.errors.resource_not_found_fault.ResourceNotFoundFault._from_aws_json_1_1(
                data, message, response=response
            )
        case "ResourceQuotaExceededFault":
            raise capo_database_migration_service.errors.resource_quota_exceeded_fault.ResourceQuotaExceededFault._from_aws_json_1_1(
                data, message, response=response
            )
        case "StorageQuotaExceededFault":
            raise capo_database_migration_service.errors.storage_quota_exceeded_fault.StorageQuotaExceededFault._from_aws_json_1_1(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_database_migration_service.types.create_replication_instance_response.CreateReplicationInstanceResponse:
    out: capo_database_migration_service.types.create_replication_instance_response.CreateReplicationInstanceResponse = capo_database_migration_service.types.create_replication_instance_response._deserialize_aws_json_1_1(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_database_migration_service.types.create_replication_instance_response.CreateReplicationInstanceResponse:
    out: capo_database_migration_service.types.create_replication_instance_response.CreateReplicationInstanceResponse = capo_database_migration_service.types.create_replication_instance_response._deserialize_aws_json_1_1(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_database_migration_service._auth._signers.Signer | None:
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
                capo_database_migration_service._auth._sigv4.build_sigv4_auth_scheme(
                    "dms", options.region, endpoint_scheme
                )
            )
            if sigv4_config is not None:
                return capo_database_migration_service._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_database_migration_service.types.create_replication_instance_message.CreateReplicationInstanceMessage,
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
    headers["X-Amz-Target"] = "AmazonDMSv20160101.CreateReplicationInstance"
    body: bytes | None = json.dumps(
        capo_database_migration_service.types.create_replication_instance_message._serialize_aws_json_1_1(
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


def create_replication_instance(
    options: OperationOptions,
    input_: capo_database_migration_service.types.create_replication_instance_message.CreateReplicationInstanceMessage,
) -> tuple[
    capo_database_migration_service.types.create_replication_instance_response.CreateReplicationInstanceResponse,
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


async def async_create_replication_instance(
    options: AsyncOperationOptions,
    input_: capo_database_migration_service.types.create_replication_instance_message.CreateReplicationInstanceMessage,
) -> tuple[
    capo_database_migration_service.types.create_replication_instance_response.CreateReplicationInstanceResponse,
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
