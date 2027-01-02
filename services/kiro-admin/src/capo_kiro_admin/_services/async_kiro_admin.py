"""Generated from Smithy shape ``com.amazonaws.kiroadmin#KiroControlPlaneQDeveloperService``."""

import random
import time
import uuid
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

import jmespath
from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_kiro_admin._auth._signers
import capo_kiro_admin._auth._sigv4
from capo_kiro_admin._async import anysleep
from capo_kiro_admin._auth._identity import Credentials
from capo_kiro_admin._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_kiro_admin._auth._zapros_handler import AuthMiddleware
from capo_kiro_admin._pagination import resolve_path as _resolve_path
from capo_kiro_admin._resources.kiro_control_plane_q_developer_service.assignment_operations import (
    AsyncAssignmentOperations,
)
from capo_kiro_admin._resources.kiro_control_plane_q_developer_service.credit_pool_operations import (
    AsyncCreditPoolOperations,
)
from capo_kiro_admin._resources.kiro_control_plane_q_developer_service.group_operations import (
    AsyncGroupOperations,
)
from capo_kiro_admin._resources.kiro_control_plane_q_developer_service.payment_model_operations import (
    AsyncPaymentModelOperations,
)
from capo_kiro_admin._resources.kiro_control_plane_q_developer_service.profile_operations import (
    AsyncProfileOperations,
)
from capo_kiro_admin._resources.kiro_control_plane_q_developer_service.user_operations import (
    AsyncUserOperations,
)
from capo_kiro_admin._services._aws_config import aaws_config
from capo_kiro_admin._services._pipeline import (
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
from capo_kiro_admin._waiters import path_matches
from capo_kiro_admin.errors import ServiceError, WaiterFailedError, WaiterTimeoutError

if TYPE_CHECKING:
    import capo_kiro_admin.types.assignment_category
    import capo_kiro_admin.types.assignment_summary
    import capo_kiro_admin.types.assignment_type
    import capo_kiro_admin.types.base64_encoded_pagination_token
    import capo_kiro_admin.types.batch_describe_groups_request
    import capo_kiro_admin.types.batch_describe_groups_response
    import capo_kiro_admin.types.batch_describe_users_request
    import capo_kiro_admin.types.batch_describe_users_response
    import capo_kiro_admin.types.create_assignment_request
    import capo_kiro_admin.types.create_assignment_response
    import capo_kiro_admin.types.create_profile_request
    import capo_kiro_admin.types.create_profile_response
    import capo_kiro_admin.types.credit_purchase
    import capo_kiro_admin.types.credit_purchase_status
    import capo_kiro_admin.types.delete_assignment_request
    import capo_kiro_admin.types.delete_assignment_response
    import capo_kiro_admin.types.delete_profile_request
    import capo_kiro_admin.types.delete_profile_response
    import capo_kiro_admin.types.deletion_mode
    import capo_kiro_admin.types.deletion_scope
    import capo_kiro_admin.types.external_ids
    import capo_kiro_admin.types.get_payment_model_eligibility_request
    import capo_kiro_admin.types.get_payment_model_eligibility_response
    import capo_kiro_admin.types.group
    import capo_kiro_admin.types.idempotency_token
    import capo_kiro_admin.types.identity_source
    import capo_kiro_admin.types.list_assignments_request
    import capo_kiro_admin.types.list_assignments_response
    import capo_kiro_admin.types.list_credit_purchases_request
    import capo_kiro_admin.types.list_credit_purchases_response
    import capo_kiro_admin.types.list_groups_request
    import capo_kiro_admin.types.list_groups_response
    import capo_kiro_admin.types.list_profiles_request
    import capo_kiro_admin.types.list_profiles_response
    import capo_kiro_admin.types.list_usage_limits_request
    import capo_kiro_admin.types.list_usage_limits_response
    import capo_kiro_admin.types.list_users_request
    import capo_kiro_admin.types.list_users_response
    import capo_kiro_admin.types.principal_id
    import capo_kiro_admin.types.principal_type
    import capo_kiro_admin.types.profile
    import capo_kiro_admin.types.profile_arn
    import capo_kiro_admin.types.profile_description
    import capo_kiro_admin.types.profile_name
    import capo_kiro_admin.types.profile_or_credit_pool_arn
    import capo_kiro_admin.types.reference_tracker_configuration
    import capo_kiro_admin.types.resource_arn
    import capo_kiro_admin.types.resource_type
    import capo_kiro_admin.types.set_usage_limit_request
    import capo_kiro_admin.types.set_usage_limit_response
    import capo_kiro_admin.types.subscription_type
    import capo_kiro_admin.types.tag_list
    import capo_kiro_admin.types.update_assignment_request
    import capo_kiro_admin.types.update_assignment_response
    import capo_kiro_admin.types.update_profile_request
    import capo_kiro_admin.types.update_profile_response
    import capo_kiro_admin.types.usage_limit_scope
    import capo_kiro_admin.types.usage_limit_summary
    import capo_kiro_admin.types.user


class AsyncKiroAdminClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    protocol: Literal["awsJson1_0", "rpcv2Cbor"]
    region: str | None
    endpoint: str | None
    use_dual_stack: bool | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncKiroAdminClient:
    """A client for the ``KiroAdmin`` service.

    Args:
        http_handler: HTTP handler for sending requests. If not provided, creates a default handler.
        operation_interceptors: Interceptors that wrap every operation call. If not provided, defaults to an empty list.
        retry_max_attempts: Maximum number of times to retry a failed operation. Defaults to 3.
        retry_mode: ``"standard"`` (the default) or ``"adaptive"``, which also slows the whole client down when the service throttles it.
        protocol: The wire protocol to call the service with. ``"rpcv2Cbor"`` needs the ``cbor`` extra.
        region: The value of the ``AWS::Region`` endpoint parameter.
        endpoint: The value of the ``SDK::Endpoint`` endpoint parameter.
        use_dual_stack: The value of the ``AWS::UseDualStack`` endpoint parameter.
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
        endpoint: str | None = None,
        use_dual_stack: bool | None = None,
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
        self._config = AsyncKiroAdminClientConfig(
            {
                "operation_interceptors": operation_interceptors or [],
                "retry_max_attempts": retry_max_attempts,
                "retry_mode": retry_mode,
                "protocol": protocol,
                "region": region,
                "endpoint": endpoint,
                "use_dual_stack": use_dual_stack,
                "credentials_provider": resolved_credentials_provider,
                "anonymous": anonymous,
            }
        )

        # resources
        self.assignment_operations = AsyncAssignmentOperations(self)
        self.credit_pool_operations = AsyncCreditPoolOperations(self)
        self.group_operations = AsyncGroupOperations(self)
        self.payment_model_operations = AsyncPaymentModelOperations(self)
        self.profile_operations = AsyncProfileOperations(self)
        self.user_operations = AsyncUserOperations(self)

    def _operation_options(
        self,
        config_overrides: Optional[AsyncKiroAdminClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncKiroAdminClientConfig = config_overrides or {}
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
            endpoint=overrides.get("endpoint", self._config.get("endpoint")),
            use_dual_stack=overrides.get(
                "use_dual_stack", self._config.get("use_dual_stack")
            ),
            credentials_provider=overrides.get(
                "credentials_provider", self._config.get("credentials_provider")
            ),
            anonymous=overrides.get("anonymous", self._config.get("anonymous")),
        )
        return interceptors_, options_

    async def create_assignment(
        self,
        *,
        config_overrides: Optional[AsyncKiroAdminClientConfig] = None,
        principal_id: Optional["capo_kiro_admin.types.principal_id.PrincipalId"] = None,
        principal_type: Optional[
            "capo_kiro_admin.types.principal_type.PrincipalType"
        ] = None,
        subscription_type: Optional[
            "capo_kiro_admin.types.subscription_type.SubscriptionType"
        ] = None,
        assignment_type: Optional[
            "capo_kiro_admin.types.assignment_type.AssignmentType"
        ] = None,
    ) -> "capo_kiro_admin.types.create_assignment_response.CreateAssignmentResponse":
        """Subscribes a user or group to a Kiro subscription tier, or adds a user or group to your account's credit pool. To subscribe a user or group, set `subscriptionType` to a Kiro tier. To add a user or group to the credit pool, set `subscriptionType` to `CREDIT_POOL`. To create the credit pool, set `assignmentType` to `CREATE_POOL` and `subscriptionType` to `CREDIT_POOL`, and omit `principalId` and `principalType`.

        Args:
            principal_id (str, optional): The ID of the user or group. Required unless `assignmentType` is `CREATE_POOL`.
            principal_type (capo_kiro_admin.types.principal_type.PrincipalType, optional): Whether `principalId` is a user or a group. Required unless `assignmentType` is `CREATE_POOL`.
            subscription_type (capo_kiro_admin.types.subscription_type.SubscriptionType, optional): The Kiro subscription tier to assign, or `CREDIT_POOL` to add the user or group to the credit pool.
            assignment_type (capo_kiro_admin.types.assignment_type.AssignmentType, optional): The type of request. The default is `ASSIGN_PRINCIPAL`. - `ASSIGN_PRINCIPAL` - Subscribes a user or group, or adds them to the credit pool. - `CREATE_POOL` - Creates the credit pool. Use with `subscriptionType` set to `CREDIT_POOL`, and don't specify a user or group.

        Raises:
            capo_kiro_admin.errors.throttling_exception.ThrottlingException: The request was denied because of request throttling.
            capo_kiro_admin.errors.access_denied_exception.AccessDeniedException: You don't have sufficient access to perform this action.
            capo_kiro_admin.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource.
            capo_kiro_admin.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_kiro_admin.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource doesn't exist.
            capo_kiro_admin.errors.validation_exception.ValidationException: The input fails to satisfy the constraints specified by the service.
            capo_kiro_admin.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Subscribe a user to Kiro Pro
            Subscribes a user to the Kiro Pro tier.

            >>> await client.create_assignment(principal_id='a1b2c3d4-5678-90ab-cdef-111122223333', principal_type='USER', subscription_type='KIRO_PRO')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kiro_admin.types.create_assignment_request.CreateAssignmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_kiro_admin.types.create_assignment_response.CreateAssignmentResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.create_assignment

                (
                    output,
                    http_response,
                ) = await capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.create_assignment.async_create_assignment(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.create_assignment

                (
                    output,
                    http_response,
                ) = await capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.create_assignment.async_create_assignment(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateAssignment")
        )
        input_: capo_kiro_admin.types.create_assignment_request.CreateAssignmentRequest = {}
        if principal_id is not None:
            input_["principal_id"] = principal_id
        if principal_type is not None:
            input_["principal_type"] = principal_type
        if subscription_type is not None:
            input_["subscription_type"] = subscription_type
        if assignment_type is not None:
            input_["assignment_type"] = assignment_type

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_assignment(
        self,
        *,
        config_overrides: Optional[AsyncKiroAdminClientConfig] = None,
        principal_id: Optional["capo_kiro_admin.types.principal_id.PrincipalId"] = None,
        principal_type: Optional[
            "capo_kiro_admin.types.principal_type.PrincipalType"
        ] = None,
        deletion_mode: Optional[
            "capo_kiro_admin.types.deletion_mode.DeletionMode"
        ] = None,
        subscription_type: Optional[
            "capo_kiro_admin.types.subscription_type.SubscriptionType"
        ] = None,
        deletion_scope: Optional[
            "capo_kiro_admin.types.deletion_scope.DeletionScope"
        ] = None,
    ) -> "capo_kiro_admin.types.delete_assignment_response.DeleteAssignmentResponse":
        """Unsubscribes a user or group from Kiro, or removes them from the credit pool when `subscriptionType` is `CREDIT_POOL`. Use `deletionMode` to choose whether access ends now or at the end of the billing period.

        Args:
            principal_id (str, optional): The ID of the user or group. Required unless `deletionScope` is `RECONCILE_STALE`.
            principal_type (capo_kiro_admin.types.principal_type.PrincipalType, optional): Whether `principalId` is a user or a group. Required unless `deletionScope` is `RECONCILE_STALE`.
            deletion_mode (capo_kiro_admin.types.deletion_mode.DeletionMode, optional): When access ends. - `IMMEDIATE` - Access ends now. Billing continues to the end of the billing period. - `END_OF_PERIOD` - Access and billing both end at the end of the billing period.
            subscription_type (capo_kiro_admin.types.subscription_type.SubscriptionType, optional): The subscription type of the assignment to delete. Use `CREDIT_POOL` to remove the user or group from the credit pool.
            deletion_scope (capo_kiro_admin.types.deletion_scope.DeletionScope, optional): The scope of the request. The default is `PRINCIPAL`. - `PRINCIPAL` - Deletes the assignment for `principalId`. - `RECONCILE_STALE` - Removes the IAM Identity Center application assignments of users and groups in the profile that no longer have a Kiro subscription. Don't specify `principalId` or `principalType`.

        Raises:
            capo_kiro_admin.errors.throttling_exception.ThrottlingException: The request was denied because of request throttling.
            capo_kiro_admin.errors.access_denied_exception.AccessDeniedException: You don't have sufficient access to perform this action.
            capo_kiro_admin.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource.
            capo_kiro_admin.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_kiro_admin.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource doesn't exist.
            capo_kiro_admin.errors.validation_exception.ValidationException: The input fails to satisfy the constraints specified by the service.
            capo_kiro_admin.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Unsubscribe a user
            Removes the subscription of a user at the end of the current billing period.

            >>> await client.delete_assignment(principal_id='a1b2c3d4-5678-90ab-cdef-111122223333', principal_type='USER', deletion_mode='END_OF_PERIOD')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kiro_admin.types.delete_assignment_request.DeleteAssignmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_kiro_admin.types.delete_assignment_response.DeleteAssignmentResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.delete_assignment

                (
                    output,
                    http_response,
                ) = await capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.delete_assignment.async_delete_assignment(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.delete_assignment

                (
                    output,
                    http_response,
                ) = await capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.delete_assignment.async_delete_assignment(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteAssignment")
        )
        input_: capo_kiro_admin.types.delete_assignment_request.DeleteAssignmentRequest = {}
        if principal_id is not None:
            input_["principal_id"] = principal_id
        if principal_type is not None:
            input_["principal_type"] = principal_type
        if deletion_mode is not None:
            input_["deletion_mode"] = deletion_mode
        if subscription_type is not None:
            input_["subscription_type"] = subscription_type
        if deletion_scope is not None:
            input_["deletion_scope"] = deletion_scope

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_assignments(
        self,
        *,
        assignment_category: "capo_kiro_admin.types.assignment_category.AssignmentCategory",
        config_overrides: Optional[AsyncKiroAdminClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_kiro_admin.types.base64_encoded_pagination_token.Base64EncodedPaginationToken"
        ] = None,
    ) -> "capo_kiro_admin.types.list_assignments_response.ListAssignmentsResponse":
        """Lists the users and groups subscribed to a Kiro tier, or the users and groups in your account's credit pool. Set `assignmentCategory` to `SUBSCRIPTION` to list subscribed users and groups across all Kiro tiers. Set it to `CREDIT_POOL` to list the users and groups in the credit pool. The results are the assignments you created with CreateAssignment. A group is listed once, not expanded into its members.

        Args:
            assignment_category (capo_kiro_admin.types.assignment_category.AssignmentCategory): Which assignments to list: subscriptions to a Kiro tier, or credit pool assignments.
            max_results (int, optional): The maximum number of results to return in one response. The response can contain fewer results even when more are available; use `nextToken` to get them.
            next_token (str, optional): The token for the next page of results, from the `nextToken` of a previous response. Use the same filter values as the request that returned the token.

        Raises:
            capo_kiro_admin.errors.throttling_exception.ThrottlingException: The request was denied because of request throttling.
            capo_kiro_admin.errors.access_denied_exception.AccessDeniedException: You don't have sufficient access to perform this action.
            capo_kiro_admin.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_kiro_admin.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource doesn't exist.
            capo_kiro_admin.errors.validation_exception.ValidationException: The input fails to satisfy the constraints specified by the service.
            capo_kiro_admin.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List subscriptions
            Lists the users and groups that have a Kiro subscription.

            >>> await client.list_assignments(assignment_category='SUBSCRIPTION', max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kiro_admin.types.list_assignments_request.ListAssignmentsRequest]",
        ) -> AsyncOperationResponse[
            "capo_kiro_admin.types.list_assignments_response.ListAssignmentsResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.list_assignments

                (
                    output,
                    http_response,
                ) = await capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.list_assignments.async_list_assignments(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.list_assignments

                (
                    output,
                    http_response,
                ) = await capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.list_assignments.async_list_assignments(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAssignments")
        )
        input_: capo_kiro_admin.types.list_assignments_request.ListAssignmentsRequest = {
            "assignment_category": assignment_category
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

    async def iter_list_assignments(
        self,
        *,
        assignment_category: "capo_kiro_admin.types.assignment_category.AssignmentCategory",
        config_overrides: Optional[AsyncKiroAdminClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_kiro_admin.types.base64_encoded_pagination_token.Base64EncodedPaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_kiro_admin.types.assignment_summary.AssignmentSummary]":
        _token = next_token
        while True:
            _response = await self.list_assignments(
                config_overrides=config_overrides,
                assignment_category=assignment_category,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("assignments",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def update_assignment(
        self,
        *,
        principal_id: "capo_kiro_admin.types.principal_id.PrincipalId",
        principal_type: "capo_kiro_admin.types.principal_type.PrincipalType",
        config_overrides: Optional[AsyncKiroAdminClientConfig] = None,
        subscription_type: Optional[
            "capo_kiro_admin.types.subscription_type.SubscriptionType"
        ] = None,
    ) -> "capo_kiro_admin.types.update_assignment_response.UpdateAssignmentResponse":
        """Changes the Kiro subscription tier of a user or group that already has a Kiro subscription.

        Args:
            principal_id (str): The ID of the user or group.
            principal_type (capo_kiro_admin.types.principal_type.PrincipalType): Whether `principalId` is a user or a group.
            subscription_type (capo_kiro_admin.types.subscription_type.SubscriptionType, optional): The new Kiro subscription tier.

        Raises:
            capo_kiro_admin.errors.throttling_exception.ThrottlingException: The request was denied because of request throttling.
            capo_kiro_admin.errors.access_denied_exception.AccessDeniedException: You don't have sufficient access to perform this action.
            capo_kiro_admin.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource.
            capo_kiro_admin.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_kiro_admin.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource doesn't exist.
            capo_kiro_admin.errors.validation_exception.ValidationException: The input fails to satisfy the constraints specified by the service.
            capo_kiro_admin.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Change the tier of a user
            Moves a subscribed user to the Kiro Pro+ tier.

            >>> await client.update_assignment(principal_id='a1b2c3d4-5678-90ab-cdef-111122223333', principal_type='USER', subscription_type='KIRO_PRO_PLUS')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kiro_admin.types.update_assignment_request.UpdateAssignmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_kiro_admin.types.update_assignment_response.UpdateAssignmentResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.update_assignment

                (
                    output,
                    http_response,
                ) = await capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.update_assignment.async_update_assignment(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.update_assignment

                (
                    output,
                    http_response,
                ) = await capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.update_assignment.async_update_assignment(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateAssignment")
        )
        input_: capo_kiro_admin.types.update_assignment_request.UpdateAssignmentRequest = {
            "principal_id": principal_id,
            "principal_type": principal_type,
        }
        if subscription_type is not None:
            input_["subscription_type"] = subscription_type

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_credit_purchases(
        self,
        *,
        config_overrides: Optional[AsyncKiroAdminClientConfig] = None,
        status: Optional[
            "capo_kiro_admin.types.credit_purchase_status.CreditPurchaseStatus"
        ] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_kiro_admin.types.base64_encoded_pagination_token.Base64EncodedPaginationToken"
        ] = None,
    ) -> "capo_kiro_admin.types.list_credit_purchases_response.ListCreditPurchasesResponse":
        """Lists the credit purchases for the credit pool.

        Args:
            status (capo_kiro_admin.types.credit_purchase_status.CreditPurchaseStatus, optional): Return only purchases with this status.
            max_results (int, optional): The maximum number of results to return in one response. The response can contain fewer results even when more are available; use `nextToken` to get them.
            next_token (str, optional): The token for the next page of results, from the `nextToken` of a previous response. Use the same filter values as the request that returned the token.

        Raises:
            capo_kiro_admin.errors.throttling_exception.ThrottlingException: The request was denied because of request throttling.
            capo_kiro_admin.errors.access_denied_exception.AccessDeniedException: You don't have sufficient access to perform this action.
            capo_kiro_admin.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_kiro_admin.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource doesn't exist.
            capo_kiro_admin.errors.validation_exception.ValidationException: The input fails to satisfy the constraints specified by the service.
            capo_kiro_admin.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List active credit purchases
            Lists the credit purchases that are still active.

            >>> await client.list_credit_purchases(status='ACTIVE', max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kiro_admin.types.list_credit_purchases_request.ListCreditPurchasesRequest]",
        ) -> AsyncOperationResponse[
            "capo_kiro_admin.types.list_credit_purchases_response.ListCreditPurchasesResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.list_credit_purchases

                (
                    output,
                    http_response,
                ) = await capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.list_credit_purchases.async_list_credit_purchases(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.list_credit_purchases

                (
                    output,
                    http_response,
                ) = await capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.list_credit_purchases.async_list_credit_purchases(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListCreditPurchases")
        )
        input_: capo_kiro_admin.types.list_credit_purchases_request.ListCreditPurchasesRequest = {}
        if status is not None:
            input_["status"] = status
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

    async def iter_list_credit_purchases(
        self,
        *,
        config_overrides: Optional[AsyncKiroAdminClientConfig] = None,
        status: Optional[
            "capo_kiro_admin.types.credit_purchase_status.CreditPurchaseStatus"
        ] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_kiro_admin.types.base64_encoded_pagination_token.Base64EncodedPaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_kiro_admin.types.credit_purchase.CreditPurchase]":
        _token = next_token
        while True:
            _response = await self.list_credit_purchases(
                config_overrides=config_overrides,
                status=status,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("credit_purchases",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_usage_limits(
        self,
        *,
        config_overrides: Optional[AsyncKiroAdminClientConfig] = None,
        scope: Optional[
            "capo_kiro_admin.types.usage_limit_scope.UsageLimitScope"
        ] = None,
        scope_id: Optional[str] = None,
        resource_type: Optional[
            "capo_kiro_admin.types.resource_type.ResourceType"
        ] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_kiro_admin.types.base64_encoded_pagination_token.Base64EncodedPaginationToken"
        ] = None,
    ) -> "capo_kiro_admin.types.list_usage_limits_response.ListUsageLimitsResponse":
        """Lists the credit usage limits set for the credit pool, its groups, and its users. Each limit is the one currently in effect for its scope.

        Args:
            scope (capo_kiro_admin.types.usage_limit_scope.UsageLimitScope, optional): Return only limits set at this scope. If you don't specify a scope, the response includes limits at every scope.
            scope_id (str, optional): Return only the limit for this ID: your AWS account ID for `POOL`, the group ID for `GROUP`, or the user ID for `USER`. Use with `scope`.
            resource_type (capo_kiro_admin.types.resource_type.ResourceType, optional): Return only limits on this resource. If you don't specify a resource type, the response includes limits on every resource.
            max_results (int, optional): The maximum number of results to return in one response. The response can contain fewer results even when more are available; use `nextToken` to get them.
            next_token (str, optional): The token for the next page of results, from the `nextToken` of a previous response. Use the same filter values as the request that returned the token.

        Raises:
            capo_kiro_admin.errors.throttling_exception.ThrottlingException: The request was denied because of request throttling.
            capo_kiro_admin.errors.access_denied_exception.AccessDeniedException: You don't have sufficient access to perform this action.
            capo_kiro_admin.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_kiro_admin.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource doesn't exist.
            capo_kiro_admin.errors.validation_exception.ValidationException: The input fails to satisfy the constraints specified by the service.
            capo_kiro_admin.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List the usage limits of the credit pool
            Lists the credit usage limits that apply to the credit pool.

            >>> await client.list_usage_limits(scope='POOL', max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kiro_admin.types.list_usage_limits_request.ListUsageLimitsRequest]",
        ) -> AsyncOperationResponse[
            "capo_kiro_admin.types.list_usage_limits_response.ListUsageLimitsResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.list_usage_limits

                (
                    output,
                    http_response,
                ) = await capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.list_usage_limits.async_list_usage_limits(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.list_usage_limits

                (
                    output,
                    http_response,
                ) = await capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.list_usage_limits.async_list_usage_limits(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListUsageLimits")
        )
        input_: capo_kiro_admin.types.list_usage_limits_request.ListUsageLimitsRequest = {}
        if scope is not None:
            input_["scope"] = scope
        if scope_id is not None:
            input_["scope_id"] = scope_id
        if resource_type is not None:
            input_["resource_type"] = resource_type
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

    async def iter_list_usage_limits(
        self,
        *,
        config_overrides: Optional[AsyncKiroAdminClientConfig] = None,
        scope: Optional[
            "capo_kiro_admin.types.usage_limit_scope.UsageLimitScope"
        ] = None,
        scope_id: Optional[str] = None,
        resource_type: Optional[
            "capo_kiro_admin.types.resource_type.ResourceType"
        ] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_kiro_admin.types.base64_encoded_pagination_token.Base64EncodedPaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_kiro_admin.types.usage_limit_summary.UsageLimitSummary]":
        _token = next_token
        while True:
            _response = await self.list_usage_limits(
                config_overrides=config_overrides,
                scope=scope,
                scope_id=scope_id,
                resource_type=resource_type,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("usage_limits",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def set_usage_limit(
        self,
        *,
        scope: "capo_kiro_admin.types.usage_limit_scope.UsageLimitScope",
        scope_id: str,
        resource_type: "capo_kiro_admin.types.resource_type.ResourceType",
        config_overrides: Optional[AsyncKiroAdminClientConfig] = None,
        usage_limit: Optional[float] = None,
        client_token: Optional[
            "capo_kiro_admin.types.idempotency_token.IdempotencyToken"
        ] = None,
    ) -> "capo_kiro_admin.types.set_usage_limit_response.SetUsageLimitResponse":
        """Sets or removes a credit usage limit for the credit pool, a group, or a user.

        Args:
            scope (capo_kiro_admin.types.usage_limit_scope.UsageLimitScope): What the limit applies to.
            scope_id (str): The ID of what the limit applies to: your AWS account ID for `POOL`, the group ID for `GROUP`, or the user ID for `USER`.
            resource_type (capo_kiro_admin.types.resource_type.ResourceType): The resource to limit. Use `CREDIT`.
            usage_limit (float, optional): The limit, in credits. If you don't specify a limit, Kiro removes the existing limit for this scope.
            client_token (str, optional): A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you don't specify one, the AWS SDK generates one.

        Raises:
            capo_kiro_admin.errors.throttling_exception.ThrottlingException: The request was denied because of request throttling.
            capo_kiro_admin.errors.access_denied_exception.AccessDeniedException: You don't have sufficient access to perform this action.
            capo_kiro_admin.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_kiro_admin.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource doesn't exist.
            capo_kiro_admin.errors.validation_exception.ValidationException: The input fails to satisfy the constraints specified by the service.
            capo_kiro_admin.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Limit the credits of a user
            Sets a limit of 500 credits for a user.

            >>> await client.set_usage_limit(scope='USER', scope_id='a1b2c3d4-5678-90ab-cdef-111122223333', resource_type='CREDIT', usage_limit=500.0)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kiro_admin.types.set_usage_limit_request.SetUsageLimitRequest]",
        ) -> AsyncOperationResponse[
            "capo_kiro_admin.types.set_usage_limit_response.SetUsageLimitResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.set_usage_limit

                (
                    output,
                    http_response,
                ) = await capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.set_usage_limit.async_set_usage_limit(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.set_usage_limit

                (
                    output,
                    http_response,
                ) = await capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.set_usage_limit.async_set_usage_limit(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("SetUsageLimit")
        )
        input_: capo_kiro_admin.types.set_usage_limit_request.SetUsageLimitRequest = {
            "scope": scope,
            "scope_id": scope_id,
            "resource_type": resource_type,
        }
        if usage_limit is not None:
            input_["usage_limit"] = usage_limit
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

    async def batch_describe_groups(
        self,
        *,
        profile_arn: "capo_kiro_admin.types.profile_arn.ProfileArn",
        group_ids: "capo_kiro_admin.types.external_ids.ExternalIds",
        config_overrides: Optional[AsyncKiroAdminClientConfig] = None,
    ) -> "capo_kiro_admin.types.batch_describe_groups_response.BatchDescribeGroupsResponse":
        """Returns details for up to 50 groups in the external identity provider connected to your Kiro profile.

        Args:
            profile_arn (str): The Amazon Resource Name (ARN) of your Kiro profile.
            group_ids (list[str]): The IDs of the groups to describe, up to 50.

        Raises:
            capo_kiro_admin.errors.throttling_exception.ThrottlingException: The request was denied because of request throttling.
            capo_kiro_admin.errors.access_denied_exception.AccessDeniedException: You don't have sufficient access to perform this action.
            capo_kiro_admin.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_kiro_admin.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource doesn't exist.
            capo_kiro_admin.errors.validation_exception.ValidationException: The input fails to satisfy the constraints specified by the service.
            capo_kiro_admin.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Describe groups by ID
            Gets the details of groups in the external identity provider.

            >>> await client.batch_describe_groups(profile_arn='arn:aws:codewhisperer:us-east-1:111122223333:profile/EXAMPLE12345', group_ids=['b2c3d4e5-6789-01ab-cdef-444455556666'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kiro_admin.types.batch_describe_groups_request.BatchDescribeGroupsRequest]",
        ) -> AsyncOperationResponse[
            "capo_kiro_admin.types.batch_describe_groups_response.BatchDescribeGroupsResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.batch_describe_groups

                (
                    output,
                    http_response,
                ) = await capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.batch_describe_groups.async_batch_describe_groups(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.batch_describe_groups

                (
                    output,
                    http_response,
                ) = await capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.batch_describe_groups.async_batch_describe_groups(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("BatchDescribeGroups")
        )
        input_: capo_kiro_admin.types.batch_describe_groups_request.BatchDescribeGroupsRequest = {
            "profile_arn": profile_arn,
            "group_ids": group_ids,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_groups(
        self,
        *,
        profile_arn: "capo_kiro_admin.types.profile_or_credit_pool_arn.ProfileOrCreditPoolArn",
        config_overrides: Optional[AsyncKiroAdminClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_kiro_admin.types.base64_encoded_pagination_token.Base64EncodedPaginationToken"
        ] = None,
    ) -> "capo_kiro_admin.types.list_groups_response.ListGroupsResponse":
        """Lists the groups in the external identity provider connected to your Kiro profile. Pass the ARN of your credit pool instead of the profile ARN to list only the groups in the credit pool. For profiles that use IAM Identity Center, use the Identity Store ListGroups operation instead.

        Args:
            profile_arn (str): The Amazon Resource Name (ARN) of your Kiro profile, or of its credit pool.
            max_results (int, optional): The maximum number of results to return in one response. The response can contain fewer results even when more are available; use `nextToken` to get them.
            next_token (str, optional): The token for the next page of results, from the `nextToken` of a previous response.

        Raises:
            capo_kiro_admin.errors.throttling_exception.ThrottlingException: The request was denied because of request throttling.
            capo_kiro_admin.errors.access_denied_exception.AccessDeniedException: You don't have sufficient access to perform this action.
            capo_kiro_admin.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_kiro_admin.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource doesn't exist.
            capo_kiro_admin.errors.validation_exception.ValidationException: The input fails to satisfy the constraints specified by the service.
            capo_kiro_admin.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List the groups in your identity provider
            Lists the groups in the external identity provider connected to a Kiro profile.

            >>> await client.list_groups(profile_arn='arn:aws:codewhisperer:us-east-1:111122223333:profile/EXAMPLE12345', max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kiro_admin.types.list_groups_request.ListGroupsRequest]",
        ) -> AsyncOperationResponse[
            "capo_kiro_admin.types.list_groups_response.ListGroupsResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.list_groups

                (
                    output,
                    http_response,
                ) = await capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.list_groups.async_list_groups(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.list_groups

                (
                    output,
                    http_response,
                ) = await capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.list_groups.async_list_groups(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListGroups")
        )
        input_: capo_kiro_admin.types.list_groups_request.ListGroupsRequest = {
            "profile_arn": profile_arn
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

    async def iter_list_groups(
        self,
        *,
        profile_arn: "capo_kiro_admin.types.profile_or_credit_pool_arn.ProfileOrCreditPoolArn",
        config_overrides: Optional[AsyncKiroAdminClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_kiro_admin.types.base64_encoded_pagination_token.Base64EncodedPaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_kiro_admin.types.group.Group]":
        _token = next_token
        while True:
            _response = await self.list_groups(
                config_overrides=config_overrides,
                profile_arn=profile_arn,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("groups",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_payment_model_eligibility(
        self, *, config_overrides: Optional[AsyncKiroAdminClientConfig] = None
    ) -> "capo_kiro_admin.types.get_payment_model_eligibility_response.GetPaymentModelEligibilityResponse":
        """Returns whether your account uses, or would use, a prepaid or postpaid credit pool. Also returns whether another account pays for your account (for example, a member account in consolidated billing), whether credit pooling is available for your account's seller of record, and whether your account can add individual Kiro subscriptions. The result always applies to the account that makes the request.

        Raises:
            capo_kiro_admin.errors.throttling_exception.ThrottlingException: The request was denied because of request throttling.
            capo_kiro_admin.errors.access_denied_exception.AccessDeniedException: You don't have sufficient access to perform this action.
            capo_kiro_admin.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_kiro_admin.errors.validation_exception.ValidationException: The input fails to satisfy the constraints specified by the service.
            capo_kiro_admin.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Check the payment model
            Checks which payment model your account can use for a credit pool.

            >>> await client.get_payment_model_eligibility()
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kiro_admin.types.get_payment_model_eligibility_request.GetPaymentModelEligibilityRequest]",
        ) -> AsyncOperationResponse[
            "capo_kiro_admin.types.get_payment_model_eligibility_response.GetPaymentModelEligibilityResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.get_payment_model_eligibility

                (
                    output,
                    http_response,
                ) = await capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.get_payment_model_eligibility.async_get_payment_model_eligibility(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.get_payment_model_eligibility

                (
                    output,
                    http_response,
                ) = await capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.get_payment_model_eligibility.async_get_payment_model_eligibility(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetPaymentModelEligibility")
        )
        input_: capo_kiro_admin.types.get_payment_model_eligibility_request.GetPaymentModelEligibilityRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_profile(
        self,
        *,
        identity_source: "capo_kiro_admin.types.identity_source.IdentitySource",
        profile_name: "capo_kiro_admin.types.profile_name.ProfileName",
        reference_tracker_configuration: "capo_kiro_admin.types.reference_tracker_configuration.ReferenceTrackerConfiguration",
        config_overrides: Optional[AsyncKiroAdminClientConfig] = None,
        description: Optional[
            "capo_kiro_admin.types.profile_description.ProfileDescription"
        ] = None,
        client_token: Optional[
            "capo_kiro_admin.types.idempotency_token.IdempotencyToken"
        ] = None,
        kms_key_arn: Optional["capo_kiro_admin.types.resource_arn.ResourceArn"] = None,
        tags: Optional["capo_kiro_admin.types.tag_list.TagList"] = None,
    ) -> "capo_kiro_admin.types.create_profile_response.CreateProfileResponse":
        """Creates a Kiro profile, which you can then use to give the users and groups of an identity source access to Kiro. Creation is asynchronous: the profile status is `CREATING` until it is `ACTIVE` or `CREATE_FAILED`. An account can have one profile.

        Args:
            identity_source (capo_kiro_admin.types.identity_source.IdentitySource): The identity source whose users and groups can use Kiro through this profile.
            profile_name (str): The name of the profile.
            description (str, optional): A description of the profile.
            reference_tracker_configuration (capo_kiro_admin.types.reference_tracker_configuration.ReferenceTrackerConfiguration): The configuration for code suggestions that match publicly available code.
            client_token (str, optional): A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you retry a request with the same client token within 8 hours, Kiro returns the profile that the first request created. If you reuse the token with a different identity source, profile name, or reference tracker configuration, the request fails with a `ConflictException`. If you don't specify a client token, the AWS SDK generates one.
            kms_key_arn (str, optional): The Amazon Resource Name (ARN) of a customer managed AWS KMS key that Kiro uses to encrypt the profile's data. Specify a key ARN, not a key ID, alias name, or alias ARN. If you don't specify a key, Kiro uses an AWS owned key.
            tags (list[capo_kiro_admin.types.tag.Tag], optional): The tags to attach to the profile. Each tag is a key-value pair.

        Raises:
            capo_kiro_admin.errors.throttling_exception.ThrottlingException: The request was denied because of request throttling.
            capo_kiro_admin.errors.access_denied_exception.AccessDeniedException: You don't have sufficient access to perform this action.
            capo_kiro_admin.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource.
            capo_kiro_admin.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_kiro_admin.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource doesn't exist.
            capo_kiro_admin.errors.validation_exception.ValidationException: The input fails to satisfy the constraints specified by the service.
            capo_kiro_admin.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create a profile that uses IAM Identity Center
            Creates a Kiro profile that uses an IAM Identity Center instance as its identity source.

            >>> await client.create_profile(profile_name='ExampleProfile', description='Kiro profile for the engineering organization', identity_source={'ssoIdentitySource': {'instanceArn': 'arn:aws:sso:::instance/ssoins-1234567890abcdef', 'ssoRegion': 'us-east-1'}}, reference_tracker_configuration={'recommendationsWithReferences': 'ALLOW'})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kiro_admin.types.create_profile_request.CreateProfileRequest]",
        ) -> AsyncOperationResponse[
            "capo_kiro_admin.types.create_profile_response.CreateProfileResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.create_profile

                (
                    output,
                    http_response,
                ) = await capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.create_profile.async_create_profile(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.create_profile

                (
                    output,
                    http_response,
                ) = await capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.create_profile.async_create_profile(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_kiro_admin.types.create_profile_request.CreateProfileRequest",
        ) -> dict[str, Any]:
            import capo_kiro_admin.types.create_profile_request

            return capo_kiro_admin.types.create_profile_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateProfile", redact_input=_redact_input),
        )
        input_: capo_kiro_admin.types.create_profile_request.CreateProfileRequest = {
            "identity_source": identity_source,
            "profile_name": profile_name,
            "reference_tracker_configuration": reference_tracker_configuration,
        }
        if description is not None:
            input_["description"] = description
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if kms_key_arn is not None:
            input_["kms_key_arn"] = kms_key_arn
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_profile(
        self,
        *,
        profile_arn: "capo_kiro_admin.types.profile_arn.ProfileArn",
        config_overrides: Optional[AsyncKiroAdminClientConfig] = None,
    ) -> "capo_kiro_admin.types.delete_profile_response.DeleteProfileResponse":
        """Deletes a Kiro profile, its subscriptions and credit pool, and, for a profile that uses IAM Identity Center, the application that Kiro created for it. Deletion is asynchronous: the profile status is `DELETING` until the profile is removed or `DELETE_FAILED`.

        Args:
            profile_arn (str): The Amazon Resource Name (ARN) of the profile to delete.

        Raises:
            capo_kiro_admin.errors.throttling_exception.ThrottlingException: The request was denied because of request throttling.
            capo_kiro_admin.errors.access_denied_exception.AccessDeniedException: You don't have sufficient access to perform this action.
            capo_kiro_admin.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource.
            capo_kiro_admin.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_kiro_admin.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource doesn't exist.
            capo_kiro_admin.errors.validation_exception.ValidationException: The input fails to satisfy the constraints specified by the service.
            capo_kiro_admin.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete a profile
            Deletes a Kiro profile.

            >>> await client.delete_profile(profile_arn='arn:aws:codewhisperer:us-east-1:111122223333:profile/EXAMPLE12345')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kiro_admin.types.delete_profile_request.DeleteProfileRequest]",
        ) -> AsyncOperationResponse[
            "capo_kiro_admin.types.delete_profile_response.DeleteProfileResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.delete_profile

                (
                    output,
                    http_response,
                ) = await capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.delete_profile.async_delete_profile(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.delete_profile

                (
                    output,
                    http_response,
                ) = await capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.delete_profile.async_delete_profile(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteProfile")
        )
        input_: capo_kiro_admin.types.delete_profile_request.DeleteProfileRequest = {
            "profile_arn": profile_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_profiles(
        self,
        *,
        config_overrides: Optional[AsyncKiroAdminClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_kiro_admin.types.base64_encoded_pagination_token.Base64EncodedPaginationToken"
        ] = None,
    ) -> "capo_kiro_admin.types.list_profiles_response.ListProfilesResponse":
        """Lists one or more Kiro profiles that you have created.

        Args:
            max_results (int, optional): The maximum number of results to return in one response.
            next_token (str, optional): The token for the next page of results, from the previous response.

        Raises:
            capo_kiro_admin.errors.throttling_exception.ThrottlingException: The request was denied because of request throttling.
            capo_kiro_admin.errors.access_denied_exception.AccessDeniedException: You don't have sufficient access to perform this action.
            capo_kiro_admin.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_kiro_admin.errors.validation_exception.ValidationException: The input fails to satisfy the constraints specified by the service.
            capo_kiro_admin.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List the profiles in your account
            Lists the Kiro profiles in your account.

            >>> await client.list_profiles(max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kiro_admin.types.list_profiles_request.ListProfilesRequest]",
        ) -> AsyncOperationResponse[
            "capo_kiro_admin.types.list_profiles_response.ListProfilesResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.list_profiles

                (
                    output,
                    http_response,
                ) = await capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.list_profiles.async_list_profiles(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.list_profiles

                (
                    output,
                    http_response,
                ) = await capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.list_profiles.async_list_profiles(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_kiro_admin.types.list_profiles_response.ListProfilesResponse",
        ) -> dict[str, Any]:
            import capo_kiro_admin.types.list_profiles_response

            return capo_kiro_admin.types.list_profiles_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListProfiles", redact_output=_redact_output),
        )
        input_: capo_kiro_admin.types.list_profiles_request.ListProfilesRequest = {}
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

    async def iter_list_profiles(
        self,
        *,
        config_overrides: Optional[AsyncKiroAdminClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_kiro_admin.types.base64_encoded_pagination_token.Base64EncodedPaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_kiro_admin.types.profile.Profile]":
        _token = next_token
        while True:
            _response = await self.list_profiles(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("profiles",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def wait_until_profile_active(
        self,
        *,
        max_wait_time: float,
        min_delay: float = 2,
        max_delay: float = 120,
        config_overrides: Optional[AsyncKiroAdminClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_kiro_admin.types.base64_encoded_pagination_token.Base64EncodedPaginationToken"
        ] = None,
    ) -> "capo_kiro_admin.types.list_profiles_response.ListProfilesResponse":
        """Waits until the account's Kiro profile is ACTIVE. An account has at most one Kiro profile, so the waiter checks the status of the profile that ListProfiles returns. The waiter fails if the profile is CREATE_FAILED, UPDATE_FAILED, DELETING, or DELETE_FAILED. While ListProfiles returns no profile, the waiter keeps polling until it times out.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            max_results (int, optional): The maximum number of results to return in one response.
            next_token (str, optional): The token for the next page of results, from the previous response.
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_kiro_admin.types.list_profiles_response.ListProfilesResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.list_profiles(  # noqa: F841
                    config_overrides=config_overrides,
                    max_results=max_results,
                    next_token=next_token,
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("profiles[].status", op_output),
                "allStringEquals",
                "ACTIVE",
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("profiles[].status", op_output),
                "anyStringEquals",
                "CREATE_FAILED",
            ):
                raise WaiterFailedError(
                    "profile_active",
                    "output profiles[].status anyStringEquals CREATE_FAILED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("profiles[].status", op_output),
                "anyStringEquals",
                "UPDATE_FAILED",
            ):
                raise WaiterFailedError(
                    "profile_active",
                    "output profiles[].status anyStringEquals UPDATE_FAILED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("profiles[].status", op_output),
                "anyStringEquals",
                "DELETING",
            ):
                raise WaiterFailedError(
                    "profile_active",
                    "output profiles[].status anyStringEquals DELETING (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("profiles[].status", op_output),
                "anyStringEquals",
                "DELETE_FAILED",
            ):
                raise WaiterFailedError(
                    "profile_active",
                    "output profiles[].status anyStringEquals DELETE_FAILED (state=failure)",
                )
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("profile_active", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def update_profile(
        self,
        *,
        profile_arn: "capo_kiro_admin.types.profile_arn.ProfileArn",
        config_overrides: Optional[AsyncKiroAdminClientConfig] = None,
        profile_name: Optional["capo_kiro_admin.types.profile_name.ProfileName"] = None,
        description: Optional[
            "capo_kiro_admin.types.profile_description.ProfileDescription"
        ] = None,
        reference_tracker_configuration: Optional[
            "capo_kiro_admin.types.reference_tracker_configuration.ReferenceTrackerConfiguration"
        ] = None,
        kms_key_arn: Optional["capo_kiro_admin.types.resource_arn.ResourceArn"] = None,
    ) -> "capo_kiro_admin.types.update_profile_response.UpdateProfileResponse":
        """Updates the name, description, code reference configuration, or encryption key of a Kiro profile. The update is asynchronous: the profile status is `UPDATING` until the update finishes, and then `ACTIVE`.

        Args:
            profile_arn (str): The Amazon Resource Name (ARN) of the profile to update.
            profile_name (str, optional): The new name of the profile. If you don't specify a name, the profile keeps its current name.
            description (str, optional): The new description of the profile. If you don't specify a description, the profile keeps its current description.
            reference_tracker_configuration (capo_kiro_admin.types.reference_tracker_configuration.ReferenceTrackerConfiguration, optional): The new configuration for code suggestions that match publicly available code. If you don't specify it, the profile keeps its current configuration.
            kms_key_arn (str, optional): The Amazon Resource Name (ARN) of a customer managed AWS KMS key that Kiro uses to encrypt the profile's data. Specify a key ARN, not a key ID, alias name, or alias ARN. If you don't specify a key, Kiro uses an AWS owned key, even if the profile currently uses a customer managed key. To keep using a customer managed key, specify its ARN in every UpdateProfile request.

        Raises:
            capo_kiro_admin.errors.throttling_exception.ThrottlingException: The request was denied because of request throttling.
            capo_kiro_admin.errors.access_denied_exception.AccessDeniedException: You don't have sufficient access to perform this action.
            capo_kiro_admin.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource.
            capo_kiro_admin.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_kiro_admin.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource doesn't exist.
            capo_kiro_admin.errors.validation_exception.ValidationException: The input fails to satisfy the constraints specified by the service.
            capo_kiro_admin.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Rename a profile
            Changes the name and description of a Kiro profile.

            >>> await client.update_profile(profile_arn='arn:aws:codewhisperer:us-east-1:111122223333:profile/EXAMPLE12345', profile_name='RenamedProfile', description='Kiro profile for all engineering teams')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kiro_admin.types.update_profile_request.UpdateProfileRequest]",
        ) -> AsyncOperationResponse[
            "capo_kiro_admin.types.update_profile_response.UpdateProfileResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.update_profile

                (
                    output,
                    http_response,
                ) = await capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.update_profile.async_update_profile(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.update_profile

                (
                    output,
                    http_response,
                ) = await capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.update_profile.async_update_profile(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateProfile")
        )
        input_: capo_kiro_admin.types.update_profile_request.UpdateProfileRequest = {
            "profile_arn": profile_arn
        }
        if profile_name is not None:
            input_["profile_name"] = profile_name
        if description is not None:
            input_["description"] = description
        if reference_tracker_configuration is not None:
            input_["reference_tracker_configuration"] = reference_tracker_configuration
        if kms_key_arn is not None:
            input_["kms_key_arn"] = kms_key_arn

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def batch_describe_users(
        self,
        *,
        profile_arn: "capo_kiro_admin.types.profile_arn.ProfileArn",
        user_ids: "capo_kiro_admin.types.external_ids.ExternalIds",
        config_overrides: Optional[AsyncKiroAdminClientConfig] = None,
    ) -> (
        "capo_kiro_admin.types.batch_describe_users_response.BatchDescribeUsersResponse"
    ):
        """Returns details for up to 50 users in the external identity provider connected to your Kiro profile.

        Args:
            profile_arn (str): The Amazon Resource Name (ARN) of your Kiro profile.
            user_ids (list[str]): The IDs of the users to describe, up to 50.

        Raises:
            capo_kiro_admin.errors.throttling_exception.ThrottlingException: The request was denied because of request throttling.
            capo_kiro_admin.errors.access_denied_exception.AccessDeniedException: You don't have sufficient access to perform this action.
            capo_kiro_admin.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_kiro_admin.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource doesn't exist.
            capo_kiro_admin.errors.validation_exception.ValidationException: The input fails to satisfy the constraints specified by the service.
            capo_kiro_admin.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Describe users by ID
            Gets the details of users in the external identity provider.

            >>> await client.batch_describe_users(profile_arn='arn:aws:codewhisperer:us-east-1:111122223333:profile/EXAMPLE12345', user_ids=['a1b2c3d4-5678-90ab-cdef-111122223333'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kiro_admin.types.batch_describe_users_request.BatchDescribeUsersRequest]",
        ) -> AsyncOperationResponse[
            "capo_kiro_admin.types.batch_describe_users_response.BatchDescribeUsersResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.batch_describe_users

                (
                    output,
                    http_response,
                ) = await capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.batch_describe_users.async_batch_describe_users(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.batch_describe_users

                (
                    output,
                    http_response,
                ) = await capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.batch_describe_users.async_batch_describe_users(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_kiro_admin.types.batch_describe_users_response.BatchDescribeUsersResponse",
        ) -> dict[str, Any]:
            import capo_kiro_admin.types.batch_describe_users_response

            return (
                capo_kiro_admin.types.batch_describe_users_response._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("BatchDescribeUsers", redact_output=_redact_output),
        )
        input_: capo_kiro_admin.types.batch_describe_users_request.BatchDescribeUsersRequest = {
            "profile_arn": profile_arn,
            "user_ids": user_ids,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_users(
        self,
        *,
        profile_arn: "capo_kiro_admin.types.profile_arn.ProfileArn",
        config_overrides: Optional[AsyncKiroAdminClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_kiro_admin.types.base64_encoded_pagination_token.Base64EncodedPaginationToken"
        ] = None,
    ) -> "capo_kiro_admin.types.list_users_response.ListUsersResponse":
        """Lists the users in the external identity provider connected to your Kiro profile. For profiles that use IAM Identity Center, use the Identity Store ListUsers operation instead.

        Args:
            profile_arn (str): The Amazon Resource Name (ARN) of your Kiro profile.
            max_results (int, optional): The maximum number of results to return in one response. The response can contain fewer results even when more are available; use `nextToken` to get them.
            next_token (str, optional): The token for the next page of results, from the `nextToken` of a previous response.

        Raises:
            capo_kiro_admin.errors.throttling_exception.ThrottlingException: The request was denied because of request throttling.
            capo_kiro_admin.errors.access_denied_exception.AccessDeniedException: You don't have sufficient access to perform this action.
            capo_kiro_admin.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_kiro_admin.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource doesn't exist.
            capo_kiro_admin.errors.validation_exception.ValidationException: The input fails to satisfy the constraints specified by the service.
            capo_kiro_admin.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List the users in your identity provider
            Lists the users in the external identity provider connected to a Kiro profile.

            >>> await client.list_users(profile_arn='arn:aws:codewhisperer:us-east-1:111122223333:profile/EXAMPLE12345', max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kiro_admin.types.list_users_request.ListUsersRequest]",
        ) -> AsyncOperationResponse[
            "capo_kiro_admin.types.list_users_response.ListUsersResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.list_users

                (
                    output,
                    http_response,
                ) = await capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.list_users.async_list_users(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.list_users

                (
                    output,
                    http_response,
                ) = await capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.list_users.async_list_users(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_kiro_admin.types.list_users_response.ListUsersResponse",
        ) -> dict[str, Any]:
            import capo_kiro_admin.types.list_users_response

            return capo_kiro_admin.types.list_users_response._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListUsers", redact_output=_redact_output),
        )
        input_: capo_kiro_admin.types.list_users_request.ListUsersRequest = {
            "profile_arn": profile_arn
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

    async def iter_list_users(
        self,
        *,
        profile_arn: "capo_kiro_admin.types.profile_arn.ProfileArn",
        config_overrides: Optional[AsyncKiroAdminClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_kiro_admin.types.base64_encoded_pagination_token.Base64EncodedPaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_kiro_admin.types.user.User]":
        _token = next_token
        while True:
            _response = await self.list_users(
                config_overrides=config_overrides,
                profile_arn=profile_arn,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("users",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, exc_type: Any, exc: Any, tb: Any):
        await self._client.aclose()
