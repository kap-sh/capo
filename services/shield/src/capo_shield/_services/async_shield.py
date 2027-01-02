"""Generated from Smithy shape ``com.amazonaws.shield#AWSShield_20160616``."""

import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_shield._auth._signers
import capo_shield._auth._sigv4
from capo_shield._auth._identity import Credentials
from capo_shield._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_shield._auth._zapros_handler import AuthMiddleware
from capo_shield._pagination import resolve_path as _resolve_path
from capo_shield._services._aws_config import aaws_config
from capo_shield._services._pipeline import (
    AsyncInterceptor,
    AsyncOperationOptions,
    AsyncOperationRequest,
    AsyncOperationResponse,
    OperationLogging,
    RateLimiter,
    RetryQuota,
    aexecute_pipeline,
    alog_operation,
    arate_limit,
    aretry,
)

if TYPE_CHECKING:
    import capo_shield.types.associate_drt_log_bucket_request
    import capo_shield.types.associate_drt_log_bucket_response
    import capo_shield.types.associate_drt_role_request
    import capo_shield.types.associate_drt_role_response
    import capo_shield.types.associate_health_check_request
    import capo_shield.types.associate_health_check_response
    import capo_shield.types.associate_proactive_engagement_details_request
    import capo_shield.types.associate_proactive_engagement_details_response
    import capo_shield.types.attack_id
    import capo_shield.types.attack_summary
    import capo_shield.types.auto_renew
    import capo_shield.types.create_protection_group_request
    import capo_shield.types.create_protection_group_response
    import capo_shield.types.create_protection_request
    import capo_shield.types.create_protection_response
    import capo_shield.types.create_subscription_request
    import capo_shield.types.create_subscription_response
    import capo_shield.types.delete_protection_group_request
    import capo_shield.types.delete_protection_group_response
    import capo_shield.types.delete_protection_request
    import capo_shield.types.delete_protection_response
    import capo_shield.types.delete_subscription_request
    import capo_shield.types.delete_subscription_response
    import capo_shield.types.describe_attack_request
    import capo_shield.types.describe_attack_response
    import capo_shield.types.describe_attack_statistics_request
    import capo_shield.types.describe_attack_statistics_response
    import capo_shield.types.describe_drt_access_request
    import capo_shield.types.describe_drt_access_response
    import capo_shield.types.describe_emergency_contact_settings_request
    import capo_shield.types.describe_emergency_contact_settings_response
    import capo_shield.types.describe_protection_group_request
    import capo_shield.types.describe_protection_group_response
    import capo_shield.types.describe_protection_request
    import capo_shield.types.describe_protection_response
    import capo_shield.types.describe_subscription_request
    import capo_shield.types.describe_subscription_response
    import capo_shield.types.disable_application_layer_automatic_response_request
    import capo_shield.types.disable_application_layer_automatic_response_response
    import capo_shield.types.disable_proactive_engagement_request
    import capo_shield.types.disable_proactive_engagement_response
    import capo_shield.types.disassociate_drt_log_bucket_request
    import capo_shield.types.disassociate_drt_log_bucket_response
    import capo_shield.types.disassociate_drt_role_request
    import capo_shield.types.disassociate_drt_role_response
    import capo_shield.types.disassociate_health_check_request
    import capo_shield.types.disassociate_health_check_response
    import capo_shield.types.emergency_contact_list
    import capo_shield.types.enable_application_layer_automatic_response_request
    import capo_shield.types.enable_application_layer_automatic_response_response
    import capo_shield.types.enable_proactive_engagement_request
    import capo_shield.types.enable_proactive_engagement_response
    import capo_shield.types.get_subscription_state_request
    import capo_shield.types.get_subscription_state_response
    import capo_shield.types.health_check_arn
    import capo_shield.types.inclusion_protection_filters
    import capo_shield.types.inclusion_protection_group_filters
    import capo_shield.types.list_attacks_request
    import capo_shield.types.list_attacks_response
    import capo_shield.types.list_protection_groups_request
    import capo_shield.types.list_protection_groups_response
    import capo_shield.types.list_protections_request
    import capo_shield.types.list_protections_response
    import capo_shield.types.list_resources_in_protection_group_request
    import capo_shield.types.list_resources_in_protection_group_response
    import capo_shield.types.list_tags_for_resource_request
    import capo_shield.types.list_tags_for_resource_response
    import capo_shield.types.log_bucket
    import capo_shield.types.max_results
    import capo_shield.types.protected_resource_type
    import capo_shield.types.protection
    import capo_shield.types.protection_group_aggregation
    import capo_shield.types.protection_group_id
    import capo_shield.types.protection_group_members
    import capo_shield.types.protection_group_pattern
    import capo_shield.types.protection_id
    import capo_shield.types.protection_name
    import capo_shield.types.resource_arn
    import capo_shield.types.resource_arn_filter_list
    import capo_shield.types.response_action
    import capo_shield.types.role_arn
    import capo_shield.types.tag_key_list
    import capo_shield.types.tag_list
    import capo_shield.types.tag_resource_request
    import capo_shield.types.tag_resource_response
    import capo_shield.types.time_range
    import capo_shield.types.token
    import capo_shield.types.untag_resource_request
    import capo_shield.types.untag_resource_response
    import capo_shield.types.update_application_layer_automatic_response_request
    import capo_shield.types.update_application_layer_automatic_response_response
    import capo_shield.types.update_emergency_contact_settings_request
    import capo_shield.types.update_emergency_contact_settings_response
    import capo_shield.types.update_protection_group_request
    import capo_shield.types.update_protection_group_response
    import capo_shield.types.update_subscription_request
    import capo_shield.types.update_subscription_response


class AsyncShieldClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    protocol: Literal["awsJson1_1", "rpcv2Cbor"]
    region: str | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncShieldClient:
    """A client for the ``Shield`` service.

    Args:
        http_handler: HTTP handler for sending requests. If not provided, creates a default handler.
        operation_interceptors: Interceptors that wrap every operation call. If not provided, defaults to an empty list.
        retry_max_attempts: Maximum number of times to retry a failed operation. Defaults to 3.
        retry_mode: ``"standard"`` (the default) or ``"adaptive"``, which also slows the whole client down when the service throttles it.
        protocol: The wire protocol to call the service with. ``"rpcv2Cbor"`` needs the ``cbor`` extra.
        region: The value of the ``AWS::Region`` endpoint parameter.
        use_dual_stack: The value of the ``AWS::UseDualStack`` endpoint parameter.
        use_fips: The value of the ``AWS::UseFIPS`` endpoint parameter.
        endpoint: The value of the ``SDK::Endpoint`` endpoint parameter.
        credentials: AWS credentials for request signing.
        credentials_provider: Provider that resolves AWS credentials. Takes precedence over ``credentials``.
        anonymous: Send requests unsigned, without resolving credentials, even for operations that require authentication.
    """

    def __init__(
        self,
        http_handler: AsyncBaseHandler | None = None,
        operation_interceptors: Iterable[AsyncInterceptor[Any, Any]] | None = None,
        retry_max_attempts: int | None = None,
        retry_mode: Literal["standard", "adaptive"] | None = None,
        protocol: Literal["awsJson1_1", "rpcv2Cbor"] = "awsJson1_1",
        region: str | None = None,
        use_dual_stack: bool | None = None,
        use_fips: bool | None = None,
        endpoint: str | None = None,
        credentials: Credentials | None = None,
        credentials_provider: CredentialsProvider | None = None,
        anonymous: bool | None = None,
    ):
        client = AsyncClient(http_handler)
        # The handler the user gave us, or the default one for this environment.
        # The SDK middlewares wrap it below, and the credential resolvers borrow
        # it for their one-off calls.
        raw_handler = client.handler
        self._client = client.wrap_with_middleware(lambda next: AuthMiddleware(next))
        # One retry quota for all of this client's operations.
        self._retry_quota = RetryQuota()
        # One send-rate limiter too, used when retry_mode is adaptive.
        self._rate_limiter = RateLimiter()
        if credentials is not None and credentials_provider is not None:
            warnings.warn(
                "Both credentials and credentials_provider given; provider takes precedence"
            )
        resolved_credentials_provider: IdentityProvider[Credentials] | None = (
            credentials_provider
        )
        if resolved_credentials_provider is None and credentials is not None:
            resolved_credentials_provider = StaticAwsCredentialsProvider(credentials)
        if resolved_credentials_provider is None and credentials is None:
            resolved_credentials_provider = default_aws_credentials_chain(
                AsyncClient(raw_handler), region=region
            )
        self._config = AsyncShieldClientConfig(
            {
                "operation_interceptors": operation_interceptors or [],
                "retry_max_attempts": retry_max_attempts,
                "retry_mode": retry_mode,
                "protocol": protocol,
                "region": region,
                "use_dual_stack": use_dual_stack,
                "use_fips": use_fips,
                "endpoint": endpoint,
                "credentials_provider": resolved_credentials_provider,
                "anonymous": anonymous,
            }
        )

    def _operation_options(
        self,
        config_overrides: Optional[AsyncShieldClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncShieldClientConfig = config_overrides or {}
        interceptors_: list[AsyncInterceptor[Any, Any]] = [
            *overrides.get(
                "operation_interceptors", self._config.get("operation_interceptors", [])
            ),
            aaws_config(),
        ]
        if operation_logging is not None:
            interceptors_.append(alog_operation(operation_logging))
        interceptors_.append(aretry())
        interceptors_.append(arate_limit())
        options_: AsyncOperationOptions = AsyncOperationOptions(
            client=self._client,
            retry_quota=self._retry_quota,
            rate_limiter=self._rate_limiter,
            retry_max_attempts=overrides.get(
                "retry_max_attempts", self._config.get("retry_max_attempts")
            ),
            retry_mode=overrides.get("retry_mode", self._config.get("retry_mode")),
            protocol=overrides.get(
                "protocol", self._config.get("protocol", "awsJson1_1")
            ),
            region=overrides.get("region", self._config.get("region")),
            use_dual_stack=overrides.get(
                "use_dual_stack", self._config.get("use_dual_stack")
            ),
            use_fips=overrides.get("use_fips", self._config.get("use_fips")),
            endpoint=overrides.get("endpoint", self._config.get("endpoint")),
            credentials_provider=overrides.get(
                "credentials_provider", self._config.get("credentials_provider")
            ),
            anonymous=overrides.get("anonymous", self._config.get("anonymous")),
        )
        return interceptors_, options_

    async def associate_drt_log_bucket(
        self,
        *,
        log_bucket: "capo_shield.types.log_bucket.LogBucket",
        config_overrides: Optional[AsyncShieldClientConfig] = None,
    ) -> "capo_shield.types.associate_drt_log_bucket_response.AssociateDRTLogBucketResponse":
        """<p>Authorizes the Shield Response Team (SRT) to access the specified Amazon S3 bucket containing log data such as Application Load Balancer access logs, CloudFront logs, or logs from third party sources. You can associate up to 10 Amazon S3 buckets with your subscription.</p> <p>To use the services of the SRT and make an <code>AssociateDRTLogBucket</code> request, you must be subscribed to the <a href="http://aws.amazon.com/premiumsupport/business-support/">Business Support plan</a> or the <a href="http://aws.amazon.com/premiumsupport/enterprise-support/">Enterprise Support plan</a>.</p>

        Args:
            log_bucket (str): <p>The Amazon S3 bucket that contains the logs that you want to share.</p>

        Raises:
            capo_shield.errors.access_denied_for_dependency_exception.AccessDeniedForDependencyException: <p>In order to grant the necessary access to the Shield Response Team (SRT) the user submitting the request must have the <code>iam:PassRole</code> permission. This error indicates the user did not have the appropriate permissions. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_passrole.html">Granting a User Permissions to Pass a Role to an Amazon Web Services Service</a>. </p>
            capo_shield.errors.internal_error_exception.InternalErrorException: <p>Exception that indicates that a problem occurred with the service infrastructure. You can retry the request.</p>
            capo_shield.errors.invalid_operation_exception.InvalidOperationException: <p>Exception that indicates that the operation would not cause any change to occur.</p>
            capo_shield.errors.invalid_parameter_exception.InvalidParameterException: <p>Exception that indicates that the parameters passed to the API are invalid. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.limits_exceeded_exception.LimitsExceededException: <p>Exception that indicates that the operation would exceed a limit.</p>
            capo_shield.errors.no_associated_role_exception.NoAssociatedRoleException: <p>The ARN of the role that you specified does not exist.</p>
            capo_shield.errors.optimistic_lock_exception.OptimisticLockException: <p>Exception that indicates that the resource state has been modified by another client. Retrieve the resource and then retry your request.</p>
            capo_shield.errors.resource_not_found_exception.ResourceNotFoundException: <p>Exception indicating the specified resource does not exist. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_shield.types.associate_drt_log_bucket_request.AssociateDRTLogBucketRequest]",
        ) -> AsyncOperationResponse[
            "capo_shield.types.associate_drt_log_bucket_response.AssociateDRTLogBucketResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_shield._operations.aws_shield_20160616.aws_json1_1.associate_drt_log_bucket

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.aws_json1_1.associate_drt_log_bucket.async_associate_drt_log_bucket(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_shield._operations.aws_shield_20160616.rpcv2_cbor.associate_drt_log_bucket

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.rpcv2_cbor.associate_drt_log_bucket.async_associate_drt_log_bucket(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateDRTLogBucket")
        )
        input_: capo_shield.types.associate_drt_log_bucket_request.AssociateDRTLogBucketRequest = {
            "log_bucket": log_bucket
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def associate_drt_role(
        self,
        *,
        role_arn: "capo_shield.types.role_arn.RoleArn",
        config_overrides: Optional[AsyncShieldClientConfig] = None,
    ) -> "capo_shield.types.associate_drt_role_response.AssociateDRTRoleResponse":
        """<p>Authorizes the Shield Response Team (SRT) using the specified role, to access your Amazon Web Services account to assist with DDoS attack mitigation during potential attacks. This enables the SRT to inspect your WAF configuration and create or update WAF rules and web ACLs.</p> <p>You can associate only one <code>RoleArn</code> with your subscription. If you submit an <code>AssociateDRTRole</code> request for an account that already has an associated role, the new <code>RoleArn</code> will replace the existing <code>RoleArn</code>. </p> <p>Prior to making the <code>AssociateDRTRole</code> request, you must attach the <code>AWSShieldDRTAccessPolicy</code> managed policy to the role that you'll specify in the request. You can access this policy in the IAM console at <a href="https://console.aws.amazon.com/iam/home?#/policies/arn:aws:iam::aws:policy/service-role/AWSShieldDRTAccessPolicy">AWSShieldDRTAccessPolicy</a>. For more information see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage-attach-detach.html">Adding and removing IAM identity permissions</a>. The role must also trust the service principal <code>drt.shield.amazonaws.com</code>. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html">IAM JSON policy elements: Principal</a>.</p> <p>The SRT will have access only to your WAF and Shield resources. By submitting this request, you authorize the SRT to inspect your WAF and Shield configuration and create and update WAF rules and web ACLs on your behalf. The SRT takes these actions only if explicitly authorized by you.</p> <p>You must have the <code>iam:PassRole</code> permission to make an <code>AssociateDRTRole</code> request. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_passrole.html">Granting a user permissions to pass a role to an Amazon Web Services service</a>. </p> <p>To use the services of the SRT and make an <code>AssociateDRTRole</code> request, you must be subscribed to the <a href="http://aws.amazon.com/premiumsupport/business-support/">Business Support plan</a> or the <a href="http://aws.amazon.com/premiumsupport/enterprise-support/">Enterprise Support plan</a>.</p>

        Args:
            role_arn (str): <p>The Amazon Resource Name (ARN) of the role the SRT will use to access your Amazon Web Services account.</p> <p>Prior to making the <code>AssociateDRTRole</code> request, you must attach the <a href="https://console.aws.amazon.com/iam/home?#/policies/arn:aws:iam::aws:policy/service-role/AWSShieldDRTAccessPolicy">AWSShieldDRTAccessPolicy</a> managed policy to this role. For more information see <a href=" https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage-attach-detach.html">Attaching and Detaching IAM Policies</a>.</p>

        Raises:
            capo_shield.errors.access_denied_for_dependency_exception.AccessDeniedForDependencyException: <p>In order to grant the necessary access to the Shield Response Team (SRT) the user submitting the request must have the <code>iam:PassRole</code> permission. This error indicates the user did not have the appropriate permissions. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_passrole.html">Granting a User Permissions to Pass a Role to an Amazon Web Services Service</a>. </p>
            capo_shield.errors.internal_error_exception.InternalErrorException: <p>Exception that indicates that a problem occurred with the service infrastructure. You can retry the request.</p>
            capo_shield.errors.invalid_operation_exception.InvalidOperationException: <p>Exception that indicates that the operation would not cause any change to occur.</p>
            capo_shield.errors.invalid_parameter_exception.InvalidParameterException: <p>Exception that indicates that the parameters passed to the API are invalid. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.optimistic_lock_exception.OptimisticLockException: <p>Exception that indicates that the resource state has been modified by another client. Retrieve the resource and then retry your request.</p>
            capo_shield.errors.resource_not_found_exception.ResourceNotFoundException: <p>Exception indicating the specified resource does not exist. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_shield.types.associate_drt_role_request.AssociateDRTRoleRequest]",
        ) -> AsyncOperationResponse[
            "capo_shield.types.associate_drt_role_response.AssociateDRTRoleResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_shield._operations.aws_shield_20160616.aws_json1_1.associate_drt_role

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.aws_json1_1.associate_drt_role.async_associate_drt_role(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_shield._operations.aws_shield_20160616.rpcv2_cbor.associate_drt_role

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.rpcv2_cbor.associate_drt_role.async_associate_drt_role(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateDRTRole")
        )
        input_: capo_shield.types.associate_drt_role_request.AssociateDRTRoleRequest = {
            "role_arn": role_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def associate_health_check(
        self,
        *,
        protection_id: "capo_shield.types.protection_id.ProtectionId",
        health_check_arn: "capo_shield.types.health_check_arn.HealthCheckArn",
        config_overrides: Optional[AsyncShieldClientConfig] = None,
    ) -> (
        "capo_shield.types.associate_health_check_response.AssociateHealthCheckResponse"
    ):
        """<p>Adds health-based detection to the Shield Advanced protection for a resource. Shield Advanced health-based detection uses the health of your Amazon Web Services resource to improve responsiveness and accuracy in attack detection and response. </p> <p>You define the health check in Route 53 and then associate it with your Shield Advanced protection. For more information, see <a href="https://docs.aws.amazon.com/waf/latest/developerguide/ddos-overview.html#ddos-advanced-health-check-option">Shield Advanced Health-Based Detection</a> in the <i>WAF Developer Guide</i>. </p>

        Args:
            protection_id (str): <p>The unique identifier (ID) for the <a>Protection</a> object to add the health check association to. </p>
            health_check_arn (str): <p>The Amazon Resource Name (ARN) of the health check to associate with the protection.</p>

        Raises:
            capo_shield.errors.internal_error_exception.InternalErrorException: <p>Exception that indicates that a problem occurred with the service infrastructure. You can retry the request.</p>
            capo_shield.errors.invalid_parameter_exception.InvalidParameterException: <p>Exception that indicates that the parameters passed to the API are invalid. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.invalid_resource_exception.InvalidResourceException: <p>Exception that indicates that the resource is invalid. You might not have access to the resource, or the resource might not exist.</p>
            capo_shield.errors.limits_exceeded_exception.LimitsExceededException: <p>Exception that indicates that the operation would exceed a limit.</p>
            capo_shield.errors.optimistic_lock_exception.OptimisticLockException: <p>Exception that indicates that the resource state has been modified by another client. Retrieve the resource and then retry your request.</p>
            capo_shield.errors.resource_not_found_exception.ResourceNotFoundException: <p>Exception indicating the specified resource does not exist. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_shield.types.associate_health_check_request.AssociateHealthCheckRequest]",
        ) -> AsyncOperationResponse[
            "capo_shield.types.associate_health_check_response.AssociateHealthCheckResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_shield._operations.aws_shield_20160616.aws_json1_1.associate_health_check

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.aws_json1_1.associate_health_check.async_associate_health_check(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_shield._operations.aws_shield_20160616.rpcv2_cbor.associate_health_check

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.rpcv2_cbor.associate_health_check.async_associate_health_check(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateHealthCheck")
        )
        input_: capo_shield.types.associate_health_check_request.AssociateHealthCheckRequest = {
            "protection_id": protection_id,
            "health_check_arn": health_check_arn,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def associate_proactive_engagement_details(
        self,
        *,
        emergency_contact_list: "capo_shield.types.emergency_contact_list.EmergencyContactList",
        config_overrides: Optional[AsyncShieldClientConfig] = None,
    ) -> "capo_shield.types.associate_proactive_engagement_details_response.AssociateProactiveEngagementDetailsResponse":
        """<p>Initializes proactive engagement and sets the list of contacts for the Shield Response Team (SRT) to use. You must provide at least one phone number in the emergency contact list. </p> <p>After you have initialized proactive engagement using this call, to disable or enable proactive engagement, use the calls <code>DisableProactiveEngagement</code> and <code>EnableProactiveEngagement</code>. </p> <note> <p>This call defines the list of email addresses and phone numbers that the SRT can use to contact you for escalations to the SRT and to initiate proactive customer support.</p> <p>The contacts that you provide in the request replace any contacts that were already defined. If you already have contacts defined and want to use them, retrieve the list using <code>DescribeEmergencyContactSettings</code> and then provide it to this call. </p> </note>

        Args:
            emergency_contact_list (list[capo_shield.types.emergency_contact.EmergencyContact]): <p>A list of email addresses and phone numbers that the Shield Response Team (SRT) can use to contact you for escalations to the SRT and to initiate proactive customer support. </p> <p>To enable proactive engagement, the contact list must include at least one phone number.</p> <note> <p>The contacts that you provide here replace any contacts that were already defined. If you already have contacts defined and want to use them, retrieve the list using <code>DescribeEmergencyContactSettings</code> and then provide it here. </p> </note>

        Raises:
            capo_shield.errors.internal_error_exception.InternalErrorException: <p>Exception that indicates that a problem occurred with the service infrastructure. You can retry the request.</p>
            capo_shield.errors.invalid_operation_exception.InvalidOperationException: <p>Exception that indicates that the operation would not cause any change to occur.</p>
            capo_shield.errors.invalid_parameter_exception.InvalidParameterException: <p>Exception that indicates that the parameters passed to the API are invalid. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.optimistic_lock_exception.OptimisticLockException: <p>Exception that indicates that the resource state has been modified by another client. Retrieve the resource and then retry your request.</p>
            capo_shield.errors.resource_not_found_exception.ResourceNotFoundException: <p>Exception indicating the specified resource does not exist. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_shield.types.associate_proactive_engagement_details_request.AssociateProactiveEngagementDetailsRequest]",
        ) -> AsyncOperationResponse[
            "capo_shield.types.associate_proactive_engagement_details_response.AssociateProactiveEngagementDetailsResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_shield._operations.aws_shield_20160616.aws_json1_1.associate_proactive_engagement_details

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.aws_json1_1.associate_proactive_engagement_details.async_associate_proactive_engagement_details(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_shield._operations.aws_shield_20160616.rpcv2_cbor.associate_proactive_engagement_details

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.rpcv2_cbor.associate_proactive_engagement_details.async_associate_proactive_engagement_details(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateProactiveEngagementDetails")
        )
        input_: capo_shield.types.associate_proactive_engagement_details_request.AssociateProactiveEngagementDetailsRequest = {
            "emergency_contact_list": emergency_contact_list
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_protection(
        self,
        *,
        name: "capo_shield.types.protection_name.ProtectionName",
        resource_arn: "capo_shield.types.resource_arn.ResourceArn",
        config_overrides: Optional[AsyncShieldClientConfig] = None,
        tags: Optional["capo_shield.types.tag_list.TagList"] = None,
    ) -> "capo_shield.types.create_protection_response.CreateProtectionResponse":
        """<p>Enables Shield Advanced for a specific Amazon Web Services resource. The resource can be an Amazon CloudFront distribution, Amazon Route 53 hosted zone, Global Accelerator standard accelerator, Elastic IP Address, Application Load Balancer, or a Classic Load Balancer. You can protect Amazon EC2 instances and Network Load Balancers by association with protected Amazon EC2 Elastic IP addresses.</p> <p>You can add protection to only a single resource with each <code>CreateProtection</code> request. You can add protection to multiple resources at once through the Shield Advanced console at <a href="https://console.aws.amazon.com/wafv2/shieldv2#/">https://console.aws.amazon.com/wafv2/shieldv2#/</a>. For more information see <a href="https://docs.aws.amazon.com/waf/latest/developerguide/getting-started-ddos.html">Getting Started with Shield Advanced</a> and <a href="https://docs.aws.amazon.com/waf/latest/developerguide/configure-new-protection.html">Adding Shield Advanced protection to Amazon Web Services resources</a>.</p>

        Args:
            name (str): <p>Friendly name for the <code>Protection</code> you are creating.</p>
            resource_arn (str): <p>The ARN (Amazon Resource Name) of the resource to be protected.</p> <p>The ARN should be in one of the following formats:</p> <ul> <li> <p>For an Application Load Balancer: <code>arn:aws:elasticloadbalancing:<i>region</i>:<i>account-id</i>:loadbalancer/app/<i>load-balancer-name</i>/<i>load-balancer-id</i> </code> </p> </li> <li> <p>For an Elastic Load Balancer (Classic Load Balancer): <code>arn:aws:elasticloadbalancing:<i>region</i>:<i>account-id</i>:loadbalancer/<i>load-balancer-name</i> </code> </p> </li> <li> <p>For an Amazon CloudFront distribution: <code>arn:aws:cloudfront::<i>account-id</i>:distribution/<i>distribution-id</i> </code> </p> </li> <li> <p>For an Global Accelerator standard accelerator: <code>arn:aws:globalaccelerator::<i>account-id</i>:accelerator/<i>accelerator-id</i> </code> </p> </li> <li> <p>For Amazon Route 53: <code>arn:aws:route53:::hostedzone/<i>hosted-zone-id</i> </code> </p> </li> <li> <p>For an Elastic IP address: <code>arn:aws:ec2:<i>region</i>:<i>account-id</i>:eip-allocation/<i>allocation-id</i> </code> </p> </li> </ul>
            tags (list[capo_shield.types.tag.Tag], optional): <p>One or more tag key-value pairs for the <a>Protection</a> object that is created.</p>

        Raises:
            capo_shield.errors.internal_error_exception.InternalErrorException: <p>Exception that indicates that a problem occurred with the service infrastructure. You can retry the request.</p>
            capo_shield.errors.invalid_operation_exception.InvalidOperationException: <p>Exception that indicates that the operation would not cause any change to occur.</p>
            capo_shield.errors.invalid_parameter_exception.InvalidParameterException: <p>Exception that indicates that the parameters passed to the API are invalid. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.invalid_resource_exception.InvalidResourceException: <p>Exception that indicates that the resource is invalid. You might not have access to the resource, or the resource might not exist.</p>
            capo_shield.errors.limits_exceeded_exception.LimitsExceededException: <p>Exception that indicates that the operation would exceed a limit.</p>
            capo_shield.errors.optimistic_lock_exception.OptimisticLockException: <p>Exception that indicates that the resource state has been modified by another client. Retrieve the resource and then retry your request.</p>
            capo_shield.errors.resource_already_exists_exception.ResourceAlreadyExistsException: <p>Exception indicating the specified resource already exists. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.resource_not_found_exception.ResourceNotFoundException: <p>Exception indicating the specified resource does not exist. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_shield.types.create_protection_request.CreateProtectionRequest]",
        ) -> AsyncOperationResponse[
            "capo_shield.types.create_protection_response.CreateProtectionResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_shield._operations.aws_shield_20160616.aws_json1_1.create_protection

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.aws_json1_1.create_protection.async_create_protection(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_shield._operations.aws_shield_20160616.rpcv2_cbor.create_protection

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.rpcv2_cbor.create_protection.async_create_protection(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateProtection")
        )
        input_: capo_shield.types.create_protection_request.CreateProtectionRequest = {
            "name": name,
            "resource_arn": resource_arn,
        }
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_protection_group(
        self,
        *,
        protection_group_id: "capo_shield.types.protection_group_id.ProtectionGroupId",
        aggregation: "capo_shield.types.protection_group_aggregation.ProtectionGroupAggregation",
        pattern: "capo_shield.types.protection_group_pattern.ProtectionGroupPattern",
        config_overrides: Optional[AsyncShieldClientConfig] = None,
        resource_type: Optional[
            "capo_shield.types.protected_resource_type.ProtectedResourceType"
        ] = None,
        members: Optional[
            "capo_shield.types.protection_group_members.ProtectionGroupMembers"
        ] = None,
        tags: Optional["capo_shield.types.tag_list.TagList"] = None,
    ) -> "capo_shield.types.create_protection_group_response.CreateProtectionGroupResponse":
        """<p>Creates a grouping of protected resources so they can be handled as a collective. This resource grouping improves the accuracy of detection and reduces false positives. </p>

        Args:
            protection_group_id (str): <p>The name of the protection group. You use this to identify the protection group in lists and to manage the protection group, for example to update, delete, or describe it. </p>
            aggregation (capo_shield.types.protection_group_aggregation.ProtectionGroupAggregation): <p>Defines how Shield combines resource data for the group in order to detect, mitigate, and report events.</p> <ul> <li> <p>Sum - Use the total traffic across the group. This is a good choice for most cases. Examples include Elastic IP addresses for EC2 instances that scale manually or automatically.</p> </li> <li> <p>Mean - Use the average of the traffic across the group. This is a good choice for resources that share traffic uniformly. Examples include accelerators and load balancers.</p> </li> <li> <p>Max - Use the highest traffic from each resource. This is useful for resources that don't share traffic and for resources that share that traffic in a non-uniform way. Examples include Amazon CloudFront and origin resources for CloudFront distributions.</p> </li> </ul>
            pattern (capo_shield.types.protection_group_pattern.ProtectionGroupPattern): <p>The criteria to use to choose the protected resources for inclusion in the group. You can include all resources that have protections, provide a list of resource Amazon Resource Names (ARNs), or include all resources of a specified resource type. </p>
            resource_type (capo_shield.types.protected_resource_type.ProtectedResourceType, optional): <p>The resource type to include in the protection group. All protected resources of this type are included in the protection group. Newly protected resources of this type are automatically added to the group. You must set this when you set <code>Pattern</code> to <code>BY_RESOURCE_TYPE</code> and you must not set it for any other <code>Pattern</code> setting. </p>
            members (list[str], optional): <p>The Amazon Resource Names (ARNs) of the resources to include in the protection group. You must set this when you set <code>Pattern</code> to <code>ARBITRARY</code> and you must not set it for any other <code>Pattern</code> setting. </p>
            tags (list[capo_shield.types.tag.Tag], optional): <p>One or more tag key-value pairs for the protection group.</p>

        Raises:
            capo_shield.errors.internal_error_exception.InternalErrorException: <p>Exception that indicates that a problem occurred with the service infrastructure. You can retry the request.</p>
            capo_shield.errors.invalid_parameter_exception.InvalidParameterException: <p>Exception that indicates that the parameters passed to the API are invalid. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.limits_exceeded_exception.LimitsExceededException: <p>Exception that indicates that the operation would exceed a limit.</p>
            capo_shield.errors.optimistic_lock_exception.OptimisticLockException: <p>Exception that indicates that the resource state has been modified by another client. Retrieve the resource and then retry your request.</p>
            capo_shield.errors.resource_already_exists_exception.ResourceAlreadyExistsException: <p>Exception indicating the specified resource already exists. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.resource_not_found_exception.ResourceNotFoundException: <p>Exception indicating the specified resource does not exist. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_shield.types.create_protection_group_request.CreateProtectionGroupRequest]",
        ) -> AsyncOperationResponse[
            "capo_shield.types.create_protection_group_response.CreateProtectionGroupResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_shield._operations.aws_shield_20160616.aws_json1_1.create_protection_group

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.aws_json1_1.create_protection_group.async_create_protection_group(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_shield._operations.aws_shield_20160616.rpcv2_cbor.create_protection_group

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.rpcv2_cbor.create_protection_group.async_create_protection_group(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateProtectionGroup")
        )
        input_: capo_shield.types.create_protection_group_request.CreateProtectionGroupRequest = {
            "protection_group_id": protection_group_id,
            "aggregation": aggregation,
            "pattern": pattern,
        }
        if resource_type is not None:
            input_["resource_type"] = resource_type
        if members is not None:
            input_["members"] = members
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_subscription(
        self, *, config_overrides: Optional[AsyncShieldClientConfig] = None
    ) -> "capo_shield.types.create_subscription_response.CreateSubscriptionResponse":
        """<p>Activates Shield Advanced for an account.</p> <note> <p>For accounts that are members of an Organizations organization, Shield Advanced subscriptions are billed against the organization's payer account, regardless of whether the payer account itself is subscribed. </p> </note> <p>When you initially create a subscription, your subscription is set to be automatically renewed at the end of the existing subscription period. You can change this by submitting an <code>UpdateSubscription</code> request. </p>

        Raises:
            capo_shield.errors.internal_error_exception.InternalErrorException: <p>Exception that indicates that a problem occurred with the service infrastructure. You can retry the request.</p>
            capo_shield.errors.resource_already_exists_exception.ResourceAlreadyExistsException: <p>Exception indicating the specified resource already exists. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_shield.types.create_subscription_request.CreateSubscriptionRequest]",
        ) -> AsyncOperationResponse[
            "capo_shield.types.create_subscription_response.CreateSubscriptionResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_shield._operations.aws_shield_20160616.aws_json1_1.create_subscription

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.aws_json1_1.create_subscription.async_create_subscription(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_shield._operations.aws_shield_20160616.rpcv2_cbor.create_subscription

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.rpcv2_cbor.create_subscription.async_create_subscription(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateSubscription")
        )
        input_: capo_shield.types.create_subscription_request.CreateSubscriptionRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_protection(
        self,
        *,
        protection_id: "capo_shield.types.protection_id.ProtectionId",
        config_overrides: Optional[AsyncShieldClientConfig] = None,
    ) -> "capo_shield.types.delete_protection_response.DeleteProtectionResponse":
        """<p>Deletes an Shield Advanced <a>Protection</a>.</p>

        Args:
            protection_id (str): <p>The unique identifier (ID) for the <a>Protection</a> object to be deleted.</p>

        Raises:
            capo_shield.errors.internal_error_exception.InternalErrorException: <p>Exception that indicates that a problem occurred with the service infrastructure. You can retry the request.</p>
            capo_shield.errors.optimistic_lock_exception.OptimisticLockException: <p>Exception that indicates that the resource state has been modified by another client. Retrieve the resource and then retry your request.</p>
            capo_shield.errors.resource_not_found_exception.ResourceNotFoundException: <p>Exception indicating the specified resource does not exist. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_shield.types.delete_protection_request.DeleteProtectionRequest]",
        ) -> AsyncOperationResponse[
            "capo_shield.types.delete_protection_response.DeleteProtectionResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_shield._operations.aws_shield_20160616.aws_json1_1.delete_protection

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.aws_json1_1.delete_protection.async_delete_protection(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_shield._operations.aws_shield_20160616.rpcv2_cbor.delete_protection

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.rpcv2_cbor.delete_protection.async_delete_protection(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteProtection")
        )
        input_: capo_shield.types.delete_protection_request.DeleteProtectionRequest = {
            "protection_id": protection_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_protection_group(
        self,
        *,
        protection_group_id: "capo_shield.types.protection_group_id.ProtectionGroupId",
        config_overrides: Optional[AsyncShieldClientConfig] = None,
    ) -> "capo_shield.types.delete_protection_group_response.DeleteProtectionGroupResponse":
        """<p>Removes the specified protection group.</p>

        Args:
            protection_group_id (str): <p>The name of the protection group. You use this to identify the protection group in lists and to manage the protection group, for example to update, delete, or describe it. </p>

        Raises:
            capo_shield.errors.internal_error_exception.InternalErrorException: <p>Exception that indicates that a problem occurred with the service infrastructure. You can retry the request.</p>
            capo_shield.errors.optimistic_lock_exception.OptimisticLockException: <p>Exception that indicates that the resource state has been modified by another client. Retrieve the resource and then retry your request.</p>
            capo_shield.errors.resource_not_found_exception.ResourceNotFoundException: <p>Exception indicating the specified resource does not exist. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_shield.types.delete_protection_group_request.DeleteProtectionGroupRequest]",
        ) -> AsyncOperationResponse[
            "capo_shield.types.delete_protection_group_response.DeleteProtectionGroupResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_shield._operations.aws_shield_20160616.aws_json1_1.delete_protection_group

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.aws_json1_1.delete_protection_group.async_delete_protection_group(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_shield._operations.aws_shield_20160616.rpcv2_cbor.delete_protection_group

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.rpcv2_cbor.delete_protection_group.async_delete_protection_group(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteProtectionGroup")
        )
        input_: capo_shield.types.delete_protection_group_request.DeleteProtectionGroupRequest = {
            "protection_group_id": protection_group_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_subscription(
        self, *, config_overrides: Optional[AsyncShieldClientConfig] = None
    ) -> "capo_shield.types.delete_subscription_response.DeleteSubscriptionResponse":
        """<p>Removes Shield Advanced from an account. Shield Advanced requires a 1-year subscription commitment. You cannot delete a subscription prior to the completion of that commitment. </p>

        Raises:
            capo_shield.errors.internal_error_exception.InternalErrorException: <p>Exception that indicates that a problem occurred with the service infrastructure. You can retry the request.</p>
            capo_shield.errors.locked_subscription_exception.LockedSubscriptionException: <p>You are trying to update a subscription that has not yet completed the 1-year commitment. You can change the <code>AutoRenew</code> parameter during the last 30 days of your subscription. This exception indicates that you are attempting to change <code>AutoRenew</code> prior to that period.</p>
            capo_shield.errors.resource_not_found_exception.ResourceNotFoundException: <p>Exception indicating the specified resource does not exist. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_shield.types.delete_subscription_request.DeleteSubscriptionRequest]",
        ) -> AsyncOperationResponse[
            "capo_shield.types.delete_subscription_response.DeleteSubscriptionResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_shield._operations.aws_shield_20160616.aws_json1_1.delete_subscription

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.aws_json1_1.delete_subscription.async_delete_subscription(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_shield._operations.aws_shield_20160616.rpcv2_cbor.delete_subscription

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.rpcv2_cbor.delete_subscription.async_delete_subscription(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteSubscription")
        )
        input_: capo_shield.types.delete_subscription_request.DeleteSubscriptionRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_attack(
        self,
        *,
        attack_id: "capo_shield.types.attack_id.AttackId",
        config_overrides: Optional[AsyncShieldClientConfig] = None,
    ) -> "capo_shield.types.describe_attack_response.DescribeAttackResponse":
        """<p>Describes the details of a DDoS attack. </p>

        Args:
            attack_id (str): <p>The unique identifier (ID) for the attack.</p>

        Raises:
            capo_shield.errors.access_denied_exception.AccessDeniedException: <p>Exception that indicates the specified <code>AttackId</code> does not exist, or the requester does not have the appropriate permissions to access the <code>AttackId</code>.</p>
            capo_shield.errors.internal_error_exception.InternalErrorException: <p>Exception that indicates that a problem occurred with the service infrastructure. You can retry the request.</p>
            capo_shield.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_shield.types.describe_attack_request.DescribeAttackRequest]",
        ) -> AsyncOperationResponse[
            "capo_shield.types.describe_attack_response.DescribeAttackResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_shield._operations.aws_shield_20160616.aws_json1_1.describe_attack

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.aws_json1_1.describe_attack.async_describe_attack(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_shield._operations.aws_shield_20160616.rpcv2_cbor.describe_attack

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.rpcv2_cbor.describe_attack.async_describe_attack(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeAttack")
        )
        input_: capo_shield.types.describe_attack_request.DescribeAttackRequest = {
            "attack_id": attack_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_attack_statistics(
        self, *, config_overrides: Optional[AsyncShieldClientConfig] = None
    ) -> "capo_shield.types.describe_attack_statistics_response.DescribeAttackStatisticsResponse":
        """<p>Provides information about the number and type of attacks Shield has detected in the last year for all resources that belong to your account, regardless of whether you've defined Shield protections for them. This operation is available to Shield customers as well as to Shield Advanced customers.</p> <p>The operation returns data for the time range of midnight UTC, one year ago, to midnight UTC, today. For example, if the current time is <code>2020-10-26 15:39:32 PDT</code>, equal to <code>2020-10-26 22:39:32 UTC</code>, then the time range for the attack data returned is from <code>2019-10-26 00:00:00 UTC</code> to <code>2020-10-26 00:00:00 UTC</code>. </p> <p>The time range indicates the period covered by the attack statistics data items.</p>

        Raises:
            capo_shield.errors.internal_error_exception.InternalErrorException: <p>Exception that indicates that a problem occurred with the service infrastructure. You can retry the request.</p>
            capo_shield.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_shield.types.describe_attack_statistics_request.DescribeAttackStatisticsRequest]",
        ) -> AsyncOperationResponse[
            "capo_shield.types.describe_attack_statistics_response.DescribeAttackStatisticsResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_shield._operations.aws_shield_20160616.aws_json1_1.describe_attack_statistics

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.aws_json1_1.describe_attack_statistics.async_describe_attack_statistics(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_shield._operations.aws_shield_20160616.rpcv2_cbor.describe_attack_statistics

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.rpcv2_cbor.describe_attack_statistics.async_describe_attack_statistics(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeAttackStatistics")
        )
        input_: capo_shield.types.describe_attack_statistics_request.DescribeAttackStatisticsRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_drt_access(
        self, *, config_overrides: Optional[AsyncShieldClientConfig] = None
    ) -> "capo_shield.types.describe_drt_access_response.DescribeDRTAccessResponse":
        """<p>Returns the current role and list of Amazon S3 log buckets used by the Shield Response Team (SRT) to access your Amazon Web Services account while assisting with attack mitigation.</p>

        Raises:
            capo_shield.errors.internal_error_exception.InternalErrorException: <p>Exception that indicates that a problem occurred with the service infrastructure. You can retry the request.</p>
            capo_shield.errors.resource_not_found_exception.ResourceNotFoundException: <p>Exception indicating the specified resource does not exist. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_shield.types.describe_drt_access_request.DescribeDRTAccessRequest]",
        ) -> AsyncOperationResponse[
            "capo_shield.types.describe_drt_access_response.DescribeDRTAccessResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_shield._operations.aws_shield_20160616.aws_json1_1.describe_drt_access

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.aws_json1_1.describe_drt_access.async_describe_drt_access(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_shield._operations.aws_shield_20160616.rpcv2_cbor.describe_drt_access

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.rpcv2_cbor.describe_drt_access.async_describe_drt_access(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeDRTAccess")
        )
        input_: capo_shield.types.describe_drt_access_request.DescribeDRTAccessRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_emergency_contact_settings(
        self, *, config_overrides: Optional[AsyncShieldClientConfig] = None
    ) -> "capo_shield.types.describe_emergency_contact_settings_response.DescribeEmergencyContactSettingsResponse":
        """<p>A list of email addresses and phone numbers that the Shield Response Team (SRT) can use to contact you if you have proactive engagement enabled, for escalations to the SRT and to initiate proactive customer support.</p>

        Raises:
            capo_shield.errors.internal_error_exception.InternalErrorException: <p>Exception that indicates that a problem occurred with the service infrastructure. You can retry the request.</p>
            capo_shield.errors.resource_not_found_exception.ResourceNotFoundException: <p>Exception indicating the specified resource does not exist. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_shield.types.describe_emergency_contact_settings_request.DescribeEmergencyContactSettingsRequest]",
        ) -> AsyncOperationResponse[
            "capo_shield.types.describe_emergency_contact_settings_response.DescribeEmergencyContactSettingsResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_shield._operations.aws_shield_20160616.aws_json1_1.describe_emergency_contact_settings

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.aws_json1_1.describe_emergency_contact_settings.async_describe_emergency_contact_settings(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_shield._operations.aws_shield_20160616.rpcv2_cbor.describe_emergency_contact_settings

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.rpcv2_cbor.describe_emergency_contact_settings.async_describe_emergency_contact_settings(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeEmergencyContactSettings")
        )
        input_: capo_shield.types.describe_emergency_contact_settings_request.DescribeEmergencyContactSettingsRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_protection(
        self,
        *,
        config_overrides: Optional[AsyncShieldClientConfig] = None,
        protection_id: Optional["capo_shield.types.protection_id.ProtectionId"] = None,
        resource_arn: Optional["capo_shield.types.resource_arn.ResourceArn"] = None,
    ) -> "capo_shield.types.describe_protection_response.DescribeProtectionResponse":
        """<p>Lists the details of a <a>Protection</a> object.</p>

        Args:
            protection_id (str, optional): <p>The unique identifier (ID) for the <a>Protection</a> object to describe. You must provide either the <code>ResourceArn</code> of the protected resource or the <code>ProtectionID</code> of the protection, but not both.</p>
            resource_arn (str, optional): <p>The ARN (Amazon Resource Name) of the protected Amazon Web Services resource. You must provide either the <code>ResourceArn</code> of the protected resource or the <code>ProtectionID</code> of the protection, but not both.</p>

        Raises:
            capo_shield.errors.internal_error_exception.InternalErrorException: <p>Exception that indicates that a problem occurred with the service infrastructure. You can retry the request.</p>
            capo_shield.errors.invalid_parameter_exception.InvalidParameterException: <p>Exception that indicates that the parameters passed to the API are invalid. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.resource_not_found_exception.ResourceNotFoundException: <p>Exception indicating the specified resource does not exist. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_shield.types.describe_protection_request.DescribeProtectionRequest]",
        ) -> AsyncOperationResponse[
            "capo_shield.types.describe_protection_response.DescribeProtectionResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_shield._operations.aws_shield_20160616.aws_json1_1.describe_protection

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.aws_json1_1.describe_protection.async_describe_protection(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_shield._operations.aws_shield_20160616.rpcv2_cbor.describe_protection

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.rpcv2_cbor.describe_protection.async_describe_protection(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeProtection")
        )
        input_: capo_shield.types.describe_protection_request.DescribeProtectionRequest = {}
        if protection_id is not None:
            input_["protection_id"] = protection_id
        if resource_arn is not None:
            input_["resource_arn"] = resource_arn

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_protection_group(
        self,
        *,
        protection_group_id: "capo_shield.types.protection_group_id.ProtectionGroupId",
        config_overrides: Optional[AsyncShieldClientConfig] = None,
    ) -> "capo_shield.types.describe_protection_group_response.DescribeProtectionGroupResponse":
        """<p>Returns the specification for the specified protection group.</p>

        Args:
            protection_group_id (str): <p>The name of the protection group. You use this to identify the protection group in lists and to manage the protection group, for example to update, delete, or describe it. </p>

        Raises:
            capo_shield.errors.internal_error_exception.InternalErrorException: <p>Exception that indicates that a problem occurred with the service infrastructure. You can retry the request.</p>
            capo_shield.errors.resource_not_found_exception.ResourceNotFoundException: <p>Exception indicating the specified resource does not exist. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_shield.types.describe_protection_group_request.DescribeProtectionGroupRequest]",
        ) -> AsyncOperationResponse[
            "capo_shield.types.describe_protection_group_response.DescribeProtectionGroupResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_shield._operations.aws_shield_20160616.aws_json1_1.describe_protection_group

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.aws_json1_1.describe_protection_group.async_describe_protection_group(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_shield._operations.aws_shield_20160616.rpcv2_cbor.describe_protection_group

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.rpcv2_cbor.describe_protection_group.async_describe_protection_group(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeProtectionGroup")
        )
        input_: capo_shield.types.describe_protection_group_request.DescribeProtectionGroupRequest = {
            "protection_group_id": protection_group_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_subscription(
        self, *, config_overrides: Optional[AsyncShieldClientConfig] = None
    ) -> (
        "capo_shield.types.describe_subscription_response.DescribeSubscriptionResponse"
    ):
        """<p>Provides details about the Shield Advanced subscription for an account.</p>

        Raises:
            capo_shield.errors.internal_error_exception.InternalErrorException: <p>Exception that indicates that a problem occurred with the service infrastructure. You can retry the request.</p>
            capo_shield.errors.resource_not_found_exception.ResourceNotFoundException: <p>Exception indicating the specified resource does not exist. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_shield.types.describe_subscription_request.DescribeSubscriptionRequest]",
        ) -> AsyncOperationResponse[
            "capo_shield.types.describe_subscription_response.DescribeSubscriptionResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_shield._operations.aws_shield_20160616.aws_json1_1.describe_subscription

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.aws_json1_1.describe_subscription.async_describe_subscription(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_shield._operations.aws_shield_20160616.rpcv2_cbor.describe_subscription

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.rpcv2_cbor.describe_subscription.async_describe_subscription(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeSubscription")
        )
        input_: capo_shield.types.describe_subscription_request.DescribeSubscriptionRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disable_application_layer_automatic_response(
        self,
        *,
        resource_arn: "capo_shield.types.resource_arn.ResourceArn",
        config_overrides: Optional[AsyncShieldClientConfig] = None,
    ) -> "capo_shield.types.disable_application_layer_automatic_response_response.DisableApplicationLayerAutomaticResponseResponse":
        """<p>Disable the Shield Advanced automatic application layer DDoS mitigation feature for the protected resource. This stops Shield Advanced from creating, verifying, and applying WAF rules for attacks that it detects for the resource. </p>

        Args:
            resource_arn (str): <p>The ARN (Amazon Resource Name) of the protected resource.</p>

        Raises:
            capo_shield.errors.internal_error_exception.InternalErrorException: <p>Exception that indicates that a problem occurred with the service infrastructure. You can retry the request.</p>
            capo_shield.errors.invalid_operation_exception.InvalidOperationException: <p>Exception that indicates that the operation would not cause any change to occur.</p>
            capo_shield.errors.invalid_parameter_exception.InvalidParameterException: <p>Exception that indicates that the parameters passed to the API are invalid. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.optimistic_lock_exception.OptimisticLockException: <p>Exception that indicates that the resource state has been modified by another client. Retrieve the resource and then retry your request.</p>
            capo_shield.errors.resource_not_found_exception.ResourceNotFoundException: <p>Exception indicating the specified resource does not exist. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_shield.types.disable_application_layer_automatic_response_request.DisableApplicationLayerAutomaticResponseRequest]",
        ) -> AsyncOperationResponse[
            "capo_shield.types.disable_application_layer_automatic_response_response.DisableApplicationLayerAutomaticResponseResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_shield._operations.aws_shield_20160616.aws_json1_1.disable_application_layer_automatic_response

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.aws_json1_1.disable_application_layer_automatic_response.async_disable_application_layer_automatic_response(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_shield._operations.aws_shield_20160616.rpcv2_cbor.disable_application_layer_automatic_response

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.rpcv2_cbor.disable_application_layer_automatic_response.async_disable_application_layer_automatic_response(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("DisableApplicationLayerAutomaticResponse"),
        )
        input_: capo_shield.types.disable_application_layer_automatic_response_request.DisableApplicationLayerAutomaticResponseRequest = {
            "resource_arn": resource_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disable_proactive_engagement(
        self, *, config_overrides: Optional[AsyncShieldClientConfig] = None
    ) -> "capo_shield.types.disable_proactive_engagement_response.DisableProactiveEngagementResponse":
        """<p>Removes authorization from the Shield Response Team (SRT) to notify contacts about escalations to the SRT and to initiate proactive customer support.</p>

        Raises:
            capo_shield.errors.internal_error_exception.InternalErrorException: <p>Exception that indicates that a problem occurred with the service infrastructure. You can retry the request.</p>
            capo_shield.errors.invalid_operation_exception.InvalidOperationException: <p>Exception that indicates that the operation would not cause any change to occur.</p>
            capo_shield.errors.invalid_parameter_exception.InvalidParameterException: <p>Exception that indicates that the parameters passed to the API are invalid. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.optimistic_lock_exception.OptimisticLockException: <p>Exception that indicates that the resource state has been modified by another client. Retrieve the resource and then retry your request.</p>
            capo_shield.errors.resource_not_found_exception.ResourceNotFoundException: <p>Exception indicating the specified resource does not exist. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_shield.types.disable_proactive_engagement_request.DisableProactiveEngagementRequest]",
        ) -> AsyncOperationResponse[
            "capo_shield.types.disable_proactive_engagement_response.DisableProactiveEngagementResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_shield._operations.aws_shield_20160616.aws_json1_1.disable_proactive_engagement

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.aws_json1_1.disable_proactive_engagement.async_disable_proactive_engagement(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_shield._operations.aws_shield_20160616.rpcv2_cbor.disable_proactive_engagement

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.rpcv2_cbor.disable_proactive_engagement.async_disable_proactive_engagement(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisableProactiveEngagement")
        )
        input_: capo_shield.types.disable_proactive_engagement_request.DisableProactiveEngagementRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disassociate_drt_log_bucket(
        self,
        *,
        log_bucket: "capo_shield.types.log_bucket.LogBucket",
        config_overrides: Optional[AsyncShieldClientConfig] = None,
    ) -> "capo_shield.types.disassociate_drt_log_bucket_response.DisassociateDRTLogBucketResponse":
        """<p>Removes the Shield Response Team's (SRT) access to the specified Amazon S3 bucket containing the logs that you shared previously.</p>

        Args:
            log_bucket (str): <p>The Amazon S3 bucket that contains the logs that you want to share.</p>

        Raises:
            capo_shield.errors.access_denied_for_dependency_exception.AccessDeniedForDependencyException: <p>In order to grant the necessary access to the Shield Response Team (SRT) the user submitting the request must have the <code>iam:PassRole</code> permission. This error indicates the user did not have the appropriate permissions. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_passrole.html">Granting a User Permissions to Pass a Role to an Amazon Web Services Service</a>. </p>
            capo_shield.errors.internal_error_exception.InternalErrorException: <p>Exception that indicates that a problem occurred with the service infrastructure. You can retry the request.</p>
            capo_shield.errors.invalid_operation_exception.InvalidOperationException: <p>Exception that indicates that the operation would not cause any change to occur.</p>
            capo_shield.errors.no_associated_role_exception.NoAssociatedRoleException: <p>The ARN of the role that you specified does not exist.</p>
            capo_shield.errors.optimistic_lock_exception.OptimisticLockException: <p>Exception that indicates that the resource state has been modified by another client. Retrieve the resource and then retry your request.</p>
            capo_shield.errors.resource_not_found_exception.ResourceNotFoundException: <p>Exception indicating the specified resource does not exist. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_shield.types.disassociate_drt_log_bucket_request.DisassociateDRTLogBucketRequest]",
        ) -> AsyncOperationResponse[
            "capo_shield.types.disassociate_drt_log_bucket_response.DisassociateDRTLogBucketResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_shield._operations.aws_shield_20160616.aws_json1_1.disassociate_drt_log_bucket

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.aws_json1_1.disassociate_drt_log_bucket.async_disassociate_drt_log_bucket(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_shield._operations.aws_shield_20160616.rpcv2_cbor.disassociate_drt_log_bucket

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.rpcv2_cbor.disassociate_drt_log_bucket.async_disassociate_drt_log_bucket(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateDRTLogBucket")
        )
        input_: capo_shield.types.disassociate_drt_log_bucket_request.DisassociateDRTLogBucketRequest = {
            "log_bucket": log_bucket
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disassociate_drt_role(
        self, *, config_overrides: Optional[AsyncShieldClientConfig] = None
    ) -> "capo_shield.types.disassociate_drt_role_response.DisassociateDRTRoleResponse":
        """<p>Removes the Shield Response Team's (SRT) access to your Amazon Web Services account.</p>

        Raises:
            capo_shield.errors.internal_error_exception.InternalErrorException: <p>Exception that indicates that a problem occurred with the service infrastructure. You can retry the request.</p>
            capo_shield.errors.invalid_operation_exception.InvalidOperationException: <p>Exception that indicates that the operation would not cause any change to occur.</p>
            capo_shield.errors.optimistic_lock_exception.OptimisticLockException: <p>Exception that indicates that the resource state has been modified by another client. Retrieve the resource and then retry your request.</p>
            capo_shield.errors.resource_not_found_exception.ResourceNotFoundException: <p>Exception indicating the specified resource does not exist. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_shield.types.disassociate_drt_role_request.DisassociateDRTRoleRequest]",
        ) -> AsyncOperationResponse[
            "capo_shield.types.disassociate_drt_role_response.DisassociateDRTRoleResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_shield._operations.aws_shield_20160616.aws_json1_1.disassociate_drt_role

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.aws_json1_1.disassociate_drt_role.async_disassociate_drt_role(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_shield._operations.aws_shield_20160616.rpcv2_cbor.disassociate_drt_role

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.rpcv2_cbor.disassociate_drt_role.async_disassociate_drt_role(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateDRTRole")
        )
        input_: capo_shield.types.disassociate_drt_role_request.DisassociateDRTRoleRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disassociate_health_check(
        self,
        *,
        protection_id: "capo_shield.types.protection_id.ProtectionId",
        health_check_arn: "capo_shield.types.health_check_arn.HealthCheckArn",
        config_overrides: Optional[AsyncShieldClientConfig] = None,
    ) -> "capo_shield.types.disassociate_health_check_response.DisassociateHealthCheckResponse":
        """<p>Removes health-based detection from the Shield Advanced protection for a resource. Shield Advanced health-based detection uses the health of your Amazon Web Services resource to improve responsiveness and accuracy in attack detection and response. </p> <p>You define the health check in Route 53 and then associate or disassociate it with your Shield Advanced protection. For more information, see <a href="https://docs.aws.amazon.com/waf/latest/developerguide/ddos-overview.html#ddos-advanced-health-check-option">Shield Advanced Health-Based Detection</a> in the <i>WAF Developer Guide</i>. </p>

        Args:
            protection_id (str): <p>The unique identifier (ID) for the <a>Protection</a> object to remove the health check association from. </p>
            health_check_arn (str): <p>The Amazon Resource Name (ARN) of the health check that is associated with the protection.</p>

        Raises:
            capo_shield.errors.internal_error_exception.InternalErrorException: <p>Exception that indicates that a problem occurred with the service infrastructure. You can retry the request.</p>
            capo_shield.errors.invalid_parameter_exception.InvalidParameterException: <p>Exception that indicates that the parameters passed to the API are invalid. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.invalid_resource_exception.InvalidResourceException: <p>Exception that indicates that the resource is invalid. You might not have access to the resource, or the resource might not exist.</p>
            capo_shield.errors.optimistic_lock_exception.OptimisticLockException: <p>Exception that indicates that the resource state has been modified by another client. Retrieve the resource and then retry your request.</p>
            capo_shield.errors.resource_not_found_exception.ResourceNotFoundException: <p>Exception indicating the specified resource does not exist. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_shield.types.disassociate_health_check_request.DisassociateHealthCheckRequest]",
        ) -> AsyncOperationResponse[
            "capo_shield.types.disassociate_health_check_response.DisassociateHealthCheckResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_shield._operations.aws_shield_20160616.aws_json1_1.disassociate_health_check

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.aws_json1_1.disassociate_health_check.async_disassociate_health_check(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_shield._operations.aws_shield_20160616.rpcv2_cbor.disassociate_health_check

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.rpcv2_cbor.disassociate_health_check.async_disassociate_health_check(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateHealthCheck")
        )
        input_: capo_shield.types.disassociate_health_check_request.DisassociateHealthCheckRequest = {
            "protection_id": protection_id,
            "health_check_arn": health_check_arn,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def enable_application_layer_automatic_response(
        self,
        *,
        resource_arn: "capo_shield.types.resource_arn.ResourceArn",
        action: "capo_shield.types.response_action.ResponseAction",
        config_overrides: Optional[AsyncShieldClientConfig] = None,
    ) -> "capo_shield.types.enable_application_layer_automatic_response_response.EnableApplicationLayerAutomaticResponseResponse":
        """<p>Enable the Shield Advanced automatic application layer DDoS mitigation for the protected resource. </p> <note> <p>This feature is available for Amazon CloudFront distributions and Application Load Balancers only.</p> </note> <p>This causes Shield Advanced to create, verify, and apply WAF rules for DDoS attacks that it detects for the resource. Shield Advanced applies the rules in a Shield rule group inside the web ACL that you've associated with the resource. For information about how automatic mitigation works and the requirements for using it, see <a href="https://docs.aws.amazon.com/waf/latest/developerguide/ddos-advanced-automatic-app-layer-response.html">Shield Advanced automatic application layer DDoS mitigation</a>.</p> <note> <p>Don't use this action to make changes to automatic mitigation settings when it's already enabled for a resource. Instead, use <a>UpdateApplicationLayerAutomaticResponse</a>.</p> </note> <p>To use this feature, you must associate a web ACL with the protected resource. The web ACL must be created using the latest version of WAF (v2). You can associate the web ACL through the Shield Advanced console at <a href="https://console.aws.amazon.com/wafv2/shieldv2#/">https://console.aws.amazon.com/wafv2/shieldv2#/</a>. For more information, see <a href="https://docs.aws.amazon.com/waf/latest/developerguide/getting-started-ddos.html">Getting Started with Shield Advanced</a>. You can also associate the web ACL to the resource through the WAF console or the WAF API, but you must manage Shield Advanced automatic mitigation through Shield Advanced. For information about WAF, see <a href="https://docs.aws.amazon.com/waf/latest/developerguide/">WAF Developer Guide</a>.</p>

        Args:
            resource_arn (str): <p>The ARN (Amazon Resource Name) of the protected resource.</p>
            action (capo_shield.types.response_action.ResponseAction): <p>Specifies the action setting that Shield Advanced should use in the WAF rules that it creates on behalf of the protected resource in response to DDoS attacks. You specify this as part of the configuration for the automatic application layer DDoS mitigation feature, when you enable or update automatic mitigation. Shield Advanced creates the WAF rules in a Shield Advanced-managed rule group, inside the web ACL that you have associated with the resource. </p>

        Raises:
            capo_shield.errors.internal_error_exception.InternalErrorException: <p>Exception that indicates that a problem occurred with the service infrastructure. You can retry the request.</p>
            capo_shield.errors.invalid_operation_exception.InvalidOperationException: <p>Exception that indicates that the operation would not cause any change to occur.</p>
            capo_shield.errors.invalid_parameter_exception.InvalidParameterException: <p>Exception that indicates that the parameters passed to the API are invalid. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.limits_exceeded_exception.LimitsExceededException: <p>Exception that indicates that the operation would exceed a limit.</p>
            capo_shield.errors.optimistic_lock_exception.OptimisticLockException: <p>Exception that indicates that the resource state has been modified by another client. Retrieve the resource and then retry your request.</p>
            capo_shield.errors.resource_not_found_exception.ResourceNotFoundException: <p>Exception indicating the specified resource does not exist. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_shield.types.enable_application_layer_automatic_response_request.EnableApplicationLayerAutomaticResponseRequest]",
        ) -> AsyncOperationResponse[
            "capo_shield.types.enable_application_layer_automatic_response_response.EnableApplicationLayerAutomaticResponseResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_shield._operations.aws_shield_20160616.aws_json1_1.enable_application_layer_automatic_response

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.aws_json1_1.enable_application_layer_automatic_response.async_enable_application_layer_automatic_response(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_shield._operations.aws_shield_20160616.rpcv2_cbor.enable_application_layer_automatic_response

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.rpcv2_cbor.enable_application_layer_automatic_response.async_enable_application_layer_automatic_response(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("EnableApplicationLayerAutomaticResponse"),
        )
        input_: capo_shield.types.enable_application_layer_automatic_response_request.EnableApplicationLayerAutomaticResponseRequest = {
            "resource_arn": resource_arn,
            "action": action,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def enable_proactive_engagement(
        self, *, config_overrides: Optional[AsyncShieldClientConfig] = None
    ) -> "capo_shield.types.enable_proactive_engagement_response.EnableProactiveEngagementResponse":
        """<p>Authorizes the Shield Response Team (SRT) to use email and phone to notify contacts about escalations to the SRT and to initiate proactive customer support.</p>

        Raises:
            capo_shield.errors.internal_error_exception.InternalErrorException: <p>Exception that indicates that a problem occurred with the service infrastructure. You can retry the request.</p>
            capo_shield.errors.invalid_operation_exception.InvalidOperationException: <p>Exception that indicates that the operation would not cause any change to occur.</p>
            capo_shield.errors.invalid_parameter_exception.InvalidParameterException: <p>Exception that indicates that the parameters passed to the API are invalid. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.optimistic_lock_exception.OptimisticLockException: <p>Exception that indicates that the resource state has been modified by another client. Retrieve the resource and then retry your request.</p>
            capo_shield.errors.resource_not_found_exception.ResourceNotFoundException: <p>Exception indicating the specified resource does not exist. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_shield.types.enable_proactive_engagement_request.EnableProactiveEngagementRequest]",
        ) -> AsyncOperationResponse[
            "capo_shield.types.enable_proactive_engagement_response.EnableProactiveEngagementResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_shield._operations.aws_shield_20160616.aws_json1_1.enable_proactive_engagement

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.aws_json1_1.enable_proactive_engagement.async_enable_proactive_engagement(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_shield._operations.aws_shield_20160616.rpcv2_cbor.enable_proactive_engagement

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.rpcv2_cbor.enable_proactive_engagement.async_enable_proactive_engagement(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("EnableProactiveEngagement")
        )
        input_: capo_shield.types.enable_proactive_engagement_request.EnableProactiveEngagementRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_subscription_state(
        self, *, config_overrides: Optional[AsyncShieldClientConfig] = None
    ) -> (
        "capo_shield.types.get_subscription_state_response.GetSubscriptionStateResponse"
    ):
        """<p>Returns the <code>SubscriptionState</code>, either <code>Active</code> or <code>Inactive</code>.</p>

        Raises:
            capo_shield.errors.internal_error_exception.InternalErrorException: <p>Exception that indicates that a problem occurred with the service infrastructure. You can retry the request.</p>
            capo_shield.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_shield.types.get_subscription_state_request.GetSubscriptionStateRequest]",
        ) -> AsyncOperationResponse[
            "capo_shield.types.get_subscription_state_response.GetSubscriptionStateResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_shield._operations.aws_shield_20160616.aws_json1_1.get_subscription_state

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.aws_json1_1.get_subscription_state.async_get_subscription_state(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_shield._operations.aws_shield_20160616.rpcv2_cbor.get_subscription_state

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.rpcv2_cbor.get_subscription_state.async_get_subscription_state(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetSubscriptionState")
        )
        input_: capo_shield.types.get_subscription_state_request.GetSubscriptionStateRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_attacks(
        self,
        *,
        config_overrides: Optional[AsyncShieldClientConfig] = None,
        resource_arns: Optional[
            "capo_shield.types.resource_arn_filter_list.ResourceArnFilterList"
        ] = None,
        start_time: Optional["capo_shield.types.time_range.TimeRange"] = None,
        end_time: Optional["capo_shield.types.time_range.TimeRange"] = None,
        next_token: Optional["capo_shield.types.token.Token"] = None,
        max_results: Optional["capo_shield.types.max_results.MaxResults"] = None,
    ) -> "capo_shield.types.list_attacks_response.ListAttacksResponse":
        """<p>Returns all ongoing DDoS attacks or all DDoS attacks during a specified time period.</p>

        Args:
            resource_arns (list[str], optional): <p>The ARNs (Amazon Resource Names) of the resources that were attacked. If you leave this blank, all applicable resources for this account will be included.</p>
            start_time (capo_shield.types.time_range.TimeRange, optional): <p>The start of the time period for the attacks. This is a <code>timestamp</code> type. The request syntax listing for this call indicates a <code>number</code> type, but you can provide the time in any valid <a href="https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters-types.html#parameter-type-timestamp">timestamp format</a> setting. </p>
            end_time (capo_shield.types.time_range.TimeRange, optional): <p>The end of the time period for the attacks. This is a <code>timestamp</code> type. The request syntax listing for this call indicates a <code>number</code> type, but you can provide the time in any valid <a href="https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters-types.html#parameter-type-timestamp">timestamp format</a> setting. </p>
            next_token (str, optional): <p>When you request a list of objects from Shield Advanced, if the response does not include all of the remaining available objects, Shield Advanced includes a <code>NextToken</code> value in the response. You can retrieve the next batch of objects by requesting the list again and providing the token that was returned by the prior call in your request. </p> <p>You can indicate the maximum number of objects that you want Shield Advanced to return for a single call with the <code>MaxResults</code> setting. Shield Advanced will not return more than <code>MaxResults</code> objects, but may return fewer, even if more objects are still available.</p> <p>Whenever more objects remain that Shield Advanced has not yet returned to you, the response will include a <code>NextToken</code> value.</p> <p>On your first call to a list operation, leave this setting empty.</p>
            max_results (int, optional): <p>The greatest number of objects that you want Shield Advanced to return to the list request. Shield Advanced might return fewer objects than you indicate in this setting, even if more objects are available. If there are more objects remaining, Shield Advanced will always also return a <code>NextToken</code> value in the response.</p> <p>The default setting is 20.</p>

        Raises:
            capo_shield.errors.internal_error_exception.InternalErrorException: <p>Exception that indicates that a problem occurred with the service infrastructure. You can retry the request.</p>
            capo_shield.errors.invalid_operation_exception.InvalidOperationException: <p>Exception that indicates that the operation would not cause any change to occur.</p>
            capo_shield.errors.invalid_parameter_exception.InvalidParameterException: <p>Exception that indicates that the parameters passed to the API are invalid. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_shield.types.list_attacks_request.ListAttacksRequest]",
        ) -> AsyncOperationResponse[
            "capo_shield.types.list_attacks_response.ListAttacksResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_shield._operations.aws_shield_20160616.aws_json1_1.list_attacks

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.aws_json1_1.list_attacks.async_list_attacks(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_shield._operations.aws_shield_20160616.rpcv2_cbor.list_attacks

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.rpcv2_cbor.list_attacks.async_list_attacks(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAttacks")
        )
        input_: capo_shield.types.list_attacks_request.ListAttacksRequest = {}
        if resource_arns is not None:
            input_["resource_arns"] = resource_arns
        if start_time is not None:
            input_["start_time"] = start_time
        if end_time is not None:
            input_["end_time"] = end_time
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_attacks(
        self,
        *,
        config_overrides: Optional[AsyncShieldClientConfig] = None,
        resource_arns: Optional[
            "capo_shield.types.resource_arn_filter_list.ResourceArnFilterList"
        ] = None,
        start_time: Optional["capo_shield.types.time_range.TimeRange"] = None,
        end_time: Optional["capo_shield.types.time_range.TimeRange"] = None,
        next_token: Optional["capo_shield.types.token.Token"] = None,
        max_results: Optional["capo_shield.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_shield.types.attack_summary.AttackSummary]":
        _token = next_token
        while True:
            _response = await self.list_attacks(
                config_overrides=config_overrides,
                resource_arns=resource_arns,
                start_time=start_time,
                end_time=end_time,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("attack_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_protection_groups(
        self,
        *,
        config_overrides: Optional[AsyncShieldClientConfig] = None,
        next_token: Optional["capo_shield.types.token.Token"] = None,
        max_results: Optional["capo_shield.types.max_results.MaxResults"] = None,
        inclusion_filters: Optional[
            "capo_shield.types.inclusion_protection_group_filters.InclusionProtectionGroupFilters"
        ] = None,
    ) -> (
        "capo_shield.types.list_protection_groups_response.ListProtectionGroupsResponse"
    ):
        """<p>Retrieves <a>ProtectionGroup</a> objects for the account. You can retrieve all protection groups or you can provide filtering criteria and retrieve just the subset of protection groups that match the criteria. </p>

        Args:
            next_token (str, optional): <p>When you request a list of objects from Shield Advanced, if the response does not include all of the remaining available objects, Shield Advanced includes a <code>NextToken</code> value in the response. You can retrieve the next batch of objects by requesting the list again and providing the token that was returned by the prior call in your request. </p> <p>You can indicate the maximum number of objects that you want Shield Advanced to return for a single call with the <code>MaxResults</code> setting. Shield Advanced will not return more than <code>MaxResults</code> objects, but may return fewer, even if more objects are still available.</p> <p>Whenever more objects remain that Shield Advanced has not yet returned to you, the response will include a <code>NextToken</code> value.</p> <p>On your first call to a list operation, leave this setting empty.</p>
            max_results (int, optional): <p>The greatest number of objects that you want Shield Advanced to return to the list request. Shield Advanced might return fewer objects than you indicate in this setting, even if more objects are available. If there are more objects remaining, Shield Advanced will always also return a <code>NextToken</code> value in the response.</p> <p>The default setting is 20.</p>
            inclusion_filters (capo_shield.types.inclusion_protection_group_filters.InclusionProtectionGroupFilters, optional): <p>Narrows the set of protection groups that the call retrieves. You can retrieve a single protection group by its name and you can retrieve all protection groups that are configured with specific pattern or aggregation settings. You can provide up to one criteria per filter type. Shield Advanced returns the protection groups that exactly match all of the search criteria that you provide.</p>

        Raises:
            capo_shield.errors.internal_error_exception.InternalErrorException: <p>Exception that indicates that a problem occurred with the service infrastructure. You can retry the request.</p>
            capo_shield.errors.invalid_pagination_token_exception.InvalidPaginationTokenException: <p>Exception that indicates that the <code>NextToken</code> specified in the request is invalid. Submit the request using the <code>NextToken</code> value that was returned in the prior response.</p>
            capo_shield.errors.resource_not_found_exception.ResourceNotFoundException: <p>Exception indicating the specified resource does not exist. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_shield.types.list_protection_groups_request.ListProtectionGroupsRequest]",
        ) -> AsyncOperationResponse[
            "capo_shield.types.list_protection_groups_response.ListProtectionGroupsResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_shield._operations.aws_shield_20160616.aws_json1_1.list_protection_groups

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.aws_json1_1.list_protection_groups.async_list_protection_groups(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_shield._operations.aws_shield_20160616.rpcv2_cbor.list_protection_groups

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.rpcv2_cbor.list_protection_groups.async_list_protection_groups(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListProtectionGroups")
        )
        input_: capo_shield.types.list_protection_groups_request.ListProtectionGroupsRequest = {}
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results
        if inclusion_filters is not None:
            input_["inclusion_filters"] = inclusion_filters

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_protection_groups(
        self,
        *,
        config_overrides: Optional[AsyncShieldClientConfig] = None,
        next_token: Optional["capo_shield.types.token.Token"] = None,
        max_results: Optional["capo_shield.types.max_results.MaxResults"] = None,
        inclusion_filters: Optional[
            "capo_shield.types.inclusion_protection_group_filters.InclusionProtectionGroupFilters"
        ] = None,
    ) -> "AsyncIterator[capo_shield.types.list_protection_groups_response.ListProtectionGroupsResponse]":
        _token = next_token
        while True:
            _response = await self.list_protection_groups(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
                inclusion_filters=inclusion_filters,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_protections(
        self,
        *,
        config_overrides: Optional[AsyncShieldClientConfig] = None,
        next_token: Optional["capo_shield.types.token.Token"] = None,
        max_results: Optional["capo_shield.types.max_results.MaxResults"] = None,
        inclusion_filters: Optional[
            "capo_shield.types.inclusion_protection_filters.InclusionProtectionFilters"
        ] = None,
    ) -> "capo_shield.types.list_protections_response.ListProtectionsResponse":
        """<p>Retrieves <a>Protection</a> objects for the account. You can retrieve all protections or you can provide filtering criteria and retrieve just the subset of protections that match the criteria. </p>

        Args:
            next_token (str, optional): <p>When you request a list of objects from Shield Advanced, if the response does not include all of the remaining available objects, Shield Advanced includes a <code>NextToken</code> value in the response. You can retrieve the next batch of objects by requesting the list again and providing the token that was returned by the prior call in your request. </p> <p>You can indicate the maximum number of objects that you want Shield Advanced to return for a single call with the <code>MaxResults</code> setting. Shield Advanced will not return more than <code>MaxResults</code> objects, but may return fewer, even if more objects are still available.</p> <p>Whenever more objects remain that Shield Advanced has not yet returned to you, the response will include a <code>NextToken</code> value.</p> <p>On your first call to a list operation, leave this setting empty.</p>
            max_results (int, optional): <p>The greatest number of objects that you want Shield Advanced to return to the list request. Shield Advanced might return fewer objects than you indicate in this setting, even if more objects are available. If there are more objects remaining, Shield Advanced will always also return a <code>NextToken</code> value in the response.</p> <p>The default setting is 20.</p>
            inclusion_filters (capo_shield.types.inclusion_protection_filters.InclusionProtectionFilters, optional): <p>Narrows the set of protections that the call retrieves. You can retrieve a single protection by providing its name or the ARN (Amazon Resource Name) of its protected resource. You can also retrieve all protections for a specific resource type. You can provide up to one criteria per filter type. Shield Advanced returns protections that exactly match all of the filter criteria that you provide.</p>

        Raises:
            capo_shield.errors.internal_error_exception.InternalErrorException: <p>Exception that indicates that a problem occurred with the service infrastructure. You can retry the request.</p>
            capo_shield.errors.invalid_pagination_token_exception.InvalidPaginationTokenException: <p>Exception that indicates that the <code>NextToken</code> specified in the request is invalid. Submit the request using the <code>NextToken</code> value that was returned in the prior response.</p>
            capo_shield.errors.resource_not_found_exception.ResourceNotFoundException: <p>Exception indicating the specified resource does not exist. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_shield.types.list_protections_request.ListProtectionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_shield.types.list_protections_response.ListProtectionsResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_shield._operations.aws_shield_20160616.aws_json1_1.list_protections

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.aws_json1_1.list_protections.async_list_protections(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_shield._operations.aws_shield_20160616.rpcv2_cbor.list_protections

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.rpcv2_cbor.list_protections.async_list_protections(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListProtections")
        )
        input_: capo_shield.types.list_protections_request.ListProtectionsRequest = {}
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results
        if inclusion_filters is not None:
            input_["inclusion_filters"] = inclusion_filters

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_protections(
        self,
        *,
        config_overrides: Optional[AsyncShieldClientConfig] = None,
        next_token: Optional["capo_shield.types.token.Token"] = None,
        max_results: Optional["capo_shield.types.max_results.MaxResults"] = None,
        inclusion_filters: Optional[
            "capo_shield.types.inclusion_protection_filters.InclusionProtectionFilters"
        ] = None,
    ) -> "AsyncIterator[capo_shield.types.protection.Protection]":
        _token = next_token
        while True:
            _response = await self.list_protections(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
                inclusion_filters=inclusion_filters,
            )
            _page = _resolve_path(_response, ("protections",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_resources_in_protection_group(
        self,
        *,
        protection_group_id: "capo_shield.types.protection_group_id.ProtectionGroupId",
        config_overrides: Optional[AsyncShieldClientConfig] = None,
        next_token: Optional["capo_shield.types.token.Token"] = None,
        max_results: Optional["capo_shield.types.max_results.MaxResults"] = None,
    ) -> "capo_shield.types.list_resources_in_protection_group_response.ListResourcesInProtectionGroupResponse":
        """<p>Retrieves the resources that are included in the protection group. </p>

        Args:
            protection_group_id (str): <p>The name of the protection group. You use this to identify the protection group in lists and to manage the protection group, for example to update, delete, or describe it. </p>
            next_token (str, optional): <p>When you request a list of objects from Shield Advanced, if the response does not include all of the remaining available objects, Shield Advanced includes a <code>NextToken</code> value in the response. You can retrieve the next batch of objects by requesting the list again and providing the token that was returned by the prior call in your request. </p> <p>You can indicate the maximum number of objects that you want Shield Advanced to return for a single call with the <code>MaxResults</code> setting. Shield Advanced will not return more than <code>MaxResults</code> objects, but may return fewer, even if more objects are still available.</p> <p>Whenever more objects remain that Shield Advanced has not yet returned to you, the response will include a <code>NextToken</code> value.</p> <p>On your first call to a list operation, leave this setting empty.</p>
            max_results (int, optional): <p>The greatest number of objects that you want Shield Advanced to return to the list request. Shield Advanced might return fewer objects than you indicate in this setting, even if more objects are available. If there are more objects remaining, Shield Advanced will always also return a <code>NextToken</code> value in the response.</p> <p>The default setting is 20.</p>

        Raises:
            capo_shield.errors.internal_error_exception.InternalErrorException: <p>Exception that indicates that a problem occurred with the service infrastructure. You can retry the request.</p>
            capo_shield.errors.invalid_pagination_token_exception.InvalidPaginationTokenException: <p>Exception that indicates that the <code>NextToken</code> specified in the request is invalid. Submit the request using the <code>NextToken</code> value that was returned in the prior response.</p>
            capo_shield.errors.resource_not_found_exception.ResourceNotFoundException: <p>Exception indicating the specified resource does not exist. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_shield.types.list_resources_in_protection_group_request.ListResourcesInProtectionGroupRequest]",
        ) -> AsyncOperationResponse[
            "capo_shield.types.list_resources_in_protection_group_response.ListResourcesInProtectionGroupResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_shield._operations.aws_shield_20160616.aws_json1_1.list_resources_in_protection_group

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.aws_json1_1.list_resources_in_protection_group.async_list_resources_in_protection_group(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_shield._operations.aws_shield_20160616.rpcv2_cbor.list_resources_in_protection_group

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.rpcv2_cbor.list_resources_in_protection_group.async_list_resources_in_protection_group(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListResourcesInProtectionGroup")
        )
        input_: capo_shield.types.list_resources_in_protection_group_request.ListResourcesInProtectionGroupRequest = {
            "protection_group_id": protection_group_id
        }
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_resources_in_protection_group(
        self,
        *,
        protection_group_id: "capo_shield.types.protection_group_id.ProtectionGroupId",
        config_overrides: Optional[AsyncShieldClientConfig] = None,
        next_token: Optional["capo_shield.types.token.Token"] = None,
        max_results: Optional["capo_shield.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_shield.types.list_resources_in_protection_group_response.ListResourcesInProtectionGroupResponse]":
        _token = next_token
        while True:
            _response = await self.list_resources_in_protection_group(
                config_overrides=config_overrides,
                protection_group_id=protection_group_id,
                next_token=_token,
                max_results=max_results,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_tags_for_resource(
        self,
        *,
        resource_arn: "capo_shield.types.resource_arn.ResourceArn",
        config_overrides: Optional[AsyncShieldClientConfig] = None,
    ) -> (
        "capo_shield.types.list_tags_for_resource_response.ListTagsForResourceResponse"
    ):
        """<p>Gets information about Amazon Web Services tags for a specified Amazon Resource Name (ARN) in Shield.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource to get tags for.</p>

        Raises:
            capo_shield.errors.internal_error_exception.InternalErrorException: <p>Exception that indicates that a problem occurred with the service infrastructure. You can retry the request.</p>
            capo_shield.errors.invalid_resource_exception.InvalidResourceException: <p>Exception that indicates that the resource is invalid. You might not have access to the resource, or the resource might not exist.</p>
            capo_shield.errors.resource_not_found_exception.ResourceNotFoundException: <p>Exception indicating the specified resource does not exist. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_shield.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_shield.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_shield._operations.aws_shield_20160616.aws_json1_1.list_tags_for_resource

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.aws_json1_1.list_tags_for_resource.async_list_tags_for_resource(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_shield._operations.aws_shield_20160616.rpcv2_cbor.list_tags_for_resource

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.rpcv2_cbor.list_tags_for_resource.async_list_tags_for_resource(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_shield.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
            "resource_arn": resource_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def tag_resource(
        self,
        *,
        resource_arn: "capo_shield.types.resource_arn.ResourceArn",
        tags: "capo_shield.types.tag_list.TagList",
        config_overrides: Optional[AsyncShieldClientConfig] = None,
    ) -> "capo_shield.types.tag_resource_response.TagResourceResponse":
        """<p>Adds or updates tags for a resource in Shield.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource that you want to add or update tags for.</p>
            tags (list[capo_shield.types.tag.Tag]): <p>The tags that you want to modify or add to the resource.</p>

        Raises:
            capo_shield.errors.internal_error_exception.InternalErrorException: <p>Exception that indicates that a problem occurred with the service infrastructure. You can retry the request.</p>
            capo_shield.errors.invalid_parameter_exception.InvalidParameterException: <p>Exception that indicates that the parameters passed to the API are invalid. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.invalid_resource_exception.InvalidResourceException: <p>Exception that indicates that the resource is invalid. You might not have access to the resource, or the resource might not exist.</p>
            capo_shield.errors.resource_not_found_exception.ResourceNotFoundException: <p>Exception indicating the specified resource does not exist. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_shield.types.tag_resource_request.TagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_shield.types.tag_resource_response.TagResourceResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_shield._operations.aws_shield_20160616.aws_json1_1.tag_resource

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.aws_json1_1.tag_resource.async_tag_resource(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_shield._operations.aws_shield_20160616.rpcv2_cbor.tag_resource

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.rpcv2_cbor.tag_resource.async_tag_resource(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_shield.types.tag_resource_request.TagResourceRequest = {
            "resource_arn": resource_arn,
            "tags": tags,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def untag_resource(
        self,
        *,
        resource_arn: "capo_shield.types.resource_arn.ResourceArn",
        tag_keys: "capo_shield.types.tag_key_list.TagKeyList",
        config_overrides: Optional[AsyncShieldClientConfig] = None,
    ) -> "capo_shield.types.untag_resource_response.UntagResourceResponse":
        """<p>Removes tags from a resource in Shield.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource that you want to remove tags from.</p>
            tag_keys (list[str]): <p>The tag key for each tag that you want to remove from the resource.</p>

        Raises:
            capo_shield.errors.internal_error_exception.InternalErrorException: <p>Exception that indicates that a problem occurred with the service infrastructure. You can retry the request.</p>
            capo_shield.errors.invalid_parameter_exception.InvalidParameterException: <p>Exception that indicates that the parameters passed to the API are invalid. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.invalid_resource_exception.InvalidResourceException: <p>Exception that indicates that the resource is invalid. You might not have access to the resource, or the resource might not exist.</p>
            capo_shield.errors.resource_not_found_exception.ResourceNotFoundException: <p>Exception indicating the specified resource does not exist. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_shield.types.untag_resource_request.UntagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_shield.types.untag_resource_response.UntagResourceResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_shield._operations.aws_shield_20160616.aws_json1_1.untag_resource

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.aws_json1_1.untag_resource.async_untag_resource(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_shield._operations.aws_shield_20160616.rpcv2_cbor.untag_resource

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.rpcv2_cbor.untag_resource.async_untag_resource(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_shield.types.untag_resource_request.UntagResourceRequest = {
            "resource_arn": resource_arn,
            "tag_keys": tag_keys,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_application_layer_automatic_response(
        self,
        *,
        resource_arn: "capo_shield.types.resource_arn.ResourceArn",
        action: "capo_shield.types.response_action.ResponseAction",
        config_overrides: Optional[AsyncShieldClientConfig] = None,
    ) -> "capo_shield.types.update_application_layer_automatic_response_response.UpdateApplicationLayerAutomaticResponseResponse":
        """<p>Updates an existing Shield Advanced automatic application layer DDoS mitigation configuration for the specified resource.</p>

        Args:
            resource_arn (str): <p>The ARN (Amazon Resource Name) of the resource.</p>
            action (capo_shield.types.response_action.ResponseAction): <p>Specifies the action setting that Shield Advanced should use in the WAF rules that it creates on behalf of the protected resource in response to DDoS attacks. You specify this as part of the configuration for the automatic application layer DDoS mitigation feature, when you enable or update automatic mitigation. Shield Advanced creates the WAF rules in a Shield Advanced-managed rule group, inside the web ACL that you have associated with the resource. </p>

        Raises:
            capo_shield.errors.internal_error_exception.InternalErrorException: <p>Exception that indicates that a problem occurred with the service infrastructure. You can retry the request.</p>
            capo_shield.errors.invalid_operation_exception.InvalidOperationException: <p>Exception that indicates that the operation would not cause any change to occur.</p>
            capo_shield.errors.invalid_parameter_exception.InvalidParameterException: <p>Exception that indicates that the parameters passed to the API are invalid. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.optimistic_lock_exception.OptimisticLockException: <p>Exception that indicates that the resource state has been modified by another client. Retrieve the resource and then retry your request.</p>
            capo_shield.errors.resource_not_found_exception.ResourceNotFoundException: <p>Exception indicating the specified resource does not exist. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_shield.types.update_application_layer_automatic_response_request.UpdateApplicationLayerAutomaticResponseRequest]",
        ) -> AsyncOperationResponse[
            "capo_shield.types.update_application_layer_automatic_response_response.UpdateApplicationLayerAutomaticResponseResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_shield._operations.aws_shield_20160616.aws_json1_1.update_application_layer_automatic_response

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.aws_json1_1.update_application_layer_automatic_response.async_update_application_layer_automatic_response(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_shield._operations.aws_shield_20160616.rpcv2_cbor.update_application_layer_automatic_response

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.rpcv2_cbor.update_application_layer_automatic_response.async_update_application_layer_automatic_response(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("UpdateApplicationLayerAutomaticResponse"),
        )
        input_: capo_shield.types.update_application_layer_automatic_response_request.UpdateApplicationLayerAutomaticResponseRequest = {
            "resource_arn": resource_arn,
            "action": action,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_emergency_contact_settings(
        self,
        *,
        config_overrides: Optional[AsyncShieldClientConfig] = None,
        emergency_contact_list: Optional[
            "capo_shield.types.emergency_contact_list.EmergencyContactList"
        ] = None,
    ) -> "capo_shield.types.update_emergency_contact_settings_response.UpdateEmergencyContactSettingsResponse":
        """<p>Updates the details of the list of email addresses and phone numbers that the Shield Response Team (SRT) can use to contact you if you have proactive engagement enabled, for escalations to the SRT and to initiate proactive customer support.</p>

        Args:
            emergency_contact_list (list[capo_shield.types.emergency_contact.EmergencyContact], optional): <p>A list of email addresses and phone numbers that the Shield Response Team (SRT) can use to contact you if you have proactive engagement enabled, for escalations to the SRT and to initiate proactive customer support.</p> <p>If you have proactive engagement enabled, the contact list must include at least one phone number.</p>

        Raises:
            capo_shield.errors.internal_error_exception.InternalErrorException: <p>Exception that indicates that a problem occurred with the service infrastructure. You can retry the request.</p>
            capo_shield.errors.invalid_parameter_exception.InvalidParameterException: <p>Exception that indicates that the parameters passed to the API are invalid. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.optimistic_lock_exception.OptimisticLockException: <p>Exception that indicates that the resource state has been modified by another client. Retrieve the resource and then retry your request.</p>
            capo_shield.errors.resource_not_found_exception.ResourceNotFoundException: <p>Exception indicating the specified resource does not exist. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_shield.types.update_emergency_contact_settings_request.UpdateEmergencyContactSettingsRequest]",
        ) -> AsyncOperationResponse[
            "capo_shield.types.update_emergency_contact_settings_response.UpdateEmergencyContactSettingsResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_shield._operations.aws_shield_20160616.aws_json1_1.update_emergency_contact_settings

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.aws_json1_1.update_emergency_contact_settings.async_update_emergency_contact_settings(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_shield._operations.aws_shield_20160616.rpcv2_cbor.update_emergency_contact_settings

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.rpcv2_cbor.update_emergency_contact_settings.async_update_emergency_contact_settings(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateEmergencyContactSettings")
        )
        input_: capo_shield.types.update_emergency_contact_settings_request.UpdateEmergencyContactSettingsRequest = {}
        if emergency_contact_list is not None:
            input_["emergency_contact_list"] = emergency_contact_list

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_protection_group(
        self,
        *,
        protection_group_id: "capo_shield.types.protection_group_id.ProtectionGroupId",
        aggregation: "capo_shield.types.protection_group_aggregation.ProtectionGroupAggregation",
        pattern: "capo_shield.types.protection_group_pattern.ProtectionGroupPattern",
        config_overrides: Optional[AsyncShieldClientConfig] = None,
        resource_type: Optional[
            "capo_shield.types.protected_resource_type.ProtectedResourceType"
        ] = None,
        members: Optional[
            "capo_shield.types.protection_group_members.ProtectionGroupMembers"
        ] = None,
    ) -> "capo_shield.types.update_protection_group_response.UpdateProtectionGroupResponse":
        """<p>Updates an existing protection group. A protection group is a grouping of protected resources so they can be handled as a collective. This resource grouping improves the accuracy of detection and reduces false positives. </p>

        Args:
            protection_group_id (str): <p>The name of the protection group. You use this to identify the protection group in lists and to manage the protection group, for example to update, delete, or describe it. </p>
            aggregation (capo_shield.types.protection_group_aggregation.ProtectionGroupAggregation): <p>Defines how Shield combines resource data for the group in order to detect, mitigate, and report events.</p> <ul> <li> <p>Sum - Use the total traffic across the group. This is a good choice for most cases. Examples include Elastic IP addresses for EC2 instances that scale manually or automatically.</p> </li> <li> <p>Mean - Use the average of the traffic across the group. This is a good choice for resources that share traffic uniformly. Examples include accelerators and load balancers.</p> </li> <li> <p>Max - Use the highest traffic from each resource. This is useful for resources that don't share traffic and for resources that share that traffic in a non-uniform way. Examples include Amazon CloudFront distributions and origin resources for CloudFront distributions.</p> </li> </ul>
            pattern (capo_shield.types.protection_group_pattern.ProtectionGroupPattern): <p>The criteria to use to choose the protected resources for inclusion in the group. You can include all resources that have protections, provide a list of resource Amazon Resource Names (ARNs), or include all resources of a specified resource type.</p>
            resource_type (capo_shield.types.protected_resource_type.ProtectedResourceType, optional): <p>The resource type to include in the protection group. All protected resources of this type are included in the protection group. You must set this when you set <code>Pattern</code> to <code>BY_RESOURCE_TYPE</code> and you must not set it for any other <code>Pattern</code> setting. </p>
            members (list[str], optional): <p>The Amazon Resource Names (ARNs) of the resources to include in the protection group. You must set this when you set <code>Pattern</code> to <code>ARBITRARY</code> and you must not set it for any other <code>Pattern</code> setting. </p>

        Raises:
            capo_shield.errors.internal_error_exception.InternalErrorException: <p>Exception that indicates that a problem occurred with the service infrastructure. You can retry the request.</p>
            capo_shield.errors.invalid_parameter_exception.InvalidParameterException: <p>Exception that indicates that the parameters passed to the API are invalid. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.optimistic_lock_exception.OptimisticLockException: <p>Exception that indicates that the resource state has been modified by another client. Retrieve the resource and then retry your request.</p>
            capo_shield.errors.resource_not_found_exception.ResourceNotFoundException: <p>Exception indicating the specified resource does not exist. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_shield.types.update_protection_group_request.UpdateProtectionGroupRequest]",
        ) -> AsyncOperationResponse[
            "capo_shield.types.update_protection_group_response.UpdateProtectionGroupResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_shield._operations.aws_shield_20160616.aws_json1_1.update_protection_group

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.aws_json1_1.update_protection_group.async_update_protection_group(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_shield._operations.aws_shield_20160616.rpcv2_cbor.update_protection_group

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.rpcv2_cbor.update_protection_group.async_update_protection_group(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateProtectionGroup")
        )
        input_: capo_shield.types.update_protection_group_request.UpdateProtectionGroupRequest = {
            "protection_group_id": protection_group_id,
            "aggregation": aggregation,
            "pattern": pattern,
        }
        if resource_type is not None:
            input_["resource_type"] = resource_type
        if members is not None:
            input_["members"] = members

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_subscription(
        self,
        *,
        config_overrides: Optional[AsyncShieldClientConfig] = None,
        auto_renew: Optional["capo_shield.types.auto_renew.AutoRenew"] = None,
    ) -> "capo_shield.types.update_subscription_response.UpdateSubscriptionResponse":
        """<p>Updates the details of an existing subscription. Only enter values for parameters you want to change. Empty parameters are not updated.</p> <note> <p>For accounts that are members of an Organizations organization, Shield Advanced subscriptions are billed against the organization's payer account, regardless of whether the payer account itself is subscribed. </p> </note>

        Args:
            auto_renew (capo_shield.types.auto_renew.AutoRenew, optional): <p>When you initally create a subscription, <code>AutoRenew</code> is set to <code>ENABLED</code>. If <code>ENABLED</code>, the subscription will be automatically renewed at the end of the existing subscription period. You can change this by submitting an <code>UpdateSubscription</code> request. If the <code>UpdateSubscription</code> request does not included a value for <code>AutoRenew</code>, the existing value for <code>AutoRenew</code> remains unchanged.</p>

        Raises:
            capo_shield.errors.internal_error_exception.InternalErrorException: <p>Exception that indicates that a problem occurred with the service infrastructure. You can retry the request.</p>
            capo_shield.errors.invalid_parameter_exception.InvalidParameterException: <p>Exception that indicates that the parameters passed to the API are invalid. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.locked_subscription_exception.LockedSubscriptionException: <p>You are trying to update a subscription that has not yet completed the 1-year commitment. You can change the <code>AutoRenew</code> parameter during the last 30 days of your subscription. This exception indicates that you are attempting to change <code>AutoRenew</code> prior to that period.</p>
            capo_shield.errors.optimistic_lock_exception.OptimisticLockException: <p>Exception that indicates that the resource state has been modified by another client. Retrieve the resource and then retry your request.</p>
            capo_shield.errors.resource_not_found_exception.ResourceNotFoundException: <p>Exception indicating the specified resource does not exist. If available, this exception includes details in additional properties. </p>
            capo_shield.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_shield.types.update_subscription_request.UpdateSubscriptionRequest]",
        ) -> AsyncOperationResponse[
            "capo_shield.types.update_subscription_response.UpdateSubscriptionResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_shield._operations.aws_shield_20160616.aws_json1_1.update_subscription

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.aws_json1_1.update_subscription.async_update_subscription(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_shield._operations.aws_shield_20160616.rpcv2_cbor.update_subscription

                (
                    output,
                    http_response,
                ) = await capo_shield._operations.aws_shield_20160616.rpcv2_cbor.update_subscription.async_update_subscription(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateSubscription")
        )
        input_: capo_shield.types.update_subscription_request.UpdateSubscriptionRequest = {}
        if auto_renew is not None:
            input_["auto_renew"] = auto_renew

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, exc_type: Any, exc: Any, tb: Any):
        await self._client.aclose()
