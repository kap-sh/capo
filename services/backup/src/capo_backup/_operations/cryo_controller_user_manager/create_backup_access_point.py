"""Generated from Smithy shape ``com.amazonaws.backup#CreateBackupAccessPoint``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_backup._auth._signers
import capo_backup._auth._sigv4
import capo_backup._protocol.eventstream
import capo_backup.errors.already_exists_exception
import capo_backup.errors.conflict_exception
import capo_backup.errors.invalid_parameter_value_exception
import capo_backup.errors.invalid_request_exception
import capo_backup.errors.limit_exceeded_exception
import capo_backup.errors.missing_parameter_value_exception
import capo_backup.errors.resource_not_found_exception
import capo_backup.errors.service_unavailable_exception
import capo_backup.types.access_point_metadata_map
import capo_backup.types.access_point_status
import capo_backup.types.create_backup_access_point_request
import capo_backup.types.create_backup_access_point_response
import capo_backup.types.tag_map
from capo_backup._protocol.errors import parse_error_metadata_json
from capo_backup._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_backup._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_backup.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AlreadyExistsException":
            raise capo_backup.errors.already_exists_exception.AlreadyExistsException._from_json(
                data, message, response=response
            )
        case "ConflictException":
            raise capo_backup.errors.conflict_exception.ConflictException._from_json(
                data, message, response=response
            )
        case "InvalidParameterValueException":
            raise capo_backup.errors.invalid_parameter_value_exception.InvalidParameterValueException._from_json(
                data, message, response=response
            )
        case "InvalidRequestException":
            raise capo_backup.errors.invalid_request_exception.InvalidRequestException._from_json(
                data, message, response=response
            )
        case "LimitExceededException":
            raise capo_backup.errors.limit_exceeded_exception.LimitExceededException._from_json(
                data, message, response=response
            )
        case "MissingParameterValueException":
            raise capo_backup.errors.missing_parameter_value_exception.MissingParameterValueException._from_json(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_backup.errors.resource_not_found_exception.ResourceNotFoundException._from_json(
                data, message, response=response
            )
        case "ServiceUnavailableException":
            raise capo_backup.errors.service_unavailable_exception.ServiceUnavailableException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_backup.types.create_backup_access_point_response.CreateBackupAccessPointResponse:
    out: capo_backup.types.create_backup_access_point_response.CreateBackupAccessPointResponse = capo_backup.types.create_backup_access_point_response._deserialize_json(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_backup.types.create_backup_access_point_response.CreateBackupAccessPointResponse:
    out: capo_backup.types.create_backup_access_point_response.CreateBackupAccessPointResponse = capo_backup.types.create_backup_access_point_response._deserialize_json(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_backup._auth._signers.Signer | None:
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
            sigv4_config = capo_backup._auth._sigv4.build_sigv4_auth_scheme(
                "backup", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_backup._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_backup.types.create_backup_access_point_request.CreateBackupAccessPointRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/backup-access-point/create"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    body: bytes | None = json.dumps(
        capo_backup.types.create_backup_access_point_request._serialize_json(input_),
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


def create_backup_access_point(
    options: OperationOptions,
    input_: capo_backup.types.create_backup_access_point_request.CreateBackupAccessPointRequest,
) -> tuple[
    capo_backup.types.create_backup_access_point_response.CreateBackupAccessPointResponse,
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


async def async_create_backup_access_point(
    options: AsyncOperationOptions,
    input_: capo_backup.types.create_backup_access_point_request.CreateBackupAccessPointRequest,
) -> tuple[
    capo_backup.types.create_backup_access_point_response.CreateBackupAccessPointResponse,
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
