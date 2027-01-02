"""Generated from Smithy shape ``com.amazonaws.s3#CreateSession``."""

from __future__ import annotations

from typing import Any

import zapros
from typing_extensions import Never

import capo_s3._auth._signers
import capo_s3._auth._sigv4
import capo_s3._auth._sigv4a
import capo_s3._protocol.eventstream
import capo_s3.errors.no_such_bucket
import capo_s3.types.create_session_output
import capo_s3.types.create_session_request
import capo_s3.types.server_side_encryption
import capo_s3.types.session_credentials
import capo_s3.types.session_mode
from capo_s3._protocol.xml import (
    Element,
    find_error_element,
    fromstring,
    parse_error_metadata,
)
from capo_s3._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_s3._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_s3.errors import UnknownServiceError

STATUS_CODE_TO_CODE = {404: "NoSuchBucket"}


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
        case "NoSuchBucket":
            raise capo_s3.errors.no_such_bucket.NoSuchBucket._from_xml(
                error_el, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_s3.types.create_session_output.CreateSessionOutput:
    out: capo_s3.types.create_session_output.CreateSessionOutput = (
        capo_s3.types.create_session_output._deserialize_xml(
            fromstring(response.read())
        )
    )
    if "x-amz-server-side-encryption" in response.headers:
        out["server_side_encryption"] = (
            capo_s3.types.server_side_encryption._from_xml_text(
                response.headers["x-amz-server-side-encryption"]
            )
        )
    if "x-amz-server-side-encryption-aws-kms-key-id" in response.headers:
        out["ssekms_key_id"] = response.headers[
            "x-amz-server-side-encryption-aws-kms-key-id"
        ]
    if "x-amz-server-side-encryption-context" in response.headers:
        out["ssekms_encryption_context"] = response.headers[
            "x-amz-server-side-encryption-context"
        ]
    if "x-amz-server-side-encryption-bucket-key-enabled" in response.headers:
        out["bucket_key_enabled"] = (
            response.headers["x-amz-server-side-encryption-bucket-key-enabled"].lower()
            == "true"
        )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_s3.types.create_session_output.CreateSessionOutput:
    out: capo_s3.types.create_session_output.CreateSessionOutput = (
        capo_s3.types.create_session_output._deserialize_xml(
            fromstring(await response.aread())
        )
    )
    if "x-amz-server-side-encryption" in response.headers:
        out["server_side_encryption"] = (
            capo_s3.types.server_side_encryption._from_xml_text(
                response.headers["x-amz-server-side-encryption"]
            )
        )
    if "x-amz-server-side-encryption-aws-kms-key-id" in response.headers:
        out["ssekms_key_id"] = response.headers[
            "x-amz-server-side-encryption-aws-kms-key-id"
        ]
    if "x-amz-server-side-encryption-context" in response.headers:
        out["ssekms_encryption_context"] = response.headers[
            "x-amz-server-side-encryption-context"
        ]
    if "x-amz-server-side-encryption-bucket-key-enabled" in response.headers:
        out["bucket_key_enabled"] = (
            response.headers["x-amz-server-side-encryption-bucket-key-enabled"].lower()
            == "true"
        )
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
    input_: capo_s3.types.create_session_request.CreateSessionRequest,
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
            Key=options.key,
            Prefix=options.prefix,
            CopySource=options.copy_source,
            DisableAccessPoints=options.disable_access_points,
            DisableMultiRegionAccessPoints=options.disable_multi_region_access_points,
            UseArnRegion=options.use_arn_region,
            UseS3ExpressControlEndpoint=options.use_s3_express_control_endpoint,
            DisableS3ExpressSessionAuth=True,
        )
    )  # noqa: F841
    import capo_s3.types.server_side_encryption
    import capo_s3.types.session_mode

    url = endpoint.url.rstrip("/") + "?session"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    if "session_mode" in input_:
        headers["x-amz-create-session-mode"] = capo_s3.types.session_mode._to_xml_text(
            input_["session_mode"]
        )
    if "server_side_encryption" in input_:
        headers["x-amz-server-side-encryption"] = (
            capo_s3.types.server_side_encryption._to_xml_text(
                input_["server_side_encryption"]
            )
        )
    if "ssekms_key_id" in input_:
        headers["x-amz-server-side-encryption-aws-kms-key-id"] = input_["ssekms_key_id"]
    if "ssekms_encryption_context" in input_:
        headers["x-amz-server-side-encryption-context"] = input_[
            "ssekms_encryption_context"
        ]
    if "bucket_key_enabled" in input_:
        headers["x-amz-server-side-encryption-bucket-key-enabled"] = (
            "true" if input_["bucket_key_enabled"] else "false"
        )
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


def create_session(
    options: OperationOptions,
    input_: capo_s3.types.create_session_request.CreateSessionRequest,
) -> tuple[capo_s3.types.create_session_output.CreateSessionOutput, zapros.Response]:
    response = options.client.handler.handle(build_request(options, input_))
    try:
        if response.status >= 300:
            response.read()
            raise_error(response, handle_error)
        return handle_response(response), response
    except BaseException:
        response.close()
        raise


async def async_create_session(
    options: AsyncOperationOptions,
    input_: capo_s3.types.create_session_request.CreateSessionRequest,
) -> tuple[capo_s3.types.create_session_output.CreateSessionOutput, zapros.Response]:
    response = await options.client.handler.ahandle(build_request(options, input_))
    try:
        if response.status >= 300:
            await response.aread()
            raise_error(response, handle_error)
        return await async_handle_response(response), response
    except BaseException:
        await response.aclose()
        raise
