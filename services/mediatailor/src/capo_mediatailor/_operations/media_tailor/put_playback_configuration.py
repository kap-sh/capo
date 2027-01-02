"""Generated from Smithy shape ``com.amazonaws.mediatailor#PutPlaybackConfiguration``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_mediatailor._auth._signers
import capo_mediatailor._auth._sigv4
import capo_mediatailor._protocol.eventstream
import capo_mediatailor.types.__map_of__string
import capo_mediatailor.types.ad_conditioning_configuration
import capo_mediatailor.types.ad_decision_server_configuration
import capo_mediatailor.types.ads_personalization_concurrency
import capo_mediatailor.types.ads_personalization_timeouts
import capo_mediatailor.types.avail_suppression
import capo_mediatailor.types.beaconing_configuration
import capo_mediatailor.types.bumper
import capo_mediatailor.types.cdn_configuration
import capo_mediatailor.types.configuration_aliases_request
import capo_mediatailor.types.configuration_aliases_response
import capo_mediatailor.types.dash_configuration
import capo_mediatailor.types.dash_configuration_for_put
import capo_mediatailor.types.function_mapping
import capo_mediatailor.types.hls_configuration
import capo_mediatailor.types.insertion_mode
import capo_mediatailor.types.live_pre_roll_configuration
import capo_mediatailor.types.log_configuration
import capo_mediatailor.types.manifest_processing_rules
import capo_mediatailor.types.put_playback_configuration_request
import capo_mediatailor.types.put_playback_configuration_response
import capo_mediatailor.types.yield_optimization_configuration
from capo_mediatailor._protocol.errors import parse_error_metadata_json
from capo_mediatailor._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_mediatailor._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_mediatailor.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_mediatailor.types.put_playback_configuration_response.PutPlaybackConfigurationResponse:
    out: capo_mediatailor.types.put_playback_configuration_response.PutPlaybackConfigurationResponse = capo_mediatailor.types.put_playback_configuration_response._deserialize_json(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_mediatailor.types.put_playback_configuration_response.PutPlaybackConfigurationResponse:
    out: capo_mediatailor.types.put_playback_configuration_response.PutPlaybackConfigurationResponse = capo_mediatailor.types.put_playback_configuration_response._deserialize_json(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_mediatailor._auth._signers.Signer | None:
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
            sigv4_config = capo_mediatailor._auth._sigv4.build_sigv4_auth_scheme(
                "mediatailor", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_mediatailor._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_mediatailor.types.put_playback_configuration_request.PutPlaybackConfigurationRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
            Region=options.region,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/playbackConfiguration"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    body: bytes | None = json.dumps(
        capo_mediatailor.types.put_playback_configuration_request._serialize_json(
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


def put_playback_configuration(
    options: OperationOptions,
    input_: capo_mediatailor.types.put_playback_configuration_request.PutPlaybackConfigurationRequest,
) -> tuple[
    capo_mediatailor.types.put_playback_configuration_response.PutPlaybackConfigurationResponse,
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


async def async_put_playback_configuration(
    options: AsyncOperationOptions,
    input_: capo_mediatailor.types.put_playback_configuration_request.PutPlaybackConfigurationRequest,
) -> tuple[
    capo_mediatailor.types.put_playback_configuration_response.PutPlaybackConfigurationResponse,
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
