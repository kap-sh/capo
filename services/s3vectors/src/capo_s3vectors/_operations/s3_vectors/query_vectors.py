"""Generated from Smithy shape ``com.amazonaws.s3vectors#QueryVectors``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_s3vectors._auth._signers
import capo_s3vectors._auth._sigv4
import capo_s3vectors._protocol.eventstream
import capo_s3vectors.errors.access_denied_exception
import capo_s3vectors.errors.internal_server_exception
import capo_s3vectors.errors.kms_disabled_exception
import capo_s3vectors.errors.kms_invalid_key_usage_exception
import capo_s3vectors.errors.kms_invalid_state_exception
import capo_s3vectors.errors.kms_not_found_exception
import capo_s3vectors.errors.not_found_exception
import capo_s3vectors.errors.request_timeout_exception
import capo_s3vectors.errors.service_unavailable_exception
import capo_s3vectors.errors.too_many_requests_exception
import capo_s3vectors.errors.validation_exception
import capo_s3vectors.types.distance_metric
import capo_s3vectors.types.index_mode
import capo_s3vectors.types.query_text_list
import capo_s3vectors.types.query_vectors_input
import capo_s3vectors.types.query_vectors_output
import capo_s3vectors.types.query_vectors_output_list
import capo_s3vectors.types.vector_data
from capo_s3vectors._protocol.errors import parse_error_metadata_json
from capo_s3vectors._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_s3vectors._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_s3vectors.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_s3vectors.errors.access_denied_exception.AccessDeniedException._from_json(
                data, message, response=response
            )
        case "InternalServerException":
            raise capo_s3vectors.errors.internal_server_exception.InternalServerException._from_json(
                data, message, response=response
            )
        case "RequestTimeoutException":
            raise capo_s3vectors.errors.request_timeout_exception.RequestTimeoutException._from_json(
                data, message, response=response
            )
        case "TooManyRequestsException":
            raise capo_s3vectors.errors.too_many_requests_exception.TooManyRequestsException._from_json(
                data, message, response=response
            )
        case "ValidationException":
            raise capo_s3vectors.errors.validation_exception.ValidationException._from_json(
                data, message, response=response
            )
        case "KmsDisabledException":
            raise capo_s3vectors.errors.kms_disabled_exception.KmsDisabledException._from_json(
                data, message, response=response
            )
        case "KmsInvalidKeyUsageException":
            raise capo_s3vectors.errors.kms_invalid_key_usage_exception.KmsInvalidKeyUsageException._from_json(
                data, message, response=response
            )
        case "KmsInvalidStateException":
            raise capo_s3vectors.errors.kms_invalid_state_exception.KmsInvalidStateException._from_json(
                data, message, response=response
            )
        case "KmsNotFoundException":
            raise capo_s3vectors.errors.kms_not_found_exception.KmsNotFoundException._from_json(
                data, message, response=response
            )
        case "NotFoundException":
            raise capo_s3vectors.errors.not_found_exception.NotFoundException._from_json(
                data, message, response=response
            )
        case "ServiceUnavailableException":
            raise capo_s3vectors.errors.service_unavailable_exception.ServiceUnavailableException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_s3vectors.types.query_vectors_output.QueryVectorsOutput:
    out: capo_s3vectors.types.query_vectors_output.QueryVectorsOutput = (
        capo_s3vectors.types.query_vectors_output._deserialize_json(
            json.loads(response.read() or b"{}")
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_s3vectors.types.query_vectors_output.QueryVectorsOutput:
    out: capo_s3vectors.types.query_vectors_output.QueryVectorsOutput = (
        capo_s3vectors.types.query_vectors_output._deserialize_json(
            json.loads(await response.aread() or b"{}")
        )
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_s3vectors._auth._signers.Signer | None:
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
            sigv4_config = capo_s3vectors._auth._sigv4.build_sigv4_auth_scheme(
                "s3vectors", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_s3vectors._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_s3vectors.types.query_vectors_input.QueryVectorsInput,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            UseFIPS=options.use_fips, Endpoint=options.endpoint, Region=options.region
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/QueryVectors"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    body: bytes | None = json.dumps(
        capo_s3vectors.types.query_vectors_input._serialize_json(input_),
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


def query_vectors(
    options: OperationOptions,
    input_: capo_s3vectors.types.query_vectors_input.QueryVectorsInput,
) -> tuple[
    capo_s3vectors.types.query_vectors_output.QueryVectorsOutput, zapros.Response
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


async def async_query_vectors(
    options: AsyncOperationOptions,
    input_: capo_s3vectors.types.query_vectors_input.QueryVectorsInput,
) -> tuple[
    capo_s3vectors.types.query_vectors_output.QueryVectorsOutput, zapros.Response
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
