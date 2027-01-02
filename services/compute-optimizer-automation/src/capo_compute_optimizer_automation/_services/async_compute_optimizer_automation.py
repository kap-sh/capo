"""Generated from Smithy shape ``com.amazonaws.computeoptimizerautomation#ComputeOptimizerAutomationService``."""

import datetime
import uuid
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_compute_optimizer_automation._auth._signers
import capo_compute_optimizer_automation._auth._sigv4
from capo_compute_optimizer_automation._auth._identity import Credentials
from capo_compute_optimizer_automation._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_compute_optimizer_automation._auth._zapros_handler import AuthMiddleware
from capo_compute_optimizer_automation._pagination import resolve_path as _resolve_path
from capo_compute_optimizer_automation._services._aws_config import aaws_config
from capo_compute_optimizer_automation._services._pipeline import (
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
    import capo_compute_optimizer_automation.types.account_id_list
    import capo_compute_optimizer_automation.types.account_info
    import capo_compute_optimizer_automation.types.associate_accounts_request
    import capo_compute_optimizer_automation.types.associate_accounts_response
    import capo_compute_optimizer_automation.types.automation_event
    import capo_compute_optimizer_automation.types.automation_event_filter_list
    import capo_compute_optimizer_automation.types.automation_event_step
    import capo_compute_optimizer_automation.types.automation_event_summary
    import capo_compute_optimizer_automation.types.automation_rule
    import capo_compute_optimizer_automation.types.client_token
    import capo_compute_optimizer_automation.types.create_automation_rule_request
    import capo_compute_optimizer_automation.types.create_automation_rule_response
    import capo_compute_optimizer_automation.types.criteria
    import capo_compute_optimizer_automation.types.delete_automation_rule_request
    import capo_compute_optimizer_automation.types.delete_automation_rule_response
    import capo_compute_optimizer_automation.types.delete_organization_enrollment_configuration_request
    import capo_compute_optimizer_automation.types.delete_organization_enrollment_configuration_response
    import capo_compute_optimizer_automation.types.disassociate_accounts_request
    import capo_compute_optimizer_automation.types.disassociate_accounts_response
    import capo_compute_optimizer_automation.types.enrollment_status
    import capo_compute_optimizer_automation.types.event_id
    import capo_compute_optimizer_automation.types.filter_list
    import capo_compute_optimizer_automation.types.get_automation_event_request
    import capo_compute_optimizer_automation.types.get_automation_event_response
    import capo_compute_optimizer_automation.types.get_automation_rule_request
    import capo_compute_optimizer_automation.types.get_automation_rule_response
    import capo_compute_optimizer_automation.types.get_enrollment_configuration_request
    import capo_compute_optimizer_automation.types.get_enrollment_configuration_response
    import capo_compute_optimizer_automation.types.list_accounts_request
    import capo_compute_optimizer_automation.types.list_accounts_response
    import capo_compute_optimizer_automation.types.list_automation_event_steps_request
    import capo_compute_optimizer_automation.types.list_automation_event_steps_response
    import capo_compute_optimizer_automation.types.list_automation_event_summaries_request
    import capo_compute_optimizer_automation.types.list_automation_event_summaries_response
    import capo_compute_optimizer_automation.types.list_automation_events_request
    import capo_compute_optimizer_automation.types.list_automation_events_response
    import capo_compute_optimizer_automation.types.list_automation_rule_preview_request
    import capo_compute_optimizer_automation.types.list_automation_rule_preview_response
    import capo_compute_optimizer_automation.types.list_automation_rule_preview_summaries_request
    import capo_compute_optimizer_automation.types.list_automation_rule_preview_summaries_response
    import capo_compute_optimizer_automation.types.list_automation_rules_request
    import capo_compute_optimizer_automation.types.list_automation_rules_response
    import capo_compute_optimizer_automation.types.list_organization_enrollment_configurations_request
    import capo_compute_optimizer_automation.types.list_organization_enrollment_configurations_response
    import capo_compute_optimizer_automation.types.list_organizational_units_request
    import capo_compute_optimizer_automation.types.list_organizational_units_response
    import capo_compute_optimizer_automation.types.list_recommended_action_summaries_request
    import capo_compute_optimizer_automation.types.list_recommended_action_summaries_response
    import capo_compute_optimizer_automation.types.list_recommended_actions_request
    import capo_compute_optimizer_automation.types.list_recommended_actions_response
    import capo_compute_optimizer_automation.types.list_tags_for_resource_request
    import capo_compute_optimizer_automation.types.list_tags_for_resource_response
    import capo_compute_optimizer_automation.types.next_token
    import capo_compute_optimizer_automation.types.organization_configuration
    import capo_compute_optimizer_automation.types.organization_enrollment_configuration
    import capo_compute_optimizer_automation.types.organization_enrollment_configuration_types
    import capo_compute_optimizer_automation.types.organization_rule_mode
    import capo_compute_optimizer_automation.types.organization_scope
    import capo_compute_optimizer_automation.types.organization_target
    import capo_compute_optimizer_automation.types.organization_target_type
    import capo_compute_optimizer_automation.types.organizational_unit_ids
    import capo_compute_optimizer_automation.types.organizational_unit_info
    import capo_compute_optimizer_automation.types.preview_result
    import capo_compute_optimizer_automation.types.preview_result_summary
    import capo_compute_optimizer_automation.types.put_organization_enrollment_configuration_request
    import capo_compute_optimizer_automation.types.put_organization_enrollment_configuration_response
    import capo_compute_optimizer_automation.types.recommended_action
    import capo_compute_optimizer_automation.types.recommended_action_filter_list
    import capo_compute_optimizer_automation.types.recommended_action_id
    import capo_compute_optimizer_automation.types.recommended_action_summary
    import capo_compute_optimizer_automation.types.recommended_action_type_list
    import capo_compute_optimizer_automation.types.rollback_automation_event_request
    import capo_compute_optimizer_automation.types.rollback_automation_event_response
    import capo_compute_optimizer_automation.types.rule_arn
    import capo_compute_optimizer_automation.types.rule_description
    import capo_compute_optimizer_automation.types.rule_name
    import capo_compute_optimizer_automation.types.rule_status
    import capo_compute_optimizer_automation.types.rule_type
    import capo_compute_optimizer_automation.types.schedule
    import capo_compute_optimizer_automation.types.start_automation_event_request
    import capo_compute_optimizer_automation.types.start_automation_event_response
    import capo_compute_optimizer_automation.types.tag_key_list
    import capo_compute_optimizer_automation.types.tag_list
    import capo_compute_optimizer_automation.types.tag_resource_request
    import capo_compute_optimizer_automation.types.tag_resource_response
    import capo_compute_optimizer_automation.types.untag_resource_request
    import capo_compute_optimizer_automation.types.untag_resource_response
    import capo_compute_optimizer_automation.types.update_automation_rule_request
    import capo_compute_optimizer_automation.types.update_automation_rule_response
    import capo_compute_optimizer_automation.types.update_enrollment_configuration_request
    import capo_compute_optimizer_automation.types.update_enrollment_configuration_response


class AsyncComputeOptimizerAutomationClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    protocol: Literal["awsJson1_0", "rpcv2Cbor"]
    region: str | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncComputeOptimizerAutomationClient:
    """A client for the ``ComputeOptimizerAutomation`` service.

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
        protocol: Literal["awsJson1_0", "rpcv2Cbor"] = "awsJson1_0",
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
        self._config = AsyncComputeOptimizerAutomationClientConfig(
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
        config_overrides: Optional[AsyncComputeOptimizerAutomationClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncComputeOptimizerAutomationClientConfig = config_overrides or {}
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
                "protocol", self._config.get("protocol", "awsJson1_0")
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

    async def associate_accounts(
        self,
        *,
        account_ids: "capo_compute_optimizer_automation.types.account_id_list.AccountIdList",
        config_overrides: Optional[AsyncComputeOptimizerAutomationClientConfig] = None,
        client_token: Optional[
            "capo_compute_optimizer_automation.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_compute_optimizer_automation.types.associate_accounts_response.AssociateAccountsResponse":
        """<p>Associates one or more member accounts with your organization's management account, enabling centralized implementation of optimization actions across those accounts. Once associated, the management account (or a delegated administrator) can apply recommended actions to the member account. When you associate a member account, its organization rule mode is automatically set to "Any allowed," which permits the management account to create Automation rules that automatically apply actions to that account. If the member account has not previously enabled the Automation feature, the association process automatically enables it.</p> <p>Requests that include an account to which an organization enrollment configuration applies are rejected.</p> <note> <p>Only the management account or a delegated administrator can perform this action.</p> </note>

        Args:
            account_ids (list[str]): <p> The IDs of the member accounts to associate. You can specify up to 50 account IDs. </p>
            client_token (str, optional): <p> A unique identifier to ensure idempotency of the request. Valid for 30 minutes after creation. </p>

        Raises:
            capo_compute_optimizer_automation.errors.access_denied_exception.AccessDeniedException: <p> You do not have sufficient permissions to perform this action. </p>
            capo_compute_optimizer_automation.errors.forbidden_exception.ForbiddenException: <p> You are not authorized to perform this action. </p>
            capo_compute_optimizer_automation.errors.idempotency_token_in_use_exception.IdempotencyTokenInUseException: <p> The specified client token is already in use. </p>
            capo_compute_optimizer_automation.errors.idempotent_parameter_mismatch_exception.IdempotentParameterMismatchException: <p>Exception thrown when the same client token is used with different parameters, indicating a mismatch in idempotent request parameters.</p>
            capo_compute_optimizer_automation.errors.internal_server_exception.InternalServerException: <p> An internal error occurred while processing the request. </p>
            capo_compute_optimizer_automation.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p> One or more parameter values are not valid. </p>
            capo_compute_optimizer_automation.errors.not_management_account_exception.NotManagementAccountException: <p> The operation can only be performed by an organization's management account or a delegated administrator. </p>
            capo_compute_optimizer_automation.errors.opt_in_required_exception.OptInRequiredException: <p> The account must be opted in to Compute Optimizer Automation before performing this action. </p>
            capo_compute_optimizer_automation.errors.service_unavailable_exception.ServiceUnavailableException: <p> The service is temporarily unavailable. </p>
            capo_compute_optimizer_automation.errors.throttling_exception.ThrottlingException: <p> The request was denied due to request throttling. </p>
            capo_compute_optimizer_automation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_compute_optimizer_automation.types.associate_accounts_request.AssociateAccountsRequest]",
        ) -> AsyncOperationResponse[
            "capo_compute_optimizer_automation.types.associate_accounts_response.AssociateAccountsResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.associate_accounts

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.associate_accounts.async_associate_accounts(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.associate_accounts

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.associate_accounts.async_associate_accounts(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateAccounts")
        )
        input_: capo_compute_optimizer_automation.types.associate_accounts_request.AssociateAccountsRequest = {
            "account_ids": account_ids
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_automation_rule(
        self,
        *,
        name: "capo_compute_optimizer_automation.types.rule_name.RuleName",
        rule_type: "capo_compute_optimizer_automation.types.rule_type.RuleType",
        recommended_action_types: "capo_compute_optimizer_automation.types.recommended_action_type_list.RecommendedActionTypeList",
        schedule: "capo_compute_optimizer_automation.types.schedule.Schedule",
        status: "capo_compute_optimizer_automation.types.rule_status.RuleStatus",
        config_overrides: Optional[AsyncComputeOptimizerAutomationClientConfig] = None,
        description: Optional[
            "capo_compute_optimizer_automation.types.rule_description.RuleDescription"
        ] = None,
        organization_configuration: Optional[
            "capo_compute_optimizer_automation.types.organization_configuration.OrganizationConfiguration"
        ] = None,
        priority: Optional[str] = None,
        criteria: Optional[
            "capo_compute_optimizer_automation.types.criteria.Criteria"
        ] = None,
        tags: Optional[
            "capo_compute_optimizer_automation.types.tag_list.TagList"
        ] = None,
        client_token: Optional[
            "capo_compute_optimizer_automation.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_compute_optimizer_automation.types.create_automation_rule_response.CreateAutomationRuleResponse":
        """<p> Creates a new automation rule to apply recommended actions to resources based on specified criteria. </p>

        Args:
            name (str): <p> The name of the automation rule. </p>
            description (str, optional): <p> A description of the automation rule. </p>
            rule_type (capo_compute_optimizer_automation.types.rule_type.RuleType): <p> The type of rule. </p> <note> <p>Only the management account or a delegated administrator can set the ruleType to be OrganizationRule.</p> </note>
            organization_configuration (capo_compute_optimizer_automation.types.organization_configuration.OrganizationConfiguration, optional): <p> Configuration for organization-level rules. Required for OrganizationRule type. </p>
            priority (str, optional): <p>A string representation of a decimal number between 0 and 1 (having up to 30 digits after the decimal point) that determines the priority of the rule. When multiple rules match the same recommended action, Compute Optimizer assigns the action to the rule with the lowest priority value (highest priority), even if that rule is scheduled to run later than other matching rules. </p>
            recommended_action_types (list[capo_compute_optimizer_automation.types.recommended_action_type.RecommendedActionType]): <p> The types of recommended actions this rule will automate. </p>
            criteria (capo_compute_optimizer_automation.types.criteria.Criteria, optional): <p>A set of conditions that specify which recommended action qualify for implementation. When a rule is active and a recommended action matches these criteria, Compute Optimizer implements the action at the scheduled run time. </p>
            schedule (capo_compute_optimizer_automation.types.schedule.Schedule): <p> The schedule for when the rule should run. </p>
            status (capo_compute_optimizer_automation.types.rule_status.RuleStatus): <p>The status of the rule </p>
            tags (list[capo_compute_optimizer_automation.types.tag.Tag], optional): <p> The tags to associate with the rule. </p>
            client_token (str, optional): <p> A unique identifier to ensure idempotency of the request. </p>

        Raises:
            capo_compute_optimizer_automation.errors.access_denied_exception.AccessDeniedException: <p> You do not have sufficient permissions to perform this action. </p>
            capo_compute_optimizer_automation.errors.forbidden_exception.ForbiddenException: <p> You are not authorized to perform this action. </p>
            capo_compute_optimizer_automation.errors.idempotency_token_in_use_exception.IdempotencyTokenInUseException: <p> The specified client token is already in use. </p>
            capo_compute_optimizer_automation.errors.idempotent_parameter_mismatch_exception.IdempotentParameterMismatchException: <p>Exception thrown when the same client token is used with different parameters, indicating a mismatch in idempotent request parameters.</p>
            capo_compute_optimizer_automation.errors.internal_server_exception.InternalServerException: <p> An internal error occurred while processing the request. </p>
            capo_compute_optimizer_automation.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p> One or more parameter values are not valid. </p>
            capo_compute_optimizer_automation.errors.opt_in_required_exception.OptInRequiredException: <p> The account must be opted in to Compute Optimizer Automation before performing this action. </p>
            capo_compute_optimizer_automation.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified resource was not found. </p>
            capo_compute_optimizer_automation.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p> The request would exceed service quotas. </p>
            capo_compute_optimizer_automation.errors.service_unavailable_exception.ServiceUnavailableException: <p> The service is temporarily unavailable. </p>
            capo_compute_optimizer_automation.errors.throttling_exception.ThrottlingException: <p> The request was denied due to request throttling. </p>
            capo_compute_optimizer_automation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_compute_optimizer_automation.types.create_automation_rule_request.CreateAutomationRuleRequest]",
        ) -> AsyncOperationResponse[
            "capo_compute_optimizer_automation.types.create_automation_rule_response.CreateAutomationRuleResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.create_automation_rule

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.create_automation_rule.async_create_automation_rule(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.create_automation_rule

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.create_automation_rule.async_create_automation_rule(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateAutomationRule")
        )
        input_: capo_compute_optimizer_automation.types.create_automation_rule_request.CreateAutomationRuleRequest = {
            "name": name,
            "rule_type": rule_type,
            "recommended_action_types": recommended_action_types,
            "schedule": schedule,
            "status": status,
        }
        if description is not None:
            input_["description"] = description
        if organization_configuration is not None:
            input_["organization_configuration"] = organization_configuration
        if priority is not None:
            input_["priority"] = priority
        if criteria is not None:
            input_["criteria"] = criteria
        if tags is not None:
            input_["tags"] = tags
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_automation_rule(
        self,
        *,
        rule_arn: "capo_compute_optimizer_automation.types.rule_arn.RuleArn",
        rule_revision: int,
        config_overrides: Optional[AsyncComputeOptimizerAutomationClientConfig] = None,
        client_token: Optional[
            "capo_compute_optimizer_automation.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_compute_optimizer_automation.types.delete_automation_rule_response.DeleteAutomationRuleResponse":
        """<p> Deletes an existing automation rule. </p>

        Args:
            rule_arn (str): <p> The ARN of the rule to delete. </p>
            rule_revision (int): <p> The revision number of the rule to delete. </p>
            client_token (str, optional): <p> A unique identifier to ensure idempotency of the request. </p>

        Raises:
            capo_compute_optimizer_automation.errors.access_denied_exception.AccessDeniedException: <p> You do not have sufficient permissions to perform this action. </p>
            capo_compute_optimizer_automation.errors.forbidden_exception.ForbiddenException: <p> You are not authorized to perform this action. </p>
            capo_compute_optimizer_automation.errors.idempotency_token_in_use_exception.IdempotencyTokenInUseException: <p> The specified client token is already in use. </p>
            capo_compute_optimizer_automation.errors.idempotent_parameter_mismatch_exception.IdempotentParameterMismatchException: <p>Exception thrown when the same client token is used with different parameters, indicating a mismatch in idempotent request parameters.</p>
            capo_compute_optimizer_automation.errors.internal_server_exception.InternalServerException: <p> An internal error occurred while processing the request. </p>
            capo_compute_optimizer_automation.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p> One or more parameter values are not valid. </p>
            capo_compute_optimizer_automation.errors.opt_in_required_exception.OptInRequiredException: <p> The account must be opted in to Compute Optimizer Automation before performing this action. </p>
            capo_compute_optimizer_automation.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified resource was not found. </p>
            capo_compute_optimizer_automation.errors.service_unavailable_exception.ServiceUnavailableException: <p> The service is temporarily unavailable. </p>
            capo_compute_optimizer_automation.errors.throttling_exception.ThrottlingException: <p> The request was denied due to request throttling. </p>
            capo_compute_optimizer_automation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_compute_optimizer_automation.types.delete_automation_rule_request.DeleteAutomationRuleRequest]",
        ) -> AsyncOperationResponse[
            "capo_compute_optimizer_automation.types.delete_automation_rule_response.DeleteAutomationRuleResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.delete_automation_rule

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.delete_automation_rule.async_delete_automation_rule(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.delete_automation_rule

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.delete_automation_rule.async_delete_automation_rule(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteAutomationRule")
        )
        input_: capo_compute_optimizer_automation.types.delete_automation_rule_request.DeleteAutomationRuleRequest = {
            "rule_arn": rule_arn,
            "rule_revision": rule_revision,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_organization_enrollment_configuration(
        self,
        *,
        target: "capo_compute_optimizer_automation.types.organization_target.OrganizationTarget",
        configuration_types: "capo_compute_optimizer_automation.types.organization_enrollment_configuration_types.OrganizationEnrollmentConfigurationTypes",
        config_overrides: Optional[AsyncComputeOptimizerAutomationClientConfig] = None,
        client_token: Optional[
            "capo_compute_optimizer_automation.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_compute_optimizer_automation.types.delete_organization_enrollment_configuration_response.DeleteOrganizationEnrollmentConfigurationResponse":
        """<p> Deletes the specified configuration types from an organization enrollment configuration. After deletion, Automation stays enabled for affected accounts and earlier account associations aren't restored. Affected accounts inherit the organization rule mode from the closest parent that has an organization enrollment configuration, or get None allowed if no parent has one. </p> <note> <p>Only the management account or a delegated administrator can perform this action.</p> </note>

        Args:
            target (capo_compute_optimizer_automation.types.organization_target.OrganizationTarget): <p> The account, organizational unit (OU), or organization root whose organization enrollment configuration you want to delete. </p>
            configuration_types (list[capo_compute_optimizer_automation.types.organization_enrollment_configuration_type.OrganizationEnrollmentConfigurationType]): <p> The organization enrollment configuration types to delete from the target. </p>
            client_token (str, optional): <p> A unique identifier to ensure idempotency of the request. </p>

        Raises:
            capo_compute_optimizer_automation.errors.access_denied_exception.AccessDeniedException: <p> You do not have sufficient permissions to perform this action. </p>
            capo_compute_optimizer_automation.errors.conflict_exception.ConflictException: <p> The request conflicts with a concurrent change to the same resource. Retry the request. </p>
            capo_compute_optimizer_automation.errors.forbidden_exception.ForbiddenException: <p> You are not authorized to perform this action. </p>
            capo_compute_optimizer_automation.errors.idempotency_token_in_use_exception.IdempotencyTokenInUseException: <p> The specified client token is already in use. </p>
            capo_compute_optimizer_automation.errors.idempotent_parameter_mismatch_exception.IdempotentParameterMismatchException: <p>Exception thrown when the same client token is used with different parameters, indicating a mismatch in idempotent request parameters.</p>
            capo_compute_optimizer_automation.errors.internal_server_exception.InternalServerException: <p> An internal error occurred while processing the request. </p>
            capo_compute_optimizer_automation.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p> One or more parameter values are not valid. </p>
            capo_compute_optimizer_automation.errors.opt_in_required_exception.OptInRequiredException: <p> The account must be opted in to Compute Optimizer Automation before performing this action. </p>
            capo_compute_optimizer_automation.errors.service_unavailable_exception.ServiceUnavailableException: <p> The service is temporarily unavailable. </p>
            capo_compute_optimizer_automation.errors.throttling_exception.ThrottlingException: <p> The request was denied due to request throttling. </p>
            capo_compute_optimizer_automation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_compute_optimizer_automation.types.delete_organization_enrollment_configuration_request.DeleteOrganizationEnrollmentConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_compute_optimizer_automation.types.delete_organization_enrollment_configuration_response.DeleteOrganizationEnrollmentConfigurationResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.delete_organization_enrollment_configuration

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.delete_organization_enrollment_configuration.async_delete_organization_enrollment_configuration(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.delete_organization_enrollment_configuration

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.delete_organization_enrollment_configuration.async_delete_organization_enrollment_configuration(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("DeleteOrganizationEnrollmentConfiguration"),
        )
        input_: capo_compute_optimizer_automation.types.delete_organization_enrollment_configuration_request.DeleteOrganizationEnrollmentConfigurationRequest = {
            "target": target,
            "configuration_types": configuration_types,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disassociate_accounts(
        self,
        *,
        account_ids: "capo_compute_optimizer_automation.types.account_id_list.AccountIdList",
        config_overrides: Optional[AsyncComputeOptimizerAutomationClientConfig] = None,
        client_token: Optional[
            "capo_compute_optimizer_automation.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_compute_optimizer_automation.types.disassociate_accounts_response.DisassociateAccountsResponse":
        """<p> Disassociates member accounts from your organization's management account, removing centralized automation capabilities. Once disassociated, organization rules no longer apply to the member account, and the management account (or delegated administrator) can't create automation rules for that account. </p> <p>Requests that include an account to which an organization enrollment configuration applies are rejected.</p> <note> <p>Only the management account or a delegated administrator can perform this action.</p> </note>

        Args:
            account_ids (list[str]): <p> The IDs of the member accounts to disassociate. </p>
            client_token (str, optional): <p> A unique identifier to ensure idempotency of the request. </p>

        Raises:
            capo_compute_optimizer_automation.errors.access_denied_exception.AccessDeniedException: <p> You do not have sufficient permissions to perform this action. </p>
            capo_compute_optimizer_automation.errors.forbidden_exception.ForbiddenException: <p> You are not authorized to perform this action. </p>
            capo_compute_optimizer_automation.errors.idempotency_token_in_use_exception.IdempotencyTokenInUseException: <p> The specified client token is already in use. </p>
            capo_compute_optimizer_automation.errors.idempotent_parameter_mismatch_exception.IdempotentParameterMismatchException: <p>Exception thrown when the same client token is used with different parameters, indicating a mismatch in idempotent request parameters.</p>
            capo_compute_optimizer_automation.errors.internal_server_exception.InternalServerException: <p> An internal error occurred while processing the request. </p>
            capo_compute_optimizer_automation.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p> One or more parameter values are not valid. </p>
            capo_compute_optimizer_automation.errors.not_management_account_exception.NotManagementAccountException: <p> The operation can only be performed by an organization's management account or a delegated administrator. </p>
            capo_compute_optimizer_automation.errors.opt_in_required_exception.OptInRequiredException: <p> The account must be opted in to Compute Optimizer Automation before performing this action. </p>
            capo_compute_optimizer_automation.errors.service_unavailable_exception.ServiceUnavailableException: <p> The service is temporarily unavailable. </p>
            capo_compute_optimizer_automation.errors.throttling_exception.ThrottlingException: <p> The request was denied due to request throttling. </p>
            capo_compute_optimizer_automation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_compute_optimizer_automation.types.disassociate_accounts_request.DisassociateAccountsRequest]",
        ) -> AsyncOperationResponse[
            "capo_compute_optimizer_automation.types.disassociate_accounts_response.DisassociateAccountsResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.disassociate_accounts

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.disassociate_accounts.async_disassociate_accounts(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.disassociate_accounts

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.disassociate_accounts.async_disassociate_accounts(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateAccounts")
        )
        input_: capo_compute_optimizer_automation.types.disassociate_accounts_request.DisassociateAccountsRequest = {
            "account_ids": account_ids
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_automation_event(
        self,
        *,
        event_id: "capo_compute_optimizer_automation.types.event_id.EventId",
        config_overrides: Optional[AsyncComputeOptimizerAutomationClientConfig] = None,
    ) -> "capo_compute_optimizer_automation.types.get_automation_event_response.GetAutomationEventResponse":
        """<p> Retrieves details about a specific automation event. </p>

        Args:
            event_id (str): <p> The ID of the automation event to retrieve. </p>

        Raises:
            capo_compute_optimizer_automation.errors.access_denied_exception.AccessDeniedException: <p> You do not have sufficient permissions to perform this action. </p>
            capo_compute_optimizer_automation.errors.forbidden_exception.ForbiddenException: <p> You are not authorized to perform this action. </p>
            capo_compute_optimizer_automation.errors.internal_server_exception.InternalServerException: <p> An internal error occurred while processing the request. </p>
            capo_compute_optimizer_automation.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p> One or more parameter values are not valid. </p>
            capo_compute_optimizer_automation.errors.opt_in_required_exception.OptInRequiredException: <p> The account must be opted in to Compute Optimizer Automation before performing this action. </p>
            capo_compute_optimizer_automation.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified resource was not found. </p>
            capo_compute_optimizer_automation.errors.service_unavailable_exception.ServiceUnavailableException: <p> The service is temporarily unavailable. </p>
            capo_compute_optimizer_automation.errors.throttling_exception.ThrottlingException: <p> The request was denied due to request throttling. </p>
            capo_compute_optimizer_automation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_compute_optimizer_automation.types.get_automation_event_request.GetAutomationEventRequest]",
        ) -> AsyncOperationResponse[
            "capo_compute_optimizer_automation.types.get_automation_event_response.GetAutomationEventResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.get_automation_event

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.get_automation_event.async_get_automation_event(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.get_automation_event

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.get_automation_event.async_get_automation_event(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAutomationEvent")
        )
        input_: capo_compute_optimizer_automation.types.get_automation_event_request.GetAutomationEventRequest = {
            "event_id": event_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_automation_rule(
        self,
        *,
        rule_arn: "capo_compute_optimizer_automation.types.rule_arn.RuleArn",
        config_overrides: Optional[AsyncComputeOptimizerAutomationClientConfig] = None,
    ) -> "capo_compute_optimizer_automation.types.get_automation_rule_response.GetAutomationRuleResponse":
        """<p> Retrieves details about a specific automation rule. </p>

        Args:
            rule_arn (str): <p> The ARN of the rule to retrieve. </p>

        Raises:
            capo_compute_optimizer_automation.errors.access_denied_exception.AccessDeniedException: <p> You do not have sufficient permissions to perform this action. </p>
            capo_compute_optimizer_automation.errors.forbidden_exception.ForbiddenException: <p> You are not authorized to perform this action. </p>
            capo_compute_optimizer_automation.errors.internal_server_exception.InternalServerException: <p> An internal error occurred while processing the request. </p>
            capo_compute_optimizer_automation.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p> One or more parameter values are not valid. </p>
            capo_compute_optimizer_automation.errors.opt_in_required_exception.OptInRequiredException: <p> The account must be opted in to Compute Optimizer Automation before performing this action. </p>
            capo_compute_optimizer_automation.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified resource was not found. </p>
            capo_compute_optimizer_automation.errors.service_unavailable_exception.ServiceUnavailableException: <p> The service is temporarily unavailable. </p>
            capo_compute_optimizer_automation.errors.throttling_exception.ThrottlingException: <p> The request was denied due to request throttling. </p>
            capo_compute_optimizer_automation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_compute_optimizer_automation.types.get_automation_rule_request.GetAutomationRuleRequest]",
        ) -> AsyncOperationResponse[
            "capo_compute_optimizer_automation.types.get_automation_rule_response.GetAutomationRuleResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.get_automation_rule

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.get_automation_rule.async_get_automation_rule(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.get_automation_rule

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.get_automation_rule.async_get_automation_rule(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAutomationRule")
        )
        input_: capo_compute_optimizer_automation.types.get_automation_rule_request.GetAutomationRuleRequest = {
            "rule_arn": rule_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_enrollment_configuration(
        self,
        *,
        config_overrides: Optional[AsyncComputeOptimizerAutomationClientConfig] = None,
    ) -> "capo_compute_optimizer_automation.types.get_enrollment_configuration_response.GetEnrollmentConfigurationResponse":
        """<p> Retrieves the current enrollment configuration for Compute Optimizer Automation. </p>

        Raises:
            capo_compute_optimizer_automation.errors.access_denied_exception.AccessDeniedException: <p> You do not have sufficient permissions to perform this action. </p>
            capo_compute_optimizer_automation.errors.forbidden_exception.ForbiddenException: <p> You are not authorized to perform this action. </p>
            capo_compute_optimizer_automation.errors.internal_server_exception.InternalServerException: <p> An internal error occurred while processing the request. </p>
            capo_compute_optimizer_automation.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p> One or more parameter values are not valid. </p>
            capo_compute_optimizer_automation.errors.opt_in_required_exception.OptInRequiredException: <p> The account must be opted in to Compute Optimizer Automation before performing this action. </p>
            capo_compute_optimizer_automation.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified resource was not found. </p>
            capo_compute_optimizer_automation.errors.service_unavailable_exception.ServiceUnavailableException: <p> The service is temporarily unavailable. </p>
            capo_compute_optimizer_automation.errors.throttling_exception.ThrottlingException: <p> The request was denied due to request throttling. </p>
            capo_compute_optimizer_automation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_compute_optimizer_automation.types.get_enrollment_configuration_request.GetEnrollmentConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_compute_optimizer_automation.types.get_enrollment_configuration_response.GetEnrollmentConfigurationResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.get_enrollment_configuration

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.get_enrollment_configuration.async_get_enrollment_configuration(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.get_enrollment_configuration

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.get_enrollment_configuration.async_get_enrollment_configuration(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetEnrollmentConfiguration")
        )
        input_: capo_compute_optimizer_automation.types.get_enrollment_configuration_request.GetEnrollmentConfigurationRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_accounts(
        self,
        *,
        config_overrides: Optional[AsyncComputeOptimizerAutomationClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_compute_optimizer_automation.types.next_token.NextToken"
        ] = None,
    ) -> "capo_compute_optimizer_automation.types.list_accounts_response.ListAccountsResponse":
        """<p> Lists the accounts in your organization that are enrolled in Compute Optimizer and whether they have enabled Automation. </p> <note> <p>Only the management account or a delegated administrator can perform this action.</p> </note>

        Args:
            max_results (int, optional): <p> The maximum number of results to return in a single call. </p>
            next_token (str, optional): <p> The token for the next page of results. </p>

        Raises:
            capo_compute_optimizer_automation.errors.access_denied_exception.AccessDeniedException: <p> You do not have sufficient permissions to perform this action. </p>
            capo_compute_optimizer_automation.errors.forbidden_exception.ForbiddenException: <p> You are not authorized to perform this action. </p>
            capo_compute_optimizer_automation.errors.internal_server_exception.InternalServerException: <p> An internal error occurred while processing the request. </p>
            capo_compute_optimizer_automation.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p> One or more parameter values are not valid. </p>
            capo_compute_optimizer_automation.errors.not_management_account_exception.NotManagementAccountException: <p> The operation can only be performed by an organization's management account or a delegated administrator. </p>
            capo_compute_optimizer_automation.errors.opt_in_required_exception.OptInRequiredException: <p> The account must be opted in to Compute Optimizer Automation before performing this action. </p>
            capo_compute_optimizer_automation.errors.service_unavailable_exception.ServiceUnavailableException: <p> The service is temporarily unavailable. </p>
            capo_compute_optimizer_automation.errors.throttling_exception.ThrottlingException: <p> The request was denied due to request throttling. </p>
            capo_compute_optimizer_automation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_compute_optimizer_automation.types.list_accounts_request.ListAccountsRequest]",
        ) -> AsyncOperationResponse[
            "capo_compute_optimizer_automation.types.list_accounts_response.ListAccountsResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.list_accounts

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.list_accounts.async_list_accounts(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.list_accounts

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.list_accounts.async_list_accounts(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAccounts")
        )
        input_: capo_compute_optimizer_automation.types.list_accounts_request.ListAccountsRequest = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_accounts(
        self,
        *,
        config_overrides: Optional[AsyncComputeOptimizerAutomationClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_compute_optimizer_automation.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_compute_optimizer_automation.types.account_info.AccountInfo]":
        _token = next_token
        while True:
            _response = await self.list_accounts(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("accounts",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_automation_events(
        self,
        *,
        config_overrides: Optional[AsyncComputeOptimizerAutomationClientConfig] = None,
        filters: Optional[
            "capo_compute_optimizer_automation.types.automation_event_filter_list.AutomationEventFilterList"
        ] = None,
        organizational_unit_ids: Optional[
            "capo_compute_optimizer_automation.types.organizational_unit_ids.OrganizationalUnitIds"
        ] = None,
        start_time_inclusive: Optional[datetime.datetime] = None,
        end_time_exclusive: Optional[datetime.datetime] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_compute_optimizer_automation.types.next_token.NextToken"
        ] = None,
    ) -> "capo_compute_optimizer_automation.types.list_automation_events_response.ListAutomationEventsResponse":
        """<p>Lists automation events based on specified filters. You can retrieve events that were created within the past year. </p>

        Args:
            filters (list[capo_compute_optimizer_automation.types.automation_event_filter.AutomationEventFilter], optional): <p> The filters to apply to the list of automation events. </p>
            organizational_unit_ids (list[str], optional): <p> The organizational unit (OU) or organization root IDs to use to filter the results. The response includes events for accounts in the specified OUs and their child OUs. Only the management account or a delegated administrator can specify this parameter. </p>
            start_time_inclusive (datetime.datetime, optional): <p> The start of the time range to query for events. </p>
            end_time_exclusive (datetime.datetime, optional): <p> The end of the time range to query for events. </p>
            max_results (int, optional): <p> The maximum number of automation events to return in a single response. If you don't specify a value, the default is 100. </p>
            next_token (str, optional): <p> The token for the next page of results. </p>

        Raises:
            capo_compute_optimizer_automation.errors.access_denied_exception.AccessDeniedException: <p> You do not have sufficient permissions to perform this action. </p>
            capo_compute_optimizer_automation.errors.forbidden_exception.ForbiddenException: <p> You are not authorized to perform this action. </p>
            capo_compute_optimizer_automation.errors.internal_server_exception.InternalServerException: <p> An internal error occurred while processing the request. </p>
            capo_compute_optimizer_automation.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p> One or more parameter values are not valid. </p>
            capo_compute_optimizer_automation.errors.opt_in_required_exception.OptInRequiredException: <p> The account must be opted in to Compute Optimizer Automation before performing this action. </p>
            capo_compute_optimizer_automation.errors.service_unavailable_exception.ServiceUnavailableException: <p> The service is temporarily unavailable. </p>
            capo_compute_optimizer_automation.errors.throttling_exception.ThrottlingException: <p> The request was denied due to request throttling. </p>
            capo_compute_optimizer_automation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_compute_optimizer_automation.types.list_automation_events_request.ListAutomationEventsRequest]",
        ) -> AsyncOperationResponse[
            "capo_compute_optimizer_automation.types.list_automation_events_response.ListAutomationEventsResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.list_automation_events

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.list_automation_events.async_list_automation_events(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.list_automation_events

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.list_automation_events.async_list_automation_events(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAutomationEvents")
        )
        input_: capo_compute_optimizer_automation.types.list_automation_events_request.ListAutomationEventsRequest = {}
        if filters is not None:
            input_["filters"] = filters
        if organizational_unit_ids is not None:
            input_["organizational_unit_ids"] = organizational_unit_ids
        if start_time_inclusive is not None:
            input_["start_time_inclusive"] = start_time_inclusive
        if end_time_exclusive is not None:
            input_["end_time_exclusive"] = end_time_exclusive
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_automation_events(
        self,
        *,
        config_overrides: Optional[AsyncComputeOptimizerAutomationClientConfig] = None,
        filters: Optional[
            "capo_compute_optimizer_automation.types.automation_event_filter_list.AutomationEventFilterList"
        ] = None,
        organizational_unit_ids: Optional[
            "capo_compute_optimizer_automation.types.organizational_unit_ids.OrganizationalUnitIds"
        ] = None,
        start_time_inclusive: Optional[datetime.datetime] = None,
        end_time_exclusive: Optional[datetime.datetime] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_compute_optimizer_automation.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_compute_optimizer_automation.types.automation_event.AutomationEvent]":
        _token = next_token
        while True:
            _response = await self.list_automation_events(
                config_overrides=config_overrides,
                filters=filters,
                organizational_unit_ids=organizational_unit_ids,
                start_time_inclusive=start_time_inclusive,
                end_time_exclusive=end_time_exclusive,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("automation_events",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_automation_event_steps(
        self,
        *,
        event_id: "capo_compute_optimizer_automation.types.event_id.EventId",
        config_overrides: Optional[AsyncComputeOptimizerAutomationClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_compute_optimizer_automation.types.next_token.NextToken"
        ] = None,
    ) -> "capo_compute_optimizer_automation.types.list_automation_event_steps_response.ListAutomationEventStepsResponse":
        """<p>Lists the steps for a specific automation event. You can only list steps for events created within the past year. </p>

        Args:
            event_id (str): <p> The ID of the automation event. </p>
            max_results (int, optional): <p>The maximum number of automation event steps to return in a single response. If you don't specify a value, the default is 100.</p>
            next_token (str, optional): <p>A token used for pagination to retrieve the next set of results when the response is truncated.</p>

        Raises:
            capo_compute_optimizer_automation.errors.access_denied_exception.AccessDeniedException: <p> You do not have sufficient permissions to perform this action. </p>
            capo_compute_optimizer_automation.errors.forbidden_exception.ForbiddenException: <p> You are not authorized to perform this action. </p>
            capo_compute_optimizer_automation.errors.internal_server_exception.InternalServerException: <p> An internal error occurred while processing the request. </p>
            capo_compute_optimizer_automation.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p> One or more parameter values are not valid. </p>
            capo_compute_optimizer_automation.errors.opt_in_required_exception.OptInRequiredException: <p> The account must be opted in to Compute Optimizer Automation before performing this action. </p>
            capo_compute_optimizer_automation.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified resource was not found. </p>
            capo_compute_optimizer_automation.errors.service_unavailable_exception.ServiceUnavailableException: <p> The service is temporarily unavailable. </p>
            capo_compute_optimizer_automation.errors.throttling_exception.ThrottlingException: <p> The request was denied due to request throttling. </p>
            capo_compute_optimizer_automation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_compute_optimizer_automation.types.list_automation_event_steps_request.ListAutomationEventStepsRequest]",
        ) -> AsyncOperationResponse[
            "capo_compute_optimizer_automation.types.list_automation_event_steps_response.ListAutomationEventStepsResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.list_automation_event_steps

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.list_automation_event_steps.async_list_automation_event_steps(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.list_automation_event_steps

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.list_automation_event_steps.async_list_automation_event_steps(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAutomationEventSteps")
        )
        input_: capo_compute_optimizer_automation.types.list_automation_event_steps_request.ListAutomationEventStepsRequest = {
            "event_id": event_id
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_automation_event_steps(
        self,
        *,
        event_id: "capo_compute_optimizer_automation.types.event_id.EventId",
        config_overrides: Optional[AsyncComputeOptimizerAutomationClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_compute_optimizer_automation.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_compute_optimizer_automation.types.automation_event_step.AutomationEventStep]":
        _token = next_token
        while True:
            _response = await self.list_automation_event_steps(
                config_overrides=config_overrides,
                event_id=event_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("automation_event_steps",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_automation_event_summaries(
        self,
        *,
        config_overrides: Optional[AsyncComputeOptimizerAutomationClientConfig] = None,
        filters: Optional[
            "capo_compute_optimizer_automation.types.automation_event_filter_list.AutomationEventFilterList"
        ] = None,
        organizational_unit_ids: Optional[
            "capo_compute_optimizer_automation.types.organizational_unit_ids.OrganizationalUnitIds"
        ] = None,
        start_date_inclusive: Optional[str] = None,
        end_date_exclusive: Optional[str] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_compute_optimizer_automation.types.next_token.NextToken"
        ] = None,
    ) -> "capo_compute_optimizer_automation.types.list_automation_event_summaries_response.ListAutomationEventSummariesResponse":
        """<p>Provides a summary of automation events based on specified filters. Only events created within the past year will be included in the summary. </p>

        Args:
            filters (list[capo_compute_optimizer_automation.types.automation_event_filter.AutomationEventFilter], optional): <p> The filters to apply to the list of automation event summaries. </p>
            organizational_unit_ids (list[str], optional): <p> The organizational unit (OU) or organization root IDs to use to filter the results. The response includes event summaries for accounts in the specified OUs and their child OUs. Only the management account or a delegated administrator can specify this parameter. </p>
            start_date_inclusive (str, optional): <p>The start date for filtering automation event summaries, inclusive. Events created on or after this date will be included.</p>
            end_date_exclusive (str, optional): <p>The end date for filtering automation event summaries, exclusive. Events created before this date will be included.</p>
            max_results (int, optional): <p>The maximum number of automation event summaries to return in a single response. If you don't specify a value, the default is 100.</p>
            next_token (str, optional): <p>A token used for pagination to retrieve the next set of results when the response is truncated.</p>

        Raises:
            capo_compute_optimizer_automation.errors.access_denied_exception.AccessDeniedException: <p> You do not have sufficient permissions to perform this action. </p>
            capo_compute_optimizer_automation.errors.forbidden_exception.ForbiddenException: <p> You are not authorized to perform this action. </p>
            capo_compute_optimizer_automation.errors.internal_server_exception.InternalServerException: <p> An internal error occurred while processing the request. </p>
            capo_compute_optimizer_automation.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p> One or more parameter values are not valid. </p>
            capo_compute_optimizer_automation.errors.opt_in_required_exception.OptInRequiredException: <p> The account must be opted in to Compute Optimizer Automation before performing this action. </p>
            capo_compute_optimizer_automation.errors.service_unavailable_exception.ServiceUnavailableException: <p> The service is temporarily unavailable. </p>
            capo_compute_optimizer_automation.errors.throttling_exception.ThrottlingException: <p> The request was denied due to request throttling. </p>
            capo_compute_optimizer_automation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_compute_optimizer_automation.types.list_automation_event_summaries_request.ListAutomationEventSummariesRequest]",
        ) -> AsyncOperationResponse[
            "capo_compute_optimizer_automation.types.list_automation_event_summaries_response.ListAutomationEventSummariesResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.list_automation_event_summaries

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.list_automation_event_summaries.async_list_automation_event_summaries(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.list_automation_event_summaries

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.list_automation_event_summaries.async_list_automation_event_summaries(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAutomationEventSummaries")
        )
        input_: capo_compute_optimizer_automation.types.list_automation_event_summaries_request.ListAutomationEventSummariesRequest = {}
        if filters is not None:
            input_["filters"] = filters
        if organizational_unit_ids is not None:
            input_["organizational_unit_ids"] = organizational_unit_ids
        if start_date_inclusive is not None:
            input_["start_date_inclusive"] = start_date_inclusive
        if end_date_exclusive is not None:
            input_["end_date_exclusive"] = end_date_exclusive
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_automation_event_summaries(
        self,
        *,
        config_overrides: Optional[AsyncComputeOptimizerAutomationClientConfig] = None,
        filters: Optional[
            "capo_compute_optimizer_automation.types.automation_event_filter_list.AutomationEventFilterList"
        ] = None,
        organizational_unit_ids: Optional[
            "capo_compute_optimizer_automation.types.organizational_unit_ids.OrganizationalUnitIds"
        ] = None,
        start_date_inclusive: Optional[str] = None,
        end_date_exclusive: Optional[str] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_compute_optimizer_automation.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_compute_optimizer_automation.types.automation_event_summary.AutomationEventSummary]":
        _token = next_token
        while True:
            _response = await self.list_automation_event_summaries(
                config_overrides=config_overrides,
                filters=filters,
                organizational_unit_ids=organizational_unit_ids,
                start_date_inclusive=start_date_inclusive,
                end_date_exclusive=end_date_exclusive,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("automation_event_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_automation_rule_preview(
        self,
        *,
        rule_type: "capo_compute_optimizer_automation.types.rule_type.RuleType",
        recommended_action_types: "capo_compute_optimizer_automation.types.recommended_action_type_list.RecommendedActionTypeList",
        config_overrides: Optional[AsyncComputeOptimizerAutomationClientConfig] = None,
        organization_scope: Optional[
            "capo_compute_optimizer_automation.types.organization_scope.OrganizationScope"
        ] = None,
        criteria: Optional[
            "capo_compute_optimizer_automation.types.criteria.Criteria"
        ] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_compute_optimizer_automation.types.next_token.NextToken"
        ] = None,
    ) -> "capo_compute_optimizer_automation.types.list_automation_rule_preview_response.ListAutomationRulePreviewResponse":
        """<p>Returns a preview of the recommended actions that match your Automation rule's configuration and criteria. </p>

        Args:
            rule_type (capo_compute_optimizer_automation.types.rule_type.RuleType): <p> The type of rule. </p> <note> <p>Only the management account or a delegated administrator can set the ruleType to be OrganizationRule.</p> </note>
            organization_scope (capo_compute_optimizer_automation.types.organization_scope.OrganizationScope, optional): <p> The organizational scope for the rule preview. This parameter is required when <code>ruleType</code> is <code>OrganizationRule</code>. Don't specify it when <code>ruleType</code> is <code>AccountRule</code>. </p>
            recommended_action_types (list[capo_compute_optimizer_automation.types.recommended_action_type.RecommendedActionType]): <p> The types of recommended actions to include in the preview. </p>
            criteria (capo_compute_optimizer_automation.types.criteria.Criteria, optional): <p>A set of conditions that specify which recommended action qualify for implementation. When a rule is active and a recommended action matches these criteria, Compute Optimizer implements the action at the scheduled run time. </p>
            max_results (int, optional): <p>The maximum number of automation rule preview results to return in a single response. If you don't specify a value, the default is 100.</p>
            next_token (str, optional): <p>A token used for pagination to retrieve the next set of results when the response is truncated.</p>

        Raises:
            capo_compute_optimizer_automation.errors.access_denied_exception.AccessDeniedException: <p> You do not have sufficient permissions to perform this action. </p>
            capo_compute_optimizer_automation.errors.forbidden_exception.ForbiddenException: <p> You are not authorized to perform this action. </p>
            capo_compute_optimizer_automation.errors.internal_server_exception.InternalServerException: <p> An internal error occurred while processing the request. </p>
            capo_compute_optimizer_automation.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p> One or more parameter values are not valid. </p>
            capo_compute_optimizer_automation.errors.opt_in_required_exception.OptInRequiredException: <p> The account must be opted in to Compute Optimizer Automation before performing this action. </p>
            capo_compute_optimizer_automation.errors.service_unavailable_exception.ServiceUnavailableException: <p> The service is temporarily unavailable. </p>
            capo_compute_optimizer_automation.errors.throttling_exception.ThrottlingException: <p> The request was denied due to request throttling. </p>
            capo_compute_optimizer_automation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_compute_optimizer_automation.types.list_automation_rule_preview_request.ListAutomationRulePreviewRequest]",
        ) -> AsyncOperationResponse[
            "capo_compute_optimizer_automation.types.list_automation_rule_preview_response.ListAutomationRulePreviewResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.list_automation_rule_preview

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.list_automation_rule_preview.async_list_automation_rule_preview(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.list_automation_rule_preview

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.list_automation_rule_preview.async_list_automation_rule_preview(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAutomationRulePreview")
        )
        input_: capo_compute_optimizer_automation.types.list_automation_rule_preview_request.ListAutomationRulePreviewRequest = {
            "rule_type": rule_type,
            "recommended_action_types": recommended_action_types,
        }
        if organization_scope is not None:
            input_["organization_scope"] = organization_scope
        if criteria is not None:
            input_["criteria"] = criteria
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_automation_rule_preview(
        self,
        *,
        rule_type: "capo_compute_optimizer_automation.types.rule_type.RuleType",
        recommended_action_types: "capo_compute_optimizer_automation.types.recommended_action_type_list.RecommendedActionTypeList",
        config_overrides: Optional[AsyncComputeOptimizerAutomationClientConfig] = None,
        organization_scope: Optional[
            "capo_compute_optimizer_automation.types.organization_scope.OrganizationScope"
        ] = None,
        criteria: Optional[
            "capo_compute_optimizer_automation.types.criteria.Criteria"
        ] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_compute_optimizer_automation.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_compute_optimizer_automation.types.preview_result.PreviewResult]":
        _token = next_token
        while True:
            _response = await self.list_automation_rule_preview(
                config_overrides=config_overrides,
                rule_type=rule_type,
                organization_scope=organization_scope,
                recommended_action_types=recommended_action_types,
                criteria=criteria,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("preview_results",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_automation_rule_preview_summaries(
        self,
        *,
        rule_type: "capo_compute_optimizer_automation.types.rule_type.RuleType",
        recommended_action_types: "capo_compute_optimizer_automation.types.recommended_action_type_list.RecommendedActionTypeList",
        config_overrides: Optional[AsyncComputeOptimizerAutomationClientConfig] = None,
        organization_scope: Optional[
            "capo_compute_optimizer_automation.types.organization_scope.OrganizationScope"
        ] = None,
        criteria: Optional[
            "capo_compute_optimizer_automation.types.criteria.Criteria"
        ] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_compute_optimizer_automation.types.next_token.NextToken"
        ] = None,
    ) -> "capo_compute_optimizer_automation.types.list_automation_rule_preview_summaries_response.ListAutomationRulePreviewSummariesResponse":
        """<p>Returns a summary of the recommended actions that match your rule preview configuration and criteria. </p>

        Args:
            rule_type (capo_compute_optimizer_automation.types.rule_type.RuleType): <p>The type of rule.</p>
            organization_scope (capo_compute_optimizer_automation.types.organization_scope.OrganizationScope, optional): <p>The organizational scope for the rule preview. This parameter is required when <code>ruleType</code> is <code>OrganizationRule</code>. Don't specify it when <code>ruleType</code> is <code>AccountRule</code>.</p>
            recommended_action_types (list[capo_compute_optimizer_automation.types.recommended_action_type.RecommendedActionType]): <p>The types of recommended actions to include in the preview.</p>
            max_results (int, optional): <p>The maximum number of automation rule preview summaries to return in a single response. If you don't specify a value, the default is 100.</p>
            next_token (str, optional): <p>A token used for pagination to retrieve the next set of results when the response is truncated.</p>

        Raises:
            capo_compute_optimizer_automation.errors.access_denied_exception.AccessDeniedException: <p> You do not have sufficient permissions to perform this action. </p>
            capo_compute_optimizer_automation.errors.forbidden_exception.ForbiddenException: <p> You are not authorized to perform this action. </p>
            capo_compute_optimizer_automation.errors.internal_server_exception.InternalServerException: <p> An internal error occurred while processing the request. </p>
            capo_compute_optimizer_automation.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p> One or more parameter values are not valid. </p>
            capo_compute_optimizer_automation.errors.opt_in_required_exception.OptInRequiredException: <p> The account must be opted in to Compute Optimizer Automation before performing this action. </p>
            capo_compute_optimizer_automation.errors.service_unavailable_exception.ServiceUnavailableException: <p> The service is temporarily unavailable. </p>
            capo_compute_optimizer_automation.errors.throttling_exception.ThrottlingException: <p> The request was denied due to request throttling. </p>
            capo_compute_optimizer_automation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_compute_optimizer_automation.types.list_automation_rule_preview_summaries_request.ListAutomationRulePreviewSummariesRequest]",
        ) -> AsyncOperationResponse[
            "capo_compute_optimizer_automation.types.list_automation_rule_preview_summaries_response.ListAutomationRulePreviewSummariesResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.list_automation_rule_preview_summaries

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.list_automation_rule_preview_summaries.async_list_automation_rule_preview_summaries(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.list_automation_rule_preview_summaries

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.list_automation_rule_preview_summaries.async_list_automation_rule_preview_summaries(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAutomationRulePreviewSummaries")
        )
        input_: capo_compute_optimizer_automation.types.list_automation_rule_preview_summaries_request.ListAutomationRulePreviewSummariesRequest = {
            "rule_type": rule_type,
            "recommended_action_types": recommended_action_types,
        }
        if organization_scope is not None:
            input_["organization_scope"] = organization_scope
        if criteria is not None:
            input_["criteria"] = criteria
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_automation_rule_preview_summaries(
        self,
        *,
        rule_type: "capo_compute_optimizer_automation.types.rule_type.RuleType",
        recommended_action_types: "capo_compute_optimizer_automation.types.recommended_action_type_list.RecommendedActionTypeList",
        config_overrides: Optional[AsyncComputeOptimizerAutomationClientConfig] = None,
        organization_scope: Optional[
            "capo_compute_optimizer_automation.types.organization_scope.OrganizationScope"
        ] = None,
        criteria: Optional[
            "capo_compute_optimizer_automation.types.criteria.Criteria"
        ] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_compute_optimizer_automation.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_compute_optimizer_automation.types.preview_result_summary.PreviewResultSummary]":
        _token = next_token
        while True:
            _response = await self.list_automation_rule_preview_summaries(
                config_overrides=config_overrides,
                rule_type=rule_type,
                organization_scope=organization_scope,
                recommended_action_types=recommended_action_types,
                criteria=criteria,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("preview_result_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_automation_rules(
        self,
        *,
        config_overrides: Optional[AsyncComputeOptimizerAutomationClientConfig] = None,
        filters: Optional[
            "capo_compute_optimizer_automation.types.filter_list.FilterList"
        ] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_compute_optimizer_automation.types.next_token.NextToken"
        ] = None,
    ) -> "capo_compute_optimizer_automation.types.list_automation_rules_response.ListAutomationRulesResponse":
        """<p> Lists the automation rules that match specified filters. </p>

        Args:
            filters (list[capo_compute_optimizer_automation.types.filter.Filter], optional): <p> The filters to apply to the list of automation rules. </p>
            max_results (int, optional): <p>The maximum number of automation rules to return in a single response. If you don't specify a value, the default is 100.</p>
            next_token (str, optional): <p>A token used for pagination to retrieve the next set of results when the response is truncated.</p>

        Raises:
            capo_compute_optimizer_automation.errors.access_denied_exception.AccessDeniedException: <p> You do not have sufficient permissions to perform this action. </p>
            capo_compute_optimizer_automation.errors.forbidden_exception.ForbiddenException: <p> You are not authorized to perform this action. </p>
            capo_compute_optimizer_automation.errors.internal_server_exception.InternalServerException: <p> An internal error occurred while processing the request. </p>
            capo_compute_optimizer_automation.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p> One or more parameter values are not valid. </p>
            capo_compute_optimizer_automation.errors.opt_in_required_exception.OptInRequiredException: <p> The account must be opted in to Compute Optimizer Automation before performing this action. </p>
            capo_compute_optimizer_automation.errors.service_unavailable_exception.ServiceUnavailableException: <p> The service is temporarily unavailable. </p>
            capo_compute_optimizer_automation.errors.throttling_exception.ThrottlingException: <p> The request was denied due to request throttling. </p>
            capo_compute_optimizer_automation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_compute_optimizer_automation.types.list_automation_rules_request.ListAutomationRulesRequest]",
        ) -> AsyncOperationResponse[
            "capo_compute_optimizer_automation.types.list_automation_rules_response.ListAutomationRulesResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.list_automation_rules

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.list_automation_rules.async_list_automation_rules(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.list_automation_rules

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.list_automation_rules.async_list_automation_rules(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAutomationRules")
        )
        input_: capo_compute_optimizer_automation.types.list_automation_rules_request.ListAutomationRulesRequest = {}
        if filters is not None:
            input_["filters"] = filters
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_automation_rules(
        self,
        *,
        config_overrides: Optional[AsyncComputeOptimizerAutomationClientConfig] = None,
        filters: Optional[
            "capo_compute_optimizer_automation.types.filter_list.FilterList"
        ] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_compute_optimizer_automation.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_compute_optimizer_automation.types.automation_rule.AutomationRule]":
        _token = next_token
        while True:
            _response = await self.list_automation_rules(
                config_overrides=config_overrides,
                filters=filters,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("automation_rules",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_organizational_units(
        self,
        *,
        config_overrides: Optional[AsyncComputeOptimizerAutomationClientConfig] = None,
        organizational_unit_ids: Optional[
            "capo_compute_optimizer_automation.types.organizational_unit_ids.OrganizationalUnitIds"
        ] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_compute_optimizer_automation.types.next_token.NextToken"
        ] = None,
    ) -> "capo_compute_optimizer_automation.types.list_organizational_units_response.ListOrganizationalUnitsResponse":
        """<p> Lists the organization root and organizational units (OUs), including whether an applicable organization enrollment configuration enables Automation for member accounts and the effective organization rule mode for each root or OU. </p> <note> <p>Only the management account or a delegated administrator can perform this action.</p> </note>

        Args:
            organizational_unit_ids (list[str], optional): <p> The organizational unit (OU) or organization root IDs to return. If you don't specify this parameter, the operation returns the organization root and every OU. </p>
            max_results (int, optional): <p> The maximum number of organizational units to return in a single response. If you don't specify a value, the default is 1,000. </p>
            next_token (str, optional): <p> The token to use to retrieve the next page of results. </p>

        Raises:
            capo_compute_optimizer_automation.errors.access_denied_exception.AccessDeniedException: <p> You do not have sufficient permissions to perform this action. </p>
            capo_compute_optimizer_automation.errors.forbidden_exception.ForbiddenException: <p> You are not authorized to perform this action. </p>
            capo_compute_optimizer_automation.errors.internal_server_exception.InternalServerException: <p> An internal error occurred while processing the request. </p>
            capo_compute_optimizer_automation.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p> One or more parameter values are not valid. </p>
            capo_compute_optimizer_automation.errors.opt_in_required_exception.OptInRequiredException: <p> The account must be opted in to Compute Optimizer Automation before performing this action. </p>
            capo_compute_optimizer_automation.errors.service_unavailable_exception.ServiceUnavailableException: <p> The service is temporarily unavailable. </p>
            capo_compute_optimizer_automation.errors.throttling_exception.ThrottlingException: <p> The request was denied due to request throttling. </p>
            capo_compute_optimizer_automation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_compute_optimizer_automation.types.list_organizational_units_request.ListOrganizationalUnitsRequest]",
        ) -> AsyncOperationResponse[
            "capo_compute_optimizer_automation.types.list_organizational_units_response.ListOrganizationalUnitsResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.list_organizational_units

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.list_organizational_units.async_list_organizational_units(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.list_organizational_units

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.list_organizational_units.async_list_organizational_units(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListOrganizationalUnits")
        )
        input_: capo_compute_optimizer_automation.types.list_organizational_units_request.ListOrganizationalUnitsRequest = {}
        if organizational_unit_ids is not None:
            input_["organizational_unit_ids"] = organizational_unit_ids
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_organizational_units(
        self,
        *,
        config_overrides: Optional[AsyncComputeOptimizerAutomationClientConfig] = None,
        organizational_unit_ids: Optional[
            "capo_compute_optimizer_automation.types.organizational_unit_ids.OrganizationalUnitIds"
        ] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_compute_optimizer_automation.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_compute_optimizer_automation.types.organizational_unit_info.OrganizationalUnitInfo]":
        _token = next_token
        while True:
            _response = await self.list_organizational_units(
                config_overrides=config_overrides,
                organizational_unit_ids=organizational_unit_ids,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("organizational_units",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_organization_enrollment_configurations(
        self,
        *,
        config_overrides: Optional[AsyncComputeOptimizerAutomationClientConfig] = None,
        target_type: Optional[
            "capo_compute_optimizer_automation.types.organization_target_type.OrganizationTargetType"
        ] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_compute_optimizer_automation.types.next_token.NextToken"
        ] = None,
    ) -> "capo_compute_optimizer_automation.types.list_organization_enrollment_configurations_response.ListOrganizationEnrollmentConfigurationsResponse":
        """<p> Lists the organization enrollment configurations that are stored directly on accounts, organizational units (OUs), and the organization root. </p> <note> <p>Only the management account or a delegated administrator can perform this action.</p> </note>

        Args:
            target_type (capo_compute_optimizer_automation.types.organization_target_type.OrganizationTargetType, optional): <p> The target type to use to filter the results. If you specify <code>OrganizationalUnit</code>, the results also include configurations stored on the organization root. If you don't specify a target type, the operation returns configurations for every target type. </p>
            max_results (int, optional): <p> The maximum number of organization enrollment configurations to return in a single response. If you don't specify a value, the default is 1,000. </p>
            next_token (str, optional): <p> The token to use to retrieve the next page of results. </p>

        Raises:
            capo_compute_optimizer_automation.errors.access_denied_exception.AccessDeniedException: <p> You do not have sufficient permissions to perform this action. </p>
            capo_compute_optimizer_automation.errors.forbidden_exception.ForbiddenException: <p> You are not authorized to perform this action. </p>
            capo_compute_optimizer_automation.errors.internal_server_exception.InternalServerException: <p> An internal error occurred while processing the request. </p>
            capo_compute_optimizer_automation.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p> One or more parameter values are not valid. </p>
            capo_compute_optimizer_automation.errors.opt_in_required_exception.OptInRequiredException: <p> The account must be opted in to Compute Optimizer Automation before performing this action. </p>
            capo_compute_optimizer_automation.errors.service_unavailable_exception.ServiceUnavailableException: <p> The service is temporarily unavailable. </p>
            capo_compute_optimizer_automation.errors.throttling_exception.ThrottlingException: <p> The request was denied due to request throttling. </p>
            capo_compute_optimizer_automation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_compute_optimizer_automation.types.list_organization_enrollment_configurations_request.ListOrganizationEnrollmentConfigurationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_compute_optimizer_automation.types.list_organization_enrollment_configurations_response.ListOrganizationEnrollmentConfigurationsResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.list_organization_enrollment_configurations

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.list_organization_enrollment_configurations.async_list_organization_enrollment_configurations(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.list_organization_enrollment_configurations

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.list_organization_enrollment_configurations.async_list_organization_enrollment_configurations(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListOrganizationEnrollmentConfigurations"),
        )
        input_: capo_compute_optimizer_automation.types.list_organization_enrollment_configurations_request.ListOrganizationEnrollmentConfigurationsRequest = {}
        if target_type is not None:
            input_["target_type"] = target_type
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_organization_enrollment_configurations(
        self,
        *,
        config_overrides: Optional[AsyncComputeOptimizerAutomationClientConfig] = None,
        target_type: Optional[
            "capo_compute_optimizer_automation.types.organization_target_type.OrganizationTargetType"
        ] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_compute_optimizer_automation.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_compute_optimizer_automation.types.organization_enrollment_configuration.OrganizationEnrollmentConfiguration]":
        _token = next_token
        while True:
            _response = await self.list_organization_enrollment_configurations(
                config_overrides=config_overrides,
                target_type=target_type,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(
                _response, ("organization_enrollment_configurations",)
            )
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_recommended_actions(
        self,
        *,
        config_overrides: Optional[AsyncComputeOptimizerAutomationClientConfig] = None,
        filters: Optional[
            "capo_compute_optimizer_automation.types.recommended_action_filter_list.RecommendedActionFilterList"
        ] = None,
        organizational_unit_ids: Optional[
            "capo_compute_optimizer_automation.types.organizational_unit_ids.OrganizationalUnitIds"
        ] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_compute_optimizer_automation.types.next_token.NextToken"
        ] = None,
    ) -> "capo_compute_optimizer_automation.types.list_recommended_actions_response.ListRecommendedActionsResponse":
        """<p> Lists the recommended actions that match the specified filters. </p> <note> <p>Management accounts and delegated administrators can retrieve recommended actions for member accounts that are associated using <code>AssociateAccounts</code> or have an applicable organization enrollment configuration with <code>organizationRuleMode</code> set to <code>AnyAllowed</code>.</p> </note>

        Args:
            filters (list[capo_compute_optimizer_automation.types.recommended_action_filter.RecommendedActionFilter], optional): <p> The filters to apply to the list of recommended actions. </p>
            organizational_unit_ids (list[str], optional): <p> The organizational unit (OU) or organization root IDs to use to filter the results. The response includes recommended actions for accounts in the specified OUs and their child OUs. Only the management account or a delegated administrator can specify this parameter. </p>
            max_results (int, optional): <p>The maximum number of recommended actions to return in a single response. If you don't specify a value, the default is 100.</p>
            next_token (str, optional): <p>A token used for pagination to retrieve the next set of results when the response is truncated.</p>

        Raises:
            capo_compute_optimizer_automation.errors.access_denied_exception.AccessDeniedException: <p> You do not have sufficient permissions to perform this action. </p>
            capo_compute_optimizer_automation.errors.forbidden_exception.ForbiddenException: <p> You are not authorized to perform this action. </p>
            capo_compute_optimizer_automation.errors.internal_server_exception.InternalServerException: <p> An internal error occurred while processing the request. </p>
            capo_compute_optimizer_automation.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p> One or more parameter values are not valid. </p>
            capo_compute_optimizer_automation.errors.opt_in_required_exception.OptInRequiredException: <p> The account must be opted in to Compute Optimizer Automation before performing this action. </p>
            capo_compute_optimizer_automation.errors.service_unavailable_exception.ServiceUnavailableException: <p> The service is temporarily unavailable. </p>
            capo_compute_optimizer_automation.errors.throttling_exception.ThrottlingException: <p> The request was denied due to request throttling. </p>
            capo_compute_optimizer_automation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_compute_optimizer_automation.types.list_recommended_actions_request.ListRecommendedActionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_compute_optimizer_automation.types.list_recommended_actions_response.ListRecommendedActionsResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.list_recommended_actions

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.list_recommended_actions.async_list_recommended_actions(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.list_recommended_actions

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.list_recommended_actions.async_list_recommended_actions(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListRecommendedActions")
        )
        input_: capo_compute_optimizer_automation.types.list_recommended_actions_request.ListRecommendedActionsRequest = {}
        if filters is not None:
            input_["filters"] = filters
        if organizational_unit_ids is not None:
            input_["organizational_unit_ids"] = organizational_unit_ids
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_recommended_actions(
        self,
        *,
        config_overrides: Optional[AsyncComputeOptimizerAutomationClientConfig] = None,
        filters: Optional[
            "capo_compute_optimizer_automation.types.recommended_action_filter_list.RecommendedActionFilterList"
        ] = None,
        organizational_unit_ids: Optional[
            "capo_compute_optimizer_automation.types.organizational_unit_ids.OrganizationalUnitIds"
        ] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_compute_optimizer_automation.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_compute_optimizer_automation.types.recommended_action.RecommendedAction]":
        _token = next_token
        while True:
            _response = await self.list_recommended_actions(
                config_overrides=config_overrides,
                filters=filters,
                organizational_unit_ids=organizational_unit_ids,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("recommended_actions",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_recommended_action_summaries(
        self,
        *,
        config_overrides: Optional[AsyncComputeOptimizerAutomationClientConfig] = None,
        filters: Optional[
            "capo_compute_optimizer_automation.types.recommended_action_filter_list.RecommendedActionFilterList"
        ] = None,
        organizational_unit_ids: Optional[
            "capo_compute_optimizer_automation.types.organizational_unit_ids.OrganizationalUnitIds"
        ] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_compute_optimizer_automation.types.next_token.NextToken"
        ] = None,
    ) -> "capo_compute_optimizer_automation.types.list_recommended_action_summaries_response.ListRecommendedActionSummariesResponse":
        """<p> Provides a summary of recommended actions based on specified filters. </p> <note> <p>Management accounts and delegated administrators can retrieve recommended action summaries for member accounts that are associated using <code>AssociateAccounts</code> or have an applicable organization enrollment configuration with <code>organizationRuleMode</code> set to <code>AnyAllowed</code>.</p> </note>

        Args:
            filters (list[capo_compute_optimizer_automation.types.recommended_action_filter.RecommendedActionFilter], optional): <p>A list of filters to apply when retrieving recommended action summaries. Filters can be based on resource type, action type, account ID, and other criteria.</p>
            organizational_unit_ids (list[str], optional): <p> The organizational unit (OU) or organization root IDs to use to filter the results. The response includes recommended action summaries for accounts in the specified OUs and their child OUs. Only the management account or a delegated administrator can specify this parameter. </p>
            max_results (int, optional): <p>The maximum number of recommended action summaries to return in a single response. If you don't specify a value, the default is 100.</p>
            next_token (str, optional): <p>A token used for pagination to retrieve the next set of results when the response is truncated.</p>

        Raises:
            capo_compute_optimizer_automation.errors.access_denied_exception.AccessDeniedException: <p> You do not have sufficient permissions to perform this action. </p>
            capo_compute_optimizer_automation.errors.forbidden_exception.ForbiddenException: <p> You are not authorized to perform this action. </p>
            capo_compute_optimizer_automation.errors.internal_server_exception.InternalServerException: <p> An internal error occurred while processing the request. </p>
            capo_compute_optimizer_automation.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p> One or more parameter values are not valid. </p>
            capo_compute_optimizer_automation.errors.opt_in_required_exception.OptInRequiredException: <p> The account must be opted in to Compute Optimizer Automation before performing this action. </p>
            capo_compute_optimizer_automation.errors.service_unavailable_exception.ServiceUnavailableException: <p> The service is temporarily unavailable. </p>
            capo_compute_optimizer_automation.errors.throttling_exception.ThrottlingException: <p> The request was denied due to request throttling. </p>
            capo_compute_optimizer_automation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_compute_optimizer_automation.types.list_recommended_action_summaries_request.ListRecommendedActionSummariesRequest]",
        ) -> AsyncOperationResponse[
            "capo_compute_optimizer_automation.types.list_recommended_action_summaries_response.ListRecommendedActionSummariesResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.list_recommended_action_summaries

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.list_recommended_action_summaries.async_list_recommended_action_summaries(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.list_recommended_action_summaries

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.list_recommended_action_summaries.async_list_recommended_action_summaries(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListRecommendedActionSummaries")
        )
        input_: capo_compute_optimizer_automation.types.list_recommended_action_summaries_request.ListRecommendedActionSummariesRequest = {}
        if filters is not None:
            input_["filters"] = filters
        if organizational_unit_ids is not None:
            input_["organizational_unit_ids"] = organizational_unit_ids
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_recommended_action_summaries(
        self,
        *,
        config_overrides: Optional[AsyncComputeOptimizerAutomationClientConfig] = None,
        filters: Optional[
            "capo_compute_optimizer_automation.types.recommended_action_filter_list.RecommendedActionFilterList"
        ] = None,
        organizational_unit_ids: Optional[
            "capo_compute_optimizer_automation.types.organizational_unit_ids.OrganizationalUnitIds"
        ] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_compute_optimizer_automation.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_compute_optimizer_automation.types.recommended_action_summary.RecommendedActionSummary]":
        _token = next_token
        while True:
            _response = await self.list_recommended_action_summaries(
                config_overrides=config_overrides,
                filters=filters,
                organizational_unit_ids=organizational_unit_ids,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("recommended_action_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_tags_for_resource(
        self,
        *,
        resource_arn: "capo_compute_optimizer_automation.types.rule_arn.RuleArn",
        config_overrides: Optional[AsyncComputeOptimizerAutomationClientConfig] = None,
    ) -> "capo_compute_optimizer_automation.types.list_tags_for_resource_response.ListTagsForResourceResponse":
        """<p> Lists the tags for a specified resource. </p>

        Args:
            resource_arn (str): <p> The ARN of the resource to list tags for. </p>

        Raises:
            capo_compute_optimizer_automation.errors.access_denied_exception.AccessDeniedException: <p> You do not have sufficient permissions to perform this action. </p>
            capo_compute_optimizer_automation.errors.forbidden_exception.ForbiddenException: <p> You are not authorized to perform this action. </p>
            capo_compute_optimizer_automation.errors.internal_server_exception.InternalServerException: <p> An internal error occurred while processing the request. </p>
            capo_compute_optimizer_automation.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p> One or more parameter values are not valid. </p>
            capo_compute_optimizer_automation.errors.opt_in_required_exception.OptInRequiredException: <p> The account must be opted in to Compute Optimizer Automation before performing this action. </p>
            capo_compute_optimizer_automation.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified resource was not found. </p>
            capo_compute_optimizer_automation.errors.service_unavailable_exception.ServiceUnavailableException: <p> The service is temporarily unavailable. </p>
            capo_compute_optimizer_automation.errors.throttling_exception.ThrottlingException: <p> The request was denied due to request throttling. </p>
            capo_compute_optimizer_automation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_compute_optimizer_automation.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_compute_optimizer_automation.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.list_tags_for_resource

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.list_tags_for_resource.async_list_tags_for_resource(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.list_tags_for_resource

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.list_tags_for_resource.async_list_tags_for_resource(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_compute_optimizer_automation.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
            "resource_arn": resource_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_organization_enrollment_configuration(
        self,
        *,
        target: "capo_compute_optimizer_automation.types.organization_target.OrganizationTarget",
        config_overrides: Optional[AsyncComputeOptimizerAutomationClientConfig] = None,
        organization_rule_mode: Optional[
            "capo_compute_optimizer_automation.types.organization_rule_mode.OrganizationRuleMode"
        ] = None,
        client_token: Optional[
            "capo_compute_optimizer_automation.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_compute_optimizer_automation.types.put_organization_enrollment_configuration_response.PutOrganizationEnrollmentConfigurationResponse":
        """<p> Creates or updates an organization enrollment configuration. The organization enrollment configuration sets the organization rule mode on the specified account, organizational unit (OU), or organization root and enables Automation for affected member accounts that have opted in to Compute Optimizer, including accounts that join later. Changes on an OU or the organization root can take up to 5 minutes. Organization enrollment configurations take precedence over settings made by <code>AssociateAccounts</code> and <code>DisassociateAccounts</code>. You must specify at least one configuration in the request. </p> <note> <p>Only the management account or a delegated administrator can perform this action.</p> <p>Organization enrollment configurations can't be created for the management account.</p> </note>

        Args:
            target (capo_compute_optimizer_automation.types.organization_target.OrganizationTarget): <p> The account, organizational unit (OU), or organization root on which to create or update the organization enrollment configuration. You can't specify the management account. </p>
            organization_rule_mode (capo_compute_optimizer_automation.types.organization_rule_mode.OrganizationRuleMode, optional): <p> The organization rule mode to set on the target. An organization enrollment configuration with either <code>AnyAllowed</code> or <code>NoneAllowed</code> enables Automation for affected member accounts. <code>AnyAllowed</code> permits organization rules to apply to those accounts, while <code>NoneAllowed</code> doesn't. </p>
            client_token (str, optional): <p> A unique identifier to ensure idempotency of the request. </p>

        Raises:
            capo_compute_optimizer_automation.errors.access_denied_exception.AccessDeniedException: <p> You do not have sufficient permissions to perform this action. </p>
            capo_compute_optimizer_automation.errors.conflict_exception.ConflictException: <p> The request conflicts with a concurrent change to the same resource. Retry the request. </p>
            capo_compute_optimizer_automation.errors.forbidden_exception.ForbiddenException: <p> You are not authorized to perform this action. </p>
            capo_compute_optimizer_automation.errors.idempotency_token_in_use_exception.IdempotencyTokenInUseException: <p> The specified client token is already in use. </p>
            capo_compute_optimizer_automation.errors.idempotent_parameter_mismatch_exception.IdempotentParameterMismatchException: <p>Exception thrown when the same client token is used with different parameters, indicating a mismatch in idempotent request parameters.</p>
            capo_compute_optimizer_automation.errors.internal_server_exception.InternalServerException: <p> An internal error occurred while processing the request. </p>
            capo_compute_optimizer_automation.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p> One or more parameter values are not valid. </p>
            capo_compute_optimizer_automation.errors.opt_in_required_exception.OptInRequiredException: <p> The account must be opted in to Compute Optimizer Automation before performing this action. </p>
            capo_compute_optimizer_automation.errors.service_unavailable_exception.ServiceUnavailableException: <p> The service is temporarily unavailable. </p>
            capo_compute_optimizer_automation.errors.throttling_exception.ThrottlingException: <p> The request was denied due to request throttling. </p>
            capo_compute_optimizer_automation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_compute_optimizer_automation.types.put_organization_enrollment_configuration_request.PutOrganizationEnrollmentConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_compute_optimizer_automation.types.put_organization_enrollment_configuration_response.PutOrganizationEnrollmentConfigurationResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.put_organization_enrollment_configuration

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.put_organization_enrollment_configuration.async_put_organization_enrollment_configuration(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.put_organization_enrollment_configuration

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.put_organization_enrollment_configuration.async_put_organization_enrollment_configuration(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutOrganizationEnrollmentConfiguration")
        )
        input_: capo_compute_optimizer_automation.types.put_organization_enrollment_configuration_request.PutOrganizationEnrollmentConfigurationRequest = {
            "target": target
        }
        if organization_rule_mode is not None:
            input_["organization_rule_mode"] = organization_rule_mode
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def rollback_automation_event(
        self,
        *,
        event_id: "capo_compute_optimizer_automation.types.event_id.EventId",
        config_overrides: Optional[AsyncComputeOptimizerAutomationClientConfig] = None,
        client_token: Optional[
            "capo_compute_optimizer_automation.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_compute_optimizer_automation.types.rollback_automation_event_response.RollbackAutomationEventResponse":
        """<p> Initiates a rollback for a completed automation event. </p> <note> <p>Management accounts and delegated administrators can initiate a rollback for events belonging to member accounts that are associated using <code>AssociateAccounts</code> or have an applicable organization enrollment configuration with <code>organizationRuleMode</code> set to <code>AnyAllowed</code>.</p> </note>

        Args:
            event_id (str): <p> The ID of the automation event to roll back. </p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Must be 1-64 characters long and contain only alphanumeric characters, underscores, and hyphens.</p>

        Raises:
            capo_compute_optimizer_automation.errors.access_denied_exception.AccessDeniedException: <p> You do not have sufficient permissions to perform this action. </p>
            capo_compute_optimizer_automation.errors.forbidden_exception.ForbiddenException: <p> You are not authorized to perform this action. </p>
            capo_compute_optimizer_automation.errors.idempotency_token_in_use_exception.IdempotencyTokenInUseException: <p> The specified client token is already in use. </p>
            capo_compute_optimizer_automation.errors.idempotent_parameter_mismatch_exception.IdempotentParameterMismatchException: <p>Exception thrown when the same client token is used with different parameters, indicating a mismatch in idempotent request parameters.</p>
            capo_compute_optimizer_automation.errors.internal_server_exception.InternalServerException: <p> An internal error occurred while processing the request. </p>
            capo_compute_optimizer_automation.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p> One or more parameter values are not valid. </p>
            capo_compute_optimizer_automation.errors.opt_in_required_exception.OptInRequiredException: <p> The account must be opted in to Compute Optimizer Automation before performing this action. </p>
            capo_compute_optimizer_automation.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified resource was not found. </p>
            capo_compute_optimizer_automation.errors.service_unavailable_exception.ServiceUnavailableException: <p> The service is temporarily unavailable. </p>
            capo_compute_optimizer_automation.errors.throttling_exception.ThrottlingException: <p> The request was denied due to request throttling. </p>
            capo_compute_optimizer_automation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_compute_optimizer_automation.types.rollback_automation_event_request.RollbackAutomationEventRequest]",
        ) -> AsyncOperationResponse[
            "capo_compute_optimizer_automation.types.rollback_automation_event_response.RollbackAutomationEventResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.rollback_automation_event

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.rollback_automation_event.async_rollback_automation_event(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.rollback_automation_event

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.rollback_automation_event.async_rollback_automation_event(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RollbackAutomationEvent")
        )
        input_: capo_compute_optimizer_automation.types.rollback_automation_event_request.RollbackAutomationEventRequest = {
            "event_id": event_id
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_automation_event(
        self,
        *,
        recommended_action_id: "capo_compute_optimizer_automation.types.recommended_action_id.RecommendedActionId",
        config_overrides: Optional[AsyncComputeOptimizerAutomationClientConfig] = None,
        client_token: Optional[
            "capo_compute_optimizer_automation.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_compute_optimizer_automation.types.start_automation_event_response.StartAutomationEventResponse":
        """<p> Initiates a one-time, on-demand automation for the specified recommended action. </p> <note> <p>Management accounts and delegated administrators can initiate recommended actions for member accounts that are associated using <code>AssociateAccounts</code> or have an applicable organization enrollment configuration with <code>organizationRuleMode</code> set to <code>AnyAllowed</code>.</p> </note>

        Args:
            recommended_action_id (str): <p> The ID of the recommended action to automate. </p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Must be 1-64 characters long and contain only alphanumeric characters, underscores, and hyphens.</p>

        Raises:
            capo_compute_optimizer_automation.errors.access_denied_exception.AccessDeniedException: <p> You do not have sufficient permissions to perform this action. </p>
            capo_compute_optimizer_automation.errors.forbidden_exception.ForbiddenException: <p> You are not authorized to perform this action. </p>
            capo_compute_optimizer_automation.errors.idempotency_token_in_use_exception.IdempotencyTokenInUseException: <p> The specified client token is already in use. </p>
            capo_compute_optimizer_automation.errors.idempotent_parameter_mismatch_exception.IdempotentParameterMismatchException: <p>Exception thrown when the same client token is used with different parameters, indicating a mismatch in idempotent request parameters.</p>
            capo_compute_optimizer_automation.errors.internal_server_exception.InternalServerException: <p> An internal error occurred while processing the request. </p>
            capo_compute_optimizer_automation.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p> One or more parameter values are not valid. </p>
            capo_compute_optimizer_automation.errors.opt_in_required_exception.OptInRequiredException: <p> The account must be opted in to Compute Optimizer Automation before performing this action. </p>
            capo_compute_optimizer_automation.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified resource was not found. </p>
            capo_compute_optimizer_automation.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p> The request would exceed service quotas. </p>
            capo_compute_optimizer_automation.errors.service_unavailable_exception.ServiceUnavailableException: <p> The service is temporarily unavailable. </p>
            capo_compute_optimizer_automation.errors.throttling_exception.ThrottlingException: <p> The request was denied due to request throttling. </p>
            capo_compute_optimizer_automation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_compute_optimizer_automation.types.start_automation_event_request.StartAutomationEventRequest]",
        ) -> AsyncOperationResponse[
            "capo_compute_optimizer_automation.types.start_automation_event_response.StartAutomationEventResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.start_automation_event

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.start_automation_event.async_start_automation_event(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.start_automation_event

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.start_automation_event.async_start_automation_event(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartAutomationEvent")
        )
        input_: capo_compute_optimizer_automation.types.start_automation_event_request.StartAutomationEventRequest = {
            "recommended_action_id": recommended_action_id
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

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
        resource_arn: "capo_compute_optimizer_automation.types.rule_arn.RuleArn",
        rule_revision: int,
        tags: "capo_compute_optimizer_automation.types.tag_list.TagList",
        config_overrides: Optional[AsyncComputeOptimizerAutomationClientConfig] = None,
        client_token: Optional[
            "capo_compute_optimizer_automation.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_compute_optimizer_automation.types.tag_resource_response.TagResourceResponse":
        """<p> Adds tags to the specified resource. </p>

        Args:
            resource_arn (str): <p> The ARN of the resource to tag. </p>
            rule_revision (int): <p>The revision number of the automation rule to tag. This ensures you're tagging the correct version of the rule.</p>
            tags (list[capo_compute_optimizer_automation.types.tag.Tag]): <p> The tags to add to the resource. </p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Must be 1-64 characters long and contain only alphanumeric characters, underscores, and hyphens.</p>

        Raises:
            capo_compute_optimizer_automation.errors.access_denied_exception.AccessDeniedException: <p> You do not have sufficient permissions to perform this action. </p>
            capo_compute_optimizer_automation.errors.forbidden_exception.ForbiddenException: <p> You are not authorized to perform this action. </p>
            capo_compute_optimizer_automation.errors.idempotency_token_in_use_exception.IdempotencyTokenInUseException: <p> The specified client token is already in use. </p>
            capo_compute_optimizer_automation.errors.idempotent_parameter_mismatch_exception.IdempotentParameterMismatchException: <p>Exception thrown when the same client token is used with different parameters, indicating a mismatch in idempotent request parameters.</p>
            capo_compute_optimizer_automation.errors.internal_server_exception.InternalServerException: <p> An internal error occurred while processing the request. </p>
            capo_compute_optimizer_automation.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p> One or more parameter values are not valid. </p>
            capo_compute_optimizer_automation.errors.opt_in_required_exception.OptInRequiredException: <p> The account must be opted in to Compute Optimizer Automation before performing this action. </p>
            capo_compute_optimizer_automation.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified resource was not found. </p>
            capo_compute_optimizer_automation.errors.service_unavailable_exception.ServiceUnavailableException: <p> The service is temporarily unavailable. </p>
            capo_compute_optimizer_automation.errors.throttling_exception.ThrottlingException: <p> The request was denied due to request throttling. </p>
            capo_compute_optimizer_automation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_compute_optimizer_automation.types.tag_resource_request.TagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_compute_optimizer_automation.types.tag_resource_response.TagResourceResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.tag_resource

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.tag_resource.async_tag_resource(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.tag_resource

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.tag_resource.async_tag_resource(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_compute_optimizer_automation.types.tag_resource_request.TagResourceRequest = {
            "resource_arn": resource_arn,
            "rule_revision": rule_revision,
            "tags": tags,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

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
        resource_arn: "capo_compute_optimizer_automation.types.rule_arn.RuleArn",
        rule_revision: int,
        tag_keys: "capo_compute_optimizer_automation.types.tag_key_list.TagKeyList",
        config_overrides: Optional[AsyncComputeOptimizerAutomationClientConfig] = None,
        client_token: Optional[
            "capo_compute_optimizer_automation.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_compute_optimizer_automation.types.untag_resource_response.UntagResourceResponse":
        """<p> Removes tags from the specified resource. </p>

        Args:
            resource_arn (str): <p> The ARN of the resource to untag. </p>
            rule_revision (int): <p>The revision number of the automation rule to untag. This ensures you're untagging the correct version of the rule.</p>
            tag_keys (list[str]): <p> The keys of the tags to remove from the resource. </p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Must be 1-64 characters long and contain only alphanumeric characters, underscores, and hyphens.</p>

        Raises:
            capo_compute_optimizer_automation.errors.access_denied_exception.AccessDeniedException: <p> You do not have sufficient permissions to perform this action. </p>
            capo_compute_optimizer_automation.errors.forbidden_exception.ForbiddenException: <p> You are not authorized to perform this action. </p>
            capo_compute_optimizer_automation.errors.idempotency_token_in_use_exception.IdempotencyTokenInUseException: <p> The specified client token is already in use. </p>
            capo_compute_optimizer_automation.errors.idempotent_parameter_mismatch_exception.IdempotentParameterMismatchException: <p>Exception thrown when the same client token is used with different parameters, indicating a mismatch in idempotent request parameters.</p>
            capo_compute_optimizer_automation.errors.internal_server_exception.InternalServerException: <p> An internal error occurred while processing the request. </p>
            capo_compute_optimizer_automation.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p> One or more parameter values are not valid. </p>
            capo_compute_optimizer_automation.errors.opt_in_required_exception.OptInRequiredException: <p> The account must be opted in to Compute Optimizer Automation before performing this action. </p>
            capo_compute_optimizer_automation.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified resource was not found. </p>
            capo_compute_optimizer_automation.errors.service_unavailable_exception.ServiceUnavailableException: <p> The service is temporarily unavailable. </p>
            capo_compute_optimizer_automation.errors.throttling_exception.ThrottlingException: <p> The request was denied due to request throttling. </p>
            capo_compute_optimizer_automation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_compute_optimizer_automation.types.untag_resource_request.UntagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_compute_optimizer_automation.types.untag_resource_response.UntagResourceResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.untag_resource

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.untag_resource.async_untag_resource(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.untag_resource

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.untag_resource.async_untag_resource(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_compute_optimizer_automation.types.untag_resource_request.UntagResourceRequest = {
            "resource_arn": resource_arn,
            "rule_revision": rule_revision,
            "tag_keys": tag_keys,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_automation_rule(
        self,
        *,
        rule_arn: "capo_compute_optimizer_automation.types.rule_arn.RuleArn",
        rule_revision: int,
        config_overrides: Optional[AsyncComputeOptimizerAutomationClientConfig] = None,
        name: Optional[
            "capo_compute_optimizer_automation.types.rule_name.RuleName"
        ] = None,
        description: Optional[
            "capo_compute_optimizer_automation.types.rule_description.RuleDescription"
        ] = None,
        rule_type: Optional[
            "capo_compute_optimizer_automation.types.rule_type.RuleType"
        ] = None,
        organization_configuration: Optional[
            "capo_compute_optimizer_automation.types.organization_configuration.OrganizationConfiguration"
        ] = None,
        priority: Optional[str] = None,
        recommended_action_types: Optional[
            "capo_compute_optimizer_automation.types.recommended_action_type_list.RecommendedActionTypeList"
        ] = None,
        criteria: Optional[
            "capo_compute_optimizer_automation.types.criteria.Criteria"
        ] = None,
        schedule: Optional[
            "capo_compute_optimizer_automation.types.schedule.Schedule"
        ] = None,
        status: Optional[
            "capo_compute_optimizer_automation.types.rule_status.RuleStatus"
        ] = None,
        client_token: Optional[
            "capo_compute_optimizer_automation.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_compute_optimizer_automation.types.update_automation_rule_response.UpdateAutomationRuleResponse":
        """<p> Updates an existing automation rule. </p>

        Args:
            rule_arn (str): <p> The ARN of the rule to update. </p>
            rule_revision (int): <p> The revision number of the rule to update. </p>
            name (str, optional): <p>The updated name of the automation rule. Must be 1-128 characters long and contain only alphanumeric characters, underscores, and hyphens.</p>
            description (str, optional): <p>The updated description of the automation rule. Can be up to 1024 characters long and contain alphanumeric characters, underscores, hyphens, spaces, and certain special characters.</p>
            rule_type (capo_compute_optimizer_automation.types.rule_type.RuleType, optional): <p>The updated type of automation rule. Can be either OrganizationRule for organization-wide rules or AccountRule for account-specific rules.</p>
            organization_configuration (capo_compute_optimizer_automation.types.organization_configuration.OrganizationConfiguration, optional): <p>Updated configuration settings for organization-wide rules, including rule application order and target account IDs.</p>
            priority (str, optional): <p>The updated priority level of the automation rule, used to determine execution order when multiple rules apply to the same resource.</p>
            recommended_action_types (list[capo_compute_optimizer_automation.types.recommended_action_type.RecommendedActionType], optional): <p>Updated list of recommended action types that this rule can execute, such as SnapshotAndDeleteUnattachedEbsVolume or UpgradeEbsVolumeType.</p>
            schedule (capo_compute_optimizer_automation.types.schedule.Schedule, optional): <p>The updated schedule configuration for when the automation rule should execute, including cron expression, timezone, and execution window.</p>
            status (capo_compute_optimizer_automation.types.rule_status.RuleStatus, optional): <p>The updated status of the automation rule. Can be Active or Inactive.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Must be 1-64 characters long and contain only alphanumeric characters, underscores, and hyphens.</p>

        Raises:
            capo_compute_optimizer_automation.errors.access_denied_exception.AccessDeniedException: <p> You do not have sufficient permissions to perform this action. </p>
            capo_compute_optimizer_automation.errors.forbidden_exception.ForbiddenException: <p> You are not authorized to perform this action. </p>
            capo_compute_optimizer_automation.errors.idempotency_token_in_use_exception.IdempotencyTokenInUseException: <p> The specified client token is already in use. </p>
            capo_compute_optimizer_automation.errors.idempotent_parameter_mismatch_exception.IdempotentParameterMismatchException: <p>Exception thrown when the same client token is used with different parameters, indicating a mismatch in idempotent request parameters.</p>
            capo_compute_optimizer_automation.errors.internal_server_exception.InternalServerException: <p> An internal error occurred while processing the request. </p>
            capo_compute_optimizer_automation.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p> One or more parameter values are not valid. </p>
            capo_compute_optimizer_automation.errors.opt_in_required_exception.OptInRequiredException: <p> The account must be opted in to Compute Optimizer Automation before performing this action. </p>
            capo_compute_optimizer_automation.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified resource was not found. </p>
            capo_compute_optimizer_automation.errors.service_unavailable_exception.ServiceUnavailableException: <p> The service is temporarily unavailable. </p>
            capo_compute_optimizer_automation.errors.throttling_exception.ThrottlingException: <p> The request was denied due to request throttling. </p>
            capo_compute_optimizer_automation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_compute_optimizer_automation.types.update_automation_rule_request.UpdateAutomationRuleRequest]",
        ) -> AsyncOperationResponse[
            "capo_compute_optimizer_automation.types.update_automation_rule_response.UpdateAutomationRuleResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.update_automation_rule

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.update_automation_rule.async_update_automation_rule(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.update_automation_rule

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.update_automation_rule.async_update_automation_rule(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateAutomationRule")
        )
        input_: capo_compute_optimizer_automation.types.update_automation_rule_request.UpdateAutomationRuleRequest = {
            "rule_arn": rule_arn,
            "rule_revision": rule_revision,
        }
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description
        if rule_type is not None:
            input_["rule_type"] = rule_type
        if organization_configuration is not None:
            input_["organization_configuration"] = organization_configuration
        if priority is not None:
            input_["priority"] = priority
        if recommended_action_types is not None:
            input_["recommended_action_types"] = recommended_action_types
        if criteria is not None:
            input_["criteria"] = criteria
        if schedule is not None:
            input_["schedule"] = schedule
        if status is not None:
            input_["status"] = status
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_enrollment_configuration(
        self,
        *,
        status: "capo_compute_optimizer_automation.types.enrollment_status.EnrollmentStatus",
        config_overrides: Optional[AsyncComputeOptimizerAutomationClientConfig] = None,
        client_token: Optional[
            "capo_compute_optimizer_automation.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_compute_optimizer_automation.types.update_enrollment_configuration_response.UpdateEnrollmentConfigurationResponse":
        """<p>Updates your account’s Compute Optimizer Automation enrollment configuration. </p>

        Args:
            status (capo_compute_optimizer_automation.types.enrollment_status.EnrollmentStatus): <p>The desired enrollment status. </p> <ul> <li> <p>Active - Enables the Automation feature for your account.</p> </li> <li> <p>Inactive - Disables the Automation feature for your account and stops all of your automation rules. If you opt in again later, all rules will be inactive, and you must enable the rules you want to run. You must wait at least 24 hours after opting out to opt in again.</p> </li> </ul> <note> <p>The <code>Pending</code> and <code>Failed</code> options can't be used to update the enrollment status of an account. They are returned in the response of a request to update the enrollment status of an account.</p> <p>If you are a member account, you can't disable Automation while an organization enrollment configuration applies. If no organization enrollment configuration applies, you also can't disable Automation while your organization rule mode is <code>AnyAllowed</code>. Ask your administrator to delete the organization enrollment configuration or disassociate your account, as applicable.</p> </note>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Must be 1-64 characters long and contain only alphanumeric characters, underscores, and hyphens.</p>

        Raises:
            capo_compute_optimizer_automation.errors.access_denied_exception.AccessDeniedException: <p> You do not have sufficient permissions to perform this action. </p>
            capo_compute_optimizer_automation.errors.forbidden_exception.ForbiddenException: <p> You are not authorized to perform this action. </p>
            capo_compute_optimizer_automation.errors.idempotency_token_in_use_exception.IdempotencyTokenInUseException: <p> The specified client token is already in use. </p>
            capo_compute_optimizer_automation.errors.idempotent_parameter_mismatch_exception.IdempotentParameterMismatchException: <p>Exception thrown when the same client token is used with different parameters, indicating a mismatch in idempotent request parameters.</p>
            capo_compute_optimizer_automation.errors.internal_server_exception.InternalServerException: <p> An internal error occurred while processing the request. </p>
            capo_compute_optimizer_automation.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p> One or more parameter values are not valid. </p>
            capo_compute_optimizer_automation.errors.not_management_account_exception.NotManagementAccountException: <p> The operation can only be performed by an organization's management account or a delegated administrator. </p>
            capo_compute_optimizer_automation.errors.opt_in_required_exception.OptInRequiredException: <p> The account must be opted in to Compute Optimizer Automation before performing this action. </p>
            capo_compute_optimizer_automation.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified resource was not found. </p>
            capo_compute_optimizer_automation.errors.service_unavailable_exception.ServiceUnavailableException: <p> The service is temporarily unavailable. </p>
            capo_compute_optimizer_automation.errors.throttling_exception.ThrottlingException: <p> The request was denied due to request throttling. </p>
            capo_compute_optimizer_automation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_compute_optimizer_automation.types.update_enrollment_configuration_request.UpdateEnrollmentConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_compute_optimizer_automation.types.update_enrollment_configuration_response.UpdateEnrollmentConfigurationResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.update_enrollment_configuration

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.aws_json1_0.update_enrollment_configuration.async_update_enrollment_configuration(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.update_enrollment_configuration

                (
                    output,
                    http_response,
                ) = await capo_compute_optimizer_automation._operations.compute_optimizer_automation_service.rpcv2_cbor.update_enrollment_configuration.async_update_enrollment_configuration(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateEnrollmentConfiguration")
        )
        input_: capo_compute_optimizer_automation.types.update_enrollment_configuration_request.UpdateEnrollmentConfigurationRequest = {
            "status": status
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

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
