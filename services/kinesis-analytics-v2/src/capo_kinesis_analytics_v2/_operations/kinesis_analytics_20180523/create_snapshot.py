"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#CreateSnapshot``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_kinesis_analytics_v2._auth._signers
import capo_kinesis_analytics_v2._auth._sigv4
import capo_kinesis_analytics_v2._protocol.eventstream
import capo_kinesis_analytics_v2.errors.concurrent_modification_exception
import capo_kinesis_analytics_v2.errors.invalid_application_configuration_exception
import capo_kinesis_analytics_v2.errors.invalid_argument_exception
import capo_kinesis_analytics_v2.errors.limit_exceeded_exception
import capo_kinesis_analytics_v2.errors.resource_in_use_exception
import capo_kinesis_analytics_v2.errors.too_many_tags_exception
import capo_kinesis_analytics_v2.errors.unsupported_operation_exception
import capo_kinesis_analytics_v2.types.create_snapshot_request
import capo_kinesis_analytics_v2.types.create_snapshot_response
import capo_kinesis_analytics_v2.types.snapshot_operation_status
import capo_kinesis_analytics_v2.types.snapshot_status
import capo_kinesis_analytics_v2.types.tags
from capo_kinesis_analytics_v2._protocol.errors import parse_error_metadata_json
from capo_kinesis_analytics_v2._rule_engine._endpoint_rule_set import (
    EndpointParams,
    resolve,
)
from capo_kinesis_analytics_v2._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_kinesis_analytics_v2.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "ConcurrentModificationException":
            raise capo_kinesis_analytics_v2.errors.concurrent_modification_exception.ConcurrentModificationException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidApplicationConfigurationException":
            raise capo_kinesis_analytics_v2.errors.invalid_application_configuration_exception.InvalidApplicationConfigurationException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidArgumentException":
            raise capo_kinesis_analytics_v2.errors.invalid_argument_exception.InvalidArgumentException._from_aws_json_1_1(
                data, message, response=response
            )
        case "LimitExceededException":
            raise capo_kinesis_analytics_v2.errors.limit_exceeded_exception.LimitExceededException._from_aws_json_1_1(
                data, message, response=response
            )
        case "ResourceInUseException":
            raise capo_kinesis_analytics_v2.errors.resource_in_use_exception.ResourceInUseException._from_aws_json_1_1(
                data, message, response=response
            )
        case "TooManyTagsException":
            raise capo_kinesis_analytics_v2.errors.too_many_tags_exception.TooManyTagsException._from_aws_json_1_1(
                data, message, response=response
            )
        case "UnsupportedOperationException":
            raise capo_kinesis_analytics_v2.errors.unsupported_operation_exception.UnsupportedOperationException._from_aws_json_1_1(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_kinesis_analytics_v2.types.create_snapshot_response.CreateSnapshotResponse:
    out: capo_kinesis_analytics_v2.types.create_snapshot_response.CreateSnapshotResponse = capo_kinesis_analytics_v2.types.create_snapshot_response._deserialize_aws_json_1_1(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_kinesis_analytics_v2.types.create_snapshot_response.CreateSnapshotResponse:
    out: capo_kinesis_analytics_v2.types.create_snapshot_response.CreateSnapshotResponse = capo_kinesis_analytics_v2.types.create_snapshot_response._deserialize_aws_json_1_1(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_kinesis_analytics_v2._auth._signers.Signer | None:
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
            sigv4_config = (
                capo_kinesis_analytics_v2._auth._sigv4.build_sigv4_auth_scheme(
                    "kinesisanalytics", options.region, endpoint_scheme
                )
            )
            if sigv4_config is not None:
                return capo_kinesis_analytics_v2._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_kinesis_analytics_v2.types.create_snapshot_request.CreateSnapshotRequest,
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
    headers["X-Amz-Target"] = "KinesisAnalytics_20180523.CreateSnapshot"
    body: bytes | None = json.dumps(
        capo_kinesis_analytics_v2.types.create_snapshot_request._serialize_aws_json_1_1(
            input_
        ),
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


def create_snapshot(
    options: OperationOptions,
    input_: capo_kinesis_analytics_v2.types.create_snapshot_request.CreateSnapshotRequest,
) -> tuple[
    capo_kinesis_analytics_v2.types.create_snapshot_response.CreateSnapshotResponse,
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


async def async_create_snapshot(
    options: AsyncOperationOptions,
    input_: capo_kinesis_analytics_v2.types.create_snapshot_request.CreateSnapshotRequest,
) -> tuple[
    capo_kinesis_analytics_v2.types.create_snapshot_response.CreateSnapshotResponse,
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
