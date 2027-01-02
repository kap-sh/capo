"""Generated from Smithy shape ``com.amazonaws.sns#PublishBatch``."""

from __future__ import annotations

from typing import Any
from urllib.parse import urlencode

import zapros
from typing_extensions import Never

import capo_sns._auth._signers
import capo_sns._auth._sigv4
import capo_sns._protocol.eventstream
import capo_sns.errors.authorization_error_exception
import capo_sns.errors.batch_entry_ids_not_distinct_exception
import capo_sns.errors.batch_request_too_long_exception
import capo_sns.errors.empty_batch_request_exception
import capo_sns.errors.endpoint_disabled_exception
import capo_sns.errors.internal_error_exception
import capo_sns.errors.invalid_batch_entry_id_exception
import capo_sns.errors.invalid_parameter_exception
import capo_sns.errors.invalid_parameter_value_exception
import capo_sns.errors.invalid_security_exception
import capo_sns.errors.kms_access_denied_exception
import capo_sns.errors.kms_disabled_exception
import capo_sns.errors.kms_invalid_state_exception
import capo_sns.errors.kms_not_found_exception
import capo_sns.errors.kms_opt_in_required
import capo_sns.errors.kms_throttling_exception
import capo_sns.errors.not_found_exception
import capo_sns.errors.platform_application_disabled_exception
import capo_sns.errors.too_many_entries_in_batch_request_exception
import capo_sns.errors.validation_exception
import capo_sns.types.batch_result_error_entry_list
import capo_sns.types.publish_batch_input
import capo_sns.types.publish_batch_request_entry_list
import capo_sns.types.publish_batch_response
import capo_sns.types.publish_batch_result_entry_list
from capo_sns._protocol.xml import (
    find_error_element,
    fromstring,
    parse_error_metadata,
)
from capo_sns._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_sns._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_sns.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    root = fromstring(response.read())
    code, message = parse_error_metadata(root)
    error_el = find_error_element(root)
    match code:
        case "AuthorizationError":
            raise capo_sns.errors.authorization_error_exception.AuthorizationErrorException._from_query(
                error_el, message, response=response
            )
        case "BatchEntryIdsNotDistinct":
            raise capo_sns.errors.batch_entry_ids_not_distinct_exception.BatchEntryIdsNotDistinctException._from_query(
                error_el, message, response=response
            )
        case "BatchRequestTooLong":
            raise capo_sns.errors.batch_request_too_long_exception.BatchRequestTooLongException._from_query(
                error_el, message, response=response
            )
        case "EmptyBatchRequest":
            raise capo_sns.errors.empty_batch_request_exception.EmptyBatchRequestException._from_query(
                error_el, message, response=response
            )
        case "EndpointDisabled":
            raise capo_sns.errors.endpoint_disabled_exception.EndpointDisabledException._from_query(
                error_el, message, response=response
            )
        case "InternalError":
            raise capo_sns.errors.internal_error_exception.InternalErrorException._from_query(
                error_el, message, response=response
            )
        case "InvalidBatchEntryId":
            raise capo_sns.errors.invalid_batch_entry_id_exception.InvalidBatchEntryIdException._from_query(
                error_el, message, response=response
            )
        case "InvalidParameter":
            raise capo_sns.errors.invalid_parameter_exception.InvalidParameterException._from_query(
                error_el, message, response=response
            )
        case "ParameterValueInvalid":
            raise capo_sns.errors.invalid_parameter_value_exception.InvalidParameterValueException._from_query(
                error_el, message, response=response
            )
        case "InvalidSecurity":
            raise capo_sns.errors.invalid_security_exception.InvalidSecurityException._from_query(
                error_el, message, response=response
            )
        case "KMSAccessDenied":
            raise capo_sns.errors.kms_access_denied_exception.KMSAccessDeniedException._from_query(
                error_el, message, response=response
            )
        case "KMSDisabled":
            raise capo_sns.errors.kms_disabled_exception.KMSDisabledException._from_query(
                error_el, message, response=response
            )
        case "KMSInvalidState":
            raise capo_sns.errors.kms_invalid_state_exception.KMSInvalidStateException._from_query(
                error_el, message, response=response
            )
        case "KMSNotFound":
            raise capo_sns.errors.kms_not_found_exception.KMSNotFoundException._from_query(
                error_el, message, response=response
            )
        case "KMSOptInRequired":
            raise capo_sns.errors.kms_opt_in_required.KMSOptInRequired._from_query(
                error_el, message, response=response
            )
        case "KMSThrottling":
            raise capo_sns.errors.kms_throttling_exception.KMSThrottlingException._from_query(
                error_el, message, response=response
            )
        case "NotFound":
            raise capo_sns.errors.not_found_exception.NotFoundException._from_query(
                error_el, message, response=response
            )
        case "PlatformApplicationDisabled":
            raise capo_sns.errors.platform_application_disabled_exception.PlatformApplicationDisabledException._from_query(
                error_el, message, response=response
            )
        case "TooManyEntriesInBatchRequest":
            raise capo_sns.errors.too_many_entries_in_batch_request_exception.TooManyEntriesInBatchRequestException._from_query(
                error_el, message, response=response
            )
        case "ValidationException":
            raise capo_sns.errors.validation_exception.ValidationException._from_query(
                error_el, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_sns.types.publish_batch_response.PublishBatchResponse:
    root = fromstring(response.read())
    result = root.find("PublishBatchResult")
    out: capo_sns.types.publish_batch_response.PublishBatchResponse = (
        capo_sns.types.publish_batch_response._deserialize_query(
            result if result is not None else root
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_sns.types.publish_batch_response.PublishBatchResponse:
    root = fromstring(await response.aread())
    result = root.find("PublishBatchResult")
    out: capo_sns.types.publish_batch_response.PublishBatchResponse = (
        capo_sns.types.publish_batch_response._deserialize_query(
            result if result is not None else root
        )
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_sns._auth._signers.Signer | None:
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
            sigv4_config = capo_sns._auth._sigv4.build_sigv4_auth_scheme(
                "sns", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_sns._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_sns.types.publish_batch_input.PublishBatchInput,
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
    pairs.append(("Action", "PublishBatch"))
    pairs.append(("Version", "2010-03-31"))
    capo_sns.types.publish_batch_input._serialize_query(input_, pairs, "")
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


def publish_batch(
    options: OperationOptions,
    input_: capo_sns.types.publish_batch_input.PublishBatchInput,
) -> tuple[capo_sns.types.publish_batch_response.PublishBatchResponse, zapros.Response]:
    response = options.client.handler.handle(build_request(options, input_))
    try:
        if response.status >= 300:
            response.read()
            raise_error(response, handle_error)
        return handle_response(response), response
    except BaseException:
        response.close()
        raise


async def async_publish_batch(
    options: AsyncOperationOptions,
    input_: capo_sns.types.publish_batch_input.PublishBatchInput,
) -> tuple[capo_sns.types.publish_batch_response.PublishBatchResponse, zapros.Response]:
    response = await options.client.handler.ahandle(build_request(options, input_))
    try:
        if response.status >= 300:
            await response.aread()
            raise_error(response, handle_error)
        return await async_handle_response(response), response
    except BaseException:
        await response.aclose()
        raise
