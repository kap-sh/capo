"""Generated from Smithy shape ``com.amazonaws.cloudfront#UpdateDistribution``."""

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
import capo_cloudfront.errors.continuous_deployment_policy_in_use
import capo_cloudfront.errors.entity_limit_exceeded
import capo_cloudfront.errors.entity_not_found
import capo_cloudfront.errors.illegal_field_level_encryption_config_association_with_cache_behavior
import capo_cloudfront.errors.illegal_origin_access_configuration
import capo_cloudfront.errors.illegal_update
import capo_cloudfront.errors.inconsistent_quantities
import capo_cloudfront.errors.invalid_argument
import capo_cloudfront.errors.invalid_default_root_object
import capo_cloudfront.errors.invalid_domain_name_for_origin_access_control
import capo_cloudfront.errors.invalid_error_code
import capo_cloudfront.errors.invalid_forward_cookies
import capo_cloudfront.errors.invalid_function_association
import capo_cloudfront.errors.invalid_geo_restriction_parameter
import capo_cloudfront.errors.invalid_headers_for_s3_origin
import capo_cloudfront.errors.invalid_if_match_version
import capo_cloudfront.errors.invalid_lambda_function_association
import capo_cloudfront.errors.invalid_location_code
import capo_cloudfront.errors.invalid_minimum_protocol_version
import capo_cloudfront.errors.invalid_origin_access_control
import capo_cloudfront.errors.invalid_origin_access_identity
import capo_cloudfront.errors.invalid_origin_keepalive_timeout
import capo_cloudfront.errors.invalid_origin_read_timeout
import capo_cloudfront.errors.invalid_query_string_parameters
import capo_cloudfront.errors.invalid_relative_path
import capo_cloudfront.errors.invalid_required_protocol
import capo_cloudfront.errors.invalid_response_code
import capo_cloudfront.errors.invalid_ttl_order
import capo_cloudfront.errors.invalid_viewer_certificate
import capo_cloudfront.errors.invalid_web_acl_id
import capo_cloudfront.errors.missing_body
import capo_cloudfront.errors.no_such_cache_policy
import capo_cloudfront.errors.no_such_continuous_deployment_policy
import capo_cloudfront.errors.no_such_distribution
import capo_cloudfront.errors.no_such_field_level_encryption_config
import capo_cloudfront.errors.no_such_origin
import capo_cloudfront.errors.no_such_origin_request_policy
import capo_cloudfront.errors.no_such_realtime_log_config
import capo_cloudfront.errors.no_such_response_headers_policy
import capo_cloudfront.errors.precondition_failed
import capo_cloudfront.errors.realtime_log_config_owner_mismatch
import capo_cloudfront.errors.staging_distribution_in_use
import capo_cloudfront.errors.too_many_cache_behaviors
import capo_cloudfront.errors.too_many_certificates
import capo_cloudfront.errors.too_many_cookie_names_in_white_list
import capo_cloudfront.errors.too_many_distribution_cnam_es
import capo_cloudfront.errors.too_many_distributions_associated_to_cache_policy
import capo_cloudfront.errors.too_many_distributions_associated_to_field_level_encryption_config
import capo_cloudfront.errors.too_many_distributions_associated_to_key_group
import capo_cloudfront.errors.too_many_distributions_associated_to_origin_access_control
import capo_cloudfront.errors.too_many_distributions_associated_to_origin_request_policy
import capo_cloudfront.errors.too_many_distributions_associated_to_response_headers_policy
import capo_cloudfront.errors.too_many_distributions_with_function_associations
import capo_cloudfront.errors.too_many_distributions_with_lambda_associations
import capo_cloudfront.errors.too_many_distributions_with_single_function_arn
import capo_cloudfront.errors.too_many_function_associations
import capo_cloudfront.errors.too_many_headers_in_forwarded_values
import capo_cloudfront.errors.too_many_key_groups_associated_to_distribution
import capo_cloudfront.errors.too_many_lambda_function_associations
import capo_cloudfront.errors.too_many_origin_custom_headers
import capo_cloudfront.errors.too_many_origin_groups_per_distribution
import capo_cloudfront.errors.too_many_origins
import capo_cloudfront.errors.too_many_query_string_parameters
import capo_cloudfront.errors.too_many_trusted_signers
import capo_cloudfront.errors.trusted_key_group_does_not_exist
import capo_cloudfront.errors.trusted_signer_does_not_exist
import capo_cloudfront.types.distribution
import capo_cloudfront.types.distribution_config
import capo_cloudfront.types.update_distribution_request
import capo_cloudfront.types.update_distribution_result
from capo_cloudfront._protocol.xml import (
    Element,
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

STATUS_CODE_TO_CODE = {
    401: "RealtimeLogConfigOwnerMismatch",
    403: "AccessDenied",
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
            raise capo_cloudfront.errors.access_denied.AccessDenied._from_xml(
                error_el, message, response=response
            )
        case "CNAMEAlreadyExists":
            raise capo_cloudfront.errors.cname_already_exists.CNAMEAlreadyExists._from_xml(
                error_el, message, response=response
            )
        case "ContinuousDeploymentPolicyInUse":
            raise capo_cloudfront.errors.continuous_deployment_policy_in_use.ContinuousDeploymentPolicyInUse._from_xml(
                error_el, message, response=response
            )
        case "EntityLimitExceeded":
            raise capo_cloudfront.errors.entity_limit_exceeded.EntityLimitExceeded._from_xml(
                error_el, message, response=response
            )
        case "EntityNotFound":
            raise capo_cloudfront.errors.entity_not_found.EntityNotFound._from_xml(
                error_el, message, response=response
            )
        case "IllegalFieldLevelEncryptionConfigAssociationWithCacheBehavior":
            raise capo_cloudfront.errors.illegal_field_level_encryption_config_association_with_cache_behavior.IllegalFieldLevelEncryptionConfigAssociationWithCacheBehavior._from_xml(
                error_el, message, response=response
            )
        case "IllegalOriginAccessConfiguration":
            raise capo_cloudfront.errors.illegal_origin_access_configuration.IllegalOriginAccessConfiguration._from_xml(
                error_el, message, response=response
            )
        case "IllegalUpdate":
            raise capo_cloudfront.errors.illegal_update.IllegalUpdate._from_xml(
                error_el, message, response=response
            )
        case "InconsistentQuantities":
            raise capo_cloudfront.errors.inconsistent_quantities.InconsistentQuantities._from_xml(
                error_el, message, response=response
            )
        case "InvalidArgument":
            raise capo_cloudfront.errors.invalid_argument.InvalidArgument._from_xml(
                error_el, message, response=response
            )
        case "InvalidDefaultRootObject":
            raise capo_cloudfront.errors.invalid_default_root_object.InvalidDefaultRootObject._from_xml(
                error_el, message, response=response
            )
        case "InvalidDomainNameForOriginAccessControl":
            raise capo_cloudfront.errors.invalid_domain_name_for_origin_access_control.InvalidDomainNameForOriginAccessControl._from_xml(
                error_el, message, response=response
            )
        case "InvalidErrorCode":
            raise capo_cloudfront.errors.invalid_error_code.InvalidErrorCode._from_xml(
                error_el, message, response=response
            )
        case "InvalidForwardCookies":
            raise capo_cloudfront.errors.invalid_forward_cookies.InvalidForwardCookies._from_xml(
                error_el, message, response=response
            )
        case "InvalidFunctionAssociation":
            raise capo_cloudfront.errors.invalid_function_association.InvalidFunctionAssociation._from_xml(
                error_el, message, response=response
            )
        case "InvalidGeoRestrictionParameter":
            raise capo_cloudfront.errors.invalid_geo_restriction_parameter.InvalidGeoRestrictionParameter._from_xml(
                error_el, message, response=response
            )
        case "InvalidHeadersForS3Origin":
            raise capo_cloudfront.errors.invalid_headers_for_s3_origin.InvalidHeadersForS3Origin._from_xml(
                error_el, message, response=response
            )
        case "InvalidIfMatchVersion":
            raise capo_cloudfront.errors.invalid_if_match_version.InvalidIfMatchVersion._from_xml(
                error_el, message, response=response
            )
        case "InvalidLambdaFunctionAssociation":
            raise capo_cloudfront.errors.invalid_lambda_function_association.InvalidLambdaFunctionAssociation._from_xml(
                error_el, message, response=response
            )
        case "InvalidLocationCode":
            raise capo_cloudfront.errors.invalid_location_code.InvalidLocationCode._from_xml(
                error_el, message, response=response
            )
        case "InvalidMinimumProtocolVersion":
            raise capo_cloudfront.errors.invalid_minimum_protocol_version.InvalidMinimumProtocolVersion._from_xml(
                error_el, message, response=response
            )
        case "InvalidOriginAccessControl":
            raise capo_cloudfront.errors.invalid_origin_access_control.InvalidOriginAccessControl._from_xml(
                error_el, message, response=response
            )
        case "InvalidOriginAccessIdentity":
            raise capo_cloudfront.errors.invalid_origin_access_identity.InvalidOriginAccessIdentity._from_xml(
                error_el, message, response=response
            )
        case "InvalidOriginKeepaliveTimeout":
            raise capo_cloudfront.errors.invalid_origin_keepalive_timeout.InvalidOriginKeepaliveTimeout._from_xml(
                error_el, message, response=response
            )
        case "InvalidOriginReadTimeout":
            raise capo_cloudfront.errors.invalid_origin_read_timeout.InvalidOriginReadTimeout._from_xml(
                error_el, message, response=response
            )
        case "InvalidQueryStringParameters":
            raise capo_cloudfront.errors.invalid_query_string_parameters.InvalidQueryStringParameters._from_xml(
                error_el, message, response=response
            )
        case "InvalidRelativePath":
            raise capo_cloudfront.errors.invalid_relative_path.InvalidRelativePath._from_xml(
                error_el, message, response=response
            )
        case "InvalidRequiredProtocol":
            raise capo_cloudfront.errors.invalid_required_protocol.InvalidRequiredProtocol._from_xml(
                error_el, message, response=response
            )
        case "InvalidResponseCode":
            raise capo_cloudfront.errors.invalid_response_code.InvalidResponseCode._from_xml(
                error_el, message, response=response
            )
        case "InvalidTTLOrder":
            raise capo_cloudfront.errors.invalid_ttl_order.InvalidTTLOrder._from_xml(
                error_el, message, response=response
            )
        case "InvalidViewerCertificate":
            raise capo_cloudfront.errors.invalid_viewer_certificate.InvalidViewerCertificate._from_xml(
                error_el, message, response=response
            )
        case "InvalidWebACLId":
            raise capo_cloudfront.errors.invalid_web_acl_id.InvalidWebACLId._from_xml(
                error_el, message, response=response
            )
        case "MissingBody":
            raise capo_cloudfront.errors.missing_body.MissingBody._from_xml(
                error_el, message, response=response
            )
        case "NoSuchCachePolicy":
            raise capo_cloudfront.errors.no_such_cache_policy.NoSuchCachePolicy._from_xml(
                error_el, message, response=response
            )
        case "NoSuchContinuousDeploymentPolicy":
            raise capo_cloudfront.errors.no_such_continuous_deployment_policy.NoSuchContinuousDeploymentPolicy._from_xml(
                error_el, message, response=response
            )
        case "NoSuchDistribution":
            raise capo_cloudfront.errors.no_such_distribution.NoSuchDistribution._from_xml(
                error_el, message, response=response
            )
        case "NoSuchFieldLevelEncryptionConfig":
            raise capo_cloudfront.errors.no_such_field_level_encryption_config.NoSuchFieldLevelEncryptionConfig._from_xml(
                error_el, message, response=response
            )
        case "NoSuchOrigin":
            raise capo_cloudfront.errors.no_such_origin.NoSuchOrigin._from_xml(
                error_el, message, response=response
            )
        case "NoSuchOriginRequestPolicy":
            raise capo_cloudfront.errors.no_such_origin_request_policy.NoSuchOriginRequestPolicy._from_xml(
                error_el, message, response=response
            )
        case "NoSuchRealtimeLogConfig":
            raise capo_cloudfront.errors.no_such_realtime_log_config.NoSuchRealtimeLogConfig._from_xml(
                error_el, message, response=response
            )
        case "NoSuchResponseHeadersPolicy":
            raise capo_cloudfront.errors.no_such_response_headers_policy.NoSuchResponseHeadersPolicy._from_xml(
                error_el, message, response=response
            )
        case "PreconditionFailed":
            raise capo_cloudfront.errors.precondition_failed.PreconditionFailed._from_xml(
                error_el, message, response=response
            )
        case "RealtimeLogConfigOwnerMismatch":
            raise capo_cloudfront.errors.realtime_log_config_owner_mismatch.RealtimeLogConfigOwnerMismatch._from_xml(
                error_el, message, response=response
            )
        case "StagingDistributionInUse":
            raise capo_cloudfront.errors.staging_distribution_in_use.StagingDistributionInUse._from_xml(
                error_el, message, response=response
            )
        case "TooManyCacheBehaviors":
            raise capo_cloudfront.errors.too_many_cache_behaviors.TooManyCacheBehaviors._from_xml(
                error_el, message, response=response
            )
        case "TooManyCertificates":
            raise capo_cloudfront.errors.too_many_certificates.TooManyCertificates._from_xml(
                error_el, message, response=response
            )
        case "TooManyCookieNamesInWhiteList":
            raise capo_cloudfront.errors.too_many_cookie_names_in_white_list.TooManyCookieNamesInWhiteList._from_xml(
                error_el, message, response=response
            )
        case "TooManyDistributionCNAMEs":
            raise capo_cloudfront.errors.too_many_distribution_cnam_es.TooManyDistributionCNAMEs._from_xml(
                error_el, message, response=response
            )
        case "TooManyDistributionsAssociatedToCachePolicy":
            raise capo_cloudfront.errors.too_many_distributions_associated_to_cache_policy.TooManyDistributionsAssociatedToCachePolicy._from_xml(
                error_el, message, response=response
            )
        case "TooManyDistributionsAssociatedToFieldLevelEncryptionConfig":
            raise capo_cloudfront.errors.too_many_distributions_associated_to_field_level_encryption_config.TooManyDistributionsAssociatedToFieldLevelEncryptionConfig._from_xml(
                error_el, message, response=response
            )
        case "TooManyDistributionsAssociatedToKeyGroup":
            raise capo_cloudfront.errors.too_many_distributions_associated_to_key_group.TooManyDistributionsAssociatedToKeyGroup._from_xml(
                error_el, message, response=response
            )
        case "TooManyDistributionsAssociatedToOriginAccessControl":
            raise capo_cloudfront.errors.too_many_distributions_associated_to_origin_access_control.TooManyDistributionsAssociatedToOriginAccessControl._from_xml(
                error_el, message, response=response
            )
        case "TooManyDistributionsAssociatedToOriginRequestPolicy":
            raise capo_cloudfront.errors.too_many_distributions_associated_to_origin_request_policy.TooManyDistributionsAssociatedToOriginRequestPolicy._from_xml(
                error_el, message, response=response
            )
        case "TooManyDistributionsAssociatedToResponseHeadersPolicy":
            raise capo_cloudfront.errors.too_many_distributions_associated_to_response_headers_policy.TooManyDistributionsAssociatedToResponseHeadersPolicy._from_xml(
                error_el, message, response=response
            )
        case "TooManyDistributionsWithFunctionAssociations":
            raise capo_cloudfront.errors.too_many_distributions_with_function_associations.TooManyDistributionsWithFunctionAssociations._from_xml(
                error_el, message, response=response
            )
        case "TooManyDistributionsWithLambdaAssociations":
            raise capo_cloudfront.errors.too_many_distributions_with_lambda_associations.TooManyDistributionsWithLambdaAssociations._from_xml(
                error_el, message, response=response
            )
        case "TooManyDistributionsWithSingleFunctionARN":
            raise capo_cloudfront.errors.too_many_distributions_with_single_function_arn.TooManyDistributionsWithSingleFunctionARN._from_xml(
                error_el, message, response=response
            )
        case "TooManyFunctionAssociations":
            raise capo_cloudfront.errors.too_many_function_associations.TooManyFunctionAssociations._from_xml(
                error_el, message, response=response
            )
        case "TooManyHeadersInForwardedValues":
            raise capo_cloudfront.errors.too_many_headers_in_forwarded_values.TooManyHeadersInForwardedValues._from_xml(
                error_el, message, response=response
            )
        case "TooManyKeyGroupsAssociatedToDistribution":
            raise capo_cloudfront.errors.too_many_key_groups_associated_to_distribution.TooManyKeyGroupsAssociatedToDistribution._from_xml(
                error_el, message, response=response
            )
        case "TooManyLambdaFunctionAssociations":
            raise capo_cloudfront.errors.too_many_lambda_function_associations.TooManyLambdaFunctionAssociations._from_xml(
                error_el, message, response=response
            )
        case "TooManyOriginCustomHeaders":
            raise capo_cloudfront.errors.too_many_origin_custom_headers.TooManyOriginCustomHeaders._from_xml(
                error_el, message, response=response
            )
        case "TooManyOriginGroupsPerDistribution":
            raise capo_cloudfront.errors.too_many_origin_groups_per_distribution.TooManyOriginGroupsPerDistribution._from_xml(
                error_el, message, response=response
            )
        case "TooManyOrigins":
            raise capo_cloudfront.errors.too_many_origins.TooManyOrigins._from_xml(
                error_el, message, response=response
            )
        case "TooManyQueryStringParameters":
            raise capo_cloudfront.errors.too_many_query_string_parameters.TooManyQueryStringParameters._from_xml(
                error_el, message, response=response
            )
        case "TooManyTrustedSigners":
            raise capo_cloudfront.errors.too_many_trusted_signers.TooManyTrustedSigners._from_xml(
                error_el, message, response=response
            )
        case "TrustedKeyGroupDoesNotExist":
            raise capo_cloudfront.errors.trusted_key_group_does_not_exist.TrustedKeyGroupDoesNotExist._from_xml(
                error_el, message, response=response
            )
        case "TrustedSignerDoesNotExist":
            raise capo_cloudfront.errors.trusted_signer_does_not_exist.TrustedSignerDoesNotExist._from_xml(
                error_el, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_cloudfront.types.update_distribution_result.UpdateDistributionResult:
    payload = response.read()
    out: capo_cloudfront.types.update_distribution_result.UpdateDistributionResult = {}  # type: ignore[typeddict-item]
    if payload:
        out["distribution"] = capo_cloudfront.types.distribution._deserialize_xml(
            fromstring(payload)
        )
    if "ETag" in response.headers:
        out["e_tag"] = response.headers["ETag"]
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_cloudfront.types.update_distribution_result.UpdateDistributionResult:
    payload = await response.aread()
    out: capo_cloudfront.types.update_distribution_result.UpdateDistributionResult = {}  # type: ignore[typeddict-item]
    if payload:
        out["distribution"] = capo_cloudfront.types.distribution._deserialize_xml(
            fromstring(payload)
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
    input_: capo_cloudfront.types.update_distribution_request.UpdateDistributionRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
            Region=options.region,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/2020-05-31/distribution/{Id}/config"
    url = url.replace("{Id}", quote(input_["id"], safe=""))
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    if "if_match" in input_:
        headers["If-Match"] = input_["if_match"]
    payload_root = Element("_")
    capo_cloudfront.types.distribution_config._serialize_xml(
        input_["distribution_config"], payload_root, "DistributionConfig"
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


def update_distribution(
    options: OperationOptions,
    input_: capo_cloudfront.types.update_distribution_request.UpdateDistributionRequest,
) -> tuple[
    capo_cloudfront.types.update_distribution_result.UpdateDistributionResult,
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


async def async_update_distribution(
    options: AsyncOperationOptions,
    input_: capo_cloudfront.types.update_distribution_request.UpdateDistributionRequest,
) -> tuple[
    capo_cloudfront.types.update_distribution_result.UpdateDistributionResult,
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
