from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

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
    import capo_kiro_admin.types.batch_describe_users_request
    import capo_kiro_admin.types.batch_describe_users_response
    import capo_kiro_admin.types.external_ids
    import capo_kiro_admin.types.list_users_request
    import capo_kiro_admin.types.list_users_response
    import capo_kiro_admin.types.profile_arn
    import capo_kiro_admin.types.user
    from capo_kiro_admin._services.async_kiro_admin import (
        AsyncKiroAdminClient,
        AsyncKiroAdminClientConfig,
    )
    from capo_kiro_admin._services.kiro_admin import (
        KiroAdminClient,
        KiroAdminClientConfig,
    )


class UserOperations:
    def __init__(self, service: KiroAdminClient) -> None:
        self._service = service

    def batch_describe_users(
        self,
        *,
        profile_arn: "capo_kiro_admin.types.profile_arn.ProfileArn",
        user_ids: "capo_kiro_admin.types.external_ids.ExternalIds",
        config_overrides: Optional[KiroAdminClientConfig] = None,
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

            >>> client.batch_describe_users(profile_arn='arn:aws:codewhisperer:us-east-1:111122223333:profile/EXAMPLE12345', user_ids=['a1b2c3d4-5678-90ab-cdef-111122223333'])
        """

        def _handler(
            req: "OperationRequest[capo_kiro_admin.types.batch_describe_users_request.BatchDescribeUsersRequest]",
        ) -> OperationResponse[
            "capo_kiro_admin.types.batch_describe_users_response.BatchDescribeUsersResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.batch_describe_users

                output, http_response = (
                    capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.batch_describe_users.batch_describe_users(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.batch_describe_users

                output, http_response = (
                    capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.batch_describe_users.batch_describe_users(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_kiro_admin.types.batch_describe_users_response.BatchDescribeUsersResponse",
        ) -> dict[str, Any]:
            import capo_kiro_admin.types.batch_describe_users_response

            return (
                capo_kiro_admin.types.batch_describe_users_response._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("BatchDescribeUsers", redact_output=_redact_output),
        )
        input_: capo_kiro_admin.types.batch_describe_users_request.BatchDescribeUsersRequest = {
            "profile_arn": profile_arn,
            "user_ids": user_ids,
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def list_users(
        self,
        *,
        profile_arn: "capo_kiro_admin.types.profile_arn.ProfileArn",
        config_overrides: Optional[KiroAdminClientConfig] = None,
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

            >>> client.list_users(profile_arn='arn:aws:codewhisperer:us-east-1:111122223333:profile/EXAMPLE12345', max_results=10)
        """

        def _handler(
            req: "OperationRequest[capo_kiro_admin.types.list_users_request.ListUsersRequest]",
        ) -> OperationResponse[
            "capo_kiro_admin.types.list_users_response.ListUsersResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.list_users

                output, http_response = (
                    capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.list_users.list_users(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.list_users

                output, http_response = (
                    capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.list_users.list_users(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_kiro_admin.types.list_users_response.ListUsersResponse",
        ) -> dict[str, Any]:
            import capo_kiro_admin.types.list_users_response

            return capo_kiro_admin.types.list_users_response._redact_sensitive(output)

        interceptors_, options_ = self._service._operation_options(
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

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output


class AsyncUserOperations:
    def __init__(self, service: AsyncKiroAdminClient) -> None:
        self._service = service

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

        interceptors_, options_ = self._service._operation_options(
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

        interceptors_, options_ = self._service._operation_options(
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
