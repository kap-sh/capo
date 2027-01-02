"""Generated from Smithy shape ``com.amazonaws.ssm#PutInventory``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_ssm._auth._signers
import capo_ssm._auth._sigv4
import capo_ssm._protocol.eventstream
import capo_ssm.errors.custom_schema_count_limit_exceeded_exception
import capo_ssm.errors.internal_server_error
import capo_ssm.errors.invalid_instance_id
import capo_ssm.errors.invalid_inventory_item_context_exception
import capo_ssm.errors.invalid_item_content_exception
import capo_ssm.errors.invalid_type_name_exception
import capo_ssm.errors.item_content_mismatch_exception
import capo_ssm.errors.item_size_limit_exceeded_exception
import capo_ssm.errors.sub_type_count_limit_exceeded_exception
import capo_ssm.errors.total_size_limit_exceeded_exception
import capo_ssm.errors.unsupported_inventory_item_context_exception
import capo_ssm.errors.unsupported_inventory_schema_version_exception
import capo_ssm.types.inventory_item_list
import capo_ssm.types.put_inventory_request
import capo_ssm.types.put_inventory_result
from capo_ssm._protocol.errors import parse_error_metadata_json
from capo_ssm._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_ssm._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_ssm.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "CustomSchemaCountLimitExceededException":
            raise capo_ssm.errors.custom_schema_count_limit_exceeded_exception.CustomSchemaCountLimitExceededException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InternalServerError":
            raise capo_ssm.errors.internal_server_error.InternalServerError._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidInstanceId":
            raise capo_ssm.errors.invalid_instance_id.InvalidInstanceId._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidInventoryItemContextException":
            raise capo_ssm.errors.invalid_inventory_item_context_exception.InvalidInventoryItemContextException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidItemContentException":
            raise capo_ssm.errors.invalid_item_content_exception.InvalidItemContentException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidTypeNameException":
            raise capo_ssm.errors.invalid_type_name_exception.InvalidTypeNameException._from_aws_json_1_1(
                data, message, response=response
            )
        case "ItemContentMismatchException":
            raise capo_ssm.errors.item_content_mismatch_exception.ItemContentMismatchException._from_aws_json_1_1(
                data, message, response=response
            )
        case "ItemSizeLimitExceededException":
            raise capo_ssm.errors.item_size_limit_exceeded_exception.ItemSizeLimitExceededException._from_aws_json_1_1(
                data, message, response=response
            )
        case "SubTypeCountLimitExceededException":
            raise capo_ssm.errors.sub_type_count_limit_exceeded_exception.SubTypeCountLimitExceededException._from_aws_json_1_1(
                data, message, response=response
            )
        case "TotalSizeLimitExceededException":
            raise capo_ssm.errors.total_size_limit_exceeded_exception.TotalSizeLimitExceededException._from_aws_json_1_1(
                data, message, response=response
            )
        case "UnsupportedInventoryItemContextException":
            raise capo_ssm.errors.unsupported_inventory_item_context_exception.UnsupportedInventoryItemContextException._from_aws_json_1_1(
                data, message, response=response
            )
        case "UnsupportedInventorySchemaVersionException":
            raise capo_ssm.errors.unsupported_inventory_schema_version_exception.UnsupportedInventorySchemaVersionException._from_aws_json_1_1(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_ssm.types.put_inventory_result.PutInventoryResult:
    out: capo_ssm.types.put_inventory_result.PutInventoryResult = (
        capo_ssm.types.put_inventory_result._deserialize_aws_json_1_1(
            json.loads(response.read() or b"{}")
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_ssm.types.put_inventory_result.PutInventoryResult:
    out: capo_ssm.types.put_inventory_result.PutInventoryResult = (
        capo_ssm.types.put_inventory_result._deserialize_aws_json_1_1(
            json.loads(await response.aread() or b"{}")
        )
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_ssm._auth._signers.Signer | None:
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
            sigv4_config = capo_ssm._auth._sigv4.build_sigv4_auth_scheme(
                "ssm", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_ssm._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_ssm.types.put_inventory_request.PutInventoryRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    headers["X-Amz-Target"] = "AmazonSSM.PutInventory"
    body: bytes | None = json.dumps(
        capo_ssm.types.put_inventory_request._serialize_aws_json_1_1(input_),
        allow_nan=False,
    ).encode()
    headers["content-type"] = "application/x-amz-json-1.1"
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


def put_inventory(
    options: OperationOptions,
    input_: capo_ssm.types.put_inventory_request.PutInventoryRequest,
) -> tuple[capo_ssm.types.put_inventory_result.PutInventoryResult, zapros.Response]:
    response = options.client.handler.handle(build_request(options, input_))
    try:
        if response.status >= 300:
            response.read()
            raise_error(response, handle_error)
        return handle_response(response), response
    except BaseException:
        response.close()
        raise


async def async_put_inventory(
    options: AsyncOperationOptions,
    input_: capo_ssm.types.put_inventory_request.PutInventoryRequest,
) -> tuple[capo_ssm.types.put_inventory_result.PutInventoryResult, zapros.Response]:
    response = await options.client.handler.ahandle(build_request(options, input_))
    try:
        if response.status >= 300:
            await response.aread()
            raise_error(response, handle_error)
        return await async_handle_response(response), response
    except BaseException:
        await response.aclose()
        raise
