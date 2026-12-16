"""Generated from Smithy shape ``com.amazonaws.s3#ListParts``."""

from __future__ import annotations

from email.utils import parsedate_to_datetime as _parse_http_date
from typing import Any
from urllib.parse import quote

import zapros
from typing_extensions import Never

import capo_s3._auth._signers
import capo_s3._auth._sigv4
import capo_s3._auth._sigv4a
import capo_s3._protocol.eventstream
import capo_s3.types.abort_date
import capo_s3.types.checksum_algorithm
import capo_s3.types.checksum_type
import capo_s3.types.initiator
import capo_s3.types.list_parts_output
import capo_s3.types.list_parts_request
import capo_s3.types.owner
import capo_s3.types.parts
import capo_s3.types.request_charged
import capo_s3.types.request_payer
import capo_s3.types.storage_class
from capo_s3._protocol.errors import parse_error_metadata
from capo_s3._protocol.xml import fromstring
from capo_s3._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_s3._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_s3.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    body = response.read()
    if not body:
        raise UnknownServiceError(code=None, message=None, response=response)
    root = fromstring(body)
    code, message = parse_error_metadata(root)
    match code:
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_s3.types.list_parts_output.ListPartsOutput:
    out: capo_s3.types.list_parts_output.ListPartsOutput = (
        capo_s3.types.list_parts_output.deserialize_xml(fromstring(response.read()))
    )
    if "x-amz-abort-date" in response.headers:
        out["abort_date"] = _parse_http_date(response.headers["x-amz-abort-date"])
    if "x-amz-abort-rule-id" in response.headers:
        out["abort_rule_id"] = response.headers["x-amz-abort-rule-id"]
    if "x-amz-request-charged" in response.headers:
        out["request_charged"] = capo_s3.types.request_charged.from_xml_text(
            response.headers["x-amz-request-charged"]
        )
    if "x-amz-version-id" in response.headers:
        out["version_id"] = response.headers["x-amz-version-id"]
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_s3.types.list_parts_output.ListPartsOutput:
    out: capo_s3.types.list_parts_output.ListPartsOutput = (
        capo_s3.types.list_parts_output.deserialize_xml(
            fromstring(await response.aread())
        )
    )
    if "x-amz-abort-date" in response.headers:
        out["abort_date"] = _parse_http_date(response.headers["x-amz-abort-date"])
    if "x-amz-abort-rule-id" in response.headers:
        out["abort_rule_id"] = response.headers["x-amz-abort-rule-id"]
    if "x-amz-request-charged" in response.headers:
        out["request_charged"] = capo_s3.types.request_charged.from_xml_text(
            response.headers["x-amz-request-charged"]
        )
    if "x-amz-version-id" in response.headers:
        out["version_id"] = response.headers["x-amz-version-id"]
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_s3._auth._signers.Signer | None:
    name_to_schema = {s["name"]: s for s in (auth_schemes or [])}  # noqa: F841
    if (
        options.credentials_provider is not None
        and name_to_schema
        and not name_to_schema.keys() & {"sigv4", "sigv4-s3express", "sigv4a"}
    ):
        raise RuntimeError(
            "Endpoint requires an unsupported auth scheme: " + ", ".join(name_to_schema)
        )
    if options.credentials_provider is not None:
        endpoint_scheme = name_to_schema.get("sigv4") or name_to_schema.get(
            "sigv4-s3express"
        )
        if endpoint_scheme is not None or not name_to_schema:
            sigv4_config = capo_s3._auth._sigv4.build_sigv4_auth_scheme(
                "s3", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_s3._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    if options.credentials_provider is not None:
        sigv4a_config = capo_s3._auth._sigv4a.build_sigv4a_auth_scheme(
            "s3", auth_schemes
        )
        if sigv4a_config is not None:
            return capo_s3._auth._signers.SigV4ASigner(
                options.credentials_provider, auth_scheme=sigv4a_config
            )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_s3.types.list_parts_request.ListPartsRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Bucket=input_.get("bucket"),
            Region=options.region,
            UseFIPS=options.use_fips,
            UseDualStack=options.use_dual_stack,
            Endpoint=options.endpoint,
            ForcePathStyle=options.force_path_style,
            Accelerate=options.accelerate,
            UseGlobalEndpoint=options.use_global_endpoint,
            UseObjectLambdaEndpoint=options.use_object_lambda_endpoint,
            Key=input_.get("key"),
            Prefix=options.prefix,
            CopySource=options.copy_source,
            DisableAccessPoints=options.disable_access_points,
            DisableMultiRegionAccessPoints=options.disable_multi_region_access_points,
            UseArnRegion=options.use_arn_region,
            UseS3ExpressControlEndpoint=options.use_s3_express_control_endpoint,
            DisableS3ExpressSessionAuth=options.disable_s3_express_session_auth,
        )
    )  # noqa: F841
    import capo_s3.types.request_payer

    url = endpoint.url.rstrip("/") + "/{Key+}?x-id=ListParts"
    url = url.replace("{Key+}", quote(input_["key"], safe="/"))
    params: list[tuple[str, str]] = []
    if "max_parts" in input_:
        params.append(("max-parts", str(input_["max_parts"])))
    if "part_number_marker" in input_:
        params.append(("part-number-marker", input_["part_number_marker"]))
    if "upload_id" in input_:
        params.append(("uploadId", input_["upload_id"]))
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    if "request_payer" in input_:
        headers["x-amz-request-payer"] = capo_s3.types.request_payer.to_xml_text(
            input_["request_payer"]
        )
    if "expected_bucket_owner" in input_:
        headers["x-amz-expected-bucket-owner"] = input_["expected_bucket_owner"]
    if "sse_customer_algorithm" in input_:
        headers["x-amz-server-side-encryption-customer-algorithm"] = input_[
            "sse_customer_algorithm"
        ]
    if "sse_customer_key" in input_:
        headers["x-amz-server-side-encryption-customer-key"] = input_[
            "sse_customer_key"
        ]
    if "sse_customer_key_md5" in input_:
        headers["x-amz-server-side-encryption-customer-key-MD5"] = input_[
            "sse_customer_key_md5"
        ]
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


def list_parts(
    options: OperationOptions, input_: capo_s3.types.list_parts_request.ListPartsRequest
) -> tuple[capo_s3.types.list_parts_output.ListPartsOutput, zapros.Response]:
    response = options.client.handler.handle(build_request(options, input_))
    try:
        if response.status >= 300:
            response.read()
            raise_error(response, handle_error)
        return handle_response(response), response
    except BaseException:
        response.close()
        raise


async def async_list_parts(
    options: AsyncOperationOptions,
    input_: capo_s3.types.list_parts_request.ListPartsRequest,
) -> tuple[capo_s3.types.list_parts_output.ListPartsOutput, zapros.Response]:
    response = await options.client.handler.ahandle(build_request(options, input_))
    try:
        if response.status >= 300:
            await response.aread()
            raise_error(response, handle_error)
        return await async_handle_response(response), response
    except BaseException:
        await response.aclose()
        raise
