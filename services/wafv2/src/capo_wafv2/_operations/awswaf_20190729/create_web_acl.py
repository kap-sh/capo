"""Generated from Smithy shape ``com.amazonaws.wafv2#CreateWebACL``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_wafv2._auth._signers
import capo_wafv2._auth._sigv4
import capo_wafv2._protocol.eventstream
import capo_wafv2.errors.waf_configuration_warning_exception
import capo_wafv2.errors.waf_duplicate_item_exception
import capo_wafv2.errors.waf_expired_managed_rule_group_version_exception
import capo_wafv2.errors.waf_internal_error_exception
import capo_wafv2.errors.waf_invalid_operation_exception
import capo_wafv2.errors.waf_invalid_parameter_exception
import capo_wafv2.errors.waf_invalid_resource_exception
import capo_wafv2.errors.waf_limits_exceeded_exception
import capo_wafv2.errors.waf_nonexistent_item_exception
import capo_wafv2.errors.waf_optimistic_lock_exception
import capo_wafv2.errors.waf_subscription_not_found_exception
import capo_wafv2.errors.waf_tag_operation_exception
import capo_wafv2.errors.waf_tag_operation_internal_error_exception
import capo_wafv2.errors.waf_unavailable_entity_exception
import capo_wafv2.types.analytics_config
import capo_wafv2.types.application_config
import capo_wafv2.types.association_config
import capo_wafv2.types.captcha_config
import capo_wafv2.types.challenge_config
import capo_wafv2.types.create_web_acl_request
import capo_wafv2.types.create_web_acl_response
import capo_wafv2.types.custom_response_bodies
import capo_wafv2.types.data_protection_config
import capo_wafv2.types.default_action
import capo_wafv2.types.monetization_config
import capo_wafv2.types.on_source_d_do_s_protection_config
import capo_wafv2.types.rules
import capo_wafv2.types.scope
import capo_wafv2.types.tag_list
import capo_wafv2.types.token_domains
import capo_wafv2.types.visibility_config
import capo_wafv2.types.web_acl_summary
from capo_wafv2._protocol.errors import parse_error_metadata_json
from capo_wafv2._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_wafv2._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_wafv2.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "WAFConfigurationWarningException":
            raise capo_wafv2.errors.waf_configuration_warning_exception.WAFConfigurationWarningException._from_aws_json_1_1(
                data, message, response=response
            )
        case "WAFDuplicateItemException":
            raise capo_wafv2.errors.waf_duplicate_item_exception.WAFDuplicateItemException._from_aws_json_1_1(
                data, message, response=response
            )
        case "WAFExpiredManagedRuleGroupVersionException":
            raise capo_wafv2.errors.waf_expired_managed_rule_group_version_exception.WAFExpiredManagedRuleGroupVersionException._from_aws_json_1_1(
                data, message, response=response
            )
        case "WAFInternalErrorException":
            raise capo_wafv2.errors.waf_internal_error_exception.WAFInternalErrorException._from_aws_json_1_1(
                data, message, response=response
            )
        case "WAFInvalidOperationException":
            raise capo_wafv2.errors.waf_invalid_operation_exception.WAFInvalidOperationException._from_aws_json_1_1(
                data, message, response=response
            )
        case "WAFInvalidParameterException":
            raise capo_wafv2.errors.waf_invalid_parameter_exception.WAFInvalidParameterException._from_aws_json_1_1(
                data, message, response=response
            )
        case "WAFInvalidResourceException":
            raise capo_wafv2.errors.waf_invalid_resource_exception.WAFInvalidResourceException._from_aws_json_1_1(
                data, message, response=response
            )
        case "WAFLimitsExceededException":
            raise capo_wafv2.errors.waf_limits_exceeded_exception.WAFLimitsExceededException._from_aws_json_1_1(
                data, message, response=response
            )
        case "WAFNonexistentItemException":
            raise capo_wafv2.errors.waf_nonexistent_item_exception.WAFNonexistentItemException._from_aws_json_1_1(
                data, message, response=response
            )
        case "WAFOptimisticLockException":
            raise capo_wafv2.errors.waf_optimistic_lock_exception.WAFOptimisticLockException._from_aws_json_1_1(
                data, message, response=response
            )
        case "WAFSubscriptionNotFoundException":
            raise capo_wafv2.errors.waf_subscription_not_found_exception.WAFSubscriptionNotFoundException._from_aws_json_1_1(
                data, message, response=response
            )
        case "WAFTagOperationException":
            raise capo_wafv2.errors.waf_tag_operation_exception.WAFTagOperationException._from_aws_json_1_1(
                data, message, response=response
            )
        case "WAFTagOperationInternalErrorException":
            raise capo_wafv2.errors.waf_tag_operation_internal_error_exception.WAFTagOperationInternalErrorException._from_aws_json_1_1(
                data, message, response=response
            )
        case "WAFUnavailableEntityException":
            raise capo_wafv2.errors.waf_unavailable_entity_exception.WAFUnavailableEntityException._from_aws_json_1_1(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_wafv2.types.create_web_acl_response.CreateWebACLResponse:
    out: capo_wafv2.types.create_web_acl_response.CreateWebACLResponse = (
        capo_wafv2.types.create_web_acl_response._deserialize_aws_json_1_1(
            json.loads(response.read() or b"{}")
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_wafv2.types.create_web_acl_response.CreateWebACLResponse:
    out: capo_wafv2.types.create_web_acl_response.CreateWebACLResponse = (
        capo_wafv2.types.create_web_acl_response._deserialize_aws_json_1_1(
            json.loads(await response.aread() or b"{}")
        )
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_wafv2._auth._signers.Signer | None:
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
            sigv4_config = capo_wafv2._auth._sigv4.build_sigv4_auth_scheme(
                "wafv2", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_wafv2._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_wafv2.types.create_web_acl_request.CreateWebACLRequest,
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
    headers["X-Amz-Target"] = "AWSWAF_20190729.CreateWebACL"
    body: bytes | None = json.dumps(
        capo_wafv2.types.create_web_acl_request._serialize_aws_json_1_1(input_),
        allow_nan=False,
    ).encode()
    headers["content-type"] = "application/x-amz-json-1.1"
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


def create_web_acl(
    options: OperationOptions,
    input_: capo_wafv2.types.create_web_acl_request.CreateWebACLRequest,
) -> tuple[
    capo_wafv2.types.create_web_acl_response.CreateWebACLResponse, zapros.Response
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


async def async_create_web_acl(
    options: AsyncOperationOptions,
    input_: capo_wafv2.types.create_web_acl_request.CreateWebACLRequest,
) -> tuple[
    capo_wafv2.types.create_web_acl_response.CreateWebACLResponse, zapros.Response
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
