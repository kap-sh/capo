"""Generated from Smithy shape ``com.amazonaws.kinesisvideoarchivedmedia#GetHLSStreamingSessionURL``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_kinesis_video_archived_media._auth._signers
import capo_kinesis_video_archived_media._auth._sigv4
import capo_kinesis_video_archived_media._protocol.eventstream
import capo_kinesis_video_archived_media.errors.client_limit_exceeded_exception
import capo_kinesis_video_archived_media.errors.invalid_argument_exception
import capo_kinesis_video_archived_media.errors.invalid_codec_private_data_exception
import capo_kinesis_video_archived_media.errors.missing_codec_private_data_exception
import capo_kinesis_video_archived_media.errors.no_data_retention_exception
import capo_kinesis_video_archived_media.errors.not_authorized_exception
import capo_kinesis_video_archived_media.errors.resource_not_found_exception
import capo_kinesis_video_archived_media.errors.unsupported_stream_media_type_exception
import capo_kinesis_video_archived_media.types.container_format
import capo_kinesis_video_archived_media.types.get_hls_streaming_session_url_input
import capo_kinesis_video_archived_media.types.get_hls_streaming_session_url_output
import capo_kinesis_video_archived_media.types.hls_discontinuity_mode
import capo_kinesis_video_archived_media.types.hls_display_fragment_timestamp
import capo_kinesis_video_archived_media.types.hls_fragment_selector
import capo_kinesis_video_archived_media.types.hls_playback_mode
from capo_kinesis_video_archived_media._protocol.errors import parse_error_metadata_json
from capo_kinesis_video_archived_media._rule_engine._endpoint_rule_set import (
    EndpointParams,
    resolve,
)
from capo_kinesis_video_archived_media._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_kinesis_video_archived_media.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "ClientLimitExceededException":
            raise capo_kinesis_video_archived_media.errors.client_limit_exceeded_exception.ClientLimitExceededException._from_json(
                data, message, response=response
            )
        case "InvalidArgumentException":
            raise capo_kinesis_video_archived_media.errors.invalid_argument_exception.InvalidArgumentException._from_json(
                data, message, response=response
            )
        case "InvalidCodecPrivateDataException":
            raise capo_kinesis_video_archived_media.errors.invalid_codec_private_data_exception.InvalidCodecPrivateDataException._from_json(
                data, message, response=response
            )
        case "MissingCodecPrivateDataException":
            raise capo_kinesis_video_archived_media.errors.missing_codec_private_data_exception.MissingCodecPrivateDataException._from_json(
                data, message, response=response
            )
        case "NoDataRetentionException":
            raise capo_kinesis_video_archived_media.errors.no_data_retention_exception.NoDataRetentionException._from_json(
                data, message, response=response
            )
        case "NotAuthorizedException":
            raise capo_kinesis_video_archived_media.errors.not_authorized_exception.NotAuthorizedException._from_json(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_kinesis_video_archived_media.errors.resource_not_found_exception.ResourceNotFoundException._from_json(
                data, message, response=response
            )
        case "UnsupportedStreamMediaTypeException":
            raise capo_kinesis_video_archived_media.errors.unsupported_stream_media_type_exception.UnsupportedStreamMediaTypeException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_kinesis_video_archived_media.types.get_hls_streaming_session_url_output.GetHLSStreamingSessionURLOutput:
    out: capo_kinesis_video_archived_media.types.get_hls_streaming_session_url_output.GetHLSStreamingSessionURLOutput = capo_kinesis_video_archived_media.types.get_hls_streaming_session_url_output._deserialize_json(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_kinesis_video_archived_media.types.get_hls_streaming_session_url_output.GetHLSStreamingSessionURLOutput:
    out: capo_kinesis_video_archived_media.types.get_hls_streaming_session_url_output.GetHLSStreamingSessionURLOutput = capo_kinesis_video_archived_media.types.get_hls_streaming_session_url_output._deserialize_json(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_kinesis_video_archived_media._auth._signers.Signer | None:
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
                capo_kinesis_video_archived_media._auth._sigv4.build_sigv4_auth_scheme(
                    "kinesisvideo", options.region, endpoint_scheme
                )
            )
            if sigv4_config is not None:
                return capo_kinesis_video_archived_media._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_kinesis_video_archived_media.types.get_hls_streaming_session_url_input.GetHLSStreamingSessionURLInput,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/getHLSStreamingSessionURL"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    body: bytes | None = json.dumps(
        capo_kinesis_video_archived_media.types.get_hls_streaming_session_url_input._serialize_json(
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


def get_hls_streaming_session_url(
    options: OperationOptions,
    input_: capo_kinesis_video_archived_media.types.get_hls_streaming_session_url_input.GetHLSStreamingSessionURLInput,
) -> tuple[
    capo_kinesis_video_archived_media.types.get_hls_streaming_session_url_output.GetHLSStreamingSessionURLOutput,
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


async def async_get_hls_streaming_session_url(
    options: AsyncOperationOptions,
    input_: capo_kinesis_video_archived_media.types.get_hls_streaming_session_url_input.GetHLSStreamingSessionURLInput,
) -> tuple[
    capo_kinesis_video_archived_media.types.get_hls_streaming_session_url_output.GetHLSStreamingSessionURLOutput,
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
