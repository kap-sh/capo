from __future__ import annotations

import uuid
from typing import TYPE_CHECKING, Any, Optional

import capo_endusermessaging._auth._signers
import capo_endusermessaging._auth._sigv4
from capo_endusermessaging._services._pipeline import (
    AsyncOperationRequest,
    AsyncOperationResponse,
    OperationLogging,
    OperationRequest,
    OperationResponse,
    aexecute_pipeline,
    execute_pipeline,
)

if TYPE_CHECKING:
    import capo_endusermessaging.types.channel_parameters
    import capo_endusermessaging.types.client_token
    import capo_endusermessaging.types.code_configuration_parameters
    import capo_endusermessaging.types.create_notify_code_configuration_input
    import capo_endusermessaging.types.create_notify_code_configuration_output
    import capo_endusermessaging.types.delete_notify_code_configuration_input
    import capo_endusermessaging.types.delete_notify_code_configuration_output
    import capo_endusermessaging.types.get_notify_code_configuration_input
    import capo_endusermessaging.types.get_notify_code_configuration_output
    import capo_endusermessaging.types.list_notify_code_configurations_input
    import capo_endusermessaging.types.list_notify_code_configurations_output
    import capo_endusermessaging.types.max_results
    import capo_endusermessaging.types.next_token
    import capo_endusermessaging.types.notify_code_configuration
    import capo_endusermessaging.types.notify_code_configuration_id_or_arn
    import capo_endusermessaging.types.notify_code_configuration_name
    import capo_endusermessaging.types.tag_list
    import capo_endusermessaging.types.update_channel_parameters
    import capo_endusermessaging.types.update_code_configuration_parameters
    import capo_endusermessaging.types.update_notify_code_configuration_input
    import capo_endusermessaging.types.update_notify_code_configuration_output
    from capo_endusermessaging._services.async_end_user_messaging import (
        AsyncEndUserMessagingClient,
        AsyncEndUserMessagingClientConfig,
    )
    from capo_endusermessaging._services.end_user_messaging import (
        EndUserMessagingClient,
        EndUserMessagingClientConfig,
    )


class NotifyCodeConfigurationResource:
    def __init__(self, service: EndUserMessagingClient) -> None:
        self._service = service

    def create(
        self,
        *,
        notify_code_configuration_name: "capo_endusermessaging.types.notify_code_configuration_name.NotifyCodeConfigurationName",
        config_overrides: Optional[EndUserMessagingClientConfig] = None,
        code_configuration_parameters: Optional[
            "capo_endusermessaging.types.code_configuration_parameters.CodeConfigurationParameters"
        ] = None,
        channel_parameters: Optional[
            "capo_endusermessaging.types.channel_parameters.ChannelParameters"
        ] = None,
        deletion_protection_enabled: Optional[bool] = None,
        client_token: Optional[
            "capo_endusermessaging.types.client_token.ClientToken"
        ] = None,
        tags: Optional["capo_endusermessaging.types.tag_list.TagList"] = None,
    ) -> "capo_endusermessaging.types.create_notify_code_configuration_output.CreateNotifyCodeConfigurationOutput":
        """<p>Creates a notify code configuration. A notify code configuration is a reusable policy that defines how one-time passcodes are generated and rendered, including the code type, length, validity period, maximum number of attempts, and channel templates.</p>

        Args:
            notify_code_configuration_name (str): <p>The name of the notify code configuration.</p>
            code_configuration_parameters (capo_endusermessaging.types.code_configuration_parameters.CodeConfigurationParameters, optional): <p>The passcode policy parameters, including the code type, length, validity period, and maximum number of attempts. Each member is optional. When you omit a member, no value is applied at create time and the default is applied when a passcode is sent.</p>
            channel_parameters (capo_endusermessaging.types.channel_parameters.ChannelParameters, optional): <p>The channel-specific parameters used to render and deliver the one-time passcode. Provide parameters for any subset of channels. Each member configures one delivery route, and the route that is selected at send time uses the matching channel.</p>
            deletion_protection_enabled (bool, optional): <p>Specifies whether deletion protection is enabled. When enabled, the resource cannot be deleted until deletion protection is turned off.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you do not specify a client token, the AWS SDK automatically generates one.</p>
            tags (list[capo_endusermessaging.types.tag.Tag], optional): <p>An array of key and value pair tags that are associated with the resource.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota for your account.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create a notify code configuration

            >>> client.create(notify_code_configuration_name='SignupOtp', code_configuration_parameters={'codeType': 'NUMERIC', 'codeLength': 6, 'validityPeriodMinutes': 10, 'maxAttempts': 3}, channel_parameters={'text': {'inlineTemplateBody': 'Your verification code is {{code}}.'}})
        """

        def _handler(
            req: "OperationRequest[capo_endusermessaging.types.create_notify_code_configuration_input.CreateNotifyCodeConfigurationInput]",
        ) -> OperationResponse[
            "capo_endusermessaging.types.create_notify_code_configuration_output.CreateNotifyCodeConfigurationOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.create_notify_code_configuration

            output, http_response = (
                capo_endusermessaging._operations.end_user_messaging.create_notify_code_configuration.create_notify_code_configuration(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_endusermessaging.types.create_notify_code_configuration_input.CreateNotifyCodeConfigurationInput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.create_notify_code_configuration_input

            return capo_endusermessaging.types.create_notify_code_configuration_input._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_endusermessaging.types.create_notify_code_configuration_output.CreateNotifyCodeConfigurationOutput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.create_notify_code_configuration_output

            return capo_endusermessaging.types.create_notify_code_configuration_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "CreateNotifyCodeConfiguration",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_endusermessaging.types.create_notify_code_configuration_input.CreateNotifyCodeConfigurationInput = {
            "notify_code_configuration_name": notify_code_configuration_name
        }
        if code_configuration_parameters is not None:
            input_["code_configuration_parameters"] = code_configuration_parameters
        if channel_parameters is not None:
            input_["channel_parameters"] = channel_parameters
        if deletion_protection_enabled is not None:
            input_["deletion_protection_enabled"] = deletion_protection_enabled
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if tags is not None:
            input_["tags"] = tags

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def read(
        self,
        *,
        notify_code_configuration_id: "capo_endusermessaging.types.notify_code_configuration_id_or_arn.NotifyCodeConfigurationIdOrArn",
        config_overrides: Optional[EndUserMessagingClientConfig] = None,
    ) -> "capo_endusermessaging.types.get_notify_code_configuration_output.GetNotifyCodeConfigurationOutput":
        """<p>Retrieves a notify code configuration.</p>

        Args:
            notify_code_configuration_id (str): <p>The unique identifier of the notify code configuration. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get a notify code configuration

            >>> client.read(notify_code_configuration_id='ncc-abc12345678901234')
        """

        def _handler(
            req: "OperationRequest[capo_endusermessaging.types.get_notify_code_configuration_input.GetNotifyCodeConfigurationInput]",
        ) -> OperationResponse[
            "capo_endusermessaging.types.get_notify_code_configuration_output.GetNotifyCodeConfigurationOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.get_notify_code_configuration

            output, http_response = (
                capo_endusermessaging._operations.end_user_messaging.get_notify_code_configuration.get_notify_code_configuration(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_endusermessaging.types.get_notify_code_configuration_output.GetNotifyCodeConfigurationOutput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.get_notify_code_configuration_output

            return capo_endusermessaging.types.get_notify_code_configuration_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "GetNotifyCodeConfiguration", redact_output=_redact_output
            ),
        )
        input_: capo_endusermessaging.types.get_notify_code_configuration_input.GetNotifyCodeConfigurationInput = {
            "notify_code_configuration_id": notify_code_configuration_id
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def update(
        self,
        *,
        notify_code_configuration_id: "capo_endusermessaging.types.notify_code_configuration_id_or_arn.NotifyCodeConfigurationIdOrArn",
        config_overrides: Optional[EndUserMessagingClientConfig] = None,
        notify_code_configuration_name: Optional[
            "capo_endusermessaging.types.notify_code_configuration_name.NotifyCodeConfigurationName"
        ] = None,
        code_configuration_parameters: Optional[
            "capo_endusermessaging.types.update_code_configuration_parameters.UpdateCodeConfigurationParameters"
        ] = None,
        channel_parameters: Optional[
            "capo_endusermessaging.types.update_channel_parameters.UpdateChannelParameters"
        ] = None,
        deletion_protection_enabled: Optional[bool] = None,
    ) -> "capo_endusermessaging.types.update_notify_code_configuration_output.UpdateNotifyCodeConfigurationOutput":
        """<p>Updates the mutable fields of a notify code configuration. Only the fields that you supply are changed. For the template and language fields, supplying an empty value clears the currently stored value.</p>

        Args:
            notify_code_configuration_id (str): <p>The unique identifier of the notify code configuration. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>
            notify_code_configuration_name (str, optional): <p>The name of the notify code configuration.</p>
            code_configuration_parameters (capo_endusermessaging.types.update_code_configuration_parameters.UpdateCodeConfigurationParameters, optional): <p>The updated passcode policy parameters, including the code type, length, validity period, and maximum number of attempts. When you omit a member, its current value is preserved.</p>
            channel_parameters (capo_endusermessaging.types.update_channel_parameters.UpdateChannelParameters, optional): <p>The updated channel-specific parameters used to render and deliver the one-time passcode. This is a loose, nested update: when you omit a channel, that channel's parameters remain unchanged. Within a supplied channel, an empty string on a string member, or an empty map on the destination-country parameters, clears the currently stored value, and absent members preserve the current value.</p>
            deletion_protection_enabled (bool, optional): <p>Specifies whether deletion protection is enabled. When enabled, the resource cannot be deleted until deletion protection is turned off.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Update a notify code configuration

            >>> client.update(notify_code_configuration_id='ncc-abc12345678901234', code_configuration_parameters={'codeLength': 8, 'validityPeriodMinutes': 15})
        """

        def _handler(
            req: "OperationRequest[capo_endusermessaging.types.update_notify_code_configuration_input.UpdateNotifyCodeConfigurationInput]",
        ) -> OperationResponse[
            "capo_endusermessaging.types.update_notify_code_configuration_output.UpdateNotifyCodeConfigurationOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.update_notify_code_configuration

            output, http_response = (
                capo_endusermessaging._operations.end_user_messaging.update_notify_code_configuration.update_notify_code_configuration(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_endusermessaging.types.update_notify_code_configuration_input.UpdateNotifyCodeConfigurationInput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.update_notify_code_configuration_input

            return capo_endusermessaging.types.update_notify_code_configuration_input._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_endusermessaging.types.update_notify_code_configuration_output.UpdateNotifyCodeConfigurationOutput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.update_notify_code_configuration_output

            return capo_endusermessaging.types.update_notify_code_configuration_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "UpdateNotifyCodeConfiguration",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_endusermessaging.types.update_notify_code_configuration_input.UpdateNotifyCodeConfigurationInput = {
            "notify_code_configuration_id": notify_code_configuration_id
        }
        if notify_code_configuration_name is not None:
            input_["notify_code_configuration_name"] = notify_code_configuration_name
        if code_configuration_parameters is not None:
            input_["code_configuration_parameters"] = code_configuration_parameters
        if channel_parameters is not None:
            input_["channel_parameters"] = channel_parameters
        if deletion_protection_enabled is not None:
            input_["deletion_protection_enabled"] = deletion_protection_enabled

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def delete(
        self,
        *,
        notify_code_configuration_id: "capo_endusermessaging.types.notify_code_configuration_id_or_arn.NotifyCodeConfigurationIdOrArn",
        config_overrides: Optional[EndUserMessagingClientConfig] = None,
    ) -> "capo_endusermessaging.types.delete_notify_code_configuration_output.DeleteNotifyCodeConfigurationOutput":
        """<p>Deletes a notify code configuration. Verifications that are already in progress are not affected, because they capture the policy at the time that the passcode was sent.</p>

        Args:
            notify_code_configuration_id (str): <p>The unique identifier of the notify code configuration. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete a notify code configuration

            >>> client.delete(notify_code_configuration_id='ncc-abc12345678901234')
        """

        def _handler(
            req: "OperationRequest[capo_endusermessaging.types.delete_notify_code_configuration_input.DeleteNotifyCodeConfigurationInput]",
        ) -> OperationResponse[
            "capo_endusermessaging.types.delete_notify_code_configuration_output.DeleteNotifyCodeConfigurationOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.delete_notify_code_configuration

            output, http_response = (
                capo_endusermessaging._operations.end_user_messaging.delete_notify_code_configuration.delete_notify_code_configuration(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteNotifyCodeConfiguration")
        )
        input_: capo_endusermessaging.types.delete_notify_code_configuration_input.DeleteNotifyCodeConfigurationInput = {
            "notify_code_configuration_id": notify_code_configuration_id
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def list(
        self,
        *,
        config_overrides: Optional[EndUserMessagingClientConfig] = None,
        max_results: Optional[
            "capo_endusermessaging.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_endusermessaging.types.next_token.NextToken"] = None,
    ) -> "capo_endusermessaging.types.list_notify_code_configurations_output.ListNotifyCodeConfigurationsOutput":
        """<p>Retrieves a paginated list of the notify code configurations in your account.</p>

        Args:
            max_results (int, optional): <p>The maximum number of results to return per page.</p>
            next_token (str, optional): <p>The token to retrieve the next page of results. This value is returned when more results are available, and is null when there are no more results to return.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List notify code configurations

            >>> client.list(max_results=10)
        """

        def _handler(
            req: "OperationRequest[capo_endusermessaging.types.list_notify_code_configurations_input.ListNotifyCodeConfigurationsInput]",
        ) -> OperationResponse[
            "capo_endusermessaging.types.list_notify_code_configurations_output.ListNotifyCodeConfigurationsOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.list_notify_code_configurations

            output, http_response = (
                capo_endusermessaging._operations.end_user_messaging.list_notify_code_configurations.list_notify_code_configurations(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_endusermessaging.types.list_notify_code_configurations_output.ListNotifyCodeConfigurationsOutput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.list_notify_code_configurations_output

            return capo_endusermessaging.types.list_notify_code_configurations_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "ListNotifyCodeConfigurations", redact_output=_redact_output
            ),
        )
        input_: capo_endusermessaging.types.list_notify_code_configurations_input.ListNotifyCodeConfigurationsInput = {}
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


class AsyncNotifyCodeConfigurationResource:
    def __init__(self, service: AsyncEndUserMessagingClient) -> None:
        self._service = service

    async def create(
        self,
        *,
        notify_code_configuration_name: "capo_endusermessaging.types.notify_code_configuration_name.NotifyCodeConfigurationName",
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        code_configuration_parameters: Optional[
            "capo_endusermessaging.types.code_configuration_parameters.CodeConfigurationParameters"
        ] = None,
        channel_parameters: Optional[
            "capo_endusermessaging.types.channel_parameters.ChannelParameters"
        ] = None,
        deletion_protection_enabled: Optional[bool] = None,
        client_token: Optional[
            "capo_endusermessaging.types.client_token.ClientToken"
        ] = None,
        tags: Optional["capo_endusermessaging.types.tag_list.TagList"] = None,
    ) -> "capo_endusermessaging.types.create_notify_code_configuration_output.CreateNotifyCodeConfigurationOutput":
        """<p>Creates a notify code configuration. A notify code configuration is a reusable policy that defines how one-time passcodes are generated and rendered, including the code type, length, validity period, maximum number of attempts, and channel templates.</p>

        Args:
            notify_code_configuration_name (str): <p>The name of the notify code configuration.</p>
            code_configuration_parameters (capo_endusermessaging.types.code_configuration_parameters.CodeConfigurationParameters, optional): <p>The passcode policy parameters, including the code type, length, validity period, and maximum number of attempts. Each member is optional. When you omit a member, no value is applied at create time and the default is applied when a passcode is sent.</p>
            channel_parameters (capo_endusermessaging.types.channel_parameters.ChannelParameters, optional): <p>The channel-specific parameters used to render and deliver the one-time passcode. Provide parameters for any subset of channels. Each member configures one delivery route, and the route that is selected at send time uses the matching channel.</p>
            deletion_protection_enabled (bool, optional): <p>Specifies whether deletion protection is enabled. When enabled, the resource cannot be deleted until deletion protection is turned off.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you do not specify a client token, the AWS SDK automatically generates one.</p>
            tags (list[capo_endusermessaging.types.tag.Tag], optional): <p>An array of key and value pair tags that are associated with the resource.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota for your account.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create a notify code configuration

            >>> await client.create(notify_code_configuration_name='SignupOtp', code_configuration_parameters={'codeType': 'NUMERIC', 'codeLength': 6, 'validityPeriodMinutes': 10, 'maxAttempts': 3}, channel_parameters={'text': {'inlineTemplateBody': 'Your verification code is {{code}}.'}})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.create_notify_code_configuration_input.CreateNotifyCodeConfigurationInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.create_notify_code_configuration_output.CreateNotifyCodeConfigurationOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.create_notify_code_configuration

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.create_notify_code_configuration.async_create_notify_code_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_endusermessaging.types.create_notify_code_configuration_input.CreateNotifyCodeConfigurationInput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.create_notify_code_configuration_input

            return capo_endusermessaging.types.create_notify_code_configuration_input._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_endusermessaging.types.create_notify_code_configuration_output.CreateNotifyCodeConfigurationOutput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.create_notify_code_configuration_output

            return capo_endusermessaging.types.create_notify_code_configuration_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "CreateNotifyCodeConfiguration",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_endusermessaging.types.create_notify_code_configuration_input.CreateNotifyCodeConfigurationInput = {
            "notify_code_configuration_name": notify_code_configuration_name
        }
        if code_configuration_parameters is not None:
            input_["code_configuration_parameters"] = code_configuration_parameters
        if channel_parameters is not None:
            input_["channel_parameters"] = channel_parameters
        if deletion_protection_enabled is not None:
            input_["deletion_protection_enabled"] = deletion_protection_enabled
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def read(
        self,
        *,
        notify_code_configuration_id: "capo_endusermessaging.types.notify_code_configuration_id_or_arn.NotifyCodeConfigurationIdOrArn",
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
    ) -> "capo_endusermessaging.types.get_notify_code_configuration_output.GetNotifyCodeConfigurationOutput":
        """<p>Retrieves a notify code configuration.</p>

        Args:
            notify_code_configuration_id (str): <p>The unique identifier of the notify code configuration. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get a notify code configuration

            >>> await client.read(notify_code_configuration_id='ncc-abc12345678901234')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.get_notify_code_configuration_input.GetNotifyCodeConfigurationInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.get_notify_code_configuration_output.GetNotifyCodeConfigurationOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.get_notify_code_configuration

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.get_notify_code_configuration.async_get_notify_code_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_endusermessaging.types.get_notify_code_configuration_output.GetNotifyCodeConfigurationOutput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.get_notify_code_configuration_output

            return capo_endusermessaging.types.get_notify_code_configuration_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "GetNotifyCodeConfiguration", redact_output=_redact_output
            ),
        )
        input_: capo_endusermessaging.types.get_notify_code_configuration_input.GetNotifyCodeConfigurationInput = {
            "notify_code_configuration_id": notify_code_configuration_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update(
        self,
        *,
        notify_code_configuration_id: "capo_endusermessaging.types.notify_code_configuration_id_or_arn.NotifyCodeConfigurationIdOrArn",
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        notify_code_configuration_name: Optional[
            "capo_endusermessaging.types.notify_code_configuration_name.NotifyCodeConfigurationName"
        ] = None,
        code_configuration_parameters: Optional[
            "capo_endusermessaging.types.update_code_configuration_parameters.UpdateCodeConfigurationParameters"
        ] = None,
        channel_parameters: Optional[
            "capo_endusermessaging.types.update_channel_parameters.UpdateChannelParameters"
        ] = None,
        deletion_protection_enabled: Optional[bool] = None,
    ) -> "capo_endusermessaging.types.update_notify_code_configuration_output.UpdateNotifyCodeConfigurationOutput":
        """<p>Updates the mutable fields of a notify code configuration. Only the fields that you supply are changed. For the template and language fields, supplying an empty value clears the currently stored value.</p>

        Args:
            notify_code_configuration_id (str): <p>The unique identifier of the notify code configuration. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>
            notify_code_configuration_name (str, optional): <p>The name of the notify code configuration.</p>
            code_configuration_parameters (capo_endusermessaging.types.update_code_configuration_parameters.UpdateCodeConfigurationParameters, optional): <p>The updated passcode policy parameters, including the code type, length, validity period, and maximum number of attempts. When you omit a member, its current value is preserved.</p>
            channel_parameters (capo_endusermessaging.types.update_channel_parameters.UpdateChannelParameters, optional): <p>The updated channel-specific parameters used to render and deliver the one-time passcode. This is a loose, nested update: when you omit a channel, that channel's parameters remain unchanged. Within a supplied channel, an empty string on a string member, or an empty map on the destination-country parameters, clears the currently stored value, and absent members preserve the current value.</p>
            deletion_protection_enabled (bool, optional): <p>Specifies whether deletion protection is enabled. When enabled, the resource cannot be deleted until deletion protection is turned off.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Update a notify code configuration

            >>> await client.update(notify_code_configuration_id='ncc-abc12345678901234', code_configuration_parameters={'codeLength': 8, 'validityPeriodMinutes': 15})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.update_notify_code_configuration_input.UpdateNotifyCodeConfigurationInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.update_notify_code_configuration_output.UpdateNotifyCodeConfigurationOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.update_notify_code_configuration

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.update_notify_code_configuration.async_update_notify_code_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_endusermessaging.types.update_notify_code_configuration_input.UpdateNotifyCodeConfigurationInput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.update_notify_code_configuration_input

            return capo_endusermessaging.types.update_notify_code_configuration_input._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_endusermessaging.types.update_notify_code_configuration_output.UpdateNotifyCodeConfigurationOutput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.update_notify_code_configuration_output

            return capo_endusermessaging.types.update_notify_code_configuration_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "UpdateNotifyCodeConfiguration",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_endusermessaging.types.update_notify_code_configuration_input.UpdateNotifyCodeConfigurationInput = {
            "notify_code_configuration_id": notify_code_configuration_id
        }
        if notify_code_configuration_name is not None:
            input_["notify_code_configuration_name"] = notify_code_configuration_name
        if code_configuration_parameters is not None:
            input_["code_configuration_parameters"] = code_configuration_parameters
        if channel_parameters is not None:
            input_["channel_parameters"] = channel_parameters
        if deletion_protection_enabled is not None:
            input_["deletion_protection_enabled"] = deletion_protection_enabled

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete(
        self,
        *,
        notify_code_configuration_id: "capo_endusermessaging.types.notify_code_configuration_id_or_arn.NotifyCodeConfigurationIdOrArn",
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
    ) -> "capo_endusermessaging.types.delete_notify_code_configuration_output.DeleteNotifyCodeConfigurationOutput":
        """<p>Deletes a notify code configuration. Verifications that are already in progress are not affected, because they capture the policy at the time that the passcode was sent.</p>

        Args:
            notify_code_configuration_id (str): <p>The unique identifier of the notify code configuration. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete a notify code configuration

            >>> await client.delete(notify_code_configuration_id='ncc-abc12345678901234')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.delete_notify_code_configuration_input.DeleteNotifyCodeConfigurationInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.delete_notify_code_configuration_output.DeleteNotifyCodeConfigurationOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.delete_notify_code_configuration

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.delete_notify_code_configuration.async_delete_notify_code_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteNotifyCodeConfiguration")
        )
        input_: capo_endusermessaging.types.delete_notify_code_configuration_input.DeleteNotifyCodeConfigurationInput = {
            "notify_code_configuration_id": notify_code_configuration_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list(
        self,
        *,
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        max_results: Optional[
            "capo_endusermessaging.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_endusermessaging.types.next_token.NextToken"] = None,
    ) -> "capo_endusermessaging.types.list_notify_code_configurations_output.ListNotifyCodeConfigurationsOutput":
        """<p>Retrieves a paginated list of the notify code configurations in your account.</p>

        Args:
            max_results (int, optional): <p>The maximum number of results to return per page.</p>
            next_token (str, optional): <p>The token to retrieve the next page of results. This value is returned when more results are available, and is null when there are no more results to return.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List notify code configurations

            >>> await client.list(max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.list_notify_code_configurations_input.ListNotifyCodeConfigurationsInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.list_notify_code_configurations_output.ListNotifyCodeConfigurationsOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.list_notify_code_configurations

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.list_notify_code_configurations.async_list_notify_code_configurations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_endusermessaging.types.list_notify_code_configurations_output.ListNotifyCodeConfigurationsOutput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.list_notify_code_configurations_output

            return capo_endusermessaging.types.list_notify_code_configurations_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "ListNotifyCodeConfigurations", redact_output=_redact_output
            ),
        )
        input_: capo_endusermessaging.types.list_notify_code_configurations_input.ListNotifyCodeConfigurationsInput = {}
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
