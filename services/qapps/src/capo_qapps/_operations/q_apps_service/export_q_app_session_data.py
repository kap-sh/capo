"""Generated from Smithy shape ``com.amazonaws.qapps#ExportQAppSessionData``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_qapps._auth._signers
import capo_qapps._auth._sigv4
import capo_qapps._protocol.eventstream
import capo_qapps.errors.access_denied_exception
import capo_qapps.errors.conflict_exception
import capo_qapps.errors.internal_server_exception
import capo_qapps.errors.resource_not_found_exception
import capo_qapps.errors.service_quota_exceeded_exception
import capo_qapps.errors.throttling_exception
import capo_qapps.errors.unauthorized_exception
import capo_qapps.errors.validation_exception
import capo_qapps.types.export_q_app_session_data_input
import capo_qapps.types.export_q_app_session_data_output
import capo_qapps.types.q_apps_timestamp
from capo_qapps._protocol.errors import parse_error_metadata_json
from capo_qapps._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_qapps._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_qapps.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_qapps.errors.access_denied_exception.AccessDeniedException._from_json(
                data, message, response=response
            )
        case "ConflictException":
            raise capo_qapps.errors.conflict_exception.ConflictException._from_json(
                data, message, response=response
            )
        case "InternalServerException":
            raise capo_qapps.errors.internal_server_exception.InternalServerException._from_json(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_qapps.errors.resource_not_found_exception.ResourceNotFoundException._from_json(
                data, message, response=response
            )
        case "ServiceQuotaExceededException":
            raise capo_qapps.errors.service_quota_exceeded_exception.ServiceQuotaExceededException._from_json(
                data, message, response=response
            )
        case "ThrottlingException":
            raise capo_qapps.errors.throttling_exception.ThrottlingException._from_json(
                data, message, response=response
            )
        case "UnauthorizedException":
            raise capo_qapps.errors.unauthorized_exception.UnauthorizedException._from_json(
                data, message, response=response
            )
        case "ValidationException":
            raise capo_qapps.errors.validation_exception.ValidationException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_qapps.types.export_q_app_session_data_output.ExportQAppSessionDataOutput:
    out: capo_qapps.types.export_q_app_session_data_output.ExportQAppSessionDataOutput = capo_qapps.types.export_q_app_session_data_output._deserialize_json(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_qapps.types.export_q_app_session_data_output.ExportQAppSessionDataOutput:
    out: capo_qapps.types.export_q_app_session_data_output.ExportQAppSessionDataOutput = capo_qapps.types.export_q_app_session_data_output._deserialize_json(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_qapps._auth._signers.Signer | None:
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
            sigv4_config = capo_qapps._auth._sigv4.build_sigv4_auth_scheme(
                "qapps", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_qapps._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_qapps.types.export_q_app_session_data_input.ExportQAppSessionDataInput,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/runtime.exportQAppSessionData"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    if "instance_id" in input_:
        headers["instance-id"] = input_["instance_id"]
    body: bytes | None = json.dumps(
        capo_qapps.types.export_q_app_session_data_input._serialize_json(input_),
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


def export_q_app_session_data(
    options: OperationOptions,
    input_: capo_qapps.types.export_q_app_session_data_input.ExportQAppSessionDataInput,
) -> tuple[
    capo_qapps.types.export_q_app_session_data_output.ExportQAppSessionDataOutput,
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


async def async_export_q_app_session_data(
    options: AsyncOperationOptions,
    input_: capo_qapps.types.export_q_app_session_data_input.ExportQAppSessionDataInput,
) -> tuple[
    capo_qapps.types.export_q_app_session_data_output.ExportQAppSessionDataOutput,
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
