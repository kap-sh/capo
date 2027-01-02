"""Generated from Smithy shape ``com.amazonaws.sso#Logout``."""

from __future__ import annotations

import json

import zapros
from typing_extensions import Never

import capo_sso._auth._signers
import capo_sso._auth._sigv4
import capo_sso._protocol.eventstream
import capo_sso.errors.invalid_request_exception
import capo_sso.errors.too_many_requests_exception
import capo_sso.errors.unauthorized_exception
import capo_sso.types.logout_request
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


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_sso.types.logout_request.LogoutRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/logout"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    if "access_token" in input_:
        headers["x-amz-sso_bearer_token"] = input_["access_token"]
    body: bytes | None = b""
    normalized_url = zapros.URL(url)
    for k, v in params:
        normalized_url.search_params.append(k, v)
    return zapros.Request(normalized_url, "POST", headers=headers, body=body)


def logout(
    options: OperationOptions, input_: capo_sso.types.logout_request.LogoutRequest
) -> tuple[None, zapros.Response]:
    response = options.client.handler.handle(build_request(options, input_))
    try:
        if response.status >= 300:
            response.read()
            raise_error(response, handle_error)
        return None, response
    except BaseException:
        response.close()
        raise


async def async_logout(
    options: AsyncOperationOptions, input_: capo_sso.types.logout_request.LogoutRequest
) -> tuple[None, zapros.Response]:
    response = await options.client.handler.ahandle(build_request(options, input_))
    try:
        if response.status >= 300:
            await response.aread()
            raise_error(response, handle_error)
        return None, response
    except BaseException:
        await response.aclose()
        raise
