"""Generated from Smithy shape ``com.amazonaws.s3tables#ListTableMigrations``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_s3tables._auth._signers
import capo_s3tables._auth._sigv4
import capo_s3tables._protocol.eventstream
import capo_s3tables.errors.access_denied_exception
import capo_s3tables.errors.bad_request_exception
import capo_s3tables.errors.forbidden_exception
import capo_s3tables.errors.internal_server_error_exception
import capo_s3tables.errors.not_found_exception
import capo_s3tables.errors.too_many_requests_exception
import capo_s3tables.types.list_table_migrations_request
import capo_s3tables.types.list_table_migrations_response
import capo_s3tables.types.migration_state
import capo_s3tables.types.migration_summary_list
from capo_s3tables._protocol.errors import parse_error_metadata_json
from capo_s3tables._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_s3tables._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_s3tables.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_s3tables.errors.access_denied_exception.AccessDeniedException._from_json(
                data, message, response=response
            )
        case "BadRequestException":
            raise capo_s3tables.errors.bad_request_exception.BadRequestException._from_json(
                data, message, response=response
            )
        case "ForbiddenException":
            raise capo_s3tables.errors.forbidden_exception.ForbiddenException._from_json(
                data, message, response=response
            )
        case "InternalServerErrorException":
            raise capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException._from_json(
                data, message, response=response
            )
        case "NotFoundException":
            raise capo_s3tables.errors.not_found_exception.NotFoundException._from_json(
                data, message, response=response
            )
        case "TooManyRequestsException":
            raise capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_s3tables.types.list_table_migrations_response.ListTableMigrationsResponse:
    out: capo_s3tables.types.list_table_migrations_response.ListTableMigrationsResponse = capo_s3tables.types.list_table_migrations_response._deserialize_json(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_s3tables.types.list_table_migrations_response.ListTableMigrationsResponse:
    out: capo_s3tables.types.list_table_migrations_response.ListTableMigrationsResponse = capo_s3tables.types.list_table_migrations_response._deserialize_json(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_s3tables._auth._signers.Signer | None:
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
            sigv4_config = capo_s3tables._auth._sigv4.build_sigv4_auth_scheme(
                "s3tables", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_s3tables._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_s3tables.types.list_table_migrations_request.ListTableMigrationsRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
            Region=options.region,
            IsPutRowsEndpoint=options.is_put_rows_endpoint,
            TableResourceArn=options.table_resource_arn,
        )
    )  # noqa: F841
    import capo_s3tables.types.migration_state

    url = endpoint.url.rstrip("/") + "/list-table-migrations"
    params: list[tuple[str, str]] = []
    if "table_bucket_arn" in input_:
        params.append(("tableBucketARN", input_["table_bucket_arn"]))
    if "namespace" in input_:
        params.append(("namespace", input_["namespace"]))
    if "name" in input_:
        params.append(("name", input_["name"]))
    if "table_arn" in input_:
        params.append(("tableARN", input_["table_arn"]))
    if "state" in input_:
        params.append(
            (
                "state",
                capo_s3tables.types.migration_state._serialize_json(input_["state"]),
            )
        )
    if "has_valid_plan" in input_:
        params.append(("hasValidPlan", "true" if input_["has_valid_plan"] else "false"))
    if "max_results" in input_:
        params.append(("maxResults", str(input_["max_results"])))
    if "next_token" in input_:
        params.append(("nextToken", input_["next_token"]))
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


def list_table_migrations(
    options: OperationOptions,
    input_: capo_s3tables.types.list_table_migrations_request.ListTableMigrationsRequest,
) -> tuple[
    capo_s3tables.types.list_table_migrations_response.ListTableMigrationsResponse,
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


async def async_list_table_migrations(
    options: AsyncOperationOptions,
    input_: capo_s3tables.types.list_table_migrations_request.ListTableMigrationsRequest,
) -> tuple[
    capo_s3tables.types.list_table_migrations_response.ListTableMigrationsResponse,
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
