"""Generated from Smithy shape ``com.amazonaws.textract#AnalyzeDocument``."""

from __future__ import annotations

from typing import Any

import zapros
from typing_extensions import Never

import capo_textract._auth._signers
import capo_textract._auth._sigv4
import capo_textract._protocol.eventstream
import capo_textract.errors.access_denied_exception
import capo_textract.errors.bad_document_exception
import capo_textract.errors.document_too_large_exception
import capo_textract.errors.human_loop_quota_exceeded_exception
import capo_textract.errors.internal_server_error
import capo_textract.errors.invalid_parameter_exception
import capo_textract.errors.invalid_s3_object_exception
import capo_textract.errors.provisioned_throughput_exceeded_exception
import capo_textract.errors.throttling_exception
import capo_textract.errors.unsupported_document_exception
import capo_textract.types.adapters_config
import capo_textract.types.analyze_document_request
import capo_textract.types.analyze_document_response
import capo_textract.types.block_list
import capo_textract.types.document
import capo_textract.types.document_metadata
import capo_textract.types.feature_types
import capo_textract.types.human_loop_activation_output
import capo_textract.types.human_loop_config
import capo_textract.types.queries_config
from capo_textract._protocol import cbor
from capo_textract._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_textract._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_textract.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data, code, message = cbor.parse_error(response)
    match code:
        case "AccessDeniedException":
            raise capo_textract.errors.access_denied_exception.AccessDeniedException._from_cbor(
                data, message, response=response
            )
        case "BadDocumentException":
            raise capo_textract.errors.bad_document_exception.BadDocumentException._from_cbor(
                data, message, response=response
            )
        case "DocumentTooLargeException":
            raise capo_textract.errors.document_too_large_exception.DocumentTooLargeException._from_cbor(
                data, message, response=response
            )
        case "HumanLoopQuotaExceededException":
            raise capo_textract.errors.human_loop_quota_exceeded_exception.HumanLoopQuotaExceededException._from_cbor(
                data, message, response=response
            )
        case "InternalServerError":
            raise capo_textract.errors.internal_server_error.InternalServerError._from_cbor(
                data, message, response=response
            )
        case "InvalidParameterException":
            raise capo_textract.errors.invalid_parameter_exception.InvalidParameterException._from_cbor(
                data, message, response=response
            )
        case "InvalidS3ObjectException":
            raise capo_textract.errors.invalid_s3_object_exception.InvalidS3ObjectException._from_cbor(
                data, message, response=response
            )
        case "ProvisionedThroughputExceededException":
            raise capo_textract.errors.provisioned_throughput_exceeded_exception.ProvisionedThroughputExceededException._from_cbor(
                data, message, response=response
            )
        case "ThrottlingException":
            raise capo_textract.errors.throttling_exception.ThrottlingException._from_cbor(
                data, message, response=response
            )
        case "UnsupportedDocumentException":
            raise capo_textract.errors.unsupported_document_exception.UnsupportedDocumentException._from_cbor(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_textract.types.analyze_document_response.AnalyzeDocumentResponse:
    out: capo_textract.types.analyze_document_response.AnalyzeDocumentResponse = (
        capo_textract.types.analyze_document_response._deserialize_cbor(
            cbor.loads(response.read())
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_textract.types.analyze_document_response.AnalyzeDocumentResponse:
    out: capo_textract.types.analyze_document_response.AnalyzeDocumentResponse = (
        capo_textract.types.analyze_document_response._deserialize_cbor(
            cbor.loads(await response.aread())
        )
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_textract._auth._signers.Signer | None:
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
            sigv4_config = capo_textract._auth._sigv4.build_sigv4_auth_scheme(
                "textract", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_textract._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_textract.types.analyze_document_request.AnalyzeDocumentRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/service/Textract/operation/AnalyzeDocument"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    headers["smithy-protocol"] = "rpc-v2-cbor"
    headers["accept"] = "application/cbor"
    body: bytes | None = cbor.dumps(
        capo_textract.types.analyze_document_request._serialize_cbor(input_)
    )
    headers["content-type"] = "application/cbor"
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


def analyze_document(
    options: OperationOptions,
    input_: capo_textract.types.analyze_document_request.AnalyzeDocumentRequest,
) -> tuple[
    capo_textract.types.analyze_document_response.AnalyzeDocumentResponse,
    zapros.Response,
]:
    response = options.client.handler.handle(build_request(options, input_))
    try:
        if (
            response.status != 200
            or response.headers.get("smithy-protocol") != "rpc-v2-cbor"
        ):
            response.read()
            raise_error(response, handle_error)
        return handle_response(response), response
    except BaseException:
        response.close()
        raise


async def async_analyze_document(
    options: AsyncOperationOptions,
    input_: capo_textract.types.analyze_document_request.AnalyzeDocumentRequest,
) -> tuple[
    capo_textract.types.analyze_document_response.AnalyzeDocumentResponse,
    zapros.Response,
]:
    response = await options.client.handler.ahandle(build_request(options, input_))
    try:
        if (
            response.status != 200
            or response.headers.get("smithy-protocol") != "rpc-v2-cbor"
        ):
            await response.aread()
            raise_error(response, handle_error)
        return await async_handle_response(response), response
    except BaseException:
        await response.aclose()
        raise
