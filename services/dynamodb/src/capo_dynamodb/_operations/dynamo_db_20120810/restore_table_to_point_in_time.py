"""Generated from Smithy shape ``com.amazonaws.dynamodb#RestoreTableToPointInTime``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_dynamodb._auth._signers
import capo_dynamodb._auth._sigv4
import capo_dynamodb._protocol.eventstream
import capo_dynamodb.errors.internal_server_error
import capo_dynamodb.errors.invalid_endpoint_exception
import capo_dynamodb.errors.invalid_restore_time_exception
import capo_dynamodb.errors.limit_exceeded_exception
import capo_dynamodb.errors.point_in_time_recovery_unavailable_exception
import capo_dynamodb.errors.table_already_exists_exception
import capo_dynamodb.errors.table_in_use_exception
import capo_dynamodb.errors.table_not_found_exception
import capo_dynamodb.types.billing_mode
import capo_dynamodb.types.date
import capo_dynamodb.types.global_secondary_index_list
import capo_dynamodb.types.local_secondary_index_list
import capo_dynamodb.types.on_demand_throughput
import capo_dynamodb.types.provisioned_throughput
import capo_dynamodb.types.restore_table_to_point_in_time_input
import capo_dynamodb.types.restore_table_to_point_in_time_output
import capo_dynamodb.types.sse_specification
import capo_dynamodb.types.table_description
import capo_dynamodb.types.vector_index_list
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
        case "InternalServerError":
            raise capo_dynamodb.errors.internal_server_error.InternalServerError._from_aws_json_1_0(
                data, message, response=response
            )
        case "InvalidEndpointException":
            raise capo_dynamodb.errors.invalid_endpoint_exception.InvalidEndpointException._from_aws_json_1_0(
                data, message, response=response
            )
        case "InvalidRestoreTimeException":
            raise capo_dynamodb.errors.invalid_restore_time_exception.InvalidRestoreTimeException._from_aws_json_1_0(
                data, message, response=response
            )
        case "LimitExceededException":
            raise capo_dynamodb.errors.limit_exceeded_exception.LimitExceededException._from_aws_json_1_0(
                data, message, response=response
            )
        case "PointInTimeRecoveryUnavailableException":
            raise capo_dynamodb.errors.point_in_time_recovery_unavailable_exception.PointInTimeRecoveryUnavailableException._from_aws_json_1_0(
                data, message, response=response
            )
        case "TableAlreadyExistsException":
            raise capo_dynamodb.errors.table_already_exists_exception.TableAlreadyExistsException._from_aws_json_1_0(
                data, message, response=response
            )
        case "TableInUseException":
            raise capo_dynamodb.errors.table_in_use_exception.TableInUseException._from_aws_json_1_0(
                data, message, response=response
            )
        case "TableNotFoundException":
            raise capo_dynamodb.errors.table_not_found_exception.TableNotFoundException._from_aws_json_1_0(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_dynamodb.types.restore_table_to_point_in_time_output.RestoreTableToPointInTimeOutput:
    out: capo_dynamodb.types.restore_table_to_point_in_time_output.RestoreTableToPointInTimeOutput = capo_dynamodb.types.restore_table_to_point_in_time_output._deserialize_aws_json_1_0(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_dynamodb.types.restore_table_to_point_in_time_output.RestoreTableToPointInTimeOutput:
    out: capo_dynamodb.types.restore_table_to_point_in_time_output.RestoreTableToPointInTimeOutput = capo_dynamodb.types.restore_table_to_point_in_time_output._deserialize_aws_json_1_0(
        json.loads(await response.aread() or b"{}")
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
    input_: capo_dynamodb.types.restore_table_to_point_in_time_input.RestoreTableToPointInTimeInput,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
            AccountId=options.account_id,
            AccountIdEndpointMode=options.account_id_endpoint_mode,
            ResourceArn=input_.get("target_table_name"),
            ResourceArnList=options.resource_arn_list,
            IsSearchOperation=options.is_search_operation,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    headers["X-Amz-Target"] = "DynamoDB_20120810.RestoreTableToPointInTime"
    body: bytes | None = json.dumps(
        capo_dynamodb.types.restore_table_to_point_in_time_input._serialize_aws_json_1_0(
            input_
        ),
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


def restore_table_to_point_in_time(
    options: OperationOptions,
    input_: capo_dynamodb.types.restore_table_to_point_in_time_input.RestoreTableToPointInTimeInput,
) -> tuple[
    capo_dynamodb.types.restore_table_to_point_in_time_output.RestoreTableToPointInTimeOutput,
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


async def async_restore_table_to_point_in_time(
    options: AsyncOperationOptions,
    input_: capo_dynamodb.types.restore_table_to_point_in_time_input.RestoreTableToPointInTimeInput,
) -> tuple[
    capo_dynamodb.types.restore_table_to_point_in_time_output.RestoreTableToPointInTimeOutput,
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
