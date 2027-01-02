from __future__ import annotations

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
    import capo_kiro_admin.types.assignment_category
    import capo_kiro_admin.types.assignment_summary
    import capo_kiro_admin.types.assignment_type
    import capo_kiro_admin.types.base64_encoded_pagination_token
    import capo_kiro_admin.types.create_assignment_request
    import capo_kiro_admin.types.create_assignment_response
    import capo_kiro_admin.types.delete_assignment_request
    import capo_kiro_admin.types.delete_assignment_response
    import capo_kiro_admin.types.deletion_mode
    import capo_kiro_admin.types.deletion_scope
    import capo_kiro_admin.types.list_assignments_request
    import capo_kiro_admin.types.list_assignments_response
    import capo_kiro_admin.types.principal_id
    import capo_kiro_admin.types.principal_type
    import capo_kiro_admin.types.subscription_type
    import capo_kiro_admin.types.update_assignment_request
    import capo_kiro_admin.types.update_assignment_response
    from capo_kiro_admin._services.async_kiro_admin import (
        AsyncKiroAdminClient,
        AsyncKiroAdminClientConfig,
    )
    from capo_kiro_admin._services.kiro_admin import (
        KiroAdminClient,
        KiroAdminClientConfig,
    )


class AssignmentOperations:
    def __init__(self, service: KiroAdminClient) -> None:
        self._service = service

    def create_assignment(
        self,
        *,
        config_overrides: Optional[KiroAdminClientConfig] = None,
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

            >>> client.create_assignment(principal_id='a1b2c3d4-5678-90ab-cdef-111122223333', principal_type='USER', subscription_type='KIRO_PRO')
        """

        def _handler(
            req: "OperationRequest[capo_kiro_admin.types.create_assignment_request.CreateAssignmentRequest]",
        ) -> OperationResponse[
            "capo_kiro_admin.types.create_assignment_response.CreateAssignmentResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.create_assignment

                output, http_response = (
                    capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.create_assignment.create_assignment(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.create_assignment

                output, http_response = (
                    capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.create_assignment.create_assignment(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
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

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def delete_assignment(
        self,
        *,
        config_overrides: Optional[KiroAdminClientConfig] = None,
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

            >>> client.delete_assignment(principal_id='a1b2c3d4-5678-90ab-cdef-111122223333', principal_type='USER', deletion_mode='END_OF_PERIOD')
        """

        def _handler(
            req: "OperationRequest[capo_kiro_admin.types.delete_assignment_request.DeleteAssignmentRequest]",
        ) -> OperationResponse[
            "capo_kiro_admin.types.delete_assignment_response.DeleteAssignmentResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.delete_assignment

                output, http_response = (
                    capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.delete_assignment.delete_assignment(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.delete_assignment

                output, http_response = (
                    capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.delete_assignment.delete_assignment(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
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

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def list_assignments(
        self,
        *,
        assignment_category: "capo_kiro_admin.types.assignment_category.AssignmentCategory",
        config_overrides: Optional[KiroAdminClientConfig] = None,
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

            >>> client.list_assignments(assignment_category='SUBSCRIPTION', max_results=10)
        """

        def _handler(
            req: "OperationRequest[capo_kiro_admin.types.list_assignments_request.ListAssignmentsRequest]",
        ) -> OperationResponse[
            "capo_kiro_admin.types.list_assignments_response.ListAssignmentsResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.list_assignments

                output, http_response = (
                    capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.list_assignments.list_assignments(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.list_assignments

                output, http_response = (
                    capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.list_assignments.list_assignments(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListAssignments")
        )
        input_: capo_kiro_admin.types.list_assignments_request.ListAssignmentsRequest = {
            "assignment_category": assignment_category
        }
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

    def update_assignment(
        self,
        *,
        principal_id: "capo_kiro_admin.types.principal_id.PrincipalId",
        principal_type: "capo_kiro_admin.types.principal_type.PrincipalType",
        config_overrides: Optional[KiroAdminClientConfig] = None,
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

            >>> client.update_assignment(principal_id='a1b2c3d4-5678-90ab-cdef-111122223333', principal_type='USER', subscription_type='KIRO_PRO_PLUS')
        """

        def _handler(
            req: "OperationRequest[capo_kiro_admin.types.update_assignment_request.UpdateAssignmentRequest]",
        ) -> OperationResponse[
            "capo_kiro_admin.types.update_assignment_response.UpdateAssignmentResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.update_assignment

                output, http_response = (
                    capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.update_assignment.update_assignment(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.update_assignment

                output, http_response = (
                    capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.update_assignment.update_assignment(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("UpdateAssignment")
        )
        input_: capo_kiro_admin.types.update_assignment_request.UpdateAssignmentRequest = {
            "principal_id": principal_id,
            "principal_type": principal_type,
        }
        if subscription_type is not None:
            input_["subscription_type"] = subscription_type

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output


class AsyncAssignmentOperations:
    def __init__(self, service: AsyncKiroAdminClient) -> None:
        self._service = service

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

        interceptors_, options_ = self._service._operation_options(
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

        interceptors_, options_ = self._service._operation_options(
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

        interceptors_, options_ = self._service._operation_options(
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

        interceptors_, options_ = self._service._operation_options(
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
