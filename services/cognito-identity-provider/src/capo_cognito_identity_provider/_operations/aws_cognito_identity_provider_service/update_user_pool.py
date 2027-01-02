"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#UpdateUserPool``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_cognito_identity_provider._auth._signers
import capo_cognito_identity_provider._auth._sigv4
import capo_cognito_identity_provider._protocol.eventstream
import capo_cognito_identity_provider.errors.concurrent_modification_exception
import capo_cognito_identity_provider.errors.feature_unavailable_in_tier_exception
import capo_cognito_identity_provider.errors.internal_error_exception
import capo_cognito_identity_provider.errors.invalid_email_role_access_policy_exception
import capo_cognito_identity_provider.errors.invalid_parameter_exception
import capo_cognito_identity_provider.errors.invalid_sms_role_access_policy_exception
import capo_cognito_identity_provider.errors.invalid_sms_role_trust_relationship_exception
import capo_cognito_identity_provider.errors.not_authorized_exception
import capo_cognito_identity_provider.errors.operation_not_enabled_exception
import capo_cognito_identity_provider.errors.resource_not_found_exception
import capo_cognito_identity_provider.errors.tier_change_not_allowed_exception
import capo_cognito_identity_provider.errors.too_many_requests_exception
import capo_cognito_identity_provider.errors.user_import_in_progress_exception
import capo_cognito_identity_provider.errors.user_pool_tagging_exception
import capo_cognito_identity_provider.types.account_recovery_setting_type
import capo_cognito_identity_provider.types.acr_configuration_type
import capo_cognito_identity_provider.types.admin_create_user_config_type
import capo_cognito_identity_provider.types.dcr_configuration_type
import capo_cognito_identity_provider.types.deletion_protection_type
import capo_cognito_identity_provider.types.device_configuration_type
import capo_cognito_identity_provider.types.email_configuration_type
import capo_cognito_identity_provider.types.issuer_configuration_type
import capo_cognito_identity_provider.types.key_configuration_type
import capo_cognito_identity_provider.types.lambda_config_type
import capo_cognito_identity_provider.types.sms_configuration_type
import capo_cognito_identity_provider.types.update_user_pool_request
import capo_cognito_identity_provider.types.update_user_pool_response
import capo_cognito_identity_provider.types.user_attribute_update_settings_type
import capo_cognito_identity_provider.types.user_pool_add_ons_type
import capo_cognito_identity_provider.types.user_pool_mfa_type
import capo_cognito_identity_provider.types.user_pool_policy_type
import capo_cognito_identity_provider.types.user_pool_tags_type
import capo_cognito_identity_provider.types.user_pool_tier_type
import capo_cognito_identity_provider.types.verification_message_template_type
import capo_cognito_identity_provider.types.verified_attributes_list_type
from capo_cognito_identity_provider._protocol.errors import parse_error_metadata_json
from capo_cognito_identity_provider._rule_engine._endpoint_rule_set import (
    EndpointParams,
    resolve,
)
from capo_cognito_identity_provider._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_cognito_identity_provider.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "ConcurrentModificationException":
            raise capo_cognito_identity_provider.errors.concurrent_modification_exception.ConcurrentModificationException._from_aws_json_1_1(
                data, message, response=response
            )
        case "FeatureUnavailableInTierException":
            raise capo_cognito_identity_provider.errors.feature_unavailable_in_tier_exception.FeatureUnavailableInTierException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InternalErrorException":
            raise capo_cognito_identity_provider.errors.internal_error_exception.InternalErrorException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidEmailRoleAccessPolicyException":
            raise capo_cognito_identity_provider.errors.invalid_email_role_access_policy_exception.InvalidEmailRoleAccessPolicyException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidParameterException":
            raise capo_cognito_identity_provider.errors.invalid_parameter_exception.InvalidParameterException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidSmsRoleAccessPolicyException":
            raise capo_cognito_identity_provider.errors.invalid_sms_role_access_policy_exception.InvalidSmsRoleAccessPolicyException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidSmsRoleTrustRelationshipException":
            raise capo_cognito_identity_provider.errors.invalid_sms_role_trust_relationship_exception.InvalidSmsRoleTrustRelationshipException._from_aws_json_1_1(
                data, message, response=response
            )
        case "NotAuthorizedException":
            raise capo_cognito_identity_provider.errors.not_authorized_exception.NotAuthorizedException._from_aws_json_1_1(
                data, message, response=response
            )
        case "OperationNotEnabledException":
            raise capo_cognito_identity_provider.errors.operation_not_enabled_exception.OperationNotEnabledException._from_aws_json_1_1(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_cognito_identity_provider.errors.resource_not_found_exception.ResourceNotFoundException._from_aws_json_1_1(
                data, message, response=response
            )
        case "TierChangeNotAllowedException":
            raise capo_cognito_identity_provider.errors.tier_change_not_allowed_exception.TierChangeNotAllowedException._from_aws_json_1_1(
                data, message, response=response
            )
        case "TooManyRequestsException":
            raise capo_cognito_identity_provider.errors.too_many_requests_exception.TooManyRequestsException._from_aws_json_1_1(
                data, message, response=response
            )
        case "UserImportInProgressException":
            raise capo_cognito_identity_provider.errors.user_import_in_progress_exception.UserImportInProgressException._from_aws_json_1_1(
                data, message, response=response
            )
        case "UserPoolTaggingException":
            raise capo_cognito_identity_provider.errors.user_pool_tagging_exception.UserPoolTaggingException._from_aws_json_1_1(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_cognito_identity_provider.types.update_user_pool_response.UpdateUserPoolResponse:
    out: capo_cognito_identity_provider.types.update_user_pool_response.UpdateUserPoolResponse = {}  # type: ignore[typeddict-item]
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_cognito_identity_provider.types.update_user_pool_response.UpdateUserPoolResponse:
    out: capo_cognito_identity_provider.types.update_user_pool_response.UpdateUserPoolResponse = {}  # type: ignore[typeddict-item]
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_cognito_identity_provider._auth._signers.Signer | None:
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
            sigv4_config = (
                capo_cognito_identity_provider._auth._sigv4.build_sigv4_auth_scheme(
                    "cognito-idp", options.region, endpoint_scheme
                )
            )
            if sigv4_config is not None:
                return capo_cognito_identity_provider._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_cognito_identity_provider.types.update_user_pool_request.UpdateUserPoolRequest,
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
    headers["X-Amz-Target"] = "AWSCognitoIdentityProviderService.UpdateUserPool"
    body: bytes | None = json.dumps(
        capo_cognito_identity_provider.types.update_user_pool_request._serialize_aws_json_1_1(
            input_
        ),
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


def update_user_pool(
    options: OperationOptions,
    input_: capo_cognito_identity_provider.types.update_user_pool_request.UpdateUserPoolRequest,
) -> tuple[
    capo_cognito_identity_provider.types.update_user_pool_response.UpdateUserPoolResponse,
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


async def async_update_user_pool(
    options: AsyncOperationOptions,
    input_: capo_cognito_identity_provider.types.update_user_pool_request.UpdateUserPoolRequest,
) -> tuple[
    capo_cognito_identity_provider.types.update_user_pool_response.UpdateUserPoolResponse,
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
