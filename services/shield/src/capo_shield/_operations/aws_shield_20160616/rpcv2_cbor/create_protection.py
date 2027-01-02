"""Generated from Smithy shape ``com.amazonaws.shield#CreateProtection``."""

from __future__ import annotations

from typing import Any

import zapros
from typing_extensions import Never

import capo_shield._auth._signers
import capo_shield._auth._sigv4
import capo_shield._protocol.eventstream
import capo_shield.errors.internal_error_exception
import capo_shield.errors.invalid_operation_exception
import capo_shield.errors.invalid_parameter_exception
import capo_shield.errors.invalid_resource_exception
import capo_shield.errors.limits_exceeded_exception
import capo_shield.errors.optimistic_lock_exception
import capo_shield.errors.resource_already_exists_exception
import capo_shield.errors.resource_not_found_exception
import capo_shield.types.create_protection_request
import capo_shield.types.create_protection_response
import capo_shield.types.tag_list
from capo_shield._protocol import cbor
from capo_shield._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_shield._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_shield.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data, code, message = cbor.parse_error(response)
    match code:
        case "InternalErrorException":
            raise capo_shield.errors.internal_error_exception.InternalErrorException._from_cbor(
                data, message, response=response
            )
        case "InvalidOperationException":
            raise capo_shield.errors.invalid_operation_exception.InvalidOperationException._from_cbor(
                data, message, response=response
            )
        case "InvalidParameterException":
            raise capo_shield.errors.invalid_parameter_exception.InvalidParameterException._from_cbor(
                data, message, response=response
            )
        case "InvalidResourceException":
            raise capo_shield.errors.invalid_resource_exception.InvalidResourceException._from_cbor(
                data, message, response=response
            )
        case "LimitsExceededException":
            raise capo_shield.errors.limits_exceeded_exception.LimitsExceededException._from_cbor(
                data, message, response=response
            )
        case "OptimisticLockException":
            raise capo_shield.errors.optimistic_lock_exception.OptimisticLockException._from_cbor(
                data, message, response=response
            )
        case "ResourceAlreadyExistsException":
            raise capo_shield.errors.resource_already_exists_exception.ResourceAlreadyExistsException._from_cbor(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_shield.errors.resource_not_found_exception.ResourceNotFoundException._from_cbor(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_shield.types.create_protection_response.CreateProtectionResponse:
    out: capo_shield.types.create_protection_response.CreateProtectionResponse = (
        capo_shield.types.create_protection_response._deserialize_cbor(
            cbor.loads(response.read())
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_shield.types.create_protection_response.CreateProtectionResponse:
    out: capo_shield.types.create_protection_response.CreateProtectionResponse = (
        capo_shield.types.create_protection_response._deserialize_cbor(
            cbor.loads(await response.aread())
        )
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_shield._auth._signers.Signer | None:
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
            sigv4_config = capo_shield._auth._sigv4.build_sigv4_auth_scheme(
                "shield", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_shield._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_shield.types.create_protection_request.CreateProtectionRequest,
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
        + "/service/AWSShield_20160616/operation/CreateProtection"
    )
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    headers["smithy-protocol"] = "rpc-v2-cbor"
    headers["accept"] = "application/cbor"
    body: bytes | None = cbor.dumps(
        capo_shield.types.create_protection_request._serialize_cbor(input_)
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


def create_protection(
    options: OperationOptions,
    input_: capo_shield.types.create_protection_request.CreateProtectionRequest,
) -> tuple[
    capo_shield.types.create_protection_response.CreateProtectionResponse,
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


async def async_create_protection(
    options: AsyncOperationOptions,
    input_: capo_shield.types.create_protection_request.CreateProtectionRequest,
) -> tuple[
    capo_shield.types.create_protection_response.CreateProtectionResponse,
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
