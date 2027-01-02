"""Generated from Smithy shape ``com.amazonaws.xray#PutResourcePolicy``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_xray._auth._signers
import capo_xray._auth._sigv4
import capo_xray._protocol.eventstream
import capo_xray.errors.invalid_policy_revision_id_exception
import capo_xray.errors.lockout_prevention_exception
import capo_xray.errors.malformed_policy_document_exception
import capo_xray.errors.policy_count_limit_exceeded_exception
import capo_xray.errors.policy_size_limit_exceeded_exception
import capo_xray.errors.throttled_exception
import capo_xray.types.put_resource_policy_request
import capo_xray.types.put_resource_policy_result
import capo_xray.types.resource_policy
from capo_xray._protocol.errors import parse_error_metadata_json
from capo_xray._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_xray._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_xray.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "InvalidPolicyRevisionIdException":
            raise capo_xray.errors.invalid_policy_revision_id_exception.InvalidPolicyRevisionIdException._from_json(
                data, message, response=response
            )
        case "LockoutPreventionException":
            raise capo_xray.errors.lockout_prevention_exception.LockoutPreventionException._from_json(
                data, message, response=response
            )
        case "MalformedPolicyDocumentException":
            raise capo_xray.errors.malformed_policy_document_exception.MalformedPolicyDocumentException._from_json(
                data, message, response=response
            )
        case "PolicyCountLimitExceededException":
            raise capo_xray.errors.policy_count_limit_exceeded_exception.PolicyCountLimitExceededException._from_json(
                data, message, response=response
            )
        case "PolicySizeLimitExceededException":
            raise capo_xray.errors.policy_size_limit_exceeded_exception.PolicySizeLimitExceededException._from_json(
                data, message, response=response
            )
        case "ThrottledException":
            raise capo_xray.errors.throttled_exception.ThrottledException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_xray.types.put_resource_policy_result.PutResourcePolicyResult:
    out: capo_xray.types.put_resource_policy_result.PutResourcePolicyResult = (
        capo_xray.types.put_resource_policy_result._deserialize_json(
            json.loads(response.read() or b"{}")
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_xray.types.put_resource_policy_result.PutResourcePolicyResult:
    out: capo_xray.types.put_resource_policy_result.PutResourcePolicyResult = (
        capo_xray.types.put_resource_policy_result._deserialize_json(
            json.loads(await response.aread() or b"{}")
        )
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_xray._auth._signers.Signer | None:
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
            sigv4_config = capo_xray._auth._sigv4.build_sigv4_auth_scheme(
                "xray", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_xray._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_xray.types.put_resource_policy_request.PutResourcePolicyRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/PutResourcePolicy"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    body: bytes | None = json.dumps(
        capo_xray.types.put_resource_policy_request._serialize_json(input_),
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


def put_resource_policy(
    options: OperationOptions,
    input_: capo_xray.types.put_resource_policy_request.PutResourcePolicyRequest,
) -> tuple[
    capo_xray.types.put_resource_policy_result.PutResourcePolicyResult, zapros.Response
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


async def async_put_resource_policy(
    options: AsyncOperationOptions,
    input_: capo_xray.types.put_resource_policy_request.PutResourcePolicyRequest,
) -> tuple[
    capo_xray.types.put_resource_policy_result.PutResourcePolicyResult, zapros.Response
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
