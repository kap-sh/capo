"""Generated from Smithy shape ``com.amazonaws.snowball#CreateReturnShippingLabel``."""

from __future__ import annotations

from typing import Any

import zapros
from typing_extensions import Never

import capo_snowball._auth._signers
import capo_snowball._auth._sigv4
import capo_snowball._protocol.eventstream
import capo_snowball.errors.conflict_exception
import capo_snowball.errors.invalid_input_combination_exception
import capo_snowball.errors.invalid_job_state_exception
import capo_snowball.errors.invalid_resource_exception
import capo_snowball.errors.return_shipping_label_already_exists_exception
import capo_snowball.types.create_return_shipping_label_request
import capo_snowball.types.create_return_shipping_label_result
import capo_snowball.types.shipping_label_status
import capo_snowball.types.shipping_option
from capo_snowball._protocol import cbor
from capo_snowball._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_snowball._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_snowball.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data, code, message = cbor.parse_error(response)
    match code:
        case "ConflictException":
            raise capo_snowball.errors.conflict_exception.ConflictException._from_cbor(
                data, message, response=response
            )
        case "InvalidInputCombinationException":
            raise capo_snowball.errors.invalid_input_combination_exception.InvalidInputCombinationException._from_cbor(
                data, message, response=response
            )
        case "InvalidJobStateException":
            raise capo_snowball.errors.invalid_job_state_exception.InvalidJobStateException._from_cbor(
                data, message, response=response
            )
        case "InvalidResourceException":
            raise capo_snowball.errors.invalid_resource_exception.InvalidResourceException._from_cbor(
                data, message, response=response
            )
        case "ReturnShippingLabelAlreadyExistsException":
            raise capo_snowball.errors.return_shipping_label_already_exists_exception.ReturnShippingLabelAlreadyExistsException._from_cbor(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_snowball.types.create_return_shipping_label_result.CreateReturnShippingLabelResult:
    out: capo_snowball.types.create_return_shipping_label_result.CreateReturnShippingLabelResult = capo_snowball.types.create_return_shipping_label_result._deserialize_cbor(
        cbor.loads(response.read())
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_snowball.types.create_return_shipping_label_result.CreateReturnShippingLabelResult:
    out: capo_snowball.types.create_return_shipping_label_result.CreateReturnShippingLabelResult = capo_snowball.types.create_return_shipping_label_result._deserialize_cbor(
        cbor.loads(await response.aread())
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_snowball._auth._signers.Signer | None:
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
            sigv4_config = capo_snowball._auth._sigv4.build_sigv4_auth_scheme(
                "snowball", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_snowball._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_snowball.types.create_return_shipping_label_request.CreateReturnShippingLabelRequest,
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
        + "/service/AWSIESnowballJobManagementService/operation/CreateReturnShippingLabel"
    )
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    headers["smithy-protocol"] = "rpc-v2-cbor"
    headers["accept"] = "application/cbor"
    body: bytes | None = cbor.dumps(
        capo_snowball.types.create_return_shipping_label_request._serialize_cbor(input_)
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


def create_return_shipping_label(
    options: OperationOptions,
    input_: capo_snowball.types.create_return_shipping_label_request.CreateReturnShippingLabelRequest,
) -> tuple[
    capo_snowball.types.create_return_shipping_label_result.CreateReturnShippingLabelResult,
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


async def async_create_return_shipping_label(
    options: AsyncOperationOptions,
    input_: capo_snowball.types.create_return_shipping_label_request.CreateReturnShippingLabelRequest,
) -> tuple[
    capo_snowball.types.create_return_shipping_label_result.CreateReturnShippingLabelResult,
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
