"""Generated from Smithy shape ``com.amazonaws.organizations#AcceptHandshake``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_organizations._auth._signers
import capo_organizations._auth._sigv4
import capo_organizations._protocol.eventstream
import capo_organizations.errors.access_denied_exception
import capo_organizations.errors.access_denied_for_dependency_exception
import capo_organizations.errors.aws_organizations_not_in_use_exception
import capo_organizations.errors.concurrent_modification_exception
import capo_organizations.errors.constraint_violation_exception
import capo_organizations.errors.handshake_already_in_state_exception
import capo_organizations.errors.handshake_constraint_violation_exception
import capo_organizations.errors.handshake_not_found_exception
import capo_organizations.errors.invalid_handshake_transition_exception
import capo_organizations.errors.invalid_input_exception
import capo_organizations.errors.master_cannot_leave_organization_exception
import capo_organizations.errors.service_exception
import capo_organizations.errors.too_many_requests_exception
import capo_organizations.types.accept_handshake_request
import capo_organizations.types.accept_handshake_response
import capo_organizations.types.handshake
from capo_organizations._protocol.errors import parse_error_metadata_json
from capo_organizations._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_organizations._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_organizations.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_organizations.errors.access_denied_exception.AccessDeniedException._from_aws_json_1_1(
                data, message, response=response
            )
        case "AccessDeniedForDependencyException":
            raise capo_organizations.errors.access_denied_for_dependency_exception.AccessDeniedForDependencyException._from_aws_json_1_1(
                data, message, response=response
            )
        case "AWSOrganizationsNotInUseException":
            raise capo_organizations.errors.aws_organizations_not_in_use_exception.AWSOrganizationsNotInUseException._from_aws_json_1_1(
                data, message, response=response
            )
        case "ConcurrentModificationException":
            raise capo_organizations.errors.concurrent_modification_exception.ConcurrentModificationException._from_aws_json_1_1(
                data, message, response=response
            )
        case "ConstraintViolationException":
            raise capo_organizations.errors.constraint_violation_exception.ConstraintViolationException._from_aws_json_1_1(
                data, message, response=response
            )
        case "HandshakeAlreadyInStateException":
            raise capo_organizations.errors.handshake_already_in_state_exception.HandshakeAlreadyInStateException._from_aws_json_1_1(
                data, message, response=response
            )
        case "HandshakeConstraintViolationException":
            raise capo_organizations.errors.handshake_constraint_violation_exception.HandshakeConstraintViolationException._from_aws_json_1_1(
                data, message, response=response
            )
        case "HandshakeNotFoundException":
            raise capo_organizations.errors.handshake_not_found_exception.HandshakeNotFoundException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidHandshakeTransitionException":
            raise capo_organizations.errors.invalid_handshake_transition_exception.InvalidHandshakeTransitionException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidInputException":
            raise capo_organizations.errors.invalid_input_exception.InvalidInputException._from_aws_json_1_1(
                data, message, response=response
            )
        case "MasterCannotLeaveOrganizationException":
            raise capo_organizations.errors.master_cannot_leave_organization_exception.MasterCannotLeaveOrganizationException._from_aws_json_1_1(
                data, message, response=response
            )
        case "ServiceException":
            raise capo_organizations.errors.service_exception.ServiceException._from_aws_json_1_1(
                data, message, response=response
            )
        case "TooManyRequestsException":
            raise capo_organizations.errors.too_many_requests_exception.TooManyRequestsException._from_aws_json_1_1(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_organizations.types.accept_handshake_response.AcceptHandshakeResponse:
    out: capo_organizations.types.accept_handshake_response.AcceptHandshakeResponse = (
        capo_organizations.types.accept_handshake_response._deserialize_aws_json_1_1(
            json.loads(response.read() or b"{}")
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_organizations.types.accept_handshake_response.AcceptHandshakeResponse:
    out: capo_organizations.types.accept_handshake_response.AcceptHandshakeResponse = (
        capo_organizations.types.accept_handshake_response._deserialize_aws_json_1_1(
            json.loads(await response.aread() or b"{}")
        )
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_organizations._auth._signers.Signer | None:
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
            sigv4_config = capo_organizations._auth._sigv4.build_sigv4_auth_scheme(
                "organizations", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_organizations._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_organizations.types.accept_handshake_request.AcceptHandshakeRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
            Region=options.region,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    headers["X-Amz-Target"] = "AWSOrganizationsV20161128.AcceptHandshake"
    body: bytes | None = json.dumps(
        capo_organizations.types.accept_handshake_request._serialize_aws_json_1_1(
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


def accept_handshake(
    options: OperationOptions,
    input_: capo_organizations.types.accept_handshake_request.AcceptHandshakeRequest,
) -> tuple[
    capo_organizations.types.accept_handshake_response.AcceptHandshakeResponse,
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


async def async_accept_handshake(
    options: AsyncOperationOptions,
    input_: capo_organizations.types.accept_handshake_request.AcceptHandshakeRequest,
) -> tuple[
    capo_organizations.types.accept_handshake_response.AcceptHandshakeResponse,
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
