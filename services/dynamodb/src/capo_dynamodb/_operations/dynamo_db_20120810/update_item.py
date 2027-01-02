"""Generated from Smithy shape ``com.amazonaws.dynamodb#UpdateItem``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_dynamodb._auth._signers
import capo_dynamodb._auth._sigv4
import capo_dynamodb._protocol.eventstream
import capo_dynamodb.errors.conditional_check_failed_exception
import capo_dynamodb.errors.internal_server_error
import capo_dynamodb.errors.invalid_endpoint_exception
import capo_dynamodb.errors.item_collection_size_limit_exceeded_exception
import capo_dynamodb.errors.provisioned_throughput_exceeded_exception
import capo_dynamodb.errors.replicated_write_conflict_exception
import capo_dynamodb.errors.request_limit_exceeded
import capo_dynamodb.errors.resource_not_found_exception
import capo_dynamodb.errors.throttling_exception
import capo_dynamodb.errors.transaction_conflict_exception
import capo_dynamodb.types.attribute_map
import capo_dynamodb.types.attribute_updates
import capo_dynamodb.types.conditional_operator
import capo_dynamodb.types.consumed_capacity
import capo_dynamodb.types.expected_attribute_map
import capo_dynamodb.types.expression_attribute_name_map
import capo_dynamodb.types.expression_attribute_value_map
import capo_dynamodb.types.item_collection_metrics
import capo_dynamodb.types.key
import capo_dynamodb.types.return_consumed_capacity
import capo_dynamodb.types.return_item_collection_metrics
import capo_dynamodb.types.return_value
import capo_dynamodb.types.return_values_on_condition_check_failure
import capo_dynamodb.types.update_item_input
import capo_dynamodb.types.update_item_output
from capo_dynamodb._protocol.errors import parse_error_metadata_json
from capo_dynamodb._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_dynamodb._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_dynamodb.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "ConditionalCheckFailedException":
            raise capo_dynamodb.errors.conditional_check_failed_exception.ConditionalCheckFailedException._from_aws_json_1_0(
                data, message, response=response
            )
        case "InternalServerError":
            raise capo_dynamodb.errors.internal_server_error.InternalServerError._from_aws_json_1_0(
                data, message, response=response
            )
        case "InvalidEndpointException":
            raise capo_dynamodb.errors.invalid_endpoint_exception.InvalidEndpointException._from_aws_json_1_0(
                data, message, response=response
            )
        case "ItemCollectionSizeLimitExceededException":
            raise capo_dynamodb.errors.item_collection_size_limit_exceeded_exception.ItemCollectionSizeLimitExceededException._from_aws_json_1_0(
                data, message, response=response
            )
        case "ProvisionedThroughputExceededException":
            raise capo_dynamodb.errors.provisioned_throughput_exceeded_exception.ProvisionedThroughputExceededException._from_aws_json_1_0(
                data, message, response=response
            )
        case "ReplicatedWriteConflictException":
            raise capo_dynamodb.errors.replicated_write_conflict_exception.ReplicatedWriteConflictException._from_aws_json_1_0(
                data, message, response=response
            )
        case "RequestLimitExceeded":
            raise capo_dynamodb.errors.request_limit_exceeded.RequestLimitExceeded._from_aws_json_1_0(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_dynamodb.errors.resource_not_found_exception.ResourceNotFoundException._from_aws_json_1_0(
                data, message, response=response
            )
        case "ThrottlingException":
            raise capo_dynamodb.errors.throttling_exception.ThrottlingException._from_aws_json_1_0(
                data, message, response=response
            )
        case "TransactionConflictException":
            raise capo_dynamodb.errors.transaction_conflict_exception.TransactionConflictException._from_aws_json_1_0(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_dynamodb.types.update_item_output.UpdateItemOutput:
    out: capo_dynamodb.types.update_item_output.UpdateItemOutput = (
        capo_dynamodb.types.update_item_output._deserialize_aws_json_1_0(
            json.loads(response.read() or b"{}")
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_dynamodb.types.update_item_output.UpdateItemOutput:
    out: capo_dynamodb.types.update_item_output.UpdateItemOutput = (
        capo_dynamodb.types.update_item_output._deserialize_aws_json_1_0(
            json.loads(await response.aread() or b"{}")
        )
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_dynamodb._auth._signers.Signer | None:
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
            sigv4_config = capo_dynamodb._auth._sigv4.build_sigv4_auth_scheme(
                "dynamodb", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_dynamodb._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_dynamodb.types.update_item_input.UpdateItemInput,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
            AccountId=options.account_id,
            AccountIdEndpointMode=options.account_id_endpoint_mode,
            ResourceArn=input_.get("table_name"),
            ResourceArnList=options.resource_arn_list,
            IsSearchOperation=options.is_search_operation,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    headers["X-Amz-Target"] = "DynamoDB_20120810.UpdateItem"
    body: bytes | None = json.dumps(
        capo_dynamodb.types.update_item_input._serialize_aws_json_1_0(input_),
        allow_nan=False,
    ).encode()
    headers["content-type"] = "application/x-amz-json-1.0"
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


def update_item(
    options: OperationOptions,
    input_: capo_dynamodb.types.update_item_input.UpdateItemInput,
) -> tuple[capo_dynamodb.types.update_item_output.UpdateItemOutput, zapros.Response]:
    response = options.client.handler.handle(build_request(options, input_))
    try:
        if response.status >= 300:
            response.read()
            raise_error(response, handle_error)
        return handle_response(response), response
    except BaseException:
        response.close()
        raise


async def async_update_item(
    options: AsyncOperationOptions,
    input_: capo_dynamodb.types.update_item_input.UpdateItemInput,
) -> tuple[capo_dynamodb.types.update_item_output.UpdateItemOutput, zapros.Response]:
    response = await options.client.handler.ahandle(build_request(options, input_))
    try:
        if response.status >= 300:
            await response.aread()
            raise_error(response, handle_error)
        return await async_handle_response(response), response
    except BaseException:
        await response.aclose()
        raise
