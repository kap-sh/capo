"""Generated from Smithy shape ``com.amazonaws.s3tables#ListTableBuckets``."""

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
import capo_s3tables.errors.conflict_exception
import capo_s3tables.errors.forbidden_exception
import capo_s3tables.errors.internal_server_error_exception
import capo_s3tables.errors.not_found_exception
import capo_s3tables.errors.too_many_requests_exception
import capo_s3tables.types.list_table_buckets_request
import capo_s3tables.types.list_table_buckets_response
import capo_s3tables.types.table_bucket_summary_list
import capo_s3tables.types.table_bucket_type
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
        case "ConflictException":
            raise capo_s3tables.errors.conflict_exception.ConflictException._from_json(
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
) -> capo_s3tables.types.list_table_buckets_response.ListTableBucketsResponse:
    out: capo_s3tables.types.list_table_buckets_response.ListTableBucketsResponse = (
        capo_s3tables.types.list_table_buckets_response._deserialize_json(
            json.loads(response.read() or b"{}")
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_s3tables.types.list_table_buckets_response.ListTableBucketsResponse:
    out: capo_s3tables.types.list_table_buckets_response.ListTableBucketsResponse = (
        capo_s3tables.types.list_table_buckets_response._deserialize_json(
            json.loads(await response.aread() or b"{}")
        )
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
    input_: capo_s3tables.types.list_table_buckets_request.ListTableBucketsRequest,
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
    import capo_s3tables.types.table_bucket_type

    url = endpoint.url.rstrip("/") + "/buckets"
    params: list[tuple[str, str]] = []
    if "prefix" in input_:
        params.append(("prefix", input_["prefix"]))
    if "continuation_token" in input_:
        params.append(("continuationToken", input_["continuation_token"]))
    if "max_buckets" in input_:
        params.append(("maxBuckets", str(input_["max_buckets"])))
    if "type" in input_:
        params.append(
            (
                "type",
                capo_s3tables.types.table_bucket_type._serialize_json(input_["type"]),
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


def list_table_buckets(
    options: OperationOptions,
    input_: capo_s3tables.types.list_table_buckets_request.ListTableBucketsRequest,
) -> tuple[
    capo_s3tables.types.list_table_buckets_response.ListTableBucketsResponse,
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


async def async_list_table_buckets(
    options: AsyncOperationOptions,
    input_: capo_s3tables.types.list_table_buckets_request.ListTableBucketsRequest,
) -> tuple[
    capo_s3tables.types.list_table_buckets_response.ListTableBucketsResponse,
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
