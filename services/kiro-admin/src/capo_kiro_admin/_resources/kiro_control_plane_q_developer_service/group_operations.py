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
    import capo_kiro_admin.types.base64_encoded_pagination_token
    import capo_kiro_admin.types.batch_describe_groups_request
    import capo_kiro_admin.types.batch_describe_groups_response
    import capo_kiro_admin.types.external_ids
    import capo_kiro_admin.types.group
    import capo_kiro_admin.types.list_groups_request
    import capo_kiro_admin.types.list_groups_response
    import capo_kiro_admin.types.profile_arn
    import capo_kiro_admin.types.profile_or_credit_pool_arn
    from capo_kiro_admin._services.async_kiro_admin import (
        AsyncKiroAdminClient,
        AsyncKiroAdminClientConfig,
    )
    from capo_kiro_admin._services.kiro_admin import (
        KiroAdminClient,
        KiroAdminClientConfig,
    )


class GroupOperations:
    def __init__(self, service: KiroAdminClient) -> None:
        self._service = service

    def batch_describe_groups(
        self,
        *,
        profile_arn: "capo_kiro_admin.types.profile_arn.ProfileArn",
        group_ids: "capo_kiro_admin.types.external_ids.ExternalIds",
        config_overrides: Optional[KiroAdminClientConfig] = None,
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

            >>> client.batch_describe_groups(profile_arn='arn:aws:codewhisperer:us-east-1:111122223333:profile/EXAMPLE12345', group_ids=['b2c3d4e5-6789-01ab-cdef-444455556666'])
        """

        def _handler(
            req: "OperationRequest[capo_kiro_admin.types.batch_describe_groups_request.BatchDescribeGroupsRequest]",
        ) -> OperationResponse[
            "capo_kiro_admin.types.batch_describe_groups_response.BatchDescribeGroupsResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.batch_describe_groups

                output, http_response = (
                    capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.batch_describe_groups.batch_describe_groups(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.batch_describe_groups

                output, http_response = (
                    capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.batch_describe_groups.batch_describe_groups(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("BatchDescribeGroups")
        )
        input_: capo_kiro_admin.types.batch_describe_groups_request.BatchDescribeGroupsRequest = {
            "profile_arn": profile_arn,
            "group_ids": group_ids,
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def list_groups(
        self,
        *,
        profile_arn: "capo_kiro_admin.types.profile_or_credit_pool_arn.ProfileOrCreditPoolArn",
        config_overrides: Optional[KiroAdminClientConfig] = None,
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

            >>> client.list_groups(profile_arn='arn:aws:codewhisperer:us-east-1:111122223333:profile/EXAMPLE12345', max_results=10)
        """

        def _handler(
            req: "OperationRequest[capo_kiro_admin.types.list_groups_request.ListGroupsRequest]",
        ) -> OperationResponse[
            "capo_kiro_admin.types.list_groups_response.ListGroupsResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.list_groups

                output, http_response = (
                    capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.list_groups.list_groups(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.list_groups

                output, http_response = (
                    capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.list_groups.list_groups(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListGroups")
        )
        input_: capo_kiro_admin.types.list_groups_request.ListGroupsRequest = {
            "profile_arn": profile_arn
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


class AsyncGroupOperations:
    def __init__(self, service: AsyncKiroAdminClient) -> None:
        self._service = service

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

        interceptors_, options_ = self._service._operation_options(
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

        interceptors_, options_ = self._service._operation_options(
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
