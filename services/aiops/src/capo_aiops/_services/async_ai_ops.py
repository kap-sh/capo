"""Generated from Smithy shape ``com.amazonaws.aiops#AIOps``."""

import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_aiops._auth._signers
import capo_aiops._auth._sigv4
from capo_aiops._auth._identity import Credentials
from capo_aiops._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_aiops._auth._zapros_handler import AuthMiddleware
from capo_aiops._pagination import resolve_path as _resolve_path
from capo_aiops._resources.ai_ops.investigation_group import AsyncInvestigationGroup
from capo_aiops._resources.ai_ops.investigation_group_policy import (
    AsyncInvestigationGroupPolicy,
)
from capo_aiops._services._aws_config import aaws_config
from capo_aiops._services._pipeline import (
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
    import capo_aiops.types.chatbot_notification_channel
    import capo_aiops.types.create_investigation_group_input
    import capo_aiops.types.create_investigation_group_output
    import capo_aiops.types.cross_account_configurations
    import capo_aiops.types.delete_investigation_group_policy_output
    import capo_aiops.types.delete_investigation_group_policy_request
    import capo_aiops.types.delete_investigation_group_request
    import capo_aiops.types.encryption_configuration
    import capo_aiops.types.get_investigation_group_policy_request
    import capo_aiops.types.get_investigation_group_policy_response
    import capo_aiops.types.get_investigation_group_request
    import capo_aiops.types.get_investigation_group_response
    import capo_aiops.types.investigation_group_identifier
    import capo_aiops.types.investigation_group_policy_document
    import capo_aiops.types.list_investigation_groups_input
    import capo_aiops.types.list_investigation_groups_model
    import capo_aiops.types.list_investigation_groups_output
    import capo_aiops.types.list_tags_for_resource_output
    import capo_aiops.types.list_tags_for_resource_request
    import capo_aiops.types.put_investigation_group_policy_request
    import capo_aiops.types.put_investigation_group_policy_response
    import capo_aiops.types.retention
    import capo_aiops.types.role_arn
    import capo_aiops.types.sensitive_string_with_length_limits
    import capo_aiops.types.string_with_pattern_and_length_limits
    import capo_aiops.types.tag_key_boundaries
    import capo_aiops.types.tag_keys
    import capo_aiops.types.tag_resource_request
    import capo_aiops.types.tag_resource_response
    import capo_aiops.types.tags
    import capo_aiops.types.untag_resource_request
    import capo_aiops.types.untag_resource_response
    import capo_aiops.types.update_investigation_group_output
    import capo_aiops.types.update_investigation_group_request


class AsyncAIOpsClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    region: str | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncAIOpsClient:
    """A client for the ``AIOps`` service.

    Args:
        http_handler: HTTP handler for sending requests. If not provided, creates a default handler.
        operation_interceptors: Interceptors that wrap every operation call. If not provided, defaults to an empty list.
        retry_max_attempts: Maximum number of times to retry a failed operation. Defaults to 3.
        retry_mode: ``"standard"`` (the default) or ``"adaptive"``, which also slows the whole client down when the service throttles it.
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
        self._config = AsyncAIOpsClientConfig(
            {
                "operation_interceptors": operation_interceptors or [],
                "retry_max_attempts": retry_max_attempts,
                "retry_mode": retry_mode,
                "region": region,
                "use_dual_stack": use_dual_stack,
                "use_fips": use_fips,
                "endpoint": endpoint,
                "credentials_provider": resolved_credentials_provider,
                "anonymous": anonymous,
            }
        )

        # resources
        self.investigation_group = AsyncInvestigationGroup(self)
        self.investigation_group_policy = AsyncInvestigationGroupPolicy(self)

    def _operation_options(
        self,
        config_overrides: Optional[AsyncAIOpsClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncAIOpsClientConfig = config_overrides or {}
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

    async def list_tags_for_resource(
        self,
        *,
        resource_arn: str,
        config_overrides: Optional[AsyncAIOpsClientConfig] = None,
    ) -> "capo_aiops.types.list_tags_for_resource_output.ListTagsForResourceOutput":
        """<p>Displays the tags associated with a CloudWatch investigations resource. Currently, investigation groups support tagging.</p>

        Args:
            resource_arn (str): <p>The ARN of the CloudWatch investigations resource that you want to view tags for. You can use the <code>ListInvestigationGroups</code> operation to find the ARNs of investigation groups.</p> <p>The ARN format for an investigation group is <code>arn:aws:aiops:<i>Region</i>:<i>account-id</i>:investigation-group:<i>investigation-group-id</i> </code>.</p>

        Raises:
            capo_aiops.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient permissions to perform this action.</p>
            capo_aiops.errors.conflict_exception.ConflictException: <p>This operation couldn't be completed because of a conflict in resource states.</p>
            capo_aiops.errors.forbidden_exception.ForbiddenException: <p>Access id denied for this operation, or this operation is not valid for the specified resource.</p>
            capo_aiops.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. You can try again later.</p>
            capo_aiops.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource doesn't exist.</p>
            capo_aiops.errors.validation_exception.ValidationException: <p>This operation or its parameters aren't formatted correctly.</p>
            capo_aiops.errors.throttling_exception.ThrottlingException: <p>The request was throttled because of quota limits. You can try again later.</p>
            capo_aiops.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_aiops.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_aiops.types.list_tags_for_resource_output.ListTagsForResourceOutput"
        ]:
            import capo_aiops._operations.ai_ops.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_aiops._operations.ai_ops.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_aiops.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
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
        resource_arn: str,
        tags: "capo_aiops.types.tags.Tags",
        config_overrides: Optional[AsyncAIOpsClientConfig] = None,
    ) -> "capo_aiops.types.tag_resource_response.TagResourceResponse":
        """<p>Assigns one or more tags (key-value pairs) to the specified resource.</p> <p>Tags can help you organize and categorize your resources. You can also use them to scope user permissions by granting a user permission to access or change only resources with certain tag values.</p> <p>Tags don't have any semantic meaning to Amazon Web Services and are interpreted strictly as strings of characters.</p> <p>You can associate as many as 50 tags with a resource.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource that you want to apply the tags to. You can use the <code>ListInvestigationGroups</code> operation to find the ARNs of investigation groups.</p>
            tags (dict[str, str]): <p>The list of key-value pairs to associate with the resource.</p>

        Raises:
            capo_aiops.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient permissions to perform this action.</p>
            capo_aiops.errors.conflict_exception.ConflictException: <p>This operation couldn't be completed because of a conflict in resource states.</p>
            capo_aiops.errors.forbidden_exception.ForbiddenException: <p>Access id denied for this operation, or this operation is not valid for the specified resource.</p>
            capo_aiops.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. You can try again later.</p>
            capo_aiops.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource doesn't exist.</p>
            capo_aiops.errors.validation_exception.ValidationException: <p>This operation or its parameters aren't formatted correctly.</p>
            capo_aiops.errors.throttling_exception.ThrottlingException: <p>The request was throttled because of quota limits. You can try again later.</p>
            capo_aiops.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_aiops.types.tag_resource_request.TagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_aiops.types.tag_resource_response.TagResourceResponse"
        ]:
            import capo_aiops._operations.ai_ops.tag_resource

            (
                output,
                http_response,
            ) = await capo_aiops._operations.ai_ops.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_aiops.types.tag_resource_request.TagResourceRequest = {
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
        resource_arn: str,
        tag_keys: "capo_aiops.types.tag_keys.TagKeys",
        config_overrides: Optional[AsyncAIOpsClientConfig] = None,
    ) -> "capo_aiops.types.untag_resource_response.UntagResourceResponse":
        """<p>Removes one or more tags from the specified resource.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource that you want to remove the tags from. You can use the<code>ListInvestigationGroups</code> operation to find the ARNs of investigation groups.</p>
            tag_keys (list[str]): <p>The list of tag keys to remove from the resource.</p>

        Raises:
            capo_aiops.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient permissions to perform this action.</p>
            capo_aiops.errors.conflict_exception.ConflictException: <p>This operation couldn't be completed because of a conflict in resource states.</p>
            capo_aiops.errors.forbidden_exception.ForbiddenException: <p>Access id denied for this operation, or this operation is not valid for the specified resource.</p>
            capo_aiops.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. You can try again later.</p>
            capo_aiops.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource doesn't exist.</p>
            capo_aiops.errors.validation_exception.ValidationException: <p>This operation or its parameters aren't formatted correctly.</p>
            capo_aiops.errors.throttling_exception.ThrottlingException: <p>The request was throttled because of quota limits. You can try again later.</p>
            capo_aiops.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_aiops.types.untag_resource_request.UntagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_aiops.types.untag_resource_response.UntagResourceResponse"
        ]:
            import capo_aiops._operations.ai_ops.untag_resource

            (
                output,
                http_response,
            ) = await capo_aiops._operations.ai_ops.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_aiops.types.untag_resource_request.UntagResourceRequest = {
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

    async def create_investigation_group(
        self,
        *,
        name: "capo_aiops.types.string_with_pattern_and_length_limits.StringWithPatternAndLengthLimits",
        role_arn: "capo_aiops.types.role_arn.RoleArn",
        config_overrides: Optional[AsyncAIOpsClientConfig] = None,
        encryption_configuration: Optional[
            "capo_aiops.types.encryption_configuration.EncryptionConfiguration"
        ] = None,
        retention_in_days: Optional["capo_aiops.types.retention.Retention"] = None,
        tags: Optional["capo_aiops.types.tags.Tags"] = None,
        tag_key_boundaries: Optional[
            "capo_aiops.types.tag_key_boundaries.TagKeyBoundaries"
        ] = None,
        chatbot_notification_channel: Optional[
            "capo_aiops.types.chatbot_notification_channel.ChatbotNotificationChannel"
        ] = None,
        is_cloud_trail_event_history_enabled: Optional[bool] = None,
        cross_account_configurations: Optional[
            "capo_aiops.types.cross_account_configurations.CrossAccountConfigurations"
        ] = None,
    ) -> "capo_aiops.types.create_investigation_group_output.CreateInvestigationGroupOutput":
        """<p>Creates an <i>investigation group</i> in your account. Creating an investigation group is a one-time setup task for each Region in your account. It is a necessary task to be able to perform investigations.</p> <p>Settings in the investigation group help you centrally manage the common properties of your investigations, such as the following:</p> <ul> <li> <p>Who can access the investigations</p> </li> <li> <p>Whether investigation data is encrypted with a customer managed Key Management Service key.</p> </li> <li> <p>How long investigations and their data are retained by default.</p> </li> </ul> <p>Currently, you can have one investigation group in each Region in your account. Each investigation in a Region is a part of the investigation group in that Region</p> <p>To create an investigation group and set up CloudWatch investigations, you must be signed in to an IAM principal that has either the <code>AIOpsConsoleAdminPolicy</code> or the <code>AdministratorAccess</code> IAM policy attached, or to an account that has similar permissions.</p> <important> <p>You can configure CloudWatch alarms to start investigations and add events to investigations. If you create your investigation group with <code>CreateInvestigationGroup</code> and you want to enable alarms to do this, you must use <code>PutInvestigationGroupPolicy</code> to create a resource policy that grants this permission to CloudWatch alarms. </p> <p>For more information about configuring CloudWatch alarms, see <a href="https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/AlarmThatSendsEmail.html">Using Amazon CloudWatch alarms</a> </p> </important>

        Args:
            name (str): <p>Provides a name for the investigation group.</p>
            role_arn (str): <p>Specify the ARN of the IAM role that CloudWatch investigations will use when it gathers investigation data. The permissions in this role determine which of your resources that CloudWatch investigations will have access to during investigations.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Investigations-Security.html#Investigations-Security-Data">How to control what data CloudWatch investigations has access to during investigations</a>.</p>
            encryption_configuration (capo_aiops.types.encryption_configuration.EncryptionConfiguration, optional): <p>Use this structure if you want to use a customer managed KMS key to encrypt your investigation data. If you omit this parameter, CloudWatch investigations will use an Amazon Web Services key to encrypt the data. For more information, see <a href="https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Investigations-Security.html#Investigations-KMS">Encryption of investigation data</a>.</p>
            retention_in_days (int, optional): <p>Specify how long that investigation data is kept. For more information, see <a href="https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Investigations-Retention.html">Operational investigation data retention</a>. </p> <p>If you omit this parameter, the default of 90 days is used.</p>
            tags (dict[str, str], optional): <p>A list of key-value pairs to associate with the investigation group. You can associate as many as 50 tags with an investigation group. To be able to associate tags when you create the investigation group, you must have the <code>cloudwatch:TagResource</code> permission.</p> <p>Tags can help you organize and categorize your resources. You can also use them to scope user permissions by granting a user permission to access or change only resources with certain tag values.</p>
            tag_key_boundaries (list[str], optional): <p>Enter the existing custom tag keys for custom applications in your system. Resource tags help CloudWatch investigations narrow the search space when it is unable to discover definite relationships between resources. For example, to discover that an Amazon ECS service depends on an Amazon RDS database, CloudWatch investigations can discover this relationship using data sources such as X-Ray and CloudWatch Application Signals. However, if you haven't deployed these features, CloudWatch investigations will attempt to identify possible relationships. Tag boundaries can be used to narrow the resources that will be discovered by CloudWatch investigations in these cases.</p> <p>You don't need to enter tags created by myApplications or CloudFormation, because CloudWatch investigations can automatically detect those tags.</p>
            chatbot_notification_channel (dict[str, list[str]], optional): <p>Use this structure to integrate CloudWatch investigations with chat applications. This structure is a string array. For the first string, specify the ARN of an Amazon SNS topic. For the array of strings, specify the ARNs of one or more chat applications configurations that you want to associate with that topic. For more information about these configuration ARNs, see <a href="https://docs.aws.amazon.com/chatbot/latest/adminguide/getting-started.html">Getting started with Amazon Q in chat applications</a> and <a href="https://docs.aws.amazon.com/service-authorization/latest/reference/list_awschatbot.html#awschatbot-resources-for-iam-policies">Resource type defined by Amazon Web Services Chatbot</a>.</p>
            is_cloud_trail_event_history_enabled (bool, optional): <p>Specify <code>true</code> to enable CloudWatch investigations to have access to change events that are recorded by CloudTrail. The default is <code>true</code>.</p>
            cross_account_configurations (list[capo_aiops.types.cross_account_configuration.CrossAccountConfiguration], optional): <p>List of <code>sourceRoleArn</code> values that have been configured for cross-account access.</p>

        Raises:
            capo_aiops.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient permissions to perform this action.</p>
            capo_aiops.errors.conflict_exception.ConflictException: <p>This operation couldn't be completed because of a conflict in resource states.</p>
            capo_aiops.errors.forbidden_exception.ForbiddenException: <p>Access id denied for this operation, or this operation is not valid for the specified resource.</p>
            capo_aiops.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. You can try again later.</p>
            capo_aiops.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource doesn't exist.</p>
            capo_aiops.errors.validation_exception.ValidationException: <p>This operation or its parameters aren't formatted correctly.</p>
            capo_aiops.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>This request exceeds a service quota.</p>
            capo_aiops.errors.throttling_exception.ThrottlingException: <p>The request was throttled because of quota limits. You can try again later.</p>
            capo_aiops.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_aiops.types.create_investigation_group_input.CreateInvestigationGroupInput]",
        ) -> AsyncOperationResponse[
            "capo_aiops.types.create_investigation_group_output.CreateInvestigationGroupOutput"
        ]:
            import capo_aiops._operations.ai_ops.create_investigation_group

            (
                output,
                http_response,
            ) = await capo_aiops._operations.ai_ops.create_investigation_group.async_create_investigation_group(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateInvestigationGroup")
        )
        input_: capo_aiops.types.create_investigation_group_input.CreateInvestigationGroupInput = {
            "name": name,
            "role_arn": role_arn,
        }
        if encryption_configuration is not None:
            input_["encryption_configuration"] = encryption_configuration
        if retention_in_days is not None:
            input_["retention_in_days"] = retention_in_days
        if tags is not None:
            input_["tags"] = tags
        if tag_key_boundaries is not None:
            input_["tag_key_boundaries"] = tag_key_boundaries
        if chatbot_notification_channel is not None:
            input_["chatbot_notification_channel"] = chatbot_notification_channel
        if is_cloud_trail_event_history_enabled is not None:
            input_["is_cloud_trail_event_history_enabled"] = (
                is_cloud_trail_event_history_enabled
            )
        if cross_account_configurations is not None:
            input_["cross_account_configurations"] = cross_account_configurations

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_investigation_group(
        self,
        *,
        identifier: "capo_aiops.types.investigation_group_identifier.InvestigationGroupIdentifier",
        config_overrides: Optional[AsyncAIOpsClientConfig] = None,
    ) -> "capo_aiops.types.get_investigation_group_response.GetInvestigationGroupResponse":
        """<p>Returns the configuration information for the specified investigation group.</p>

        Args:
            identifier (str): <p>Specify either the name or the ARN of the investigation group that you want to view. This is used to set the name of the investigation group.</p>

        Raises:
            capo_aiops.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient permissions to perform this action.</p>
            capo_aiops.errors.conflict_exception.ConflictException: <p>This operation couldn't be completed because of a conflict in resource states.</p>
            capo_aiops.errors.forbidden_exception.ForbiddenException: <p>Access id denied for this operation, or this operation is not valid for the specified resource.</p>
            capo_aiops.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. You can try again later.</p>
            capo_aiops.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource doesn't exist.</p>
            capo_aiops.errors.validation_exception.ValidationException: <p>This operation or its parameters aren't formatted correctly.</p>
            capo_aiops.errors.throttling_exception.ThrottlingException: <p>The request was throttled because of quota limits. You can try again later.</p>
            capo_aiops.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_aiops.types.get_investigation_group_request.GetInvestigationGroupRequest]",
        ) -> AsyncOperationResponse[
            "capo_aiops.types.get_investigation_group_response.GetInvestigationGroupResponse"
        ]:
            import capo_aiops._operations.ai_ops.get_investigation_group

            (
                output,
                http_response,
            ) = await capo_aiops._operations.ai_ops.get_investigation_group.async_get_investigation_group(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetInvestigationGroup")
        )
        input_: capo_aiops.types.get_investigation_group_request.GetInvestigationGroupRequest = {
            "identifier": identifier
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_investigation_group(
        self,
        *,
        identifier: "capo_aiops.types.investigation_group_identifier.InvestigationGroupIdentifier",
        config_overrides: Optional[AsyncAIOpsClientConfig] = None,
        role_arn: Optional["capo_aiops.types.role_arn.RoleArn"] = None,
        encryption_configuration: Optional[
            "capo_aiops.types.encryption_configuration.EncryptionConfiguration"
        ] = None,
        tag_key_boundaries: Optional[
            "capo_aiops.types.tag_key_boundaries.TagKeyBoundaries"
        ] = None,
        chatbot_notification_channel: Optional[
            "capo_aiops.types.chatbot_notification_channel.ChatbotNotificationChannel"
        ] = None,
        is_cloud_trail_event_history_enabled: Optional[bool] = None,
        cross_account_configurations: Optional[
            "capo_aiops.types.cross_account_configurations.CrossAccountConfigurations"
        ] = None,
    ) -> "capo_aiops.types.update_investigation_group_output.UpdateInvestigationGroupOutput":
        """<p>Updates the configuration of the specified investigation group.</p>

        Args:
            identifier (str): <p>Specify either the name or the ARN of the investigation group that you want to modify.</p>
            role_arn (str, optional): <p>Specify this field if you want to change the IAM role that CloudWatch investigations will use when it gathers investigation data. To do so, specify the ARN of the new role.</p> <p>The permissions in this role determine which of your resources that CloudWatch investigations will have access to during investigations.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Investigations-Security.html#Investigations-Security-Data">How to control what data CloudWatch investigations has access to during investigations</a>.</p>
            encryption_configuration (capo_aiops.types.encryption_configuration.EncryptionConfiguration, optional): <p>Use this structure if you want to use a customer managed KMS key to encrypt your investigation data. If you omit this parameter, CloudWatch investigations will use an Amazon Web Services key to encrypt the data. For more information, see <a href="https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Investigations-Security.html#Investigations-KMS">Encryption of investigation data</a>.</p>
            tag_key_boundaries (list[str], optional): <p>Enter the existing custom tag keys for custom applications in your system. Resource tags help CloudWatch investigations narrow the search space when it is unable to discover definite relationships between resources. For example, to discover that an Amazon ECS service depends on an Amazon RDS database, CloudWatch investigations can discover this relationship using data sources such as X-Ray and CloudWatch Application Signals. However, if you haven't deployed these features, CloudWatch investigations will attempt to identify possible relationships. Tag boundaries can be used to narrow the resources that will be discovered by CloudWatch investigations in these cases.</p> <p>You don't need to enter tags created by myApplications or CloudFormation, because CloudWatch investigations can automatically detect those tags.</p>
            chatbot_notification_channel (dict[str, list[str]], optional): <p>Use this structure to integrate CloudWatch investigations with chat applications. This structure is a string array. For the first string, specify the ARN of an Amazon SNS topic. For the array of strings, specify the ARNs of one or more chat applications configurations that you want to associate with that topic. For more information about these configuration ARNs, see <a href="https://docs.aws.amazon.com/chatbot/latest/adminguide/getting-started.html">Getting started with Amazon Q in chat applications</a> and <a href="https://docs.aws.amazon.com/service-authorization/latest/reference/list_awschatbot.html#awschatbot-resources-for-iam-policies">Resource type defined by Amazon Web Services Chatbot</a>.</p>
            is_cloud_trail_event_history_enabled (bool, optional): <p>Specify <code>true</code> to enable CloudWatch investigations to have access to change events that are recorded by CloudTrail. The default is <code>true</code>.</p>
            cross_account_configurations (list[capo_aiops.types.cross_account_configuration.CrossAccountConfiguration], optional): <p>Used to configure cross-account access for an investigation group. It allows the investigation group to access resources in other accounts. </p>

        Raises:
            capo_aiops.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient permissions to perform this action.</p>
            capo_aiops.errors.conflict_exception.ConflictException: <p>This operation couldn't be completed because of a conflict in resource states.</p>
            capo_aiops.errors.forbidden_exception.ForbiddenException: <p>Access id denied for this operation, or this operation is not valid for the specified resource.</p>
            capo_aiops.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. You can try again later.</p>
            capo_aiops.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource doesn't exist.</p>
            capo_aiops.errors.validation_exception.ValidationException: <p>This operation or its parameters aren't formatted correctly.</p>
            capo_aiops.errors.throttling_exception.ThrottlingException: <p>The request was throttled because of quota limits. You can try again later.</p>
            capo_aiops.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_aiops.types.update_investigation_group_request.UpdateInvestigationGroupRequest]",
        ) -> AsyncOperationResponse[
            "capo_aiops.types.update_investigation_group_output.UpdateInvestigationGroupOutput"
        ]:
            import capo_aiops._operations.ai_ops.update_investigation_group

            (
                output,
                http_response,
            ) = await capo_aiops._operations.ai_ops.update_investigation_group.async_update_investigation_group(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateInvestigationGroup")
        )
        input_: capo_aiops.types.update_investigation_group_request.UpdateInvestigationGroupRequest = {
            "identifier": identifier
        }
        if role_arn is not None:
            input_["role_arn"] = role_arn
        if encryption_configuration is not None:
            input_["encryption_configuration"] = encryption_configuration
        if tag_key_boundaries is not None:
            input_["tag_key_boundaries"] = tag_key_boundaries
        if chatbot_notification_channel is not None:
            input_["chatbot_notification_channel"] = chatbot_notification_channel
        if is_cloud_trail_event_history_enabled is not None:
            input_["is_cloud_trail_event_history_enabled"] = (
                is_cloud_trail_event_history_enabled
            )
        if cross_account_configurations is not None:
            input_["cross_account_configurations"] = cross_account_configurations

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_investigation_group(
        self,
        *,
        identifier: "capo_aiops.types.investigation_group_identifier.InvestigationGroupIdentifier",
        config_overrides: Optional[AsyncAIOpsClientConfig] = None,
    ) -> None:
        """<p>Deletes the specified investigation group from your account. You can currently have one investigation group per Region in your account. After you delete an investigation group, you can later create a new investigation group in the same Region.</p>

        Args:
            identifier (str): <p>Specify either the name or the ARN of the investigation group that you want to delete.</p>

        Raises:
            capo_aiops.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient permissions to perform this action.</p>
            capo_aiops.errors.conflict_exception.ConflictException: <p>This operation couldn't be completed because of a conflict in resource states.</p>
            capo_aiops.errors.forbidden_exception.ForbiddenException: <p>Access id denied for this operation, or this operation is not valid for the specified resource.</p>
            capo_aiops.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. You can try again later.</p>
            capo_aiops.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource doesn't exist.</p>
            capo_aiops.errors.validation_exception.ValidationException: <p>This operation or its parameters aren't formatted correctly.</p>
            capo_aiops.errors.throttling_exception.ThrottlingException: <p>The request was throttled because of quota limits. You can try again later.</p>
            capo_aiops.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_aiops.types.delete_investigation_group_request.DeleteInvestigationGroupRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_aiops._operations.ai_ops.delete_investigation_group

            (
                output,
                http_response,
            ) = await capo_aiops._operations.ai_ops.delete_investigation_group.async_delete_investigation_group(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteInvestigationGroup")
        )
        input_: capo_aiops.types.delete_investigation_group_request.DeleteInvestigationGroupRequest = {
            "identifier": identifier
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_investigation_groups(
        self,
        *,
        config_overrides: Optional[AsyncAIOpsClientConfig] = None,
        next_token: Optional[
            "capo_aiops.types.sensitive_string_with_length_limits.SensitiveStringWithLengthLimits"
        ] = None,
        max_results: Optional[int] = None,
    ) -> "capo_aiops.types.list_investigation_groups_output.ListInvestigationGroupsOutput":
        """<p>Returns the ARN and name of each investigation group in the account.</p>

        Args:
            next_token (str, optional): <p>Include this value, if it was returned by the previous operation, to get the next set of service operations.</p>
            max_results (int, optional): <p>The maximum number of results to return in one operation. If you omit this parameter, the default of 50 is used.</p>

        Raises:
            capo_aiops.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient permissions to perform this action.</p>
            capo_aiops.errors.conflict_exception.ConflictException: <p>This operation couldn't be completed because of a conflict in resource states.</p>
            capo_aiops.errors.forbidden_exception.ForbiddenException: <p>Access id denied for this operation, or this operation is not valid for the specified resource.</p>
            capo_aiops.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. You can try again later.</p>
            capo_aiops.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource doesn't exist.</p>
            capo_aiops.errors.validation_exception.ValidationException: <p>This operation or its parameters aren't formatted correctly.</p>
            capo_aiops.errors.throttling_exception.ThrottlingException: <p>The request was throttled because of quota limits. You can try again later.</p>
            capo_aiops.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_aiops.types.list_investigation_groups_input.ListInvestigationGroupsInput]",
        ) -> AsyncOperationResponse[
            "capo_aiops.types.list_investigation_groups_output.ListInvestigationGroupsOutput"
        ]:
            import capo_aiops._operations.ai_ops.list_investigation_groups

            (
                output,
                http_response,
            ) = await capo_aiops._operations.ai_ops.list_investigation_groups.async_list_investigation_groups(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_aiops.types.list_investigation_groups_input.ListInvestigationGroupsInput",
        ) -> dict[str, Any]:
            import capo_aiops.types.list_investigation_groups_input

            return capo_aiops.types.list_investigation_groups_input._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_aiops.types.list_investigation_groups_output.ListInvestigationGroupsOutput",
        ) -> dict[str, Any]:
            import capo_aiops.types.list_investigation_groups_output

            return capo_aiops.types.list_investigation_groups_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "ListInvestigationGroups",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_aiops.types.list_investigation_groups_input.ListInvestigationGroupsInput = {}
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

    async def iter_list_investigation_groups(
        self,
        *,
        config_overrides: Optional[AsyncAIOpsClientConfig] = None,
        next_token: Optional[
            "capo_aiops.types.sensitive_string_with_length_limits.SensitiveStringWithLengthLimits"
        ] = None,
        max_results: Optional[int] = None,
    ) -> "AsyncIterator[capo_aiops.types.list_investigation_groups_model.ListInvestigationGroupsModel]":
        _token = next_token
        while True:
            _response = await self.list_investigation_groups(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("investigation_groups",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def put_investigation_group_policy(
        self,
        *,
        identifier: "capo_aiops.types.investigation_group_identifier.InvestigationGroupIdentifier",
        policy: "capo_aiops.types.investigation_group_policy_document.InvestigationGroupPolicyDocument",
        config_overrides: Optional[AsyncAIOpsClientConfig] = None,
    ) -> "capo_aiops.types.put_investigation_group_policy_response.PutInvestigationGroupPolicyResponse":
        """<p>Creates an IAM resource policy and assigns it to the specified investigation group.</p> <p>If you create your investigation group with <code>CreateInvestigationGroup</code> and you want to enable CloudWatch alarms to create investigations and add events to investigations, you must use this operation to create a policy similar to this example.</p> <p> <code> { "Version": "2008-10-17", "Statement": [ { "Effect": "Allow", "Principal": { "Service": "aiops.alarms.cloudwatch.amazonaws.com" }, "Action": [ "aiops:CreateInvestigation", "aiops:CreateInvestigationEvent" ], "Resource": "*", "Condition": { "StringEquals": { "aws:SourceAccount": "account-id" }, "ArnLike": { "aws:SourceArn": "arn:aws:cloudwatch:region:account-id:alarm:*" } } } ] } </code> </p>

        Args:
            identifier (str): <p>Specify either the name or the ARN of the investigation group that you want to assign the policy to.</p>
            policy (str): <p>The policy, in JSON format.</p>

        Raises:
            capo_aiops.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient permissions to perform this action.</p>
            capo_aiops.errors.conflict_exception.ConflictException: <p>This operation couldn't be completed because of a conflict in resource states.</p>
            capo_aiops.errors.forbidden_exception.ForbiddenException: <p>Access id denied for this operation, or this operation is not valid for the specified resource.</p>
            capo_aiops.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. You can try again later.</p>
            capo_aiops.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource doesn't exist.</p>
            capo_aiops.errors.validation_exception.ValidationException: <p>This operation or its parameters aren't formatted correctly.</p>
            capo_aiops.errors.throttling_exception.ThrottlingException: <p>The request was throttled because of quota limits. You can try again later.</p>
            capo_aiops.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_aiops.types.put_investigation_group_policy_request.PutInvestigationGroupPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_aiops.types.put_investigation_group_policy_response.PutInvestigationGroupPolicyResponse"
        ]:
            import capo_aiops._operations.ai_ops.put_investigation_group_policy

            (
                output,
                http_response,
            ) = await capo_aiops._operations.ai_ops.put_investigation_group_policy.async_put_investigation_group_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutInvestigationGroupPolicy")
        )
        input_: capo_aiops.types.put_investigation_group_policy_request.PutInvestigationGroupPolicyRequest = {
            "identifier": identifier,
            "policy": policy,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_investigation_group_policy(
        self,
        *,
        identifier: "capo_aiops.types.investigation_group_identifier.InvestigationGroupIdentifier",
        config_overrides: Optional[AsyncAIOpsClientConfig] = None,
    ) -> "capo_aiops.types.get_investigation_group_policy_response.GetInvestigationGroupPolicyResponse":
        r"""<p>Returns the JSON of the IAM resource policy associated with the specified investigation group in a string. For example, <code>{\"Version\":\"2012-10-17\",\"Statement\":[{\"Effect\":\"Allow\",\"Principal\":{\"Service\":\"aiops.alarms.cloudwatch.amazonaws.com\"},\"Action\":[\"aiops:CreateInvestigation\",\"aiops:CreateInvestigationEvent\"],\"Resource\":\"*\",\"Condition\":{\"StringEquals\":{\"aws:SourceAccount\":\"111122223333\"},\"ArnLike\":{\"aws:SourceArn\":\"arn:aws:cloudwatch:us-east-1:111122223333:alarm:*\"}}}]}</code>.</p>

        Args:
            identifier (str): <p>Specify either the name or the ARN of the investigation group that you want to view the policy of.</p>

        Raises:
            capo_aiops.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient permissions to perform this action.</p>
            capo_aiops.errors.conflict_exception.ConflictException: <p>This operation couldn't be completed because of a conflict in resource states.</p>
            capo_aiops.errors.forbidden_exception.ForbiddenException: <p>Access id denied for this operation, or this operation is not valid for the specified resource.</p>
            capo_aiops.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. You can try again later.</p>
            capo_aiops.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource doesn't exist.</p>
            capo_aiops.errors.validation_exception.ValidationException: <p>This operation or its parameters aren't formatted correctly.</p>
            capo_aiops.errors.throttling_exception.ThrottlingException: <p>The request was throttled because of quota limits. You can try again later.</p>
            capo_aiops.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_aiops.types.get_investigation_group_policy_request.GetInvestigationGroupPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_aiops.types.get_investigation_group_policy_response.GetInvestigationGroupPolicyResponse"
        ]:
            import capo_aiops._operations.ai_ops.get_investigation_group_policy

            (
                output,
                http_response,
            ) = await capo_aiops._operations.ai_ops.get_investigation_group_policy.async_get_investigation_group_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetInvestigationGroupPolicy")
        )
        input_: capo_aiops.types.get_investigation_group_policy_request.GetInvestigationGroupPolicyRequest = {
            "identifier": identifier
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_investigation_group_policy(
        self,
        *,
        identifier: "capo_aiops.types.investigation_group_identifier.InvestigationGroupIdentifier",
        config_overrides: Optional[AsyncAIOpsClientConfig] = None,
    ) -> "capo_aiops.types.delete_investigation_group_policy_output.DeleteInvestigationGroupPolicyOutput":
        """<p>Removes the IAM resource policy from being associated with the investigation group that you specify.</p>

        Args:
            identifier (str): <p>Specify either the name or the ARN of the investigation group that you want to remove the policy from.</p>

        Raises:
            capo_aiops.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient permissions to perform this action.</p>
            capo_aiops.errors.conflict_exception.ConflictException: <p>This operation couldn't be completed because of a conflict in resource states.</p>
            capo_aiops.errors.forbidden_exception.ForbiddenException: <p>Access id denied for this operation, or this operation is not valid for the specified resource.</p>
            capo_aiops.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. You can try again later.</p>
            capo_aiops.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource doesn't exist.</p>
            capo_aiops.errors.validation_exception.ValidationException: <p>This operation or its parameters aren't formatted correctly.</p>
            capo_aiops.errors.throttling_exception.ThrottlingException: <p>The request was throttled because of quota limits. You can try again later.</p>
            capo_aiops.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_aiops.types.delete_investigation_group_policy_request.DeleteInvestigationGroupPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_aiops.types.delete_investigation_group_policy_output.DeleteInvestigationGroupPolicyOutput"
        ]:
            import capo_aiops._operations.ai_ops.delete_investigation_group_policy

            (
                output,
                http_response,
            ) = await capo_aiops._operations.ai_ops.delete_investigation_group_policy.async_delete_investigation_group_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteInvestigationGroupPolicy")
        )
        input_: capo_aiops.types.delete_investigation_group_policy_request.DeleteInvestigationGroupPolicyRequest = {
            "identifier": identifier
        }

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
