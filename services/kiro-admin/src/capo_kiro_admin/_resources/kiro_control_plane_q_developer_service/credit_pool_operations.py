from __future__ import annotations

import uuid
from typing import TYPE_CHECKING, Optional

from capo_kiro_admin._services._pipeline import (
    AsyncOperationRequest,
    AsyncOperationResponse,
    OperationLogging,
    OperationRequest,
    OperationResponse,
    aexecute_pipeline,
    execute_pipeline,
)

if TYPE_CHECKING:
    import capo_kiro_admin.types.base64_encoded_pagination_token
    import capo_kiro_admin.types.credit_purchase
    import capo_kiro_admin.types.credit_purchase_status
    import capo_kiro_admin.types.idempotency_token
    import capo_kiro_admin.types.list_credit_purchases_request
    import capo_kiro_admin.types.list_credit_purchases_response
    import capo_kiro_admin.types.list_usage_limits_request
    import capo_kiro_admin.types.list_usage_limits_response
    import capo_kiro_admin.types.resource_type
    import capo_kiro_admin.types.set_usage_limit_request
    import capo_kiro_admin.types.set_usage_limit_response
    import capo_kiro_admin.types.usage_limit_scope
    import capo_kiro_admin.types.usage_limit_summary
    from capo_kiro_admin._services.async_kiro_admin import (
        AsyncKiroAdminClient,
        AsyncKiroAdminClientConfig,
    )
    from capo_kiro_admin._services.kiro_admin import (
        KiroAdminClient,
        KiroAdminClientConfig,
    )


class CreditPoolOperations:
    def __init__(self, service: KiroAdminClient) -> None:
        self._service = service

    def list_credit_purchases(
        self,
        *,
        config_overrides: Optional[KiroAdminClientConfig] = None,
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

            >>> client.list_credit_purchases(status='ACTIVE', max_results=10)
        """

        def _handler(
            req: "OperationRequest[capo_kiro_admin.types.list_credit_purchases_request.ListCreditPurchasesRequest]",
        ) -> OperationResponse[
            "capo_kiro_admin.types.list_credit_purchases_response.ListCreditPurchasesResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.list_credit_purchases

                output, http_response = (
                    capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.list_credit_purchases.list_credit_purchases(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.list_credit_purchases

                output, http_response = (
                    capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.list_credit_purchases.list_credit_purchases(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListCreditPurchases")
        )
        input_: capo_kiro_admin.types.list_credit_purchases_request.ListCreditPurchasesRequest = {}
        if status is not None:
            input_["status"] = status
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def list_usage_limits(
        self,
        *,
        config_overrides: Optional[KiroAdminClientConfig] = None,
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

            >>> client.list_usage_limits(scope='POOL', max_results=10)
        """

        def _handler(
            req: "OperationRequest[capo_kiro_admin.types.list_usage_limits_request.ListUsageLimitsRequest]",
        ) -> OperationResponse[
            "capo_kiro_admin.types.list_usage_limits_response.ListUsageLimitsResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.list_usage_limits

                output, http_response = (
                    capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.list_usage_limits.list_usage_limits(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.list_usage_limits

                output, http_response = (
                    capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.list_usage_limits.list_usage_limits(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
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

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def set_usage_limit(
        self,
        *,
        scope: "capo_kiro_admin.types.usage_limit_scope.UsageLimitScope",
        scope_id: str,
        resource_type: "capo_kiro_admin.types.resource_type.ResourceType",
        config_overrides: Optional[KiroAdminClientConfig] = None,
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

            >>> client.set_usage_limit(scope='USER', scope_id='a1b2c3d4-5678-90ab-cdef-111122223333', resource_type='CREDIT', usage_limit=500.0)
        """

        def _handler(
            req: "OperationRequest[capo_kiro_admin.types.set_usage_limit_request.SetUsageLimitRequest]",
        ) -> OperationResponse[
            "capo_kiro_admin.types.set_usage_limit_response.SetUsageLimitResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.set_usage_limit

                output, http_response = (
                    capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.set_usage_limit.set_usage_limit(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.set_usage_limit

                output, http_response = (
                    capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.set_usage_limit.set_usage_limit(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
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

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output


class AsyncCreditPoolOperations:
    def __init__(self, service: AsyncKiroAdminClient) -> None:
        self._service = service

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

        interceptors_, options_ = self._service._operation_options(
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

        interceptors_, options_ = self._service._operation_options(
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

        interceptors_, options_ = self._service._operation_options(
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
