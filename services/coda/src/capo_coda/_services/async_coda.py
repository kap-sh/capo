"""Generated from Smithy shape ``com.amazonaws.coda#CODA_20261007``."""

import uuid
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_coda._auth._signers
import capo_coda._auth._sigv4
from capo_coda._auth._identity import Credentials
from capo_coda._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_coda._auth._zapros_handler import AuthMiddleware
from capo_coda._pagination import resolve_path as _resolve_path
from capo_coda._services._aws_config import aaws_config
from capo_coda._services._pipeline import (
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
    import capo_coda.types.accept_delegation_input
    import capo_coda.types.accept_delegation_output
    import capo_coda.types.accept_delegation_renewal_input
    import capo_coda.types.accept_delegation_renewal_output
    import capo_coda.types.access_group_arn
    import capo_coda.types.access_group_name
    import capo_coda.types.access_group_summary
    import capo_coda.types.arn
    import capo_coda.types.associate_capability_grant_input
    import capo_coda.types.associate_capability_grant_output
    import capo_coda.types.cancel_delegation_input
    import capo_coda.types.cancel_delegation_output
    import capo_coda.types.capability_arn
    import capo_coda.types.capability_arn_list
    import capo_coda.types.capability_grant_arn
    import capo_coda.types.capability_grant_summary
    import capo_coda.types.capability_name
    import capo_coda.types.capability_parameter_definition_list
    import capo_coda.types.capability_summary
    import capo_coda.types.capability_type
    import capo_coda.types.capability_type_filter_list
    import capo_coda.types.client_token
    import capo_coda.types.create_access_group_input
    import capo_coda.types.create_access_group_output
    import capo_coda.types.create_capability_input
    import capo_coda.types.create_capability_output
    import capo_coda.types.create_delegation_input
    import capo_coda.types.create_delegation_output
    import capo_coda.types.create_delegation_renewal_input
    import capo_coda.types.create_delegation_renewal_output
    import capo_coda.types.create_package_input
    import capo_coda.types.create_package_output
    import capo_coda.types.delegation_acknowledgment_list
    import capo_coda.types.delegation_arn
    import capo_coda.types.delegation_capability_parameter_list
    import capo_coda.types.delegation_direction
    import capo_coda.types.delegation_status_filter_list
    import capo_coda.types.delegation_summary
    import capo_coda.types.delegation_target
    import capo_coda.types.delete_access_group_input
    import capo_coda.types.delete_access_group_output
    import capo_coda.types.delete_capability_input
    import capo_coda.types.delete_capability_output
    import capo_coda.types.delete_package_input
    import capo_coda.types.delete_package_output
    import capo_coda.types.description
    import capo_coda.types.disassociate_capability_grant_input
    import capo_coda.types.disassociate_capability_grant_output
    import capo_coda.types.display_name
    import capo_coda.types.get_access_group_input
    import capo_coda.types.get_access_group_output
    import capo_coda.types.get_access_group_policy_input
    import capo_coda.types.get_access_group_policy_output
    import capo_coda.types.get_capability_grant_input
    import capo_coda.types.get_capability_grant_output
    import capo_coda.types.get_capability_input
    import capo_coda.types.get_capability_output
    import capo_coda.types.get_delegation_input
    import capo_coda.types.get_delegation_output
    import capo_coda.types.get_linked_account_input
    import capo_coda.types.get_linked_account_output
    import capo_coda.types.get_package_input
    import capo_coda.types.get_package_output
    import capo_coda.types.get_settings_input
    import capo_coda.types.get_settings_output
    import capo_coda.types.grant_status_filter_list
    import capo_coda.types.grant_type_filter_list
    import capo_coda.types.linked_account_arn
    import capo_coda.types.linked_account_summary
    import capo_coda.types.list_access_groups_input
    import capo_coda.types.list_access_groups_output
    import capo_coda.types.list_capabilities_input
    import capo_coda.types.list_capabilities_output
    import capo_coda.types.list_capability_grants_input
    import capo_coda.types.list_capability_grants_output
    import capo_coda.types.list_delegations_input
    import capo_coda.types.list_delegations_output
    import capo_coda.types.list_linked_accounts_input
    import capo_coda.types.list_linked_accounts_output
    import capo_coda.types.list_packages_input
    import capo_coda.types.list_packages_output
    import capo_coda.types.list_tags_for_resource_input
    import capo_coda.types.list_tags_for_resource_output
    import capo_coda.types.managed_policy_arn_list
    import capo_coda.types.next_token
    import capo_coda.types.owner_type
    import capo_coda.types.package_arn
    import capo_coda.types.package_name
    import capo_coda.types.package_summary
    import capo_coda.types.policy_document
    import capo_coda.types.put_access_group_policy_input
    import capo_coda.types.put_access_group_policy_output
    import capo_coda.types.reject_delegation_input
    import capo_coda.types.reject_delegation_output
    import capo_coda.types.reject_delegation_renewal_input
    import capo_coda.types.reject_delegation_renewal_output
    import capo_coda.types.renewal_status_filter_list
    import capo_coda.types.revoke_delegation_input
    import capo_coda.types.revoke_delegation_output
    import capo_coda.types.role_name
    import capo_coda.types.role_tag_map
    import capo_coda.types.session_context_mapping
    import capo_coda.types.string_filter_list
    import capo_coda.types.tag_key_list
    import capo_coda.types.tag_map
    import capo_coda.types.tag_resource_input
    import capo_coda.types.tag_resource_output
    import capo_coda.types.target_name
    import capo_coda.types.timestamp
    import capo_coda.types.untag_resource_input
    import capo_coda.types.untag_resource_output
    import capo_coda.types.update_access_group_input
    import capo_coda.types.update_access_group_output
    import capo_coda.types.update_linked_account_input
    import capo_coda.types.update_linked_account_output
    import capo_coda.types.update_settings_input
    import capo_coda.types.update_settings_output


class AsyncCODAClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    use_fips: bool | None
    endpoint: str | None
    region: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncCODAClient:
    """A client for the ``CODA`` service.

    Args:
        http_handler: HTTP handler for sending requests. If not provided, creates a default handler.
        operation_interceptors: Interceptors that wrap every operation call. If not provided, defaults to an empty list.
        retry_max_attempts: Maximum number of times to retry a failed operation. Defaults to 3.
        retry_mode: ``"standard"`` (the default) or ``"adaptive"``, which also slows the whole client down when the service throttles it.
        use_fips: The value of the ``AWS::UseFIPS`` endpoint parameter.
        endpoint: The value of the ``SDK::Endpoint`` endpoint parameter.
        region: The value of the ``AWS::Region`` endpoint parameter.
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
        use_fips: bool | None = None,
        endpoint: str | None = None,
        region: str | None = None,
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
        self._config = AsyncCODAClientConfig(
            {
                "operation_interceptors": operation_interceptors or [],
                "retry_max_attempts": retry_max_attempts,
                "retry_mode": retry_mode,
                "use_fips": use_fips,
                "endpoint": endpoint,
                "region": region,
                "credentials_provider": resolved_credentials_provider,
                "anonymous": anonymous,
            }
        )

    def _operation_options(
        self,
        config_overrides: Optional[AsyncCODAClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncCODAClientConfig = config_overrides or {}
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
            use_fips=overrides.get("use_fips", self._config.get("use_fips")),
            endpoint=overrides.get("endpoint", self._config.get("endpoint")),
            region=overrides.get("region", self._config.get("region")),
            credentials_provider=overrides.get(
                "credentials_provider", self._config.get("credentials_provider")
            ),
            anonymous=overrides.get("anonymous", self._config.get("anonymous")),
        )
        return interceptors_, options_

    async def accept_delegation(
        self,
        *,
        delegation_arn: "capo_coda.types.delegation_arn.DelegationArn",
        acknowledgments: "capo_coda.types.delegation_acknowledgment_list.DelegationAcknowledgmentList",
        config_overrides: Optional[AsyncCODAClientConfig] = None,
        client_token: Optional["capo_coda.types.client_token.ClientToken"] = None,
        capability_parameters: Optional[
            "capo_coda.types.delegation_capability_parameter_list.DelegationCapabilityParameterList"
        ] = None,
    ) -> "capo_coda.types.accept_delegation_output.AcceptDelegationOutput":
        """<p>Accepts a delegation that was offered to your account or organization. Only the customer that the delegation targets can call this operation, and only while the delegation is <code>REQUESTED</code>. If the delegation is already <code>ACCEPTED</code>, the operation returns it unchanged. For any other status, the operation fails with <code>ConflictException</code>.</p> <p>You must have permission to create and view CloudFormation stacks and stack sets and to create the IAM CODA service-linked role in the target account. For an organization or OU target, you must call from the organization's management account and have permission to view the organization, list the accounts in each OU, and activate trusted access for CloudFormation StackSets, which this operation activates if it is not active. If provisioning cannot start, the operation fails with <code>ValidationException</code> or <code>ConflictException</code>. If acceptance would exceed the service provider's quota for active delegations, the operation fails with <code>ServiceQuotaExceededException</code>. In all cases, the delegation remains <code>REQUESTED</code>.</p> <p>After acceptance, IAM CODA creates a capability grant for each capability in the delegated package in each account that the delegation covers, and associates the grants with the delegation's default access group.</p>

        Args:
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>
            delegation_arn (str): <p>The ARN of the delegation to accept.</p>
            acknowledgments (list[capo_coda.types.delegation_acknowledgment.DelegationAcknowledgment]): <p>The acknowledgments that you make when accepting the delegation. The list must contain <code>POLICY_AND_SCOPE_REVIEWED</code>; otherwise, the request fails. By providing this value, you confirm that you have reviewed the delegation and the underlying policies, and that you understand the scope of access being granted. You understand that you are responsible for all actions taken by the delegated party using credentials issued under this delegation.</p>
            capability_parameters (list[capo_coda.types.delegation_capability_parameter.DelegationCapabilityParameter], optional): <p>Per-capability inputs, keyed by capability ARN. You can set only <code>RoleName</code>, which replaces the role name set on CreateDelegation. <code>RoleName</code> is required for a capability that provisions an IAM role and has no role name set, and is not allowed for a capability that provisions no IAM role. If an entry sets <code>Parameters</code> or sets neither member, the request fails.</p>

        Raises:
            capo_coda.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action.</p>
            capo_coda.errors.conflict_exception.ConflictException: <p>The request was rejected because it conflicts with the current state of the resource.</p>
            capo_coda.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected server-side error.</p>
            capo_coda.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request was rejected because it referenced a resource that does not exist.</p>
            capo_coda.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request was rejected because it would exceed a service quota.</p>
            capo_coda.errors.throttling_exception.ThrottlingException: <p>The request was rejected because of throttling.</p>
            capo_coda.errors.validation_exception.ValidationException: <p>The request was rejected because the input is not valid.</p>
            capo_coda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_coda.types.accept_delegation_input.AcceptDelegationInput]",
        ) -> AsyncOperationResponse[
            "capo_coda.types.accept_delegation_output.AcceptDelegationOutput"
        ]:
            import capo_coda._operations.coda_20261007.accept_delegation

            (
                output,
                http_response,
            ) = await capo_coda._operations.coda_20261007.accept_delegation.async_accept_delegation(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_coda.types.accept_delegation_input.AcceptDelegationInput",
        ) -> dict[str, Any]:
            import capo_coda.types.accept_delegation_input

            return capo_coda.types.accept_delegation_input._redact_sensitive(input_)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("AcceptDelegation", redact_input=_redact_input),
        )
        input_: capo_coda.types.accept_delegation_input.AcceptDelegationInput = {
            "delegation_arn": delegation_arn,
            "acknowledgments": acknowledgments,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if capability_parameters is not None:
            input_["capability_parameters"] = capability_parameters

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def accept_delegation_renewal(
        self,
        *,
        delegation_arn: "capo_coda.types.delegation_arn.DelegationArn",
        config_overrides: Optional[AsyncCODAClientConfig] = None,
        client_token: Optional["capo_coda.types.client_token.ClientToken"] = None,
    ) -> (
        "capo_coda.types.accept_delegation_renewal_output.AcceptDelegationRenewalOutput"
    ):
        """<p>Accepts a pending renewal and changes the delegation's expiration to its <code>ProposedExpiresAt</code> value. Only the customer that the delegation targets can call this operation, and only while the delegation is <code>ACCEPTED</code>, has not expired, and has a pending renewal. Otherwise, the operation fails with <code>ConflictException</code>.</p>

        Args:
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>
            delegation_arn (str): <p>The ARN of the delegation whose pending renewal to accept.</p>

        Raises:
            capo_coda.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action.</p>
            capo_coda.errors.conflict_exception.ConflictException: <p>The request was rejected because it conflicts with the current state of the resource.</p>
            capo_coda.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected server-side error.</p>
            capo_coda.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request was rejected because it referenced a resource that does not exist.</p>
            capo_coda.errors.throttling_exception.ThrottlingException: <p>The request was rejected because of throttling.</p>
            capo_coda.errors.validation_exception.ValidationException: <p>The request was rejected because the input is not valid.</p>
            capo_coda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_coda.types.accept_delegation_renewal_input.AcceptDelegationRenewalInput]",
        ) -> AsyncOperationResponse[
            "capo_coda.types.accept_delegation_renewal_output.AcceptDelegationRenewalOutput"
        ]:
            import capo_coda._operations.coda_20261007.accept_delegation_renewal

            (
                output,
                http_response,
            ) = await capo_coda._operations.coda_20261007.accept_delegation_renewal.async_accept_delegation_renewal(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AcceptDelegationRenewal")
        )
        input_: capo_coda.types.accept_delegation_renewal_input.AcceptDelegationRenewalInput = {
            "delegation_arn": delegation_arn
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

    async def associate_capability_grant(
        self,
        *,
        access_group_arn: "capo_coda.types.access_group_arn.AccessGroupArn",
        capability_grant_arn: "capo_coda.types.capability_grant_arn.CapabilityGrantArn",
        config_overrides: Optional[AsyncCODAClientConfig] = None,
        client_token: Optional["capo_coda.types.client_token.ClientToken"] = None,
    ) -> "capo_coda.types.associate_capability_grant_output.AssociateCapabilityGrantOutput":
        """<p>Associates a capability grant with an access group. The capability grant must be <code>ACTIVE</code>.</p>

        Args:
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>
            access_group_arn (str): <p>The ARN of the access group to associate the capability grant with.</p>
            capability_grant_arn (str): <p>The ARN of the capability grant to associate.</p>

        Raises:
            capo_coda.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action.</p>
            capo_coda.errors.conflict_exception.ConflictException: <p>The request was rejected because it conflicts with the current state of the resource.</p>
            capo_coda.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected server-side error.</p>
            capo_coda.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request was rejected because it referenced a resource that does not exist.</p>
            capo_coda.errors.throttling_exception.ThrottlingException: <p>The request was rejected because of throttling.</p>
            capo_coda.errors.validation_exception.ValidationException: <p>The request was rejected because the input is not valid.</p>
            capo_coda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_coda.types.associate_capability_grant_input.AssociateCapabilityGrantInput]",
        ) -> AsyncOperationResponse[
            "capo_coda.types.associate_capability_grant_output.AssociateCapabilityGrantOutput"
        ]:
            import capo_coda._operations.coda_20261007.associate_capability_grant

            (
                output,
                http_response,
            ) = await capo_coda._operations.coda_20261007.associate_capability_grant.async_associate_capability_grant(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateCapabilityGrant")
        )
        input_: capo_coda.types.associate_capability_grant_input.AssociateCapabilityGrantInput = {
            "access_group_arn": access_group_arn,
            "capability_grant_arn": capability_grant_arn,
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

    async def cancel_delegation(
        self,
        *,
        delegation_arn: "capo_coda.types.delegation_arn.DelegationArn",
        config_overrides: Optional[AsyncCODAClientConfig] = None,
        client_token: Optional["capo_coda.types.client_token.ClientToken"] = None,
    ) -> "capo_coda.types.cancel_delegation_output.CancelDelegationOutput":
        """<p>Cancels a delegation that you offered. Only the service provider that created the delegation can call this operation, and only while the delegation is <code>REQUESTED</code>. If the delegation is already <code>CANCELLED</code>, the operation returns it unchanged. For any other status, the operation fails with <code>ConflictException</code>.</p>

        Args:
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>
            delegation_arn (str): <p>The ARN of the delegation to cancel.</p>

        Raises:
            capo_coda.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action.</p>
            capo_coda.errors.conflict_exception.ConflictException: <p>The request was rejected because it conflicts with the current state of the resource.</p>
            capo_coda.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected server-side error.</p>
            capo_coda.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request was rejected because it referenced a resource that does not exist.</p>
            capo_coda.errors.throttling_exception.ThrottlingException: <p>The request was rejected because of throttling.</p>
            capo_coda.errors.validation_exception.ValidationException: <p>The request was rejected because the input is not valid.</p>
            capo_coda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_coda.types.cancel_delegation_input.CancelDelegationInput]",
        ) -> AsyncOperationResponse[
            "capo_coda.types.cancel_delegation_output.CancelDelegationOutput"
        ]:
            import capo_coda._operations.coda_20261007.cancel_delegation

            (
                output,
                http_response,
            ) = await capo_coda._operations.coda_20261007.cancel_delegation.async_cancel_delegation(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_coda.types.cancel_delegation_output.CancelDelegationOutput",
        ) -> dict[str, Any]:
            import capo_coda.types.cancel_delegation_output

            return capo_coda.types.cancel_delegation_output._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CancelDelegation", redact_output=_redact_output),
        )
        input_: capo_coda.types.cancel_delegation_input.CancelDelegationInput = {
            "delegation_arn": delegation_arn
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

    async def create_access_group(
        self,
        *,
        name: "capo_coda.types.access_group_name.AccessGroupName",
        config_overrides: Optional[AsyncCODAClientConfig] = None,
        client_token: Optional["capo_coda.types.client_token.ClientToken"] = None,
        description: Optional["capo_coda.types.description.Description"] = None,
        tags: Optional["capo_coda.types.tag_map.TagMap"] = None,
    ) -> "capo_coda.types.create_access_group_output.CreateAccessGroupOutput":
        """<p>Creates an access group. The default resource policy of the access group allows principals in your account to call the IssueGrantContext operation of IAM CODA Access if their identity-based policies also allow it.</p>

        Args:
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>
            name (str): <p>The name of the access group. Names do not have to be unique.</p>
            description (str, optional): <p>A description of the access group.</p>
            tags (dict[str, str], optional): <p>The tags to attach to the access group.</p>

        Raises:
            capo_coda.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action.</p>
            capo_coda.errors.conflict_exception.ConflictException: <p>The request was rejected because it conflicts with the current state of the resource.</p>
            capo_coda.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected server-side error.</p>
            capo_coda.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request was rejected because it would exceed a service quota.</p>
            capo_coda.errors.throttling_exception.ThrottlingException: <p>The request was rejected because of throttling.</p>
            capo_coda.errors.validation_exception.ValidationException: <p>The request was rejected because the input is not valid.</p>
            capo_coda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_coda.types.create_access_group_input.CreateAccessGroupInput]",
        ) -> AsyncOperationResponse[
            "capo_coda.types.create_access_group_output.CreateAccessGroupOutput"
        ]:
            import capo_coda._operations.coda_20261007.create_access_group

            (
                output,
                http_response,
            ) = await capo_coda._operations.coda_20261007.create_access_group.async_create_access_group(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateAccessGroup")
        )
        input_: capo_coda.types.create_access_group_input.CreateAccessGroupInput = {
            "name": name
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if description is not None:
            input_["description"] = description
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_capability(
        self,
        *,
        name: "capo_coda.types.capability_name.CapabilityName",
        type: "capo_coda.types.capability_type.CapabilityType",
        config_overrides: Optional[AsyncCODAClientConfig] = None,
        client_token: Optional["capo_coda.types.client_token.ClientToken"] = None,
        description: Optional["capo_coda.types.description.Description"] = None,
        default_role_name: Optional["capo_coda.types.role_name.RoleName"] = None,
        managed_policy_arns: Optional[
            "capo_coda.types.managed_policy_arn_list.ManagedPolicyArnList"
        ] = None,
        policy_document: Optional[
            "capo_coda.types.policy_document.PolicyDocument"
        ] = None,
        parameter_definitions: Optional[
            "capo_coda.types.capability_parameter_definition_list.CapabilityParameterDefinitionList"
        ] = None,
        tags: Optional["capo_coda.types.tag_map.TagMap"] = None,
    ) -> "capo_coda.types.create_capability_output.CreateCapabilityOutput":
        """<p>Creates a capability: a permission template that you can bundle in a package and delegate. If the request would exceed your quota for capabilities, the operation fails with <code>ServiceQuotaExceededException</code>.</p>

        Args:
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>
            name (str): <p>The name of the capability. Names do not have to be unique.</p>
            type (capo_coda.types.capability_type.CapabilityType): <p>The type of the capability. A <code>DELEGATION_AND_ACCESS</code> capability must specify <code>ManagedPolicyArns</code>, <code>PolicyDocument</code>, or both. A <code>DELEGATION_ONLY</code> capability cannot specify <code>DefaultRoleName</code>, <code>ManagedPolicyArns</code>, or <code>PolicyDocument</code>.</p>
            description (str, optional): <p>A description of the capability. In a delegation that includes the capability, it is returned only to the service provider that created the delegation.</p>
            default_role_name (str, optional): <p>The default name for the IAM role provisioned in linked accounts.</p>
            managed_policy_arns (list[str], optional): <p>The ARNs of the Amazon Web Services managed policies to attach to the role. Each ARN must identify an existing Amazon Web Services managed policy.</p>
            policy_document (str, optional): <p>The inline IAM policy template of the capability. String values can use <code>{{AccountId}}</code>, which resolves to the account that each role is created in, and <code>{{params.&lt;name&gt;}}</code>, where <code>&lt;name&gt;</code> is a parameter declared in <code>ParameterDefinitions</code>. If the template contains any other <code>{{...}}</code> text, the request fails. With its variables resolved, the document must be a valid IAM identity-based policy of at most 10,240 characters, not counting white space.</p>
            parameter_definitions (list[capo_coda.types.capability_parameter_definition.CapabilityParameterDefinition], optional): <p>The parameters that the capability accepts.</p>
            tags (dict[str, str], optional): <p>The tags to attach to the capability.</p>

        Raises:
            capo_coda.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action.</p>
            capo_coda.errors.conflict_exception.ConflictException: <p>The request was rejected because it conflicts with the current state of the resource.</p>
            capo_coda.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected server-side error.</p>
            capo_coda.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request was rejected because it would exceed a service quota.</p>
            capo_coda.errors.throttling_exception.ThrottlingException: <p>The request was rejected because of throttling.</p>
            capo_coda.errors.validation_exception.ValidationException: <p>The request was rejected because the input is not valid.</p>
            capo_coda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_coda.types.create_capability_input.CreateCapabilityInput]",
        ) -> AsyncOperationResponse[
            "capo_coda.types.create_capability_output.CreateCapabilityOutput"
        ]:
            import capo_coda._operations.coda_20261007.create_capability

            (
                output,
                http_response,
            ) = await capo_coda._operations.coda_20261007.create_capability.async_create_capability(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateCapability")
        )
        input_: capo_coda.types.create_capability_input.CreateCapabilityInput = {
            "name": name,
            "type": type,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if description is not None:
            input_["description"] = description
        if default_role_name is not None:
            input_["default_role_name"] = default_role_name
        if managed_policy_arns is not None:
            input_["managed_policy_arns"] = managed_policy_arns
        if policy_document is not None:
            input_["policy_document"] = policy_document
        if parameter_definitions is not None:
            input_["parameter_definitions"] = parameter_definitions
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_delegation(
        self,
        *,
        package_arn: "capo_coda.types.package_arn.PackageArn",
        default_access_group_arn: "capo_coda.types.access_group_arn.AccessGroupArn",
        target: "capo_coda.types.delegation_target.DelegationTarget",
        expires_at: "capo_coda.types.timestamp.Timestamp",
        config_overrides: Optional[AsyncCODAClientConfig] = None,
        client_token: Optional["capo_coda.types.client_token.ClientToken"] = None,
        target_name: Optional["capo_coda.types.target_name.TargetName"] = None,
        description: Optional["capo_coda.types.description.Description"] = None,
        capability_parameters: Optional[
            "capo_coda.types.delegation_capability_parameter_list.DelegationCapabilityParameterList"
        ] = None,
        role_tags: Optional["capo_coda.types.role_tag_map.RoleTagMap"] = None,
        tags: Optional["capo_coda.types.tag_map.TagMap"] = None,
    ) -> "capo_coda.types.create_delegation_output.CreateDelegationOutput":
        """<p>Offers a package of capabilities to a customer account, or to an organization or organizational units (OUs) in Organizations. Your account must have an eligible Amazon Web Services Support plan; otherwise, the operation fails with <code>AccessDeniedException</code>. The delegation starts in <code>REQUESTED</code> status. If the customer does not accept or reject it within 7 days, it moves to <code>REQUEST_EXPIRED</code>. If the request would exceed your quota for pending delegations, or for the rate of delegations offered to the same target account, the operation fails with <code>ServiceQuotaExceededException</code>.</p>

        Args:
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>
            package_arn (str): <p>The ARN of the package to delegate. You must own the package.</p>
            default_access_group_arn (str): <p>The ARN of the access group that capability grants are associated with when the delegation is accepted. You must own the access group.</p>
            target (capo_coda.types.delegation_target.DelegationTarget): <p>The customer target: a single account, an entire organization, or specific organizational units (OUs). The target account, or the management account of the target organization, cannot be your account.</p>
            target_name (str, optional): <p>A label that you assign to the delegation's target, such as the customer's name. It cannot be changed after creation.</p>
            expires_at (datetime.datetime): <p>The date and time when the delegation and its grants expire. The value must be at least 8 days after the request and no later than 23:59:59 UTC on the date 3 calendar years after the UTC date of the request (February 28 for a request on February 29). Both bounds are inclusive.</p>
            description (str, optional): <p>A description of the delegation. It is returned only to you, the service provider that created the delegation, and cannot be changed after creation.</p>
            capability_parameters (list[capo_coda.types.delegation_capability_parameter.DelegationCapabilityParameter], optional): <p>Per-capability inputs for the package's capabilities, one entry per capability, keyed by capability ARN. An entry can set parameter values and a <code>RoleName</code> to use for the capability in place of its <code>DefaultRoleName</code>. An entry that sets neither has no effect.</p>
            role_tags (dict[str, str], optional): <p>The tags to apply to the IAM roles provisioned in linked accounts. Tag keys cannot begin with <code>aws:</code> or <code>coda:</code>.</p>
            tags (dict[str, str], optional): <p>The tags to attach to the delegation.</p>

        Raises:
            capo_coda.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action.</p>
            capo_coda.errors.conflict_exception.ConflictException: <p>The request was rejected because it conflicts with the current state of the resource.</p>
            capo_coda.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected server-side error.</p>
            capo_coda.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request was rejected because it referenced a resource that does not exist.</p>
            capo_coda.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request was rejected because it would exceed a service quota.</p>
            capo_coda.errors.throttling_exception.ThrottlingException: <p>The request was rejected because of throttling.</p>
            capo_coda.errors.validation_exception.ValidationException: <p>The request was rejected because the input is not valid.</p>
            capo_coda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_coda.types.create_delegation_input.CreateDelegationInput]",
        ) -> AsyncOperationResponse[
            "capo_coda.types.create_delegation_output.CreateDelegationOutput"
        ]:
            import capo_coda._operations.coda_20261007.create_delegation

            (
                output,
                http_response,
            ) = await capo_coda._operations.coda_20261007.create_delegation.async_create_delegation(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_coda.types.create_delegation_input.CreateDelegationInput",
        ) -> dict[str, Any]:
            import capo_coda.types.create_delegation_input

            return capo_coda.types.create_delegation_input._redact_sensitive(input_)

        def _redact_output(
            output: "capo_coda.types.create_delegation_output.CreateDelegationOutput",
        ) -> dict[str, Any]:
            import capo_coda.types.create_delegation_output

            return capo_coda.types.create_delegation_output._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreateDelegation",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_coda.types.create_delegation_input.CreateDelegationInput = {
            "package_arn": package_arn,
            "default_access_group_arn": default_access_group_arn,
            "target": target,
            "expires_at": expires_at,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if target_name is not None:
            input_["target_name"] = target_name
        if description is not None:
            input_["description"] = description
        if capability_parameters is not None:
            input_["capability_parameters"] = capability_parameters
        if role_tags is not None:
            input_["role_tags"] = role_tags
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_delegation_renewal(
        self,
        *,
        delegation_arn: "capo_coda.types.delegation_arn.DelegationArn",
        proposed_expires_at: "capo_coda.types.timestamp.Timestamp",
        config_overrides: Optional[AsyncCODAClientConfig] = None,
        client_token: Optional["capo_coda.types.client_token.ClientToken"] = None,
    ) -> (
        "capo_coda.types.create_delegation_renewal_output.CreateDelegationRenewalOutput"
    ):
        """<p>Proposes a new expiration date for a delegation. Only the service provider that created the delegation can call this operation, and only while the delegation is <code>ACCEPTED</code>, has not expired, and has no pending renewal. Otherwise, the operation fails with <code>ConflictException</code>. Your account must have an eligible Amazon Web Services Support plan; otherwise, the operation fails with <code>AccessDeniedException</code>.</p> <p>The customer responds with AcceptDelegationRenewal or RejectDelegationRenewal. While the renewal is pending, the delegation's <code>RenewalStatus</code> is <code>PENDING_RENEWAL</code> and its <code>Status</code> does not change. You cannot replace a pending renewal; propose a new one after the customer accepts or rejects it.</p>

        Args:
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>
            delegation_arn (str): <p>The ARN of the delegation to renew.</p>
            proposed_expires_at (datetime.datetime): <p>The proposed expiration date and time. The value must be in the future, after the delegation's current <code>ExpiresAt</code>, and no later than 23:59:59 UTC (inclusive) on the date 3 calendar years after the UTC date of the request (February 28 for a request on February 29).</p>

        Raises:
            capo_coda.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action.</p>
            capo_coda.errors.conflict_exception.ConflictException: <p>The request was rejected because it conflicts with the current state of the resource.</p>
            capo_coda.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected server-side error.</p>
            capo_coda.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request was rejected because it referenced a resource that does not exist.</p>
            capo_coda.errors.throttling_exception.ThrottlingException: <p>The request was rejected because of throttling.</p>
            capo_coda.errors.validation_exception.ValidationException: <p>The request was rejected because the input is not valid.</p>
            capo_coda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_coda.types.create_delegation_renewal_input.CreateDelegationRenewalInput]",
        ) -> AsyncOperationResponse[
            "capo_coda.types.create_delegation_renewal_output.CreateDelegationRenewalOutput"
        ]:
            import capo_coda._operations.coda_20261007.create_delegation_renewal

            (
                output,
                http_response,
            ) = await capo_coda._operations.coda_20261007.create_delegation_renewal.async_create_delegation_renewal(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_coda.types.create_delegation_renewal_output.CreateDelegationRenewalOutput",
        ) -> dict[str, Any]:
            import capo_coda.types.create_delegation_renewal_output

            return capo_coda.types.create_delegation_renewal_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateDelegationRenewal", redact_output=_redact_output),
        )
        input_: capo_coda.types.create_delegation_renewal_input.CreateDelegationRenewalInput = {
            "delegation_arn": delegation_arn,
            "proposed_expires_at": proposed_expires_at,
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

    async def create_package(
        self,
        *,
        name: "capo_coda.types.package_name.PackageName",
        capability_arns: "capo_coda.types.capability_arn_list.CapabilityArnList",
        config_overrides: Optional[AsyncCODAClientConfig] = None,
        client_token: Optional["capo_coda.types.client_token.ClientToken"] = None,
        description: Optional["capo_coda.types.description.Description"] = None,
        tags: Optional["capo_coda.types.tag_map.TagMap"] = None,
    ) -> "capo_coda.types.create_package_output.CreatePackageOutput":
        """<p>Creates a package bundling one or more capabilities.</p>

        Args:
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>
            name (str): <p>The name of the package. Names do not have to be unique.</p>
            capability_arns (list[str]): <p>The ARNs of the capabilities to bundle.</p>
            description (str, optional): <p>A description of the package.</p>
            tags (dict[str, str], optional): <p>The tags to attach to the package.</p>

        Raises:
            capo_coda.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action.</p>
            capo_coda.errors.conflict_exception.ConflictException: <p>The request was rejected because it conflicts with the current state of the resource.</p>
            capo_coda.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected server-side error.</p>
            capo_coda.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request was rejected because it referenced a resource that does not exist.</p>
            capo_coda.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request was rejected because it would exceed a service quota.</p>
            capo_coda.errors.throttling_exception.ThrottlingException: <p>The request was rejected because of throttling.</p>
            capo_coda.errors.validation_exception.ValidationException: <p>The request was rejected because the input is not valid.</p>
            capo_coda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_coda.types.create_package_input.CreatePackageInput]",
        ) -> AsyncOperationResponse[
            "capo_coda.types.create_package_output.CreatePackageOutput"
        ]:
            import capo_coda._operations.coda_20261007.create_package

            (
                output,
                http_response,
            ) = await capo_coda._operations.coda_20261007.create_package.async_create_package(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreatePackage")
        )
        input_: capo_coda.types.create_package_input.CreatePackageInput = {
            "name": name,
            "capability_arns": capability_arns,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if description is not None:
            input_["description"] = description
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_access_group(
        self,
        *,
        access_group_arn: "capo_coda.types.access_group_arn.AccessGroupArn",
        config_overrides: Optional[AsyncCODAClientConfig] = None,
        client_token: Optional["capo_coda.types.client_token.ClientToken"] = None,
    ) -> "capo_coda.types.delete_access_group_output.DeleteAccessGroupOutput":
        """<p>Deletes the specified access group. If capability grants are associated with the access group, or a delegation in <code>REQUESTED</code>, <code>ACCEPTED</code>, or <code>SUSPENDED</code> status references it, the operation fails with <code>ConflictException</code>.</p>

        Args:
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>
            access_group_arn (str): <p>The ARN of the access group to delete.</p>

        Raises:
            capo_coda.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action.</p>
            capo_coda.errors.conflict_exception.ConflictException: <p>The request was rejected because it conflicts with the current state of the resource.</p>
            capo_coda.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected server-side error.</p>
            capo_coda.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request was rejected because it referenced a resource that does not exist.</p>
            capo_coda.errors.throttling_exception.ThrottlingException: <p>The request was rejected because of throttling.</p>
            capo_coda.errors.validation_exception.ValidationException: <p>The request was rejected because the input is not valid.</p>
            capo_coda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_coda.types.delete_access_group_input.DeleteAccessGroupInput]",
        ) -> AsyncOperationResponse[
            "capo_coda.types.delete_access_group_output.DeleteAccessGroupOutput"
        ]:
            import capo_coda._operations.coda_20261007.delete_access_group

            (
                output,
                http_response,
            ) = await capo_coda._operations.coda_20261007.delete_access_group.async_delete_access_group(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteAccessGroup")
        )
        input_: capo_coda.types.delete_access_group_input.DeleteAccessGroupInput = {
            "access_group_arn": access_group_arn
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

    async def delete_capability(
        self,
        *,
        capability_arn: "capo_coda.types.capability_arn.CapabilityArn",
        config_overrides: Optional[AsyncCODAClientConfig] = None,
        client_token: Optional["capo_coda.types.client_token.ClientToken"] = None,
    ) -> "capo_coda.types.delete_capability_output.DeleteCapabilityOutput":
        """<p>Deletes the specified capability. If a package includes the capability, or a delegation in <code>REQUESTED</code>, <code>ACCEPTED</code>, or <code>SUSPENDED</code> status references it, the operation fails with <code>ConflictException</code>. You cannot delete an Amazon Web Services managed capability.</p>

        Args:
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>
            capability_arn (str): <p>The ARN of the capability to delete.</p>

        Raises:
            capo_coda.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action.</p>
            capo_coda.errors.conflict_exception.ConflictException: <p>The request was rejected because it conflicts with the current state of the resource.</p>
            capo_coda.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected server-side error.</p>
            capo_coda.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request was rejected because it referenced a resource that does not exist.</p>
            capo_coda.errors.throttling_exception.ThrottlingException: <p>The request was rejected because of throttling.</p>
            capo_coda.errors.validation_exception.ValidationException: <p>The request was rejected because the input is not valid.</p>
            capo_coda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_coda.types.delete_capability_input.DeleteCapabilityInput]",
        ) -> AsyncOperationResponse[
            "capo_coda.types.delete_capability_output.DeleteCapabilityOutput"
        ]:
            import capo_coda._operations.coda_20261007.delete_capability

            (
                output,
                http_response,
            ) = await capo_coda._operations.coda_20261007.delete_capability.async_delete_capability(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteCapability")
        )
        input_: capo_coda.types.delete_capability_input.DeleteCapabilityInput = {
            "capability_arn": capability_arn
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

    async def delete_package(
        self,
        *,
        package_arn: "capo_coda.types.package_arn.PackageArn",
        config_overrides: Optional[AsyncCODAClientConfig] = None,
        client_token: Optional["capo_coda.types.client_token.ClientToken"] = None,
    ) -> "capo_coda.types.delete_package_output.DeletePackageOutput":
        """<p>Deletes the specified package. If a delegation in <code>REQUESTED</code>, <code>ACCEPTED</code>, or <code>SUSPENDED</code> status references it, the operation fails with <code>ConflictException</code>.</p>

        Args:
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>
            package_arn (str): <p>The ARN of the package to delete.</p>

        Raises:
            capo_coda.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action.</p>
            capo_coda.errors.conflict_exception.ConflictException: <p>The request was rejected because it conflicts with the current state of the resource.</p>
            capo_coda.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected server-side error.</p>
            capo_coda.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request was rejected because it referenced a resource that does not exist.</p>
            capo_coda.errors.throttling_exception.ThrottlingException: <p>The request was rejected because of throttling.</p>
            capo_coda.errors.validation_exception.ValidationException: <p>The request was rejected because the input is not valid.</p>
            capo_coda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_coda.types.delete_package_input.DeletePackageInput]",
        ) -> AsyncOperationResponse[
            "capo_coda.types.delete_package_output.DeletePackageOutput"
        ]:
            import capo_coda._operations.coda_20261007.delete_package

            (
                output,
                http_response,
            ) = await capo_coda._operations.coda_20261007.delete_package.async_delete_package(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeletePackage")
        )
        input_: capo_coda.types.delete_package_input.DeletePackageInput = {
            "package_arn": package_arn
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

    async def disassociate_capability_grant(
        self,
        *,
        access_group_arn: "capo_coda.types.access_group_arn.AccessGroupArn",
        capability_grant_arn: "capo_coda.types.capability_grant_arn.CapabilityGrantArn",
        config_overrides: Optional[AsyncCODAClientConfig] = None,
        client_token: Optional["capo_coda.types.client_token.ClientToken"] = None,
    ) -> "capo_coda.types.disassociate_capability_grant_output.DisassociateCapabilityGrantOutput":
        """<p>Disassociates a capability grant from an access group. If the capability grant is not associated with the access group, the operation fails with <code>ResourceNotFoundException</code>.</p>

        Args:
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>
            access_group_arn (str): <p>The ARN of the access group to disassociate the capability grant from.</p>
            capability_grant_arn (str): <p>The ARN of the capability grant to disassociate.</p>

        Raises:
            capo_coda.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action.</p>
            capo_coda.errors.conflict_exception.ConflictException: <p>The request was rejected because it conflicts with the current state of the resource.</p>
            capo_coda.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected server-side error.</p>
            capo_coda.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request was rejected because it referenced a resource that does not exist.</p>
            capo_coda.errors.throttling_exception.ThrottlingException: <p>The request was rejected because of throttling.</p>
            capo_coda.errors.validation_exception.ValidationException: <p>The request was rejected because the input is not valid.</p>
            capo_coda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_coda.types.disassociate_capability_grant_input.DisassociateCapabilityGrantInput]",
        ) -> AsyncOperationResponse[
            "capo_coda.types.disassociate_capability_grant_output.DisassociateCapabilityGrantOutput"
        ]:
            import capo_coda._operations.coda_20261007.disassociate_capability_grant

            (
                output,
                http_response,
            ) = await capo_coda._operations.coda_20261007.disassociate_capability_grant.async_disassociate_capability_grant(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateCapabilityGrant")
        )
        input_: capo_coda.types.disassociate_capability_grant_input.DisassociateCapabilityGrantInput = {
            "access_group_arn": access_group_arn,
            "capability_grant_arn": capability_grant_arn,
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

    async def get_access_group(
        self,
        *,
        access_group_arn: "capo_coda.types.access_group_arn.AccessGroupArn",
        config_overrides: Optional[AsyncCODAClientConfig] = None,
    ) -> "capo_coda.types.get_access_group_output.GetAccessGroupOutput":
        """<p>Returns the specified access group.</p>

        Args:
            access_group_arn (str): <p>The ARN of the access group to return.</p>

        Raises:
            capo_coda.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action.</p>
            capo_coda.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected server-side error.</p>
            capo_coda.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request was rejected because it referenced a resource that does not exist.</p>
            capo_coda.errors.throttling_exception.ThrottlingException: <p>The request was rejected because of throttling.</p>
            capo_coda.errors.validation_exception.ValidationException: <p>The request was rejected because the input is not valid.</p>
            capo_coda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_coda.types.get_access_group_input.GetAccessGroupInput]",
        ) -> AsyncOperationResponse[
            "capo_coda.types.get_access_group_output.GetAccessGroupOutput"
        ]:
            import capo_coda._operations.coda_20261007.get_access_group

            (
                output,
                http_response,
            ) = await capo_coda._operations.coda_20261007.get_access_group.async_get_access_group(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAccessGroup")
        )
        input_: capo_coda.types.get_access_group_input.GetAccessGroupInput = {
            "access_group_arn": access_group_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_access_group_policy(
        self,
        *,
        access_group_arn: "capo_coda.types.access_group_arn.AccessGroupArn",
        config_overrides: Optional[AsyncCODAClientConfig] = None,
    ) -> "capo_coda.types.get_access_group_policy_output.GetAccessGroupPolicyOutput":
        """<p>Returns the resource policy of the specified access group.</p>

        Args:
            access_group_arn (str): <p>The ARN of the access group whose resource policy to return.</p>

        Raises:
            capo_coda.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action.</p>
            capo_coda.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected server-side error.</p>
            capo_coda.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request was rejected because it referenced a resource that does not exist.</p>
            capo_coda.errors.throttling_exception.ThrottlingException: <p>The request was rejected because of throttling.</p>
            capo_coda.errors.validation_exception.ValidationException: <p>The request was rejected because the input is not valid.</p>
            capo_coda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_coda.types.get_access_group_policy_input.GetAccessGroupPolicyInput]",
        ) -> AsyncOperationResponse[
            "capo_coda.types.get_access_group_policy_output.GetAccessGroupPolicyOutput"
        ]:
            import capo_coda._operations.coda_20261007.get_access_group_policy

            (
                output,
                http_response,
            ) = await capo_coda._operations.coda_20261007.get_access_group_policy.async_get_access_group_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAccessGroupPolicy")
        )
        input_: capo_coda.types.get_access_group_policy_input.GetAccessGroupPolicyInput = {
            "access_group_arn": access_group_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_capability(
        self,
        *,
        capability_arn: "capo_coda.types.capability_arn.CapabilityArn",
        config_overrides: Optional[AsyncCODAClientConfig] = None,
    ) -> "capo_coda.types.get_capability_output.GetCapabilityOutput":
        """<p>Returns the specified capability.</p>

        Args:
            capability_arn (str): <p>The ARN of the capability to return.</p>

        Raises:
            capo_coda.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action.</p>
            capo_coda.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected server-side error.</p>
            capo_coda.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request was rejected because it referenced a resource that does not exist.</p>
            capo_coda.errors.throttling_exception.ThrottlingException: <p>The request was rejected because of throttling.</p>
            capo_coda.errors.validation_exception.ValidationException: <p>The request was rejected because the input is not valid.</p>
            capo_coda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_coda.types.get_capability_input.GetCapabilityInput]",
        ) -> AsyncOperationResponse[
            "capo_coda.types.get_capability_output.GetCapabilityOutput"
        ]:
            import capo_coda._operations.coda_20261007.get_capability

            (
                output,
                http_response,
            ) = await capo_coda._operations.coda_20261007.get_capability.async_get_capability(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetCapability")
        )
        input_: capo_coda.types.get_capability_input.GetCapabilityInput = {
            "capability_arn": capability_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_capability_grant(
        self,
        *,
        capability_grant_arn: "capo_coda.types.capability_grant_arn.CapabilityGrantArn",
        config_overrides: Optional[AsyncCODAClientConfig] = None,
    ) -> "capo_coda.types.get_capability_grant_output.GetCapabilityGrantOutput":
        """<p>Returns the specified capability grant.</p>

        Args:
            capability_grant_arn (str): <p>The ARN of the capability grant to return.</p>

        Raises:
            capo_coda.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action.</p>
            capo_coda.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected server-side error.</p>
            capo_coda.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request was rejected because it referenced a resource that does not exist.</p>
            capo_coda.errors.throttling_exception.ThrottlingException: <p>The request was rejected because of throttling.</p>
            capo_coda.errors.validation_exception.ValidationException: <p>The request was rejected because the input is not valid.</p>
            capo_coda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_coda.types.get_capability_grant_input.GetCapabilityGrantInput]",
        ) -> AsyncOperationResponse[
            "capo_coda.types.get_capability_grant_output.GetCapabilityGrantOutput"
        ]:
            import capo_coda._operations.coda_20261007.get_capability_grant

            (
                output,
                http_response,
            ) = await capo_coda._operations.coda_20261007.get_capability_grant.async_get_capability_grant(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_coda.types.get_capability_grant_output.GetCapabilityGrantOutput",
        ) -> dict[str, Any]:
            import capo_coda.types.get_capability_grant_output

            return capo_coda.types.get_capability_grant_output._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetCapabilityGrant", redact_output=_redact_output),
        )
        input_: capo_coda.types.get_capability_grant_input.GetCapabilityGrantInput = {
            "capability_grant_arn": capability_grant_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_delegation(
        self,
        *,
        delegation_arn: "capo_coda.types.delegation_arn.DelegationArn",
        config_overrides: Optional[AsyncCODAClientConfig] = None,
    ) -> "capo_coda.types.get_delegation_output.GetDelegationOutput":
        """<p>Returns the specified delegation, including the permissions that each capability provisions.</p>

        Args:
            delegation_arn (str): <p>The ARN of the delegation to return.</p>

        Raises:
            capo_coda.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action.</p>
            capo_coda.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected server-side error.</p>
            capo_coda.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request was rejected because it referenced a resource that does not exist.</p>
            capo_coda.errors.throttling_exception.ThrottlingException: <p>The request was rejected because of throttling.</p>
            capo_coda.errors.validation_exception.ValidationException: <p>The request was rejected because the input is not valid.</p>
            capo_coda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_coda.types.get_delegation_input.GetDelegationInput]",
        ) -> AsyncOperationResponse[
            "capo_coda.types.get_delegation_output.GetDelegationOutput"
        ]:
            import capo_coda._operations.coda_20261007.get_delegation

            (
                output,
                http_response,
            ) = await capo_coda._operations.coda_20261007.get_delegation.async_get_delegation(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_coda.types.get_delegation_output.GetDelegationOutput",
        ) -> dict[str, Any]:
            import capo_coda.types.get_delegation_output

            return capo_coda.types.get_delegation_output._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetDelegation", redact_output=_redact_output),
        )
        input_: capo_coda.types.get_delegation_input.GetDelegationInput = {
            "delegation_arn": delegation_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_linked_account(
        self,
        *,
        linked_account_arn: "capo_coda.types.linked_account_arn.LinkedAccountArn",
        config_overrides: Optional[AsyncCODAClientConfig] = None,
    ) -> "capo_coda.types.get_linked_account_output.GetLinkedAccountOutput":
        """<p>Returns the specified linked account.</p>

        Args:
            linked_account_arn (str): <p>The ARN of the linked account to return.</p>

        Raises:
            capo_coda.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action.</p>
            capo_coda.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected server-side error.</p>
            capo_coda.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request was rejected because it referenced a resource that does not exist.</p>
            capo_coda.errors.throttling_exception.ThrottlingException: <p>The request was rejected because of throttling.</p>
            capo_coda.errors.validation_exception.ValidationException: <p>The request was rejected because the input is not valid.</p>
            capo_coda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_coda.types.get_linked_account_input.GetLinkedAccountInput]",
        ) -> AsyncOperationResponse[
            "capo_coda.types.get_linked_account_output.GetLinkedAccountOutput"
        ]:
            import capo_coda._operations.coda_20261007.get_linked_account

            (
                output,
                http_response,
            ) = await capo_coda._operations.coda_20261007.get_linked_account.async_get_linked_account(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetLinkedAccount")
        )
        input_: capo_coda.types.get_linked_account_input.GetLinkedAccountInput = {
            "linked_account_arn": linked_account_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_package(
        self,
        *,
        package_arn: "capo_coda.types.package_arn.PackageArn",
        config_overrides: Optional[AsyncCODAClientConfig] = None,
    ) -> "capo_coda.types.get_package_output.GetPackageOutput":
        """<p>Returns the specified package.</p>

        Args:
            package_arn (str): <p>The ARN of the package to return.</p>

        Raises:
            capo_coda.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action.</p>
            capo_coda.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected server-side error.</p>
            capo_coda.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request was rejected because it referenced a resource that does not exist.</p>
            capo_coda.errors.throttling_exception.ThrottlingException: <p>The request was rejected because of throttling.</p>
            capo_coda.errors.validation_exception.ValidationException: <p>The request was rejected because the input is not valid.</p>
            capo_coda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_coda.types.get_package_input.GetPackageInput]",
        ) -> AsyncOperationResponse[
            "capo_coda.types.get_package_output.GetPackageOutput"
        ]:
            import capo_coda._operations.coda_20261007.get_package

            (
                output,
                http_response,
            ) = await capo_coda._operations.coda_20261007.get_package.async_get_package(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetPackage")
        )
        input_: capo_coda.types.get_package_input.GetPackageInput = {
            "package_arn": package_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_settings(
        self, *, config_overrides: Optional[AsyncCODAClientConfig] = None
    ) -> "capo_coda.types.get_settings_output.GetSettingsOutput":
        """<p>Returns the settings of your service provider account, including the session context mapping.</p>

        Raises:
            capo_coda.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action.</p>
            capo_coda.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected server-side error.</p>
            capo_coda.errors.throttling_exception.ThrottlingException: <p>The request was rejected because of throttling.</p>
            capo_coda.errors.validation_exception.ValidationException: <p>The request was rejected because the input is not valid.</p>
            capo_coda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_coda.types.get_settings_input.GetSettingsInput]",
        ) -> AsyncOperationResponse[
            "capo_coda.types.get_settings_output.GetSettingsOutput"
        ]:
            import capo_coda._operations.coda_20261007.get_settings

            (
                output,
                http_response,
            ) = await capo_coda._operations.coda_20261007.get_settings.async_get_settings(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetSettings")
        )
        input_: capo_coda.types.get_settings_input.GetSettingsInput = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_access_groups(
        self,
        *,
        config_overrides: Optional[AsyncCODAClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_coda.types.next_token.NextToken"] = None,
        name: Optional["capo_coda.types.string_filter_list.StringFilterList"] = None,
        capability_grant_arn: Optional[
            "capo_coda.types.string_filter_list.StringFilterList"
        ] = None,
        linked_account_arn: Optional[
            "capo_coda.types.string_filter_list.StringFilterList"
        ] = None,
    ) -> "capo_coda.types.list_access_groups_output.ListAccessGroupsOutput":
        """<p>Lists your access groups.</p>

        Args:
            max_results (int, optional): <p>The maximum number of results to return per page. If you do not specify this parameter, the default is 50. A page can contain fewer results, or none, when more are available.</p>
            next_token (str, optional): <p>The pagination token returned by a previous request. Use it with the same request parameters. If the token is expired or not valid, the request fails.</p>
            name (list[capo_coda.types.string_filter.StringFilter], optional): <p>A filter that returns only access groups whose name contains the specified value (case-sensitive). The value can have up to 256 characters. This filter accepts the <code>CONTAINS</code> comparison.</p>
            capability_grant_arn (list[capo_coda.types.string_filter.StringFilter], optional): <p>A filter that returns only access groups that the specified capability grant is associated with. This filter accepts the <code>EQUALS</code> comparison. To list the grants associated with an access group, call ListCapabilityGrants with <code>AccessGroupArn</code>.</p>
            linked_account_arn (list[capo_coda.types.string_filter.StringFilter], optional): <p>A filter that returns only access groups that have associated grants for the specified linked account. This filter accepts the <code>EQUALS</code> comparison. To list the grants associated with an access group, call ListCapabilityGrants with <code>AccessGroupArn</code>.</p>

        Raises:
            capo_coda.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action.</p>
            capo_coda.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected server-side error.</p>
            capo_coda.errors.throttling_exception.ThrottlingException: <p>The request was rejected because of throttling.</p>
            capo_coda.errors.validation_exception.ValidationException: <p>The request was rejected because the input is not valid.</p>
            capo_coda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_coda.types.list_access_groups_input.ListAccessGroupsInput]",
        ) -> AsyncOperationResponse[
            "capo_coda.types.list_access_groups_output.ListAccessGroupsOutput"
        ]:
            import capo_coda._operations.coda_20261007.list_access_groups

            (
                output,
                http_response,
            ) = await capo_coda._operations.coda_20261007.list_access_groups.async_list_access_groups(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAccessGroups")
        )
        input_: capo_coda.types.list_access_groups_input.ListAccessGroupsInput = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if name is not None:
            input_["name"] = name
        if capability_grant_arn is not None:
            input_["capability_grant_arn"] = capability_grant_arn
        if linked_account_arn is not None:
            input_["linked_account_arn"] = linked_account_arn

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_access_groups(
        self,
        *,
        config_overrides: Optional[AsyncCODAClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_coda.types.next_token.NextToken"] = None,
        name: Optional["capo_coda.types.string_filter_list.StringFilterList"] = None,
        capability_grant_arn: Optional[
            "capo_coda.types.string_filter_list.StringFilterList"
        ] = None,
        linked_account_arn: Optional[
            "capo_coda.types.string_filter_list.StringFilterList"
        ] = None,
    ) -> "AsyncIterator[capo_coda.types.access_group_summary.AccessGroupSummary]":
        _token = next_token
        while True:
            _response = await self.list_access_groups(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
                name=name,
                capability_grant_arn=capability_grant_arn,
                linked_account_arn=linked_account_arn,
            )
            _page = _resolve_path(_response, ("access_groups",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_capabilities(
        self,
        *,
        owner_type: "capo_coda.types.owner_type.OwnerType",
        config_overrides: Optional[AsyncCODAClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_coda.types.next_token.NextToken"] = None,
        name: Optional["capo_coda.types.string_filter_list.StringFilterList"] = None,
        type: Optional[
            "capo_coda.types.capability_type_filter_list.CapabilityTypeFilterList"
        ] = None,
    ) -> "capo_coda.types.list_capabilities_output.ListCapabilitiesOutput":
        """<p>Lists your capabilities or Amazon Web Services managed capabilities.</p>

        Args:
            max_results (int, optional): <p>The maximum number of results to return per page. If you do not specify this parameter, the default is 50. A page can contain fewer results, or none, when more are available.</p>
            next_token (str, optional): <p>The pagination token returned by a previous request. Use it with the same request parameters. If the token is expired or not valid, the request fails.</p>
            owner_type (capo_coda.types.owner_type.OwnerType): <p>The ownership scope to list. <code>SERVICE_PROVIDER</code> lists your capabilities, and <code>AWS_MANAGED</code> lists Amazon Web Services managed capabilities.</p>
            name (list[capo_coda.types.string_filter.StringFilter], optional): <p>A filter that returns only capabilities whose name contains the specified value (case-sensitive). The value can have up to 128 characters. This filter accepts the <code>CONTAINS</code> comparison.</p>
            type (list[capo_coda.types.capability_type_filter.CapabilityTypeFilter], optional): <p>A filter that returns only capabilities of the specified type. This filter accepts the <code>EQUALS</code> comparison.</p>

        Raises:
            capo_coda.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action.</p>
            capo_coda.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected server-side error.</p>
            capo_coda.errors.throttling_exception.ThrottlingException: <p>The request was rejected because of throttling.</p>
            capo_coda.errors.validation_exception.ValidationException: <p>The request was rejected because the input is not valid.</p>
            capo_coda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_coda.types.list_capabilities_input.ListCapabilitiesInput]",
        ) -> AsyncOperationResponse[
            "capo_coda.types.list_capabilities_output.ListCapabilitiesOutput"
        ]:
            import capo_coda._operations.coda_20261007.list_capabilities

            (
                output,
                http_response,
            ) = await capo_coda._operations.coda_20261007.list_capabilities.async_list_capabilities(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListCapabilities")
        )
        input_: capo_coda.types.list_capabilities_input.ListCapabilitiesInput = {
            "owner_type": owner_type
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if name is not None:
            input_["name"] = name
        if type is not None:
            input_["type"] = type

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_capabilities(
        self,
        *,
        owner_type: "capo_coda.types.owner_type.OwnerType",
        config_overrides: Optional[AsyncCODAClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_coda.types.next_token.NextToken"] = None,
        name: Optional["capo_coda.types.string_filter_list.StringFilterList"] = None,
        type: Optional[
            "capo_coda.types.capability_type_filter_list.CapabilityTypeFilterList"
        ] = None,
    ) -> "AsyncIterator[capo_coda.types.capability_summary.CapabilitySummary]":
        _token = next_token
        while True:
            _response = await self.list_capabilities(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
                owner_type=owner_type,
                name=name,
                type=type,
            )
            _page = _resolve_path(_response, ("capabilities",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_capability_grants(
        self,
        *,
        config_overrides: Optional[AsyncCODAClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_coda.types.next_token.NextToken"] = None,
        access_group_arn: Optional[
            "capo_coda.types.string_filter_list.StringFilterList"
        ] = None,
        capability_arn: Optional[
            "capo_coda.types.string_filter_list.StringFilterList"
        ] = None,
        delegation_arn: Optional[
            "capo_coda.types.string_filter_list.StringFilterList"
        ] = None,
        linked_account_arn: Optional[
            "capo_coda.types.string_filter_list.StringFilterList"
        ] = None,
        status: Optional[
            "capo_coda.types.grant_status_filter_list.GrantStatusFilterList"
        ] = None,
        type: Optional[
            "capo_coda.types.grant_type_filter_list.GrantTypeFilterList"
        ] = None,
    ) -> "capo_coda.types.list_capability_grants_output.ListCapabilityGrantsOutput":
        """<p>Lists your capability grants. The target account of a delegation can list that delegation's grants; see <code>CapabilityArn</code>.</p>

        Args:
            max_results (int, optional): <p>The maximum number of results to return per page. If you do not specify this parameter, the default is 50. A page can contain fewer results, or none, when more are available.</p>
            next_token (str, optional): <p>The pagination token returned by a previous request. Use it with the same request parameters. If the token is expired or not valid, the request fails.</p>
            access_group_arn (list[capo_coda.types.string_filter.StringFilter], optional): <p>A filter that returns only grants associated with the specified access group. This filter accepts the <code>EQUALS</code> comparison.</p>
            capability_arn (list[capo_coda.types.string_filter.StringFilter], optional): <p>A filter on the capability of the grants. If you own the grants, only grants for the specified capability are returned. If you are the delegation's target account, you must specify this filter with <code>DelegationArn</code>, the capability must be in the delegation, and the grants of all of the delegation's capabilities are returned. This filter accepts the <code>EQUALS</code> comparison.</p>
            delegation_arn (list[capo_coda.types.string_filter.StringFilter], optional): <p>A filter that returns only grants produced by the specified delegation. This filter accepts the <code>EQUALS</code> comparison.</p>
            linked_account_arn (list[capo_coda.types.string_filter.StringFilter], optional): <p>A filter that returns only grants for the specified linked account. This filter accepts the <code>EQUALS</code> comparison.</p>
            status (list[capo_coda.types.grant_status_filter.GrantStatusFilter], optional): <p>A filter that returns only grants with the specified status. This filter accepts the <code>EQUALS</code> comparison.</p>
            type (list[capo_coda.types.grant_type_filter.GrantTypeFilter], optional): <p>A filter that returns only grants of the specified type. This filter accepts the <code>EQUALS</code> comparison.</p>

        Raises:
            capo_coda.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action.</p>
            capo_coda.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected server-side error.</p>
            capo_coda.errors.throttling_exception.ThrottlingException: <p>The request was rejected because of throttling.</p>
            capo_coda.errors.validation_exception.ValidationException: <p>The request was rejected because the input is not valid.</p>
            capo_coda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_coda.types.list_capability_grants_input.ListCapabilityGrantsInput]",
        ) -> AsyncOperationResponse[
            "capo_coda.types.list_capability_grants_output.ListCapabilityGrantsOutput"
        ]:
            import capo_coda._operations.coda_20261007.list_capability_grants

            (
                output,
                http_response,
            ) = await capo_coda._operations.coda_20261007.list_capability_grants.async_list_capability_grants(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListCapabilityGrants")
        )
        input_: capo_coda.types.list_capability_grants_input.ListCapabilityGrantsInput = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if access_group_arn is not None:
            input_["access_group_arn"] = access_group_arn
        if capability_arn is not None:
            input_["capability_arn"] = capability_arn
        if delegation_arn is not None:
            input_["delegation_arn"] = delegation_arn
        if linked_account_arn is not None:
            input_["linked_account_arn"] = linked_account_arn
        if status is not None:
            input_["status"] = status
        if type is not None:
            input_["type"] = type

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_capability_grants(
        self,
        *,
        config_overrides: Optional[AsyncCODAClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_coda.types.next_token.NextToken"] = None,
        access_group_arn: Optional[
            "capo_coda.types.string_filter_list.StringFilterList"
        ] = None,
        capability_arn: Optional[
            "capo_coda.types.string_filter_list.StringFilterList"
        ] = None,
        delegation_arn: Optional[
            "capo_coda.types.string_filter_list.StringFilterList"
        ] = None,
        linked_account_arn: Optional[
            "capo_coda.types.string_filter_list.StringFilterList"
        ] = None,
        status: Optional[
            "capo_coda.types.grant_status_filter_list.GrantStatusFilterList"
        ] = None,
        type: Optional[
            "capo_coda.types.grant_type_filter_list.GrantTypeFilterList"
        ] = None,
    ) -> (
        "AsyncIterator[capo_coda.types.capability_grant_summary.CapabilityGrantSummary]"
    ):
        _token = next_token
        while True:
            _response = await self.list_capability_grants(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
                access_group_arn=access_group_arn,
                capability_arn=capability_arn,
                delegation_arn=delegation_arn,
                linked_account_arn=linked_account_arn,
                status=status,
                type=type,
            )
            _page = _resolve_path(_response, ("capability_grants",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_delegations(
        self,
        *,
        config_overrides: Optional[AsyncCODAClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_coda.types.next_token.NextToken"] = None,
        direction: Optional[
            "capo_coda.types.delegation_direction.DelegationDirection"
        ] = None,
        status: Optional[
            "capo_coda.types.delegation_status_filter_list.DelegationStatusFilterList"
        ] = None,
        renewal_status: Optional[
            "capo_coda.types.renewal_status_filter_list.RenewalStatusFilterList"
        ] = None,
        target_account_id: Optional[
            "capo_coda.types.string_filter_list.StringFilterList"
        ] = None,
    ) -> "capo_coda.types.list_delegations_output.ListDelegationsOutput":
        """<p>Lists the delegations that you offered (<code>OUTGOING</code>) or that target your account (<code>INCOMING</code>).</p>

        Args:
            max_results (int, optional): <p>The maximum number of results to return per page. If you do not specify this parameter, the default is 50. A page can contain fewer results, or none, when more are available.</p>
            next_token (str, optional): <p>The pagination token returned by a previous request. Use it with the same request parameters. If the token is expired or not valid, the request fails.</p>
            direction (capo_coda.types.delegation_direction.DelegationDirection, optional): <p>The direction of the listing. <code>OUTGOING</code> lists delegations that you offered. <code>INCOMING</code> lists delegations whose <code>TargetAccountId</code> is your account; member accounts of a targeted organization do not see the delegation. If you do not specify this parameter, the default is <code>OUTGOING</code>.</p>
            status (list[capo_coda.types.delegation_status_filter.DelegationStatusFilter], optional): <p>A filter that returns only delegations with the specified status. This filter accepts the <code>EQUALS</code> comparison.</p>
            renewal_status (list[capo_coda.types.renewal_status_filter.RenewalStatusFilter], optional): <p>A filter that returns only delegations with the specified renewal status. You can combine this filter with <code>Status</code>, which remains <code>ACCEPTED</code> throughout a renewal. This filter accepts the <code>EQUALS</code> comparison.</p>
            target_account_id (list[capo_coda.types.string_filter.StringFilter], optional): <p>A filter that returns only delegations that target the specified Amazon Web Services account. For a delegation that targets an organization or organizational units (OUs), this is the organization's management account, not a member account. If <code>Direction</code> is <code>INCOMING</code>, the request fails. This filter accepts the <code>EQUALS</code> comparison.</p>

        Raises:
            capo_coda.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action.</p>
            capo_coda.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected server-side error.</p>
            capo_coda.errors.throttling_exception.ThrottlingException: <p>The request was rejected because of throttling.</p>
            capo_coda.errors.validation_exception.ValidationException: <p>The request was rejected because the input is not valid.</p>
            capo_coda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_coda.types.list_delegations_input.ListDelegationsInput]",
        ) -> AsyncOperationResponse[
            "capo_coda.types.list_delegations_output.ListDelegationsOutput"
        ]:
            import capo_coda._operations.coda_20261007.list_delegations

            (
                output,
                http_response,
            ) = await capo_coda._operations.coda_20261007.list_delegations.async_list_delegations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_coda.types.list_delegations_output.ListDelegationsOutput",
        ) -> dict[str, Any]:
            import capo_coda.types.list_delegations_output

            return capo_coda.types.list_delegations_output._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListDelegations", redact_output=_redact_output),
        )
        input_: capo_coda.types.list_delegations_input.ListDelegationsInput = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if direction is not None:
            input_["direction"] = direction
        if status is not None:
            input_["status"] = status
        if renewal_status is not None:
            input_["renewal_status"] = renewal_status
        if target_account_id is not None:
            input_["target_account_id"] = target_account_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_delegations(
        self,
        *,
        config_overrides: Optional[AsyncCODAClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_coda.types.next_token.NextToken"] = None,
        direction: Optional[
            "capo_coda.types.delegation_direction.DelegationDirection"
        ] = None,
        status: Optional[
            "capo_coda.types.delegation_status_filter_list.DelegationStatusFilterList"
        ] = None,
        renewal_status: Optional[
            "capo_coda.types.renewal_status_filter_list.RenewalStatusFilterList"
        ] = None,
        target_account_id: Optional[
            "capo_coda.types.string_filter_list.StringFilterList"
        ] = None,
    ) -> "AsyncIterator[capo_coda.types.delegation_summary.DelegationSummary]":
        _token = next_token
        while True:
            _response = await self.list_delegations(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
                direction=direction,
                status=status,
                renewal_status=renewal_status,
                target_account_id=target_account_id,
            )
            _page = _resolve_path(_response, ("delegations",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_linked_accounts(
        self,
        *,
        config_overrides: Optional[AsyncCODAClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_coda.types.next_token.NextToken"] = None,
        display_name: Optional[
            "capo_coda.types.string_filter_list.StringFilterList"
        ] = None,
    ) -> "capo_coda.types.list_linked_accounts_output.ListLinkedAccountsOutput":
        """<p>Lists your linked accounts, which are the accounts that you have capability grants for.</p>

        Args:
            max_results (int, optional): <p>The maximum number of results to return per page. If you do not specify this parameter, the default is 50. A page can contain fewer results, or none, when more are available.</p>
            next_token (str, optional): <p>The pagination token returned by a previous request. Use it with the same request parameters. If the token is expired or not valid, the request fails.</p>
            display_name (list[capo_coda.types.string_filter.StringFilter], optional): <p>A filter that returns only linked accounts whose display name contains the specified value (case-sensitive). The value can have up to 256 characters. This filter accepts the <code>CONTAINS</code> comparison.</p>

        Raises:
            capo_coda.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action.</p>
            capo_coda.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected server-side error.</p>
            capo_coda.errors.throttling_exception.ThrottlingException: <p>The request was rejected because of throttling.</p>
            capo_coda.errors.validation_exception.ValidationException: <p>The request was rejected because the input is not valid.</p>
            capo_coda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_coda.types.list_linked_accounts_input.ListLinkedAccountsInput]",
        ) -> AsyncOperationResponse[
            "capo_coda.types.list_linked_accounts_output.ListLinkedAccountsOutput"
        ]:
            import capo_coda._operations.coda_20261007.list_linked_accounts

            (
                output,
                http_response,
            ) = await capo_coda._operations.coda_20261007.list_linked_accounts.async_list_linked_accounts(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListLinkedAccounts")
        )
        input_: capo_coda.types.list_linked_accounts_input.ListLinkedAccountsInput = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if display_name is not None:
            input_["display_name"] = display_name

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_linked_accounts(
        self,
        *,
        config_overrides: Optional[AsyncCODAClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_coda.types.next_token.NextToken"] = None,
        display_name: Optional[
            "capo_coda.types.string_filter_list.StringFilterList"
        ] = None,
    ) -> "AsyncIterator[capo_coda.types.linked_account_summary.LinkedAccountSummary]":
        _token = next_token
        while True:
            _response = await self.list_linked_accounts(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
                display_name=display_name,
            )
            _page = _resolve_path(_response, ("linked_accounts",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_packages(
        self,
        *,
        config_overrides: Optional[AsyncCODAClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_coda.types.next_token.NextToken"] = None,
        name: Optional["capo_coda.types.string_filter_list.StringFilterList"] = None,
    ) -> "capo_coda.types.list_packages_output.ListPackagesOutput":
        """<p>Lists your packages.</p>

        Args:
            max_results (int, optional): <p>The maximum number of results to return per page. If you do not specify this parameter, the default is 50. A page can contain fewer results, or none, when more are available.</p>
            next_token (str, optional): <p>The pagination token returned by a previous request. Use it with the same request parameters. If the token is expired or not valid, the request fails.</p>
            name (list[capo_coda.types.string_filter.StringFilter], optional): <p>A filter that returns only packages whose name contains the specified value (case-sensitive). The value can have up to 256 characters. This filter accepts the <code>CONTAINS</code> comparison.</p>

        Raises:
            capo_coda.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action.</p>
            capo_coda.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected server-side error.</p>
            capo_coda.errors.throttling_exception.ThrottlingException: <p>The request was rejected because of throttling.</p>
            capo_coda.errors.validation_exception.ValidationException: <p>The request was rejected because the input is not valid.</p>
            capo_coda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_coda.types.list_packages_input.ListPackagesInput]",
        ) -> AsyncOperationResponse[
            "capo_coda.types.list_packages_output.ListPackagesOutput"
        ]:
            import capo_coda._operations.coda_20261007.list_packages

            (
                output,
                http_response,
            ) = await capo_coda._operations.coda_20261007.list_packages.async_list_packages(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListPackages")
        )
        input_: capo_coda.types.list_packages_input.ListPackagesInput = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if name is not None:
            input_["name"] = name

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_packages(
        self,
        *,
        config_overrides: Optional[AsyncCODAClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_coda.types.next_token.NextToken"] = None,
        name: Optional["capo_coda.types.string_filter_list.StringFilterList"] = None,
    ) -> "AsyncIterator[capo_coda.types.package_summary.PackageSummary]":
        _token = next_token
        while True:
            _response = await self.list_packages(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
                name=name,
            )
            _page = _resolve_path(_response, ("packages",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_tags_for_resource(
        self,
        *,
        resource_arn: "capo_coda.types.arn.Arn",
        config_overrides: Optional[AsyncCODAClientConfig] = None,
    ) -> "capo_coda.types.list_tags_for_resource_output.ListTagsForResourceOutput":
        """<p>Lists the tags attached to the specified resource.</p>

        Args:
            resource_arn (str): <p>The ARN of the resource whose tags to return.</p>

        Raises:
            capo_coda.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action.</p>
            capo_coda.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected server-side error.</p>
            capo_coda.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request was rejected because it referenced a resource that does not exist.</p>
            capo_coda.errors.throttling_exception.ThrottlingException: <p>The request was rejected because of throttling.</p>
            capo_coda.errors.validation_exception.ValidationException: <p>The request was rejected because the input is not valid.</p>
            capo_coda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_coda.types.list_tags_for_resource_input.ListTagsForResourceInput]",
        ) -> AsyncOperationResponse[
            "capo_coda.types.list_tags_for_resource_output.ListTagsForResourceOutput"
        ]:
            import capo_coda._operations.coda_20261007.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_coda._operations.coda_20261007.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_coda.types.list_tags_for_resource_input.ListTagsForResourceInput = {
            "resource_arn": resource_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_access_group_policy(
        self,
        *,
        access_group_arn: "capo_coda.types.access_group_arn.AccessGroupArn",
        policy_document: "capo_coda.types.policy_document.PolicyDocument",
        config_overrides: Optional[AsyncCODAClientConfig] = None,
        client_token: Optional["capo_coda.types.client_token.ClientToken"] = None,
    ) -> "capo_coda.types.put_access_group_policy_output.PutAccessGroupPolicyOutput":
        """<p>Sets the resource policy of the specified access group. The change can take a short time to apply to calls to the IssueGrantContext operation of IAM CODA Access.</p> <p>An empty policy document resets the access group to its default policy, which allows principals in the owning account to call that operation if their identity-based policies also allow it.</p>

        Args:
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>
            access_group_arn (str): <p>The ARN of the access group whose resource policy to set.</p>
            policy_document (str): <p>The resource policy to set, in JSON format. Every principal that the policy names must exist. Specify an empty string to reset the access group to its default policy.</p>

        Raises:
            capo_coda.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action.</p>
            capo_coda.errors.conflict_exception.ConflictException: <p>The request was rejected because it conflicts with the current state of the resource.</p>
            capo_coda.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected server-side error.</p>
            capo_coda.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request was rejected because it referenced a resource that does not exist.</p>
            capo_coda.errors.throttling_exception.ThrottlingException: <p>The request was rejected because of throttling.</p>
            capo_coda.errors.validation_exception.ValidationException: <p>The request was rejected because the input is not valid.</p>
            capo_coda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_coda.types.put_access_group_policy_input.PutAccessGroupPolicyInput]",
        ) -> AsyncOperationResponse[
            "capo_coda.types.put_access_group_policy_output.PutAccessGroupPolicyOutput"
        ]:
            import capo_coda._operations.coda_20261007.put_access_group_policy

            (
                output,
                http_response,
            ) = await capo_coda._operations.coda_20261007.put_access_group_policy.async_put_access_group_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutAccessGroupPolicy")
        )
        input_: capo_coda.types.put_access_group_policy_input.PutAccessGroupPolicyInput = {
            "access_group_arn": access_group_arn,
            "policy_document": policy_document,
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

    async def reject_delegation(
        self,
        *,
        delegation_arn: "capo_coda.types.delegation_arn.DelegationArn",
        config_overrides: Optional[AsyncCODAClientConfig] = None,
        client_token: Optional["capo_coda.types.client_token.ClientToken"] = None,
    ) -> "capo_coda.types.reject_delegation_output.RejectDelegationOutput":
        """<p>Rejects a delegation that was offered to your account or organization. Only the customer that the delegation targets can call this operation, and only while the delegation is <code>REQUESTED</code>. If the delegation is already <code>REJECTED</code>, the operation returns it unchanged. For any other status, the operation fails with <code>ConflictException</code>.</p>

        Args:
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>
            delegation_arn (str): <p>The ARN of the delegation to reject.</p>

        Raises:
            capo_coda.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action.</p>
            capo_coda.errors.conflict_exception.ConflictException: <p>The request was rejected because it conflicts with the current state of the resource.</p>
            capo_coda.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected server-side error.</p>
            capo_coda.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request was rejected because it referenced a resource that does not exist.</p>
            capo_coda.errors.throttling_exception.ThrottlingException: <p>The request was rejected because of throttling.</p>
            capo_coda.errors.validation_exception.ValidationException: <p>The request was rejected because the input is not valid.</p>
            capo_coda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_coda.types.reject_delegation_input.RejectDelegationInput]",
        ) -> AsyncOperationResponse[
            "capo_coda.types.reject_delegation_output.RejectDelegationOutput"
        ]:
            import capo_coda._operations.coda_20261007.reject_delegation

            (
                output,
                http_response,
            ) = await capo_coda._operations.coda_20261007.reject_delegation.async_reject_delegation(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RejectDelegation")
        )
        input_: capo_coda.types.reject_delegation_input.RejectDelegationInput = {
            "delegation_arn": delegation_arn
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

    async def reject_delegation_renewal(
        self,
        *,
        delegation_arn: "capo_coda.types.delegation_arn.DelegationArn",
        config_overrides: Optional[AsyncCODAClientConfig] = None,
        client_token: Optional["capo_coda.types.client_token.ClientToken"] = None,
    ) -> (
        "capo_coda.types.reject_delegation_renewal_output.RejectDelegationRenewalOutput"
    ):
        """<p>Rejects a pending renewal. The delegation keeps its current <code>ExpiresAt</code> value. Only the customer that the delegation targets can call this operation, and only while the delegation is <code>ACCEPTED</code> and has a pending renewal. Otherwise, the operation fails with <code>ConflictException</code>.</p>

        Args:
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>
            delegation_arn (str): <p>The ARN of the delegation whose pending renewal to reject.</p>

        Raises:
            capo_coda.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action.</p>
            capo_coda.errors.conflict_exception.ConflictException: <p>The request was rejected because it conflicts with the current state of the resource.</p>
            capo_coda.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected server-side error.</p>
            capo_coda.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request was rejected because it referenced a resource that does not exist.</p>
            capo_coda.errors.throttling_exception.ThrottlingException: <p>The request was rejected because of throttling.</p>
            capo_coda.errors.validation_exception.ValidationException: <p>The request was rejected because the input is not valid.</p>
            capo_coda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_coda.types.reject_delegation_renewal_input.RejectDelegationRenewalInput]",
        ) -> AsyncOperationResponse[
            "capo_coda.types.reject_delegation_renewal_output.RejectDelegationRenewalOutput"
        ]:
            import capo_coda._operations.coda_20261007.reject_delegation_renewal

            (
                output,
                http_response,
            ) = await capo_coda._operations.coda_20261007.reject_delegation_renewal.async_reject_delegation_renewal(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RejectDelegationRenewal")
        )
        input_: capo_coda.types.reject_delegation_renewal_input.RejectDelegationRenewalInput = {
            "delegation_arn": delegation_arn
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

    async def revoke_delegation(
        self,
        *,
        delegation_arn: "capo_coda.types.delegation_arn.DelegationArn",
        config_overrides: Optional[AsyncCODAClientConfig] = None,
        client_token: Optional["capo_coda.types.client_token.ClientToken"] = None,
    ) -> "capo_coda.types.revoke_delegation_output.RevokeDelegationOutput":
        """<p>Revokes a delegation. Only the service provider that created the delegation or the customer that it targets can call this operation, and only while the delegation is <code>ACCEPTED</code>. If the delegation is already <code>REVOKED</code>, the operation returns it unchanged. For any other status, the operation fails with <code>ConflictException</code>.</p>

        Args:
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>
            delegation_arn (str): <p>The ARN of the delegation to revoke.</p>

        Raises:
            capo_coda.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action.</p>
            capo_coda.errors.conflict_exception.ConflictException: <p>The request was rejected because it conflicts with the current state of the resource.</p>
            capo_coda.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected server-side error.</p>
            capo_coda.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request was rejected because it referenced a resource that does not exist.</p>
            capo_coda.errors.throttling_exception.ThrottlingException: <p>The request was rejected because of throttling.</p>
            capo_coda.errors.validation_exception.ValidationException: <p>The request was rejected because the input is not valid.</p>
            capo_coda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_coda.types.revoke_delegation_input.RevokeDelegationInput]",
        ) -> AsyncOperationResponse[
            "capo_coda.types.revoke_delegation_output.RevokeDelegationOutput"
        ]:
            import capo_coda._operations.coda_20261007.revoke_delegation

            (
                output,
                http_response,
            ) = await capo_coda._operations.coda_20261007.revoke_delegation.async_revoke_delegation(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RevokeDelegation")
        )
        input_: capo_coda.types.revoke_delegation_input.RevokeDelegationInput = {
            "delegation_arn": delegation_arn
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
        resource_arn: "capo_coda.types.arn.Arn",
        tags: "capo_coda.types.tag_map.TagMap",
        config_overrides: Optional[AsyncCODAClientConfig] = None,
        client_token: Optional["capo_coda.types.client_token.ClientToken"] = None,
    ) -> "capo_coda.types.tag_resource_output.TagResourceOutput":
        """<p>Adds or overwrites tags on the specified resource.</p>

        Args:
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>
            resource_arn (str): <p>The ARN of the resource to tag.</p>
            tags (dict[str, str]): <p>The tags to add. A resource can have up to 50 tags.</p>

        Raises:
            capo_coda.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action.</p>
            capo_coda.errors.conflict_exception.ConflictException: <p>The request was rejected because it conflicts with the current state of the resource.</p>
            capo_coda.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected server-side error.</p>
            capo_coda.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request was rejected because it referenced a resource that does not exist.</p>
            capo_coda.errors.throttling_exception.ThrottlingException: <p>The request was rejected because of throttling.</p>
            capo_coda.errors.validation_exception.ValidationException: <p>The request was rejected because the input is not valid.</p>
            capo_coda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_coda.types.tag_resource_input.TagResourceInput]",
        ) -> AsyncOperationResponse[
            "capo_coda.types.tag_resource_output.TagResourceOutput"
        ]:
            import capo_coda._operations.coda_20261007.tag_resource

            (
                output,
                http_response,
            ) = await capo_coda._operations.coda_20261007.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_coda.types.tag_resource_input.TagResourceInput = {
            "resource_arn": resource_arn,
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
        resource_arn: "capo_coda.types.arn.Arn",
        tag_keys: "capo_coda.types.tag_key_list.TagKeyList",
        config_overrides: Optional[AsyncCODAClientConfig] = None,
        client_token: Optional["capo_coda.types.client_token.ClientToken"] = None,
    ) -> "capo_coda.types.untag_resource_output.UntagResourceOutput":
        """<p>Removes the specified tags from the specified resource.</p>

        Args:
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>
            resource_arn (str): <p>The ARN of the resource to untag.</p>
            tag_keys (list[str]): <p>The keys of the tags to remove from the resource.</p>

        Raises:
            capo_coda.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action.</p>
            capo_coda.errors.conflict_exception.ConflictException: <p>The request was rejected because it conflicts with the current state of the resource.</p>
            capo_coda.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected server-side error.</p>
            capo_coda.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request was rejected because it referenced a resource that does not exist.</p>
            capo_coda.errors.throttling_exception.ThrottlingException: <p>The request was rejected because of throttling.</p>
            capo_coda.errors.validation_exception.ValidationException: <p>The request was rejected because the input is not valid.</p>
            capo_coda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_coda.types.untag_resource_input.UntagResourceInput]",
        ) -> AsyncOperationResponse[
            "capo_coda.types.untag_resource_output.UntagResourceOutput"
        ]:
            import capo_coda._operations.coda_20261007.untag_resource

            (
                output,
                http_response,
            ) = await capo_coda._operations.coda_20261007.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_coda.types.untag_resource_input.UntagResourceInput = {
            "resource_arn": resource_arn,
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

    async def update_access_group(
        self,
        *,
        access_group_arn: "capo_coda.types.access_group_arn.AccessGroupArn",
        config_overrides: Optional[AsyncCODAClientConfig] = None,
        client_token: Optional["capo_coda.types.client_token.ClientToken"] = None,
        name: Optional["capo_coda.types.access_group_name.AccessGroupName"] = None,
        description: Optional["capo_coda.types.description.Description"] = None,
    ) -> "capo_coda.types.update_access_group_output.UpdateAccessGroupOutput":
        """<p>Updates the name or description of the specified access group.</p>

        Args:
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>
            access_group_arn (str): <p>The ARN of the access group to update.</p>
            name (str, optional): <p>The new name of the access group. If you do not specify this parameter, the name does not change.</p>
            description (str, optional): <p>The new description of the access group. If you do not specify this parameter, the description does not change. Specify an empty string to remove the description.</p>

        Raises:
            capo_coda.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action.</p>
            capo_coda.errors.conflict_exception.ConflictException: <p>The request was rejected because it conflicts with the current state of the resource.</p>
            capo_coda.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected server-side error.</p>
            capo_coda.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request was rejected because it referenced a resource that does not exist.</p>
            capo_coda.errors.throttling_exception.ThrottlingException: <p>The request was rejected because of throttling.</p>
            capo_coda.errors.validation_exception.ValidationException: <p>The request was rejected because the input is not valid.</p>
            capo_coda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_coda.types.update_access_group_input.UpdateAccessGroupInput]",
        ) -> AsyncOperationResponse[
            "capo_coda.types.update_access_group_output.UpdateAccessGroupOutput"
        ]:
            import capo_coda._operations.coda_20261007.update_access_group

            (
                output,
                http_response,
            ) = await capo_coda._operations.coda_20261007.update_access_group.async_update_access_group(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateAccessGroup")
        )
        input_: capo_coda.types.update_access_group_input.UpdateAccessGroupInput = {
            "access_group_arn": access_group_arn
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_linked_account(
        self,
        *,
        linked_account_arn: "capo_coda.types.linked_account_arn.LinkedAccountArn",
        config_overrides: Optional[AsyncCODAClientConfig] = None,
        client_token: Optional["capo_coda.types.client_token.ClientToken"] = None,
        display_name: Optional["capo_coda.types.display_name.DisplayName"] = None,
    ) -> "capo_coda.types.update_linked_account_output.UpdateLinkedAccountOutput":
        """<p>Updates the display name of the specified linked account.</p>

        Args:
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>
            linked_account_arn (str): <p>The ARN of the linked account to update.</p>
            display_name (str, optional): <p>The new display name of the linked account. If you do not specify this parameter, the display name does not change. Specify an empty string to remove the display name.</p>

        Raises:
            capo_coda.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action.</p>
            capo_coda.errors.conflict_exception.ConflictException: <p>The request was rejected because it conflicts with the current state of the resource.</p>
            capo_coda.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected server-side error.</p>
            capo_coda.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request was rejected because it referenced a resource that does not exist.</p>
            capo_coda.errors.throttling_exception.ThrottlingException: <p>The request was rejected because of throttling.</p>
            capo_coda.errors.validation_exception.ValidationException: <p>The request was rejected because the input is not valid.</p>
            capo_coda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_coda.types.update_linked_account_input.UpdateLinkedAccountInput]",
        ) -> AsyncOperationResponse[
            "capo_coda.types.update_linked_account_output.UpdateLinkedAccountOutput"
        ]:
            import capo_coda._operations.coda_20261007.update_linked_account

            (
                output,
                http_response,
            ) = await capo_coda._operations.coda_20261007.update_linked_account.async_update_linked_account(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateLinkedAccount")
        )
        input_: capo_coda.types.update_linked_account_input.UpdateLinkedAccountInput = {
            "linked_account_arn": linked_account_arn
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if display_name is not None:
            input_["display_name"] = display_name

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_settings(
        self,
        *,
        session_context_mapping: "capo_coda.types.session_context_mapping.SessionContextMapping",
        config_overrides: Optional[AsyncCODAClientConfig] = None,
        client_token: Optional["capo_coda.types.client_token.ClientToken"] = None,
    ) -> "capo_coda.types.update_settings_output.UpdateSettingsOutput":
        """<p>Replaces the session context mapping of your service provider account. The operation replaces the entire mapping.</p>

        Args:
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>
            session_context_mapping (capo_coda.types.session_context_mapping.SessionContextMapping): <p>The new session context mapping.</p>

        Raises:
            capo_coda.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action.</p>
            capo_coda.errors.conflict_exception.ConflictException: <p>The request was rejected because it conflicts with the current state of the resource.</p>
            capo_coda.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected server-side error.</p>
            capo_coda.errors.throttling_exception.ThrottlingException: <p>The request was rejected because of throttling.</p>
            capo_coda.errors.validation_exception.ValidationException: <p>The request was rejected because the input is not valid.</p>
            capo_coda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_coda.types.update_settings_input.UpdateSettingsInput]",
        ) -> AsyncOperationResponse[
            "capo_coda.types.update_settings_output.UpdateSettingsOutput"
        ]:
            import capo_coda._operations.coda_20261007.update_settings

            (
                output,
                http_response,
            ) = await capo_coda._operations.coda_20261007.update_settings.async_update_settings(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateSettings")
        )
        input_: capo_coda.types.update_settings_input.UpdateSettingsInput = {
            "session_context_mapping": session_context_mapping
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
