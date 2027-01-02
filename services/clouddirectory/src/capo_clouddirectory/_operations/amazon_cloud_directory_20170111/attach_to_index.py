"""Generated from Smithy shape ``com.amazonaws.clouddirectory#AttachToIndex``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_clouddirectory._auth._signers
import capo_clouddirectory._auth._sigv4
import capo_clouddirectory._protocol.eventstream
import capo_clouddirectory.errors.access_denied_exception
import capo_clouddirectory.errors.directory_not_enabled_exception
import capo_clouddirectory.errors.indexed_attribute_missing_exception
import capo_clouddirectory.errors.internal_service_exception
import capo_clouddirectory.errors.invalid_arn_exception
import capo_clouddirectory.errors.invalid_attachment_exception
import capo_clouddirectory.errors.limit_exceeded_exception
import capo_clouddirectory.errors.link_name_already_in_use_exception
import capo_clouddirectory.errors.not_index_exception
import capo_clouddirectory.errors.resource_not_found_exception
import capo_clouddirectory.errors.retryable_conflict_exception
import capo_clouddirectory.errors.validation_exception
import capo_clouddirectory.types.attach_to_index_request
import capo_clouddirectory.types.attach_to_index_response
import capo_clouddirectory.types.object_reference
from capo_clouddirectory._protocol.errors import parse_error_metadata_json
from capo_clouddirectory._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_clouddirectory._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_clouddirectory.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_clouddirectory.errors.access_denied_exception.AccessDeniedException._from_json(
                data, message, response=response
            )
        case "DirectoryNotEnabledException":
            raise capo_clouddirectory.errors.directory_not_enabled_exception.DirectoryNotEnabledException._from_json(
                data, message, response=response
            )
        case "IndexedAttributeMissingException":
            raise capo_clouddirectory.errors.indexed_attribute_missing_exception.IndexedAttributeMissingException._from_json(
                data, message, response=response
            )
        case "InternalServiceException":
            raise capo_clouddirectory.errors.internal_service_exception.InternalServiceException._from_json(
                data, message, response=response
            )
        case "InvalidArnException":
            raise capo_clouddirectory.errors.invalid_arn_exception.InvalidArnException._from_json(
                data, message, response=response
            )
        case "InvalidAttachmentException":
            raise capo_clouddirectory.errors.invalid_attachment_exception.InvalidAttachmentException._from_json(
                data, message, response=response
            )
        case "LimitExceededException":
            raise capo_clouddirectory.errors.limit_exceeded_exception.LimitExceededException._from_json(
                data, message, response=response
            )
        case "LinkNameAlreadyInUseException":
            raise capo_clouddirectory.errors.link_name_already_in_use_exception.LinkNameAlreadyInUseException._from_json(
                data, message, response=response
            )
        case "NotIndexException":
            raise capo_clouddirectory.errors.not_index_exception.NotIndexException._from_json(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_clouddirectory.errors.resource_not_found_exception.ResourceNotFoundException._from_json(
                data, message, response=response
            )
        case "RetryableConflictException":
            raise capo_clouddirectory.errors.retryable_conflict_exception.RetryableConflictException._from_json(
                data, message, response=response
            )
        case "ValidationException":
            raise capo_clouddirectory.errors.validation_exception.ValidationException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_clouddirectory.types.attach_to_index_response.AttachToIndexResponse:
    out: capo_clouddirectory.types.attach_to_index_response.AttachToIndexResponse = (
        capo_clouddirectory.types.attach_to_index_response._deserialize_json(
            json.loads(response.read() or b"{}")
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_clouddirectory.types.attach_to_index_response.AttachToIndexResponse:
    out: capo_clouddirectory.types.attach_to_index_response.AttachToIndexResponse = (
        capo_clouddirectory.types.attach_to_index_response._deserialize_json(
            json.loads(await response.aread() or b"{}")
        )
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_clouddirectory._auth._signers.Signer | None:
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
            sigv4_config = capo_clouddirectory._auth._sigv4.build_sigv4_auth_scheme(
                "clouddirectory", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_clouddirectory._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_clouddirectory.types.attach_to_index_request.AttachToIndexRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/amazonclouddirectory/2017-01-11/index/attach"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    if "directory_arn" in input_:
        headers["x-amz-data-partition"] = input_["directory_arn"]
    body: bytes | None = json.dumps(
        capo_clouddirectory.types.attach_to_index_request._serialize_json(input_),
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


def attach_to_index(
    options: OperationOptions,
    input_: capo_clouddirectory.types.attach_to_index_request.AttachToIndexRequest,
) -> tuple[
    capo_clouddirectory.types.attach_to_index_response.AttachToIndexResponse,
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


async def async_attach_to_index(
    options: AsyncOperationOptions,
    input_: capo_clouddirectory.types.attach_to_index_request.AttachToIndexRequest,
) -> tuple[
    capo_clouddirectory.types.attach_to_index_response.AttachToIndexResponse,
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
