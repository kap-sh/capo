from __future__ import annotations

import uuid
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
    import capo_kiro_admin.types.create_profile_request
    import capo_kiro_admin.types.create_profile_response
    import capo_kiro_admin.types.delete_profile_request
    import capo_kiro_admin.types.delete_profile_response
    import capo_kiro_admin.types.idempotency_token
    import capo_kiro_admin.types.identity_source
    import capo_kiro_admin.types.list_profiles_request
    import capo_kiro_admin.types.list_profiles_response
    import capo_kiro_admin.types.profile
    import capo_kiro_admin.types.profile_arn
    import capo_kiro_admin.types.profile_description
    import capo_kiro_admin.types.profile_name
    import capo_kiro_admin.types.reference_tracker_configuration
    import capo_kiro_admin.types.resource_arn
    import capo_kiro_admin.types.tag_list
    import capo_kiro_admin.types.update_profile_request
    import capo_kiro_admin.types.update_profile_response
    from capo_kiro_admin._services.async_kiro_admin import (
        AsyncKiroAdminClient,
        AsyncKiroAdminClientConfig,
    )
    from capo_kiro_admin._services.kiro_admin import (
        KiroAdminClient,
        KiroAdminClientConfig,
    )


class ProfileOperations:
    def __init__(self, service: KiroAdminClient) -> None:
        self._service = service

    def create_profile(
        self,
        *,
        identity_source: "capo_kiro_admin.types.identity_source.IdentitySource",
        profile_name: "capo_kiro_admin.types.profile_name.ProfileName",
        reference_tracker_configuration: "capo_kiro_admin.types.reference_tracker_configuration.ReferenceTrackerConfiguration",
        config_overrides: Optional[KiroAdminClientConfig] = None,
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

            >>> client.create_profile(profile_name='ExampleProfile', description='Kiro profile for the engineering organization', identity_source={'ssoIdentitySource': {'instanceArn': 'arn:aws:sso:::instance/ssoins-1234567890abcdef', 'ssoRegion': 'us-east-1'}}, reference_tracker_configuration={'recommendationsWithReferences': 'ALLOW'})
        """

        def _handler(
            req: "OperationRequest[capo_kiro_admin.types.create_profile_request.CreateProfileRequest]",
        ) -> OperationResponse[
            "capo_kiro_admin.types.create_profile_response.CreateProfileResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.create_profile

                output, http_response = (
                    capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.create_profile.create_profile(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.create_profile

                output, http_response = (
                    capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.create_profile.create_profile(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_kiro_admin.types.create_profile_request.CreateProfileRequest",
        ) -> dict[str, Any]:
            import capo_kiro_admin.types.create_profile_request

            return capo_kiro_admin.types.create_profile_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service._operation_options(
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

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def delete_profile(
        self,
        *,
        profile_arn: "capo_kiro_admin.types.profile_arn.ProfileArn",
        config_overrides: Optional[KiroAdminClientConfig] = None,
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

            >>> client.delete_profile(profile_arn='arn:aws:codewhisperer:us-east-1:111122223333:profile/EXAMPLE12345')
        """

        def _handler(
            req: "OperationRequest[capo_kiro_admin.types.delete_profile_request.DeleteProfileRequest]",
        ) -> OperationResponse[
            "capo_kiro_admin.types.delete_profile_response.DeleteProfileResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.delete_profile

                output, http_response = (
                    capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.delete_profile.delete_profile(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.delete_profile

                output, http_response = (
                    capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.delete_profile.delete_profile(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteProfile")
        )
        input_: capo_kiro_admin.types.delete_profile_request.DeleteProfileRequest = {
            "profile_arn": profile_arn
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def list_profiles(
        self,
        *,
        config_overrides: Optional[KiroAdminClientConfig] = None,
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

            >>> client.list_profiles(max_results=10)
        """

        def _handler(
            req: "OperationRequest[capo_kiro_admin.types.list_profiles_request.ListProfilesRequest]",
        ) -> OperationResponse[
            "capo_kiro_admin.types.list_profiles_response.ListProfilesResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.list_profiles

                output, http_response = (
                    capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.list_profiles.list_profiles(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.list_profiles

                output, http_response = (
                    capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.list_profiles.list_profiles(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_kiro_admin.types.list_profiles_response.ListProfilesResponse",
        ) -> dict[str, Any]:
            import capo_kiro_admin.types.list_profiles_response

            return capo_kiro_admin.types.list_profiles_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("ListProfiles", redact_output=_redact_output),
        )
        input_: capo_kiro_admin.types.list_profiles_request.ListProfilesRequest = {}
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

    def update_profile(
        self,
        *,
        profile_arn: "capo_kiro_admin.types.profile_arn.ProfileArn",
        config_overrides: Optional[KiroAdminClientConfig] = None,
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

            >>> client.update_profile(profile_arn='arn:aws:codewhisperer:us-east-1:111122223333:profile/EXAMPLE12345', profile_name='RenamedProfile', description='Kiro profile for all engineering teams')
        """

        def _handler(
            req: "OperationRequest[capo_kiro_admin.types.update_profile_request.UpdateProfileRequest]",
        ) -> OperationResponse[
            "capo_kiro_admin.types.update_profile_response.UpdateProfileResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.update_profile

                output, http_response = (
                    capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.update_profile.update_profile(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.update_profile

                output, http_response = (
                    capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.update_profile.update_profile(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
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

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output


class AsyncProfileOperations:
    def __init__(self, service: AsyncKiroAdminClient) -> None:
        self._service = service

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

        interceptors_, options_ = self._service._operation_options(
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

        interceptors_, options_ = self._service._operation_options(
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

        interceptors_, options_ = self._service._operation_options(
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

        interceptors_, options_ = self._service._operation_options(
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
