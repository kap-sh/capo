"""Generated from Smithy shape ``com.amazonaws.redshift#EnableLogging``."""

from __future__ import annotations

from typing import Any
from urllib.parse import urlencode

import zapros
from typing_extensions import Never

import capo_redshift._auth._signers
import capo_redshift._auth._sigv4
import capo_redshift._protocol.eventstream
import capo_redshift.errors.bucket_not_found_fault
import capo_redshift.errors.cluster_not_found_fault
import capo_redshift.errors.insufficient_s3_bucket_policy_fault
import capo_redshift.errors.invalid_cluster_state_fault
import capo_redshift.errors.invalid_s3_bucket_name_fault
import capo_redshift.errors.invalid_s3_key_prefix_fault
import capo_redshift.errors.unsupported_operation_fault
import capo_redshift.types.enable_logging_message
import capo_redshift.types.log_destination_type
import capo_redshift.types.log_type_list
import capo_redshift.types.logging_status
import capo_redshift.types.s3_table_publish_status
import capo_redshift.types.t_stamp
from capo_redshift._protocol.errors import find_error_element, parse_error_metadata
from capo_redshift._protocol.xml import fromstring
from capo_redshift._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_redshift._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_redshift.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    root = fromstring(response.read())
    code, message = parse_error_metadata(root)
    error_el = find_error_element(root)
    match code:
        case "BucketNotFoundFault":
            raise capo_redshift.errors.bucket_not_found_fault.BucketNotFoundFault.from_query(
                error_el, message, response=response
            )
        case "ClusterNotFound":
            raise capo_redshift.errors.cluster_not_found_fault.ClusterNotFoundFault.from_query(
                error_el, message, response=response
            )
        case "InsufficientS3BucketPolicyFault":
            raise capo_redshift.errors.insufficient_s3_bucket_policy_fault.InsufficientS3BucketPolicyFault.from_query(
                error_el, message, response=response
            )
        case "InvalidClusterState":
            raise capo_redshift.errors.invalid_cluster_state_fault.InvalidClusterStateFault.from_query(
                error_el, message, response=response
            )
        case "InvalidS3BucketNameFault":
            raise capo_redshift.errors.invalid_s3_bucket_name_fault.InvalidS3BucketNameFault.from_query(
                error_el, message, response=response
            )
        case "InvalidS3KeyPrefixFault":
            raise capo_redshift.errors.invalid_s3_key_prefix_fault.InvalidS3KeyPrefixFault.from_query(
                error_el, message, response=response
            )
        case "UnsupportedOperation":
            raise capo_redshift.errors.unsupported_operation_fault.UnsupportedOperationFault.from_query(
                error_el, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_redshift.types.logging_status.LoggingStatus:
    root = fromstring(response.read())
    result = root.find("EnableLoggingResult")
    out: capo_redshift.types.logging_status.LoggingStatus = (
        capo_redshift.types.logging_status.deserialize_query(
            result if result is not None else root
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_redshift.types.logging_status.LoggingStatus:
    root = fromstring(await response.aread())
    result = root.find("EnableLoggingResult")
    out: capo_redshift.types.logging_status.LoggingStatus = (
        capo_redshift.types.logging_status.deserialize_query(
            result if result is not None else root
        )
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_redshift._auth._signers.Signer | None:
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
            sigv4_config = capo_redshift._auth._sigv4.build_sigv4_auth_scheme(
                "redshift", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_redshift._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_redshift.types.enable_logging_message.EnableLoggingMessage,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    pairs: list[tuple[str, str]] = []
    pairs.append(("Action", "EnableLogging"))
    pairs.append(("Version", "2012-12-01"))
    capo_redshift.types.enable_logging_message.serialize_query(input_, pairs, "")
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


def enable_logging(
    options: OperationOptions,
    input_: capo_redshift.types.enable_logging_message.EnableLoggingMessage,
) -> tuple[capo_redshift.types.logging_status.LoggingStatus, zapros.Response]:
    response = options.client.handler.handle(build_request(options, input_))
    try:
        if response.status >= 300:
            response.read()
            raise_error(response, handle_error)
        return handle_response(response), response
    except BaseException:
        response.close()
        raise


async def async_enable_logging(
    options: AsyncOperationOptions,
    input_: capo_redshift.types.enable_logging_message.EnableLoggingMessage,
) -> tuple[capo_redshift.types.logging_status.LoggingStatus, zapros.Response]:
    response = await options.client.handler.ahandle(build_request(options, input_))
    try:
        if response.status >= 300:
            await response.aread()
            raise_error(response, handle_error)
        return await async_handle_response(response), response
    except BaseException:
        await response.aclose()
        raise
