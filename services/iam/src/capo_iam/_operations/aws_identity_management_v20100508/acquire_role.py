"""Generated from Smithy shape ``com.amazonaws.iam#AcquireRole``."""

from __future__ import annotations

from typing import Any
from urllib.parse import urlencode

import zapros
from typing_extensions import Never

import capo_iam._auth._signers
import capo_iam._auth._sigv4
import capo_iam._protocol.eventstream
import capo_iam.errors.concurrent_modification_exception
import capo_iam.errors.entity_already_exists_exception
import capo_iam.errors.invalid_input_exception
import capo_iam.errors.limit_exceeded_exception
import capo_iam.errors.malformed_policy_document_exception
import capo_iam.errors.name_conflict_exception
import capo_iam.errors.no_such_entity_exception
import capo_iam.errors.role_modified_exception
import capo_iam.errors.role_template_disabled_exception
import capo_iam.errors.service_failure_exception
import capo_iam.types.acquire_role_request
import capo_iam.types.acquire_role_response
import capo_iam.types.map_string_replacement_value_entry
import capo_iam.types.role
from capo_iam._protocol.errors import find_error_element, parse_error_metadata
from capo_iam._protocol.xml import fromstring
from capo_iam._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_iam._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_iam.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    root = fromstring(response.read())
    code, message = parse_error_metadata(root)
    error_el = find_error_element(root)
    match code:
        case "ConcurrentModification":
            raise capo_iam.errors.concurrent_modification_exception.ConcurrentModificationException.from_query(
                error_el, message, response=response
            )
        case "EntityAlreadyExists":
            raise capo_iam.errors.entity_already_exists_exception.EntityAlreadyExistsException.from_query(
                error_el, message, response=response
            )
        case "InvalidInput":
            raise capo_iam.errors.invalid_input_exception.InvalidInputException.from_query(
                error_el, message, response=response
            )
        case "LimitExceeded":
            raise capo_iam.errors.limit_exceeded_exception.LimitExceededException.from_query(
                error_el, message, response=response
            )
        case "MalformedPolicyDocument":
            raise capo_iam.errors.malformed_policy_document_exception.MalformedPolicyDocumentException.from_query(
                error_el, message, response=response
            )
        case "NameConflict":
            raise capo_iam.errors.name_conflict_exception.NameConflictException.from_query(
                error_el, message, response=response
            )
        case "NoSuchEntity":
            raise capo_iam.errors.no_such_entity_exception.NoSuchEntityException.from_query(
                error_el, message, response=response
            )
        case "RoleModified":
            raise capo_iam.errors.role_modified_exception.RoleModifiedException.from_query(
                error_el, message, response=response
            )
        case "RoleTemplateDisabled":
            raise capo_iam.errors.role_template_disabled_exception.RoleTemplateDisabledException.from_query(
                error_el, message, response=response
            )
        case "ServiceFailure":
            raise capo_iam.errors.service_failure_exception.ServiceFailureException.from_query(
                error_el, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_iam.types.acquire_role_response.AcquireRoleResponse:
    root = fromstring(response.read())
    result = root.find("AcquireRoleResult")
    out: capo_iam.types.acquire_role_response.AcquireRoleResponse = (
        capo_iam.types.acquire_role_response.deserialize_query(
            result if result is not None else root
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_iam.types.acquire_role_response.AcquireRoleResponse:
    root = fromstring(await response.aread())
    result = root.find("AcquireRoleResult")
    out: capo_iam.types.acquire_role_response.AcquireRoleResponse = (
        capo_iam.types.acquire_role_response.deserialize_query(
            result if result is not None else root
        )
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_iam._auth._signers.Signer | None:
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
            sigv4_config = capo_iam._auth._sigv4.build_sigv4_auth_scheme(
                "iam", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_iam._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_iam.types.acquire_role_request.AcquireRoleRequest,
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
    pairs: list[tuple[str, str]] = []
    pairs.append(("Action", "AcquireRole"))
    pairs.append(("Version", "2010-05-08"))
    capo_iam.types.acquire_role_request.serialize_query(input_, pairs, "")
    body: bytes | None = urlencode(pairs).encode()
    headers["content-type"] = "application/x-www-form-urlencoded"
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


def acquire_role(
    options: OperationOptions,
    input_: capo_iam.types.acquire_role_request.AcquireRoleRequest,
) -> tuple[capo_iam.types.acquire_role_response.AcquireRoleResponse, zapros.Response]:
    response = options.client.handler.handle(build_request(options, input_))
    try:
        if response.status >= 300:
            response.read()
            raise_error(response, handle_error)
        return handle_response(response), response
    except BaseException:
        response.close()
        raise


async def async_acquire_role(
    options: AsyncOperationOptions,
    input_: capo_iam.types.acquire_role_request.AcquireRoleRequest,
) -> tuple[capo_iam.types.acquire_role_response.AcquireRoleResponse, zapros.Response]:
    response = await options.client.handler.ahandle(build_request(options, input_))
    try:
        if response.status >= 300:
            await response.aread()
            raise_error(response, handle_error)
        return await async_handle_response(response), response
    except BaseException:
        await response.aclose()
        raise
