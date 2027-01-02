"""Generated from Smithy shape ``com.amazonaws.wickr#ListUsers``."""

from __future__ import annotations

import json
from typing import Any
from urllib.parse import quote

import zapros
from typing_extensions import Never

import capo_wickr._auth._signers
import capo_wickr._auth._sigv4
import capo_wickr._protocol.eventstream
import capo_wickr.errors.bad_request_error
import capo_wickr.errors.forbidden_error
import capo_wickr.errors.internal_server_error
import capo_wickr.errors.rate_limit_error
import capo_wickr.errors.resource_not_found_error
import capo_wickr.errors.unauthorized_error
import capo_wickr.errors.validation_error
import capo_wickr.types.list_users_request
import capo_wickr.types.list_users_response
import capo_wickr.types.sort_direction
import capo_wickr.types.user_status
import capo_wickr.types.users
from capo_wickr._protocol.errors import parse_error_metadata_json
from capo_wickr._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_wickr._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_wickr.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "BadRequestError":
            raise capo_wickr.errors.bad_request_error.BadRequestError._from_json(
                data, message, response=response
            )
        case "ForbiddenError":
            raise capo_wickr.errors.forbidden_error.ForbiddenError._from_json(
                data, message, response=response
            )
        case "InternalServerError":
            raise capo_wickr.errors.internal_server_error.InternalServerError._from_json(
                data, message, response=response
            )
        case "RateLimitError":
            raise capo_wickr.errors.rate_limit_error.RateLimitError._from_json(
                data, message, response=response
            )
        case "ResourceNotFoundError":
            raise capo_wickr.errors.resource_not_found_error.ResourceNotFoundError._from_json(
                data, message, response=response
            )
        case "UnauthorizedError":
            raise capo_wickr.errors.unauthorized_error.UnauthorizedError._from_json(
                data, message, response=response
            )
        case "ValidationError":
            raise capo_wickr.errors.validation_error.ValidationError._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_wickr.types.list_users_response.ListUsersResponse:
    out: capo_wickr.types.list_users_response.ListUsersResponse = (
        capo_wickr.types.list_users_response._deserialize_json(
            json.loads(response.read() or b"{}")
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_wickr.types.list_users_response.ListUsersResponse:
    out: capo_wickr.types.list_users_response.ListUsersResponse = (
        capo_wickr.types.list_users_response._deserialize_json(
            json.loads(await response.aread() or b"{}")
        )
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_wickr._auth._signers.Signer | None:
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
            sigv4_config = capo_wickr._auth._sigv4.build_sigv4_auth_scheme(
                "wickr", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_wickr._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_wickr.types.list_users_request.ListUsersRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    import capo_wickr.types.sort_direction
    import capo_wickr.types.user_status

    url = endpoint.url.rstrip("/") + "/networks/{networkId}/users"
    url = url.replace("{networkId}", quote(input_["network_id"], safe=""))
    params: list[tuple[str, str]] = []
    if "next_token" in input_:
        params.append(("nextToken", input_["next_token"]))
    if "max_results" in input_:
        params.append(("maxResults", str(input_["max_results"])))
    if "sort_fields" in input_:
        params.append(("sortFields", input_["sort_fields"]))
    if "sort_direction" in input_:
        params.append(
            (
                "sortDirection",
                capo_wickr.types.sort_direction._serialize_json(
                    input_["sort_direction"]
                ),
            )
        )
    if "first_name" in input_:
        params.append(("firstName", input_["first_name"]))
    if "last_name" in input_:
        params.append(("lastName", input_["last_name"]))
    if "username" in input_:
        params.append(("username", input_["username"]))
    if "status" in input_:
        params.append(
            (
                "status",
                str(capo_wickr.types.user_status._serialize_json(input_["status"])),
            )
        )
    if "group_id" in input_:
        params.append(("groupId", input_["group_id"]))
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


def list_users(
    options: OperationOptions,
    input_: capo_wickr.types.list_users_request.ListUsersRequest,
) -> tuple[capo_wickr.types.list_users_response.ListUsersResponse, zapros.Response]:
    response = options.client.handler.handle(build_request(options, input_))
    try:
        if response.status >= 300:
            response.read()
            raise_error(response, handle_error)
        return handle_response(response), response
    except BaseException:
        response.close()
        raise


async def async_list_users(
    options: AsyncOperationOptions,
    input_: capo_wickr.types.list_users_request.ListUsersRequest,
) -> tuple[capo_wickr.types.list_users_response.ListUsersResponse, zapros.Response]:
    response = await options.client.handler.ahandle(build_request(options, input_))
    try:
        if response.status >= 300:
            await response.aread()
            raise_error(response, handle_error)
        return await async_handle_response(response), response
    except BaseException:
        await response.aclose()
        raise
