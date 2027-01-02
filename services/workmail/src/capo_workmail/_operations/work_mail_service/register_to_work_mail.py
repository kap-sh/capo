"""Generated from Smithy shape ``com.amazonaws.workmail#RegisterToWorkMail``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_workmail._auth._signers
import capo_workmail._auth._sigv4
import capo_workmail._protocol.eventstream
import capo_workmail.errors.directory_service_authentication_failed_exception
import capo_workmail.errors.directory_unavailable_exception
import capo_workmail.errors.email_address_in_use_exception
import capo_workmail.errors.entity_already_registered_exception
import capo_workmail.errors.entity_not_found_exception
import capo_workmail.errors.entity_state_exception
import capo_workmail.errors.invalid_parameter_exception
import capo_workmail.errors.mail_domain_not_found_exception
import capo_workmail.errors.mail_domain_state_exception
import capo_workmail.errors.organization_not_found_exception
import capo_workmail.errors.organization_state_exception
import capo_workmail.errors.unsupported_operation_exception
import capo_workmail.types.register_to_work_mail_request
import capo_workmail.types.register_to_work_mail_response
from capo_workmail._protocol.errors import parse_error_metadata_json
from capo_workmail._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_workmail._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_workmail.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "DirectoryServiceAuthenticationFailedException":
            raise capo_workmail.errors.directory_service_authentication_failed_exception.DirectoryServiceAuthenticationFailedException._from_aws_json_1_1(
                data, message, response=response
            )
        case "DirectoryUnavailableException":
            raise capo_workmail.errors.directory_unavailable_exception.DirectoryUnavailableException._from_aws_json_1_1(
                data, message, response=response
            )
        case "EmailAddressInUseException":
            raise capo_workmail.errors.email_address_in_use_exception.EmailAddressInUseException._from_aws_json_1_1(
                data, message, response=response
            )
        case "EntityAlreadyRegisteredException":
            raise capo_workmail.errors.entity_already_registered_exception.EntityAlreadyRegisteredException._from_aws_json_1_1(
                data, message, response=response
            )
        case "EntityNotFoundException":
            raise capo_workmail.errors.entity_not_found_exception.EntityNotFoundException._from_aws_json_1_1(
                data, message, response=response
            )
        case "EntityStateException":
            raise capo_workmail.errors.entity_state_exception.EntityStateException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidParameterException":
            raise capo_workmail.errors.invalid_parameter_exception.InvalidParameterException._from_aws_json_1_1(
                data, message, response=response
            )
        case "MailDomainNotFoundException":
            raise capo_workmail.errors.mail_domain_not_found_exception.MailDomainNotFoundException._from_aws_json_1_1(
                data, message, response=response
            )
        case "MailDomainStateException":
            raise capo_workmail.errors.mail_domain_state_exception.MailDomainStateException._from_aws_json_1_1(
                data, message, response=response
            )
        case "OrganizationNotFoundException":
            raise capo_workmail.errors.organization_not_found_exception.OrganizationNotFoundException._from_aws_json_1_1(
                data, message, response=response
            )
        case "OrganizationStateException":
            raise capo_workmail.errors.organization_state_exception.OrganizationStateException._from_aws_json_1_1(
                data, message, response=response
            )
        case "UnsupportedOperationException":
            raise capo_workmail.errors.unsupported_operation_exception.UnsupportedOperationException._from_aws_json_1_1(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_workmail.types.register_to_work_mail_response.RegisterToWorkMailResponse:
    out: capo_workmail.types.register_to_work_mail_response.RegisterToWorkMailResponse = {}  # type: ignore[typeddict-item]
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_workmail.types.register_to_work_mail_response.RegisterToWorkMailResponse:
    out: capo_workmail.types.register_to_work_mail_response.RegisterToWorkMailResponse = {}  # type: ignore[typeddict-item]
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_workmail._auth._signers.Signer | None:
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
            sigv4_config = capo_workmail._auth._sigv4.build_sigv4_auth_scheme(
                "workmail", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_workmail._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_workmail.types.register_to_work_mail_request.RegisterToWorkMailRequest,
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
    headers["X-Amz-Target"] = "WorkMailService.RegisterToWorkMail"
    body: bytes | None = json.dumps(
        capo_workmail.types.register_to_work_mail_request._serialize_aws_json_1_1(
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


def register_to_work_mail(
    options: OperationOptions,
    input_: capo_workmail.types.register_to_work_mail_request.RegisterToWorkMailRequest,
) -> tuple[
    capo_workmail.types.register_to_work_mail_response.RegisterToWorkMailResponse,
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


async def async_register_to_work_mail(
    options: AsyncOperationOptions,
    input_: capo_workmail.types.register_to_work_mail_request.RegisterToWorkMailRequest,
) -> tuple[
    capo_workmail.types.register_to_work_mail_response.RegisterToWorkMailResponse,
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
