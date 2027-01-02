"""Generated from Smithy shape ``com.amazonaws.comprehend#CreateFlywheel``."""

from __future__ import annotations

from typing import Any

import zapros
from typing_extensions import Never

import capo_comprehend._auth._signers
import capo_comprehend._auth._sigv4
import capo_comprehend._protocol.eventstream
import capo_comprehend.errors.internal_server_exception
import capo_comprehend.errors.invalid_request_exception
import capo_comprehend.errors.kms_key_validation_exception
import capo_comprehend.errors.resource_in_use_exception
import capo_comprehend.errors.resource_limit_exceeded_exception
import capo_comprehend.errors.resource_not_found_exception
import capo_comprehend.errors.resource_unavailable_exception
import capo_comprehend.errors.too_many_requests_exception
import capo_comprehend.errors.too_many_tags_exception
import capo_comprehend.errors.unsupported_language_exception
import capo_comprehend.types.create_flywheel_request
import capo_comprehend.types.create_flywheel_response
import capo_comprehend.types.data_security_config
import capo_comprehend.types.model_type
import capo_comprehend.types.tag_list
import capo_comprehend.types.task_config
from capo_comprehend._protocol import cbor
from capo_comprehend._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_comprehend._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_comprehend.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data, code, message = cbor.parse_error(response)
    match code:
        case "InternalServerException":
            raise capo_comprehend.errors.internal_server_exception.InternalServerException._from_cbor(
                data, message, response=response
            )
        case "InvalidRequestException":
            raise capo_comprehend.errors.invalid_request_exception.InvalidRequestException._from_cbor(
                data, message, response=response
            )
        case "KmsKeyValidationException":
            raise capo_comprehend.errors.kms_key_validation_exception.KmsKeyValidationException._from_cbor(
                data, message, response=response
            )
        case "ResourceInUseException":
            raise capo_comprehend.errors.resource_in_use_exception.ResourceInUseException._from_cbor(
                data, message, response=response
            )
        case "ResourceLimitExceededException":
            raise capo_comprehend.errors.resource_limit_exceeded_exception.ResourceLimitExceededException._from_cbor(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_comprehend.errors.resource_not_found_exception.ResourceNotFoundException._from_cbor(
                data, message, response=response
            )
        case "ResourceUnavailableException":
            raise capo_comprehend.errors.resource_unavailable_exception.ResourceUnavailableException._from_cbor(
                data, message, response=response
            )
        case "TooManyRequestsException":
            raise capo_comprehend.errors.too_many_requests_exception.TooManyRequestsException._from_cbor(
                data, message, response=response
            )
        case "TooManyTagsException":
            raise capo_comprehend.errors.too_many_tags_exception.TooManyTagsException._from_cbor(
                data, message, response=response
            )
        case "UnsupportedLanguageException":
            raise capo_comprehend.errors.unsupported_language_exception.UnsupportedLanguageException._from_cbor(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_comprehend.types.create_flywheel_response.CreateFlywheelResponse:
    out: capo_comprehend.types.create_flywheel_response.CreateFlywheelResponse = (
        capo_comprehend.types.create_flywheel_response._deserialize_cbor(
            cbor.loads(response.read())
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_comprehend.types.create_flywheel_response.CreateFlywheelResponse:
    out: capo_comprehend.types.create_flywheel_response.CreateFlywheelResponse = (
        capo_comprehend.types.create_flywheel_response._deserialize_cbor(
            cbor.loads(await response.aread())
        )
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_comprehend._auth._signers.Signer | None:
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
            sigv4_config = capo_comprehend._auth._sigv4.build_sigv4_auth_scheme(
                "comprehend", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_comprehend._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_comprehend.types.create_flywheel_request.CreateFlywheelRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    url = (
        endpoint.url.rstrip("/")
        + "/service/Comprehend_20171127/operation/CreateFlywheel"
    )
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    headers["smithy-protocol"] = "rpc-v2-cbor"
    headers["accept"] = "application/cbor"
    body: bytes | None = cbor.dumps(
        capo_comprehend.types.create_flywheel_request._serialize_cbor(input_)
    )
    headers["content-type"] = "application/cbor"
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


def create_flywheel(
    options: OperationOptions,
    input_: capo_comprehend.types.create_flywheel_request.CreateFlywheelRequest,
) -> tuple[
    capo_comprehend.types.create_flywheel_response.CreateFlywheelResponse,
    zapros.Response,
]:
    response = options.client.handler.handle(build_request(options, input_))
    try:
        if (
            response.status != 200
            or response.headers.get("smithy-protocol") != "rpc-v2-cbor"
        ):
            response.read()
            raise_error(response, handle_error)
        return handle_response(response), response
    except BaseException:
        response.close()
        raise


async def async_create_flywheel(
    options: AsyncOperationOptions,
    input_: capo_comprehend.types.create_flywheel_request.CreateFlywheelRequest,
) -> tuple[
    capo_comprehend.types.create_flywheel_response.CreateFlywheelResponse,
    zapros.Response,
]:
    response = await options.client.handler.ahandle(build_request(options, input_))
    try:
        if (
            response.status != 200
            or response.headers.get("smithy-protocol") != "rpc-v2-cbor"
        ):
            await response.aread()
            raise_error(response, handle_error)
        return await async_handle_response(response), response
    except BaseException:
        await response.aclose()
        raise
