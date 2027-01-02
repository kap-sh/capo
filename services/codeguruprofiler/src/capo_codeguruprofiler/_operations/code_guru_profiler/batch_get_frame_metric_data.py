"""Generated from Smithy shape ``com.amazonaws.codeguruprofiler#BatchGetFrameMetricData``."""

from __future__ import annotations

import json
from typing import Any
from urllib.parse import quote

import zapros
from typing_extensions import Never

import capo_codeguruprofiler._auth._signers
import capo_codeguruprofiler._auth._sigv4
import capo_codeguruprofiler._protocol.eventstream
import capo_codeguruprofiler.errors.internal_server_exception
import capo_codeguruprofiler.errors.resource_not_found_exception
import capo_codeguruprofiler.errors.throttling_exception
import capo_codeguruprofiler.errors.validation_exception
import capo_codeguruprofiler.types.batch_get_frame_metric_data_request
import capo_codeguruprofiler.types.batch_get_frame_metric_data_response
import capo_codeguruprofiler.types.frame_metric_data
import capo_codeguruprofiler.types.frame_metrics
import capo_codeguruprofiler.types.list_of_timestamps
import capo_codeguruprofiler.types.timestamp
import capo_codeguruprofiler.types.unprocessed_end_time_map
from capo_codeguruprofiler._protocol.errors import parse_error_metadata_json
from capo_codeguruprofiler._rule_engine._endpoint_rule_set import (
    EndpointParams,
    resolve,
)
from capo_codeguruprofiler._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_codeguruprofiler.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "InternalServerException":
            raise capo_codeguruprofiler.errors.internal_server_exception.InternalServerException._from_json(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_codeguruprofiler.errors.resource_not_found_exception.ResourceNotFoundException._from_json(
                data, message, response=response
            )
        case "ThrottlingException":
            raise capo_codeguruprofiler.errors.throttling_exception.ThrottlingException._from_json(
                data, message, response=response
            )
        case "ValidationException":
            raise capo_codeguruprofiler.errors.validation_exception.ValidationException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_codeguruprofiler.types.batch_get_frame_metric_data_response.BatchGetFrameMetricDataResponse:
    out: capo_codeguruprofiler.types.batch_get_frame_metric_data_response.BatchGetFrameMetricDataResponse = capo_codeguruprofiler.types.batch_get_frame_metric_data_response._deserialize_json(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_codeguruprofiler.types.batch_get_frame_metric_data_response.BatchGetFrameMetricDataResponse:
    out: capo_codeguruprofiler.types.batch_get_frame_metric_data_response.BatchGetFrameMetricDataResponse = capo_codeguruprofiler.types.batch_get_frame_metric_data_response._deserialize_json(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_codeguruprofiler._auth._signers.Signer | None:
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
            sigv4_config = capo_codeguruprofiler._auth._sigv4.build_sigv4_auth_scheme(
                "codeguru-profiler", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_codeguruprofiler._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_codeguruprofiler.types.batch_get_frame_metric_data_request.BatchGetFrameMetricDataRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    import capo_codeguruprofiler._protocol.serialize

    url = (
        endpoint.url.rstrip("/")
        + "/profilingGroups/{profilingGroupName}/frames/-/metrics"
    )
    url = url.replace(
        "{profilingGroupName}", quote(input_["profiling_group_name"], safe="")
    )
    params: list[tuple[str, str]] = []
    if "start_time" in input_:
        params.append(
            (
                "startTime",
                capo_codeguruprofiler._protocol.serialize.fmt_date_time(
                    input_["start_time"]
                ),
            )
        )
    if "end_time" in input_:
        params.append(
            (
                "endTime",
                capo_codeguruprofiler._protocol.serialize.fmt_date_time(
                    input_["end_time"]
                ),
            )
        )
    if "period" in input_:
        params.append(("period", input_["period"]))
    if "target_resolution" in input_:
        params.append(("targetResolution", input_["target_resolution"]))
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    body: bytes | None = json.dumps(
        capo_codeguruprofiler.types.batch_get_frame_metric_data_request._serialize_json(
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
        normalized_url, "POST", headers=headers, body=body, context={"signer": signer}
    )


def batch_get_frame_metric_data(
    options: OperationOptions,
    input_: capo_codeguruprofiler.types.batch_get_frame_metric_data_request.BatchGetFrameMetricDataRequest,
) -> tuple[
    capo_codeguruprofiler.types.batch_get_frame_metric_data_response.BatchGetFrameMetricDataResponse,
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


async def async_batch_get_frame_metric_data(
    options: AsyncOperationOptions,
    input_: capo_codeguruprofiler.types.batch_get_frame_metric_data_request.BatchGetFrameMetricDataRequest,
) -> tuple[
    capo_codeguruprofiler.types.batch_get_frame_metric_data_response.BatchGetFrameMetricDataResponse,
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
