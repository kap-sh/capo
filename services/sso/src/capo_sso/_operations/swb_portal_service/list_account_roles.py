"""Generated from Smithy shape ``com.amazonaws.sso#ListAccountRoles``."""

from __future__ import annotations

import json

import zapros
from typing_extensions import Never

import capo_sso._auth._signers
import capo_sso._auth._sigv4
import capo_sso._protocol.eventstream
import capo_sso.errors.invalid_request_exception
import capo_sso.errors.resource_not_found_exception
import capo_sso.errors.too_many_requests_exception
import capo_sso.errors.unauthorized_exception
import capo_sso.types.list_account_roles_request
import capo_sso.types.list_account_roles_response
import capo_sso.types.role_list_type
from capo_sso._protocol.errors import parse_error_metadata_json
from capo_sso._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_sso._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_sso.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "InvalidRequestException":
            raise capo_sso.errors.invalid_request_exception.InvalidRequestException._from_json(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_sso.errors.resource_not_found_exception.ResourceNotFoundException._from_json(
                data, message, response=response
            )
        case "TooManyRequestsException":
            raise capo_sso.errors.too_many_requests_exception.TooManyRequestsException._from_json(
                data, message, response=response
            )
        case "UnauthorizedException":
            raise capo_sso.errors.unauthorized_exception.UnauthorizedException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_sso.types.list_account_roles_response.ListAccountRolesResponse:
    out: capo_sso.types.list_account_roles_response.ListAccountRolesResponse = (
        capo_sso.types.list_account_roles_response._deserialize_json(
            json.loads(response.read() or b"{}")
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_sso.types.list_account_roles_response.ListAccountRolesResponse:
    out: capo_sso.types.list_account_roles_response.ListAccountRolesResponse = (
        capo_sso.types.list_account_roles_response._deserialize_json(
            json.loads(await response.aread() or b"{}")
        )
    )
    return out


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_sso.types.list_account_roles_request.ListAccountRolesRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/assignment/roles"
    params: list[tuple[str, str]] = []
    if "next_token" in input_:
        params.append(("next_token", input_["next_token"]))
    if "max_results" in input_:
        params.append(("max_result", str(input_["max_results"])))
    if "account_id" in input_:
        params.append(("account_id", input_["account_id"]))
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    if "access_token" in input_:
        headers["x-amz-sso_bearer_token"] = input_["access_token"]
    body: bytes | None = None
    normalized_url = zapros.URL(url)
    for k, v in params:
        normalized_url.search_params.append(k, v)
    return zapros.Request(normalized_url, "GET", headers=headers, body=body)


def list_account_roles(
    options: OperationOptions,
    input_: capo_sso.types.list_account_roles_request.ListAccountRolesRequest,
) -> tuple[
    capo_sso.types.list_account_roles_response.ListAccountRolesResponse, zapros.Response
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


async def async_list_account_roles(
    options: AsyncOperationOptions,
    input_: capo_sso.types.list_account_roles_request.ListAccountRolesRequest,
) -> tuple[
    capo_sso.types.list_account_roles_response.ListAccountRolesResponse, zapros.Response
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
