"""Generated from Smithy shape ``com.amazonaws.servicecatalog#AssociateTagOptionWithResource``."""

from __future__ import annotations

from typing import Any

import zapros
from typing_extensions import Never

import capo_service_catalog._auth._signers
import capo_service_catalog._auth._sigv4
import capo_service_catalog._protocol.eventstream
import capo_service_catalog.errors.duplicate_resource_exception
import capo_service_catalog.errors.invalid_parameters_exception
import capo_service_catalog.errors.invalid_state_exception
import capo_service_catalog.errors.limit_exceeded_exception
import capo_service_catalog.errors.resource_not_found_exception
import capo_service_catalog.errors.tag_option_not_migrated_exception
import capo_service_catalog.types.associate_tag_option_with_resource_input
import capo_service_catalog.types.associate_tag_option_with_resource_output
from capo_service_catalog._protocol import cbor
from capo_service_catalog._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_service_catalog._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_service_catalog.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data, code, message = cbor.parse_error(response)
    match code:
        case "DuplicateResourceException":
            raise capo_service_catalog.errors.duplicate_resource_exception.DuplicateResourceException._from_cbor(
                data, message, response=response
            )
        case "InvalidParametersException":
            raise capo_service_catalog.errors.invalid_parameters_exception.InvalidParametersException._from_cbor(
                data, message, response=response
            )
        case "InvalidStateException":
            raise capo_service_catalog.errors.invalid_state_exception.InvalidStateException._from_cbor(
                data, message, response=response
            )
        case "LimitExceededException":
            raise capo_service_catalog.errors.limit_exceeded_exception.LimitExceededException._from_cbor(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_service_catalog.errors.resource_not_found_exception.ResourceNotFoundException._from_cbor(
                data, message, response=response
            )
        case "TagOptionNotMigratedException":
            raise capo_service_catalog.errors.tag_option_not_migrated_exception.TagOptionNotMigratedException._from_cbor(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_service_catalog.types.associate_tag_option_with_resource_output.AssociateTagOptionWithResourceOutput:
    out: capo_service_catalog.types.associate_tag_option_with_resource_output.AssociateTagOptionWithResourceOutput = {}  # type: ignore[typeddict-item]
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_service_catalog.types.associate_tag_option_with_resource_output.AssociateTagOptionWithResourceOutput:
    out: capo_service_catalog.types.associate_tag_option_with_resource_output.AssociateTagOptionWithResourceOutput = {}  # type: ignore[typeddict-item]
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_service_catalog._auth._signers.Signer | None:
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
            sigv4_config = capo_service_catalog._auth._sigv4.build_sigv4_auth_scheme(
                "servicecatalog", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_service_catalog._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_service_catalog.types.associate_tag_option_with_resource_input.AssociateTagOptionWithResourceInput,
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
        + "/service/AWS242ServiceCatalogService/operation/AssociateTagOptionWithResource"
    )
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    headers["smithy-protocol"] = "rpc-v2-cbor"
    headers["accept"] = "application/cbor"
    body: bytes | None = cbor.dumps(
        capo_service_catalog.types.associate_tag_option_with_resource_input._serialize_cbor(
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


def associate_tag_option_with_resource(
    options: OperationOptions,
    input_: capo_service_catalog.types.associate_tag_option_with_resource_input.AssociateTagOptionWithResourceInput,
) -> tuple[
    capo_service_catalog.types.associate_tag_option_with_resource_output.AssociateTagOptionWithResourceOutput,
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


async def async_associate_tag_option_with_resource(
    options: AsyncOperationOptions,
    input_: capo_service_catalog.types.associate_tag_option_with_resource_input.AssociateTagOptionWithResourceInput,
) -> tuple[
    capo_service_catalog.types.associate_tag_option_with_resource_output.AssociateTagOptionWithResourceOutput,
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
