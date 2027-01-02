"""Generated from Smithy shape ``com.amazonaws.directconnect#AllocateTransitVirtualInterface``."""

from __future__ import annotations

from typing import Any

import zapros
from typing_extensions import Never

import capo_direct_connect._auth._signers
import capo_direct_connect._auth._sigv4
import capo_direct_connect._protocol.eventstream
import capo_direct_connect.errors.direct_connect_client_exception
import capo_direct_connect.errors.direct_connect_server_exception
import capo_direct_connect.errors.duplicate_tag_keys_exception
import capo_direct_connect.errors.limit_exceeded_exception
import capo_direct_connect.errors.too_many_tags_exception
import capo_direct_connect.types.allocate_transit_virtual_interface_request
import capo_direct_connect.types.allocate_transit_virtual_interface_result
import capo_direct_connect.types.new_transit_virtual_interface_allocation
import capo_direct_connect.types.virtual_interface
from capo_direct_connect._protocol import cbor
from capo_direct_connect._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_direct_connect._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_direct_connect.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data, code, message = cbor.parse_error(response)
    match code:
        case "DirectConnectClientException":
            raise capo_direct_connect.errors.direct_connect_client_exception.DirectConnectClientException._from_cbor(
                data, message, response=response
            )
        case "DirectConnectServerException":
            raise capo_direct_connect.errors.direct_connect_server_exception.DirectConnectServerException._from_cbor(
                data, message, response=response
            )
        case "DuplicateTagKeysException":
            raise capo_direct_connect.errors.duplicate_tag_keys_exception.DuplicateTagKeysException._from_cbor(
                data, message, response=response
            )
        case "LimitExceededException":
            raise capo_direct_connect.errors.limit_exceeded_exception.LimitExceededException._from_cbor(
                data, message, response=response
            )
        case "TooManyTagsException":
            raise capo_direct_connect.errors.too_many_tags_exception.TooManyTagsException._from_cbor(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_direct_connect.types.allocate_transit_virtual_interface_result.AllocateTransitVirtualInterfaceResult:
    out: capo_direct_connect.types.allocate_transit_virtual_interface_result.AllocateTransitVirtualInterfaceResult = capo_direct_connect.types.allocate_transit_virtual_interface_result._deserialize_cbor(
        cbor.loads(response.read())
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_direct_connect.types.allocate_transit_virtual_interface_result.AllocateTransitVirtualInterfaceResult:
    out: capo_direct_connect.types.allocate_transit_virtual_interface_result.AllocateTransitVirtualInterfaceResult = capo_direct_connect.types.allocate_transit_virtual_interface_result._deserialize_cbor(
        cbor.loads(await response.aread())
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_direct_connect._auth._signers.Signer | None:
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
            sigv4_config = capo_direct_connect._auth._sigv4.build_sigv4_auth_scheme(
                "directconnect", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_direct_connect._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_direct_connect.types.allocate_transit_virtual_interface_request.AllocateTransitVirtualInterfaceRequest,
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
        + "/service/OvertureService/operation/AllocateTransitVirtualInterface"
    )
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    headers["smithy-protocol"] = "rpc-v2-cbor"
    headers["accept"] = "application/cbor"
    body: bytes | None = cbor.dumps(
        capo_direct_connect.types.allocate_transit_virtual_interface_request._serialize_cbor(
            input_
        )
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


def allocate_transit_virtual_interface(
    options: OperationOptions,
    input_: capo_direct_connect.types.allocate_transit_virtual_interface_request.AllocateTransitVirtualInterfaceRequest,
) -> tuple[
    capo_direct_connect.types.allocate_transit_virtual_interface_result.AllocateTransitVirtualInterfaceResult,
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


async def async_allocate_transit_virtual_interface(
    options: AsyncOperationOptions,
    input_: capo_direct_connect.types.allocate_transit_virtual_interface_request.AllocateTransitVirtualInterfaceRequest,
) -> tuple[
    capo_direct_connect.types.allocate_transit_virtual_interface_result.AllocateTransitVirtualInterfaceResult,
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
