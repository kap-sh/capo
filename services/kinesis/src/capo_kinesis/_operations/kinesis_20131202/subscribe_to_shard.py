"""Generated from Smithy shape ``com.amazonaws.kinesis#SubscribeToShard``."""

from __future__ import annotations

import functools
import json
from typing import Any, cast

import zapros
from typing_extensions import Never

import capo_kinesis._auth._signers
import capo_kinesis._auth._sigv4
import capo_kinesis._iter
import capo_kinesis._protocol.eventstream
import capo_kinesis.errors.access_denied_exception
import capo_kinesis.errors.dry_run_operation_exception
import capo_kinesis.errors.invalid_argument_exception
import capo_kinesis.errors.limit_exceeded_exception
import capo_kinesis.errors.resource_in_use_exception
import capo_kinesis.errors.resource_not_found_exception
import capo_kinesis.types.starting_position
import capo_kinesis.types.subscribe_to_shard_event_stream
import capo_kinesis.types.subscribe_to_shard_input
import capo_kinesis.types.subscribe_to_shard_output
from capo_kinesis._protocol.errors import parse_error_metadata_json
from capo_kinesis._protocol.eventstream import (
    MessageDecoder,
    async_read_messages,
    read_messages,
)
from capo_kinesis._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_kinesis._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_kinesis.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_kinesis.errors.access_denied_exception.AccessDeniedException._from_aws_json_1_1(
                data, message, response=response
            )
        case "DryRunOperationException":
            raise capo_kinesis.errors.dry_run_operation_exception.DryRunOperationException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidArgumentException":
            raise capo_kinesis.errors.invalid_argument_exception.InvalidArgumentException._from_aws_json_1_1(
                data, message, response=response
            )
        case "LimitExceededException":
            raise capo_kinesis.errors.limit_exceeded_exception.LimitExceededException._from_aws_json_1_1(
                data, message, response=response
            )
        case "ResourceInUseException":
            raise capo_kinesis.errors.resource_in_use_exception.ResourceInUseException._from_aws_json_1_1(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_kinesis.errors.resource_not_found_exception.ResourceNotFoundException._from_aws_json_1_1(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_kinesis.types.subscribe_to_shard_output.SubscribeToShardOutput:
    _decoder = MessageDecoder()
    _messages = read_messages(response.iter_bytes(), _decoder)
    out: capo_kinesis.types.subscribe_to_shard_output.SubscribeToShardOutput = {}  # type: ignore[typeddict-item]
    out["event_stream"] = cast(
        Any,
        capo_kinesis._iter.map_sync_iterator(
            _messages,
            functools.partial(
                capo_kinesis.types.subscribe_to_shard_event_stream._deserialize_event_aws_json_1_1,
                response=response,
            ),
        ),
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_kinesis.types.subscribe_to_shard_output.SubscribeToShardOutput:
    _decoder = MessageDecoder()
    _messages = async_read_messages(response.async_iter_bytes(), _decoder)
    out: capo_kinesis.types.subscribe_to_shard_output.SubscribeToShardOutput = {}  # type: ignore[typeddict-item]
    out["event_stream"] = cast(
        Any,
        capo_kinesis._iter.map_async_iterator(
            _messages,
            functools.partial(
                capo_kinesis.types.subscribe_to_shard_event_stream._deserialize_event_aws_json_1_1,
                response=response,
            ),
        ),
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_kinesis._auth._signers.Signer | None:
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
            sigv4_config = capo_kinesis._auth._sigv4.build_sigv4_auth_scheme(
                "kinesis", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_kinesis._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_kinesis.types.subscribe_to_shard_input.SubscribeToShardInput,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
            OperationType="data",
            StreamId=input_.get("stream_id"),
            StreamARN=options.stream_arn,
            ConsumerARN=input_.get("consumer_arn"),
            ResourceARN=options.resource_arn,
            ChannelARN=options.channel_arn,
            QueueARN=options.queue_arn,
            ResourceType=options.resource_type,
            AccountId=options.account_id,
            AccountIdEndpointMode=options.account_id_endpoint_mode,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    headers["X-Amz-Target"] = "Kinesis_20131202.SubscribeToShard"
    body: bytes | None = json.dumps(
        capo_kinesis.types.subscribe_to_shard_input._serialize_aws_json_1_1(input_),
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
        normalized_url,
        "POST",
        headers=headers,
        body=body,
        context={
            "signer": signer,
            "handler_overrides": {"network": {"http1": False, "http2": True}},
        },
    )


def subscribe_to_shard(
    options: OperationOptions,
    input_: capo_kinesis.types.subscribe_to_shard_input.SubscribeToShardInput,
) -> tuple[
    capo_kinesis.types.subscribe_to_shard_output.SubscribeToShardOutput, zapros.Response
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


async def async_subscribe_to_shard(
    options: AsyncOperationOptions,
    input_: capo_kinesis.types.subscribe_to_shard_input.SubscribeToShardInput,
) -> tuple[
    capo_kinesis.types.subscribe_to_shard_output.SubscribeToShardOutput, zapros.Response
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
