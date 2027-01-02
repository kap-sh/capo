"""Generated from Smithy shape ``com.amazonaws.networkmanager#UpdateAttachmentNatConfiguration``."""

from __future__ import annotations

import json
from typing import Any
from urllib.parse import quote

import zapros
from typing_extensions import Never

import capo_networkmanager._auth._signers
import capo_networkmanager._auth._sigv4
import capo_networkmanager._protocol.eventstream
import capo_networkmanager.errors.access_denied_exception
import capo_networkmanager.errors.conflict_exception
import capo_networkmanager.errors.internal_server_exception
import capo_networkmanager.errors.resource_not_found_exception
import capo_networkmanager.errors.service_quota_exceeded_exception
import capo_networkmanager.errors.throttling_exception
import capo_networkmanager.errors.validation_exception
import capo_networkmanager.types.nat_gateway_support_state
import capo_networkmanager.types.nat_gateway_support_value
import capo_networkmanager.types.nat_rule_list
import capo_networkmanager.types.nat_rule_request_list
import capo_networkmanager.types.update_attachment_nat_configuration_request
import capo_networkmanager.types.update_attachment_nat_configuration_response
from capo_networkmanager._protocol.errors import parse_error_metadata_json
from capo_networkmanager._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_networkmanager._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_networkmanager.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_networkmanager.errors.access_denied_exception.AccessDeniedException._from_json(
                data, message, response=response
            )
        case "ConflictException":
            raise capo_networkmanager.errors.conflict_exception.ConflictException._from_json(
                data, message, response=response
            )
        case "InternalServerException":
            raise capo_networkmanager.errors.internal_server_exception.InternalServerException._from_json(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException._from_json(
                data, message, response=response
            )
        case "ServiceQuotaExceededException":
            raise capo_networkmanager.errors.service_quota_exceeded_exception.ServiceQuotaExceededException._from_json(
                data, message, response=response
            )
        case "ThrottlingException":
            raise capo_networkmanager.errors.throttling_exception.ThrottlingException._from_json(
                data, message, response=response
            )
        case "ValidationException":
            raise capo_networkmanager.errors.validation_exception.ValidationException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_networkmanager.types.update_attachment_nat_configuration_response.UpdateAttachmentNatConfigurationResponse:
    out: capo_networkmanager.types.update_attachment_nat_configuration_response.UpdateAttachmentNatConfigurationResponse = capo_networkmanager.types.update_attachment_nat_configuration_response._deserialize_json(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_networkmanager.types.update_attachment_nat_configuration_response.UpdateAttachmentNatConfigurationResponse:
    out: capo_networkmanager.types.update_attachment_nat_configuration_response.UpdateAttachmentNatConfigurationResponse = capo_networkmanager.types.update_attachment_nat_configuration_response._deserialize_json(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_networkmanager._auth._signers.Signer | None:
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
            sigv4_config = capo_networkmanager._auth._sigv4.build_sigv4_auth_scheme(
                "networkmanager", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_networkmanager._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_networkmanager.types.update_attachment_nat_configuration_request.UpdateAttachmentNatConfigurationRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
            NetworkAgentRegional=options.network_agent_regional,
            OperationType=options.operation_type,
            ResourceARN=options.resource_arn,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/attachments/{AttachmentId}/nat-configuration"
    url = url.replace("{AttachmentId}", quote(input_["attachment_id"], safe=""))
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    body: bytes | None = json.dumps(
        capo_networkmanager.types.update_attachment_nat_configuration_request._serialize_json(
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
        normalized_url, "PATCH", headers=headers, body=body, context={"signer": signer}
    )


def update_attachment_nat_configuration(
    options: OperationOptions,
    input_: capo_networkmanager.types.update_attachment_nat_configuration_request.UpdateAttachmentNatConfigurationRequest,
) -> tuple[
    capo_networkmanager.types.update_attachment_nat_configuration_response.UpdateAttachmentNatConfigurationResponse,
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


async def async_update_attachment_nat_configuration(
    options: AsyncOperationOptions,
    input_: capo_networkmanager.types.update_attachment_nat_configuration_request.UpdateAttachmentNatConfigurationRequest,
) -> tuple[
    capo_networkmanager.types.update_attachment_nat_configuration_response.UpdateAttachmentNatConfigurationResponse,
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
