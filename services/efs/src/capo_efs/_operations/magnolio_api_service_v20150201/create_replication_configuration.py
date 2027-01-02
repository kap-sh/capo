"""Generated from Smithy shape ``com.amazonaws.efs#CreateReplicationConfiguration``."""

from __future__ import annotations

import json
from typing import Any
from urllib.parse import quote

import zapros
from typing_extensions import Never

import capo_efs._auth._signers
import capo_efs._auth._sigv4
import capo_efs._protocol.eventstream
import capo_efs.errors.bad_request
import capo_efs.errors.conflict_exception
import capo_efs.errors.file_system_limit_exceeded
import capo_efs.errors.file_system_not_found
import capo_efs.errors.incorrect_file_system_life_cycle_state
import capo_efs.errors.insufficient_throughput_capacity
import capo_efs.errors.internal_server_error
import capo_efs.errors.replication_not_found
import capo_efs.errors.throughput_limit_exceeded
import capo_efs.errors.unsupported_availability_zone
import capo_efs.errors.validation_exception
import capo_efs.types.create_replication_configuration_request
import capo_efs.types.destinations
import capo_efs.types.destinations_to_create
import capo_efs.types.replication_configuration_description
import capo_efs.types.timestamp
from capo_efs._protocol.errors import parse_error_metadata_json
from capo_efs._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_efs._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_efs.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "BadRequest":
            raise capo_efs.errors.bad_request.BadRequest._from_json(
                data, message, response=response
            )
        case "ConflictException":
            raise capo_efs.errors.conflict_exception.ConflictException._from_json(
                data, message, response=response
            )
        case "FileSystemLimitExceeded":
            raise capo_efs.errors.file_system_limit_exceeded.FileSystemLimitExceeded._from_json(
                data, message, response=response
            )
        case "FileSystemNotFound":
            raise capo_efs.errors.file_system_not_found.FileSystemNotFound._from_json(
                data, message, response=response
            )
        case "IncorrectFileSystemLifeCycleState":
            raise capo_efs.errors.incorrect_file_system_life_cycle_state.IncorrectFileSystemLifeCycleState._from_json(
                data, message, response=response
            )
        case "InsufficientThroughputCapacity":
            raise capo_efs.errors.insufficient_throughput_capacity.InsufficientThroughputCapacity._from_json(
                data, message, response=response
            )
        case "InternalServerError":
            raise capo_efs.errors.internal_server_error.InternalServerError._from_json(
                data, message, response=response
            )
        case "ReplicationNotFound":
            raise capo_efs.errors.replication_not_found.ReplicationNotFound._from_json(
                data, message, response=response
            )
        case "ThroughputLimitExceeded":
            raise capo_efs.errors.throughput_limit_exceeded.ThroughputLimitExceeded._from_json(
                data, message, response=response
            )
        case "UnsupportedAvailabilityZone":
            raise capo_efs.errors.unsupported_availability_zone.UnsupportedAvailabilityZone._from_json(
                data, message, response=response
            )
        case "ValidationException":
            raise capo_efs.errors.validation_exception.ValidationException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_efs.types.replication_configuration_description.ReplicationConfigurationDescription:
    out: capo_efs.types.replication_configuration_description.ReplicationConfigurationDescription = capo_efs.types.replication_configuration_description._deserialize_json(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_efs.types.replication_configuration_description.ReplicationConfigurationDescription:
    out: capo_efs.types.replication_configuration_description.ReplicationConfigurationDescription = capo_efs.types.replication_configuration_description._deserialize_json(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_efs._auth._signers.Signer | None:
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
            sigv4_config = capo_efs._auth._sigv4.build_sigv4_auth_scheme(
                "elasticfilesystem", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_efs._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_efs.types.create_replication_configuration_request.CreateReplicationConfigurationRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
            Region=options.region,
        )
    )  # noqa: F841
    url = (
        endpoint.url.rstrip("/")
        + "/2015-02-01/file-systems/{SourceFileSystemId}/replication-configuration"
    )
    url = url.replace(
        "{SourceFileSystemId}", quote(input_["source_file_system_id"], safe="")
    )
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    body: bytes | None = json.dumps(
        capo_efs.types.create_replication_configuration_request._serialize_json(input_),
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


def create_replication_configuration(
    options: OperationOptions,
    input_: capo_efs.types.create_replication_configuration_request.CreateReplicationConfigurationRequest,
) -> tuple[
    capo_efs.types.replication_configuration_description.ReplicationConfigurationDescription,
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


async def async_create_replication_configuration(
    options: AsyncOperationOptions,
    input_: capo_efs.types.create_replication_configuration_request.CreateReplicationConfigurationRequest,
) -> tuple[
    capo_efs.types.replication_configuration_description.ReplicationConfigurationDescription,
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
