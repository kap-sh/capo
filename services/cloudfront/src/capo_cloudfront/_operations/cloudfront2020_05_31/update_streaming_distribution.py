"""Generated from Smithy shape ``com.amazonaws.cloudfront#UpdateStreamingDistribution``."""

from __future__ import annotations

from typing import Any
from urllib.parse import quote

import zapros
from typing_extensions import Never

import capo_cloudfront._auth._signers
import capo_cloudfront._auth._sigv4
import capo_cloudfront._protocol.eventstream
import capo_cloudfront.errors.access_denied
import capo_cloudfront.errors.cname_already_exists
import capo_cloudfront.errors.illegal_update
import capo_cloudfront.errors.inconsistent_quantities
import capo_cloudfront.errors.invalid_argument
import capo_cloudfront.errors.invalid_if_match_version
import capo_cloudfront.errors.invalid_origin_access_control
import capo_cloudfront.errors.invalid_origin_access_identity
import capo_cloudfront.errors.missing_body
import capo_cloudfront.errors.no_such_streaming_distribution
import capo_cloudfront.errors.precondition_failed
import capo_cloudfront.errors.too_many_streaming_distribution_cnam_es
import capo_cloudfront.errors.too_many_trusted_signers
import capo_cloudfront.errors.trusted_signer_does_not_exist
import capo_cloudfront.types.streaming_distribution
import capo_cloudfront.types.streaming_distribution_config
import capo_cloudfront.types.update_streaming_distribution_request
import capo_cloudfront.types.update_streaming_distribution_result
from capo_cloudfront._protocol.errors import find_error_element, parse_error_metadata
from capo_cloudfront._protocol.xml import Element, fromstring, tostring
from capo_cloudfront._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_cloudfront._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_cloudfront.errors import UnknownServiceError

STATUS_CODE_TO_CODE = {
    403: "AccessDenied",
    404: "NoSuchStreamingDistribution",
    409: "CNAMEAlreadyExists",
    412: "PreconditionFailed",
}


def handle_error(response: zapros.Response) -> Never:
    body = response.read()
    if body:
        root = fromstring(body)
        code, message = parse_error_metadata(root)
        error_el = find_error_element(root)
    else:
        code = STATUS_CODE_TO_CODE.get(response.status)
        message = None
        error_el = Element("Error")
    match code:
        case "AccessDenied":
            raise capo_cloudfront.errors.access_denied.AccessDenied.from_xml(
                error_el, message, response=response
            )
        case "CNAMEAlreadyExists":
            raise capo_cloudfront.errors.cname_already_exists.CNAMEAlreadyExists.from_xml(
                error_el, message, response=response
            )
        case "IllegalUpdate":
            raise capo_cloudfront.errors.illegal_update.IllegalUpdate.from_xml(
                error_el, message, response=response
            )
        case "InconsistentQuantities":
            raise capo_cloudfront.errors.inconsistent_quantities.InconsistentQuantities.from_xml(
                error_el, message, response=response
            )
        case "InvalidArgument":
            raise capo_cloudfront.errors.invalid_argument.InvalidArgument.from_xml(
                error_el, message, response=response
            )
        case "InvalidIfMatchVersion":
            raise capo_cloudfront.errors.invalid_if_match_version.InvalidIfMatchVersion.from_xml(
                error_el, message, response=response
            )
        case "InvalidOriginAccessControl":
            raise capo_cloudfront.errors.invalid_origin_access_control.InvalidOriginAccessControl.from_xml(
                error_el, message, response=response
            )
        case "InvalidOriginAccessIdentity":
            raise capo_cloudfront.errors.invalid_origin_access_identity.InvalidOriginAccessIdentity.from_xml(
                error_el, message, response=response
            )
        case "MissingBody":
            raise capo_cloudfront.errors.missing_body.MissingBody.from_xml(
                error_el, message, response=response
            )
        case "NoSuchStreamingDistribution":
            raise capo_cloudfront.errors.no_such_streaming_distribution.NoSuchStreamingDistribution.from_xml(
                error_el, message, response=response
            )
        case "PreconditionFailed":
            raise capo_cloudfront.errors.precondition_failed.PreconditionFailed.from_xml(
                error_el, message, response=response
            )
        case "TooManyStreamingDistributionCNAMEs":
            raise capo_cloudfront.errors.too_many_streaming_distribution_cnam_es.TooManyStreamingDistributionCNAMEs.from_xml(
                error_el, message, response=response
            )
        case "TooManyTrustedSigners":
            raise capo_cloudfront.errors.too_many_trusted_signers.TooManyTrustedSigners.from_xml(
                error_el, message, response=response
            )
        case "TrustedSignerDoesNotExist":
            raise capo_cloudfront.errors.trusted_signer_does_not_exist.TrustedSignerDoesNotExist.from_xml(
                error_el, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_cloudfront.types.update_streaming_distribution_result.UpdateStreamingDistributionResult:
    payload = response.read()
    out: capo_cloudfront.types.update_streaming_distribution_result.UpdateStreamingDistributionResult = {}  # type: ignore[typeddict-item]
    if payload:
        out["streaming_distribution"] = (
            capo_cloudfront.types.streaming_distribution.deserialize_xml(
                fromstring(payload)
            )
        )
    if "ETag" in response.headers:
        out["e_tag"] = response.headers["ETag"]
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_cloudfront.types.update_streaming_distribution_result.UpdateStreamingDistributionResult:
    payload = await response.aread()
    out: capo_cloudfront.types.update_streaming_distribution_result.UpdateStreamingDistributionResult = {}  # type: ignore[typeddict-item]
    if payload:
        out["streaming_distribution"] = (
            capo_cloudfront.types.streaming_distribution.deserialize_xml(
                fromstring(payload)
            )
        )
    if "ETag" in response.headers:
        out["e_tag"] = response.headers["ETag"]
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_cloudfront._auth._signers.Signer | None:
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
            sigv4_config = capo_cloudfront._auth._sigv4.build_sigv4_auth_scheme(
                "cloudfront", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_cloudfront._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_cloudfront.types.update_streaming_distribution_request.UpdateStreamingDistributionRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
            Region=options.region,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/2020-05-31/streaming-distribution/{Id}/config"
    url = url.replace("{Id}", quote(input_["id"], safe=""))
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    if "if_match" in input_:
        headers["If-Match"] = input_["if_match"]
    payload_root = Element("_")
    capo_cloudfront.types.streaming_distribution_config.serialize_xml(
        input_["streaming_distribution_config"],
        payload_root,
        "StreamingDistributionConfig",
    )
    body: bytes | None = tostring(payload_root[0])
    headers["content-type"] = "application/xml"
    signer = (
        None
        if options.anonymous
        else get_signer(options, auth_schemes=endpoint.properties.get("authSchemes"))
    )
    normalized_url = zapros.URL(url)
    for k, v in params:
        normalized_url.search_params.append(k, v)
    return zapros.Request(
        normalized_url, "PUT", headers=headers, body=body, context={"signer": signer}
    )


def update_streaming_distribution(
    options: OperationOptions,
    input_: capo_cloudfront.types.update_streaming_distribution_request.UpdateStreamingDistributionRequest,
) -> tuple[
    capo_cloudfront.types.update_streaming_distribution_result.UpdateStreamingDistributionResult,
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


async def async_update_streaming_distribution(
    options: AsyncOperationOptions,
    input_: capo_cloudfront.types.update_streaming_distribution_request.UpdateStreamingDistributionRequest,
) -> tuple[
    capo_cloudfront.types.update_streaming_distribution_result.UpdateStreamingDistributionResult,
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
