"""Generated from Smithy shape ``com.amazonaws.gameliftstreams#ListStreamSessions``."""

from __future__ import annotations

import json
from typing import Any
from urllib.parse import quote

import zapros
from typing_extensions import Never

import capo_gameliftstreams._auth._signers
import capo_gameliftstreams._auth._sigv4
import capo_gameliftstreams._protocol.eventstream
import capo_gameliftstreams.errors.access_denied_exception
import capo_gameliftstreams.errors.internal_server_exception
import capo_gameliftstreams.errors.resource_not_found_exception
import capo_gameliftstreams.errors.throttling_exception
import capo_gameliftstreams.errors.validation_exception
import capo_gameliftstreams.types.export_files_status
import capo_gameliftstreams.types.list_stream_sessions_input
import capo_gameliftstreams.types.list_stream_sessions_output
import capo_gameliftstreams.types.stream_session_status
import capo_gameliftstreams.types.stream_session_summary_list
from capo_gameliftstreams._protocol.errors import parse_error_metadata_json
from capo_gameliftstreams._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_gameliftstreams._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_gameliftstreams.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_gameliftstreams.errors.access_denied_exception.AccessDeniedException._from_json(
                data, message, response=response
            )
        case "InternalServerException":
            raise capo_gameliftstreams.errors.internal_server_exception.InternalServerException._from_json(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_gameliftstreams.errors.resource_not_found_exception.ResourceNotFoundException._from_json(
                data, message, response=response
            )
        case "ThrottlingException":
            raise capo_gameliftstreams.errors.throttling_exception.ThrottlingException._from_json(
                data, message, response=response
            )
        case "ValidationException":
            raise capo_gameliftstreams.errors.validation_exception.ValidationException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_gameliftstreams.types.list_stream_sessions_output.ListStreamSessionsOutput:
    out: capo_gameliftstreams.types.list_stream_sessions_output.ListStreamSessionsOutput = capo_gameliftstreams.types.list_stream_sessions_output._deserialize_json(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_gameliftstreams.types.list_stream_sessions_output.ListStreamSessionsOutput:
    out: capo_gameliftstreams.types.list_stream_sessions_output.ListStreamSessionsOutput = capo_gameliftstreams.types.list_stream_sessions_output._deserialize_json(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_gameliftstreams._auth._signers.Signer | None:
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
            sigv4_config = capo_gameliftstreams._auth._sigv4.build_sigv4_auth_scheme(
                "gameliftstreams", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_gameliftstreams._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_gameliftstreams.types.list_stream_sessions_input.ListStreamSessionsInput,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            UseFIPS=options.use_fips, Endpoint=options.endpoint, Region=options.region
        )
    )  # noqa: F841
    import capo_gameliftstreams.types.export_files_status
    import capo_gameliftstreams.types.stream_session_status

    url = endpoint.url.rstrip("/") + "/streamgroups/{Identifier}/streamsessions"
    url = url.replace("{Identifier}", quote(input_["identifier"], safe=""))
    params: list[tuple[str, str]] = []
    if "status" in input_:
        params.append(
            (
                "Status",
                capo_gameliftstreams.types.stream_session_status._serialize_json(
                    input_["status"]
                ),
            )
        )
    if "export_files_status" in input_:
        params.append(
            (
                "ExportFilesStatus",
                capo_gameliftstreams.types.export_files_status._serialize_json(
                    input_["export_files_status"]
                ),
            )
        )
    if "next_token" in input_:
        params.append(("NextToken", input_["next_token"]))
    if "max_results" in input_:
        params.append(("MaxResults", str(input_["max_results"])))
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    body: bytes | None = None
    signer = (
        None
        if options.anonymous
        else get_signer(options, auth_schemes=endpoint.properties.get("authSchemes"))
    )
    normalized_url = zapros.URL(url)
    for k, v in params:
        normalized_url.search_params.append(k, v)
    return zapros.Request(
        normalized_url, "GET", headers=headers, body=body, context={"signer": signer}
    )


def list_stream_sessions(
    options: OperationOptions,
    input_: capo_gameliftstreams.types.list_stream_sessions_input.ListStreamSessionsInput,
) -> tuple[
    capo_gameliftstreams.types.list_stream_sessions_output.ListStreamSessionsOutput,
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


async def async_list_stream_sessions(
    options: AsyncOperationOptions,
    input_: capo_gameliftstreams.types.list_stream_sessions_input.ListStreamSessionsInput,
) -> tuple[
    capo_gameliftstreams.types.list_stream_sessions_output.ListStreamSessionsOutput,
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
