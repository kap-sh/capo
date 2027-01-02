"""Generated from Smithy shape ``com.amazonaws.omics#GetReadSet``."""

from __future__ import annotations

import json
from typing import Any, cast
from urllib.parse import quote

import zapros
from typing_extensions import Never

import capo_omics._auth._signers
import capo_omics._auth._sigv4
import capo_omics._protocol.eventstream
import capo_omics.errors.access_denied_exception
import capo_omics.errors.conflict_exception
import capo_omics.errors.internal_server_exception
import capo_omics.errors.range_not_satisfiable_exception
import capo_omics.errors.request_timeout_exception
import capo_omics.errors.resource_not_found_exception
import capo_omics.errors.throttling_exception
import capo_omics.errors.validation_exception
import capo_omics.types.get_read_set_request
import capo_omics.types.get_read_set_response
import capo_omics.types.read_set_streaming_blob
from capo_omics._protocol.errors import parse_error_metadata_json
from capo_omics._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_omics._rule_engine._endpoint_runtime import add_host_prefix
from capo_omics._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_omics.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_omics.errors.access_denied_exception.AccessDeniedException._from_json(
                data, message, response=response
            )
        case "ConflictException":
            raise capo_omics.errors.conflict_exception.ConflictException._from_json(
                data, message, response=response
            )
        case "InternalServerException":
            raise capo_omics.errors.internal_server_exception.InternalServerException._from_json(
                data, message, response=response
            )
        case "RangeNotSatisfiableException":
            raise capo_omics.errors.range_not_satisfiable_exception.RangeNotSatisfiableException._from_json(
                data, message, response=response
            )
        case "RequestTimeoutException":
            raise capo_omics.errors.request_timeout_exception.RequestTimeoutException._from_json(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_omics.errors.resource_not_found_exception.ResourceNotFoundException._from_json(
                data, message, response=response
            )
        case "ThrottlingException":
            raise capo_omics.errors.throttling_exception.ThrottlingException._from_json(
                data, message, response=response
            )
        case "ValidationException":
            raise capo_omics.errors.validation_exception.ValidationException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_omics.types.get_read_set_response.GetReadSetResponse:
    _iter = cast(Any, response.iter_raw())
    out: capo_omics.types.get_read_set_response.GetReadSetResponse = {"payload": _iter}  # type: ignore[reportAssignmentType]
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_omics.types.get_read_set_response.GetReadSetResponse:
    _iter = cast(Any, response.async_iter_raw())
    out: capo_omics.types.get_read_set_response.GetReadSetResponse = {"payload": _iter}  # type: ignore[reportAssignmentType]
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_omics._auth._signers.Signer | None:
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
            sigv4_config = capo_omics._auth._sigv4.build_sigv4_auth_scheme(
                "omics", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_omics._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_omics.types.get_read_set_request.GetReadSetRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    url = add_host_prefix(endpoint.url, "storage-")
    url = url.rstrip("/") + "/sequencestore/{sequenceStoreId}/readset/{id}"
    url = url.replace("{id}", quote(input_["id"], safe=""))
    url = url.replace("{sequenceStoreId}", quote(input_["sequence_store_id"], safe=""))
    params: list[tuple[str, str]] = []
    if "file" in input_:
        params.append(("file", input_["file"]))
    if "part_number" in input_:
        params.append(("partNumber", str(input_["part_number"])))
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


def get_read_set(
    options: OperationOptions,
    input_: capo_omics.types.get_read_set_request.GetReadSetRequest,
) -> tuple[capo_omics.types.get_read_set_response.GetReadSetResponse, zapros.Response]:
    response = options.client.handler.handle(build_request(options, input_))
    try:
        if response.status >= 300:
            response.read()
            raise_error(response, handle_error)
        return handle_response(response), response
    except BaseException:
        response.close()
        raise


async def async_get_read_set(
    options: AsyncOperationOptions,
    input_: capo_omics.types.get_read_set_request.GetReadSetRequest,
) -> tuple[capo_omics.types.get_read_set_response.GetReadSetResponse, zapros.Response]:
    response = await options.client.handler.ahandle(build_request(options, input_))
    try:
        if response.status >= 300:
            await response.aread()
            raise_error(response, handle_error)
        return await async_handle_response(response), response
    except BaseException:
        await response.aclose()
        raise
