"""Generated from Smithy shape ``com.amazonaws.signerdata#GetRevocationStatus``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_signer_data._auth._signers
import capo_signer_data._auth._sigv4
import capo_signer_data._protocol.eventstream
import capo_signer_data.errors.access_denied_exception
import capo_signer_data.errors.internal_service_error_exception
import capo_signer_data.errors.too_many_requests_exception
import capo_signer_data.errors.validation_exception
import capo_signer_data.types.certificate_hashes
import capo_signer_data.types.get_revocation_status_request
import capo_signer_data.types.get_revocation_status_response
import capo_signer_data.types.revoked_entities
from capo_signer_data._protocol.errors import parse_error_metadata_json
from capo_signer_data._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_signer_data._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_signer_data.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_signer_data.errors.access_denied_exception.AccessDeniedException._from_json(
                data, message, response=response
            )
        case "InternalServiceErrorException":
            raise capo_signer_data.errors.internal_service_error_exception.InternalServiceErrorException._from_json(
                data, message, response=response
            )
        case "TooManyRequestsException":
            raise capo_signer_data.errors.too_many_requests_exception.TooManyRequestsException._from_json(
                data, message, response=response
            )
        case "ValidationException":
            raise capo_signer_data.errors.validation_exception.ValidationException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_signer_data.types.get_revocation_status_response.GetRevocationStatusResponse:
    out: capo_signer_data.types.get_revocation_status_response.GetRevocationStatusResponse = capo_signer_data.types.get_revocation_status_response._deserialize_json(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_signer_data.types.get_revocation_status_response.GetRevocationStatusResponse:
    out: capo_signer_data.types.get_revocation_status_response.GetRevocationStatusResponse = capo_signer_data.types.get_revocation_status_response._deserialize_json(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_signer_data._auth._signers.Signer | None:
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
            sigv4_config = capo_signer_data._auth._sigv4.build_sigv4_auth_scheme(
                "signer", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_signer_data._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_signer_data.types.get_revocation_status_request.GetRevocationStatusRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseFIPS=options.use_fips,
            UseDualStack=options.use_dual_stack,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    import capo_signer_data._protocol.serialize

    url = endpoint.url.rstrip("/") + "/revocations"
    params: list[tuple[str, str]] = []
    if "signature_timestamp" in input_:
        params.append(
            (
                "signatureTimestamp",
                capo_signer_data._protocol.serialize.fmt_date_time(
                    input_["signature_timestamp"]
                ),
            )
        )
    if "platform_id" in input_:
        params.append(("platformId", input_["platform_id"]))
    if "profile_version_arn" in input_:
        params.append(("profileVersionArn", input_["profile_version_arn"]))
    if "job_arn" in input_:
        params.append(("jobArn", input_["job_arn"]))
    for item in input_["certificate_hashes"]:
        params.append(("certificateHashes", item))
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


def get_revocation_status(
    options: OperationOptions,
    input_: capo_signer_data.types.get_revocation_status_request.GetRevocationStatusRequest,
) -> tuple[
    capo_signer_data.types.get_revocation_status_response.GetRevocationStatusResponse,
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


async def async_get_revocation_status(
    options: AsyncOperationOptions,
    input_: capo_signer_data.types.get_revocation_status_request.GetRevocationStatusRequest,
) -> tuple[
    capo_signer_data.types.get_revocation_status_response.GetRevocationStatusResponse,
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
