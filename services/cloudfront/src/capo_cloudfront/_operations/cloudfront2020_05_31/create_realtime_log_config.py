"""Generated from Smithy shape ``com.amazonaws.cloudfront#CreateRealtimeLogConfig``."""

from __future__ import annotations

from typing import Any

import zapros
from typing_extensions import Never

import capo_cloudfront._auth._signers
import capo_cloudfront._auth._sigv4
import capo_cloudfront._protocol.eventstream
import capo_cloudfront.errors.access_denied
import capo_cloudfront.errors.invalid_argument
import capo_cloudfront.errors.realtime_log_config_already_exists
import capo_cloudfront.errors.too_many_realtime_log_configs
import capo_cloudfront.types.create_realtime_log_config_request
import capo_cloudfront.types.create_realtime_log_config_result
import capo_cloudfront.types.end_point_list
import capo_cloudfront.types.field_list
import capo_cloudfront.types.realtime_log_config
from capo_cloudfront._protocol.xml import (
    Element,
    SubElement,
    find_error_element,
    fromstring,
    parse_error_metadata,
    tostring,
)
from capo_cloudfront._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_cloudfront._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_cloudfront.errors import UnknownServiceError

STATUS_CODE_TO_CODE = {403: "AccessDenied", 409: "RealtimeLogConfigAlreadyExists"}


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
            raise capo_cloudfront.errors.access_denied.AccessDenied._from_xml(
                error_el, message, response=response
            )
        case "InvalidArgument":
            raise capo_cloudfront.errors.invalid_argument.InvalidArgument._from_xml(
                error_el, message, response=response
            )
        case "RealtimeLogConfigAlreadyExists":
            raise capo_cloudfront.errors.realtime_log_config_already_exists.RealtimeLogConfigAlreadyExists._from_xml(
                error_el, message, response=response
            )
        case "TooManyRealtimeLogConfigs":
            raise capo_cloudfront.errors.too_many_realtime_log_configs.TooManyRealtimeLogConfigs._from_xml(
                error_el, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_cloudfront.types.create_realtime_log_config_result.CreateRealtimeLogConfigResult:
    out: capo_cloudfront.types.create_realtime_log_config_result.CreateRealtimeLogConfigResult = capo_cloudfront.types.create_realtime_log_config_result._deserialize_xml(
        fromstring(response.read())
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_cloudfront.types.create_realtime_log_config_result.CreateRealtimeLogConfigResult:
    out: capo_cloudfront.types.create_realtime_log_config_result.CreateRealtimeLogConfigResult = capo_cloudfront.types.create_realtime_log_config_result._deserialize_xml(
        fromstring(await response.aread())
    )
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
    input_: capo_cloudfront.types.create_realtime_log_config_request.CreateRealtimeLogConfigRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
            Region=options.region,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/2020-05-31/realtime-log-config"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    import capo_cloudfront.types.end_point_list
    import capo_cloudfront.types.field_list

    root = Element("CreateRealtimeLogConfigRequest")
    if "end_points" in input_:
        capo_cloudfront.types.end_point_list._serialize_xml(
            input_["end_points"], root, "EndPoints"
        )
    if "fields" in input_:
        capo_cloudfront.types.field_list._serialize_xml(
            input_["fields"], root, "Fields"
        )
    if "name" in input_:
        SubElement(root, "Name").text = input_["name"]
    if "sampling_rate" in input_:
        SubElement(root, "SamplingRate").text = str(input_["sampling_rate"])
    body: bytes | None = tostring(root)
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
        normalized_url, "POST", headers=headers, body=body, context={"signer": signer}
    )


def create_realtime_log_config(
    options: OperationOptions,
    input_: capo_cloudfront.types.create_realtime_log_config_request.CreateRealtimeLogConfigRequest,
) -> tuple[
    capo_cloudfront.types.create_realtime_log_config_result.CreateRealtimeLogConfigResult,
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


async def async_create_realtime_log_config(
    options: AsyncOperationOptions,
    input_: capo_cloudfront.types.create_realtime_log_config_request.CreateRealtimeLogConfigRequest,
) -> tuple[
    capo_cloudfront.types.create_realtime_log_config_result.CreateRealtimeLogConfigResult,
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
