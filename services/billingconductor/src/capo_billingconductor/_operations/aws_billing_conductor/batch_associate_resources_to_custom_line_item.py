"""Generated from Smithy shape ``com.amazonaws.billingconductor#BatchAssociateResourcesToCustomLineItem``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_billingconductor._auth._signers
import capo_billingconductor._auth._sigv4
import capo_billingconductor._protocol.eventstream
import capo_billingconductor.errors.access_denied_exception
import capo_billingconductor.errors.conflict_exception
import capo_billingconductor.errors.internal_server_exception
import capo_billingconductor.errors.resource_not_found_exception
import capo_billingconductor.errors.service_limit_exceeded_exception
import capo_billingconductor.errors.throttling_exception
import capo_billingconductor.errors.validation_exception
import capo_billingconductor.types.associate_resources_response_list
import capo_billingconductor.types.batch_associate_resources_to_custom_line_item_input
import capo_billingconductor.types.batch_associate_resources_to_custom_line_item_output
import capo_billingconductor.types.custom_line_item_batch_associations_list
import capo_billingconductor.types.custom_line_item_billing_period_range
from capo_billingconductor._protocol.errors import parse_error_metadata_json
from capo_billingconductor._rule_engine._endpoint_rule_set import (
    EndpointParams,
    resolve,
)
from capo_billingconductor._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_billingconductor.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_billingconductor.errors.access_denied_exception.AccessDeniedException._from_json(
                data, message, response=response
            )
        case "ConflictException":
            raise capo_billingconductor.errors.conflict_exception.ConflictException._from_json(
                data, message, response=response
            )
        case "InternalServerException":
            raise capo_billingconductor.errors.internal_server_exception.InternalServerException._from_json(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_billingconductor.errors.resource_not_found_exception.ResourceNotFoundException._from_json(
                data, message, response=response
            )
        case "ServiceLimitExceededException":
            raise capo_billingconductor.errors.service_limit_exceeded_exception.ServiceLimitExceededException._from_json(
                data, message, response=response
            )
        case "ThrottlingException":
            raise capo_billingconductor.errors.throttling_exception.ThrottlingException._from_json(
                data, message, response=response
            )
        case "ValidationException":
            raise capo_billingconductor.errors.validation_exception.ValidationException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_billingconductor.types.batch_associate_resources_to_custom_line_item_output.BatchAssociateResourcesToCustomLineItemOutput:
    out: capo_billingconductor.types.batch_associate_resources_to_custom_line_item_output.BatchAssociateResourcesToCustomLineItemOutput = capo_billingconductor.types.batch_associate_resources_to_custom_line_item_output._deserialize_json(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_billingconductor.types.batch_associate_resources_to_custom_line_item_output.BatchAssociateResourcesToCustomLineItemOutput:
    out: capo_billingconductor.types.batch_associate_resources_to_custom_line_item_output.BatchAssociateResourcesToCustomLineItemOutput = capo_billingconductor.types.batch_associate_resources_to_custom_line_item_output._deserialize_json(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_billingconductor._auth._signers.Signer | None:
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
            sigv4_config = capo_billingconductor._auth._sigv4.build_sigv4_auth_scheme(
                "billingconductor", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_billingconductor._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_billingconductor.types.batch_associate_resources_to_custom_line_item_input.BatchAssociateResourcesToCustomLineItemInput,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/batch-associate-resources-to-custom-line-item"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    body: bytes | None = json.dumps(
        capo_billingconductor.types.batch_associate_resources_to_custom_line_item_input._serialize_json(
            input_
        ),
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


def batch_associate_resources_to_custom_line_item(
    options: OperationOptions,
    input_: capo_billingconductor.types.batch_associate_resources_to_custom_line_item_input.BatchAssociateResourcesToCustomLineItemInput,
) -> tuple[
    capo_billingconductor.types.batch_associate_resources_to_custom_line_item_output.BatchAssociateResourcesToCustomLineItemOutput,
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


async def async_batch_associate_resources_to_custom_line_item(
    options: AsyncOperationOptions,
    input_: capo_billingconductor.types.batch_associate_resources_to_custom_line_item_input.BatchAssociateResourcesToCustomLineItemInput,
) -> tuple[
    capo_billingconductor.types.batch_associate_resources_to_custom_line_item_output.BatchAssociateResourcesToCustomLineItemOutput,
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
