from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

import capo_amplifygen3._auth._signers
import capo_amplifygen3._auth._sigv4
from capo_amplifygen3._services._pipeline import (
    AsyncOperationRequest,
    AsyncOperationResponse,
    OperationLogging,
    OperationRequest,
    OperationResponse,
    aexecute_pipeline,
    execute_pipeline,
)

if TYPE_CHECKING:
    import capo_amplifygen3.types.create_integration_configuration_request
    import capo_amplifygen3.types.create_integration_configuration_response
    import capo_amplifygen3.types.delete_integration_configuration_request
    import capo_amplifygen3.types.delete_integration_configuration_response
    import capo_amplifygen3.types.get_integration_configuration_request
    import capo_amplifygen3.types.get_integration_configuration_response
    import capo_amplifygen3.types.integration_configuration_summary
    import capo_amplifygen3.types.integration_environment_variable_input_list
    import capo_amplifygen3.types.integration_environment_variable_key_list
    import capo_amplifygen3.types.integration_name
    import capo_amplifygen3.types.integration_type_id
    import capo_amplifygen3.types.list_integration_configurations_request
    import capo_amplifygen3.types.list_integration_configurations_response
    import capo_amplifygen3.types.max_results
    import capo_amplifygen3.types.next_token
    import capo_amplifygen3.types.resource_configuration
    import capo_amplifygen3.types.tag_map
    import capo_amplifygen3.types.update_integration_configuration_request
    import capo_amplifygen3.types.update_integration_configuration_response
    from capo_amplifygen3._services.amplify_gen3 import (
        AmplifyGen3Client,
        AmplifyGen3ClientConfig,
    )
    from capo_amplifygen3._services.async_amplify_gen3 import (
        AsyncAmplifyGen3Client,
        AsyncAmplifyGen3ClientConfig,
    )


class IntegrationConfiguration:
    def __init__(self, service: AmplifyGen3Client) -> None:
        self._service = service

    def put(
        self,
        *,
        integration_name: "capo_amplifygen3.types.integration_name.IntegrationName",
        integration_type_id: "capo_amplifygen3.types.integration_type_id.IntegrationTypeId",
        config_overrides: Optional[AmplifyGen3ClientConfig] = None,
        resource_configuration: Optional[
            "capo_amplifygen3.types.resource_configuration.ResourceConfiguration"
        ] = None,
        tags: Optional["capo_amplifygen3.types.tag_map.TagMap"] = None,
        environment_variables: Optional[
            "capo_amplifygen3.types.integration_environment_variable_input_list.IntegrationEnvironmentVariableInputList"
        ] = None,
    ) -> "capo_amplifygen3.types.create_integration_configuration_response.CreateIntegrationConfigurationResponse":
        """<p>Creates an integration configuration that makes an external resource available to app environments. Amplify Gen 3 handles IAM permissions and credential management automatically, so there are no role assumptions in your application code.</p>

        Args:
            integration_name (str): <p>The name of the integration.</p>
            integration_type_id (str): <p>The ID of the integration type.</p>
            resource_configuration (capo_amplifygen3.types.resource_configuration.ResourceConfiguration, optional): <p>The resource configuration for the integration.</p>
            tags (dict[str, str], optional): <p>The tags to apply to the resource.</p>
            environment_variables (list[capo_amplifygen3.types.integration_environment_variable_input.IntegrationEnvironmentVariableInput], optional): <p>The environment variables.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota for your account.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_amplifygen3.types.create_integration_configuration_request.CreateIntegrationConfigurationRequest]",
        ) -> OperationResponse[
            "capo_amplifygen3.types.create_integration_configuration_response.CreateIntegrationConfigurationResponse"
        ]:
            import capo_amplifygen3._operations.omega.create_integration_configuration

            output, http_response = (
                capo_amplifygen3._operations.omega.create_integration_configuration.create_integration_configuration(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_amplifygen3.types.create_integration_configuration_request.CreateIntegrationConfigurationRequest",
        ) -> dict[str, Any]:
            import capo_amplifygen3.types.create_integration_configuration_request

            return capo_amplifygen3.types.create_integration_configuration_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "CreateIntegrationConfiguration", redact_input=_redact_input
            ),
        )
        input_: capo_amplifygen3.types.create_integration_configuration_request.CreateIntegrationConfigurationRequest = {
            "integration_name": integration_name,
            "integration_type_id": integration_type_id,
        }
        if resource_configuration is not None:
            input_["resource_configuration"] = resource_configuration
        if tags is not None:
            input_["tags"] = tags
        if environment_variables is not None:
            input_["environment_variables"] = environment_variables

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
        integration_name: "capo_amplifygen3.types.integration_name.IntegrationName",
        config_overrides: Optional[AmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.get_integration_configuration_response.GetIntegrationConfigurationResponse":
        """<p>Retrieves an integration configuration.</p>

        Args:
            integration_name (str): <p>The name of the integration.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_amplifygen3.types.get_integration_configuration_request.GetIntegrationConfigurationRequest]",
        ) -> OperationResponse[
            "capo_amplifygen3.types.get_integration_configuration_response.GetIntegrationConfigurationResponse"
        ]:
            import capo_amplifygen3._operations.omega.get_integration_configuration

            output, http_response = (
                capo_amplifygen3._operations.omega.get_integration_configuration.get_integration_configuration(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_amplifygen3.types.get_integration_configuration_response.GetIntegrationConfigurationResponse",
        ) -> dict[str, Any]:
            import capo_amplifygen3.types.get_integration_configuration_response

            return capo_amplifygen3.types.get_integration_configuration_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "GetIntegrationConfiguration", redact_output=_redact_output
            ),
        )
        input_: capo_amplifygen3.types.get_integration_configuration_request.GetIntegrationConfigurationRequest = {
            "integration_name": integration_name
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
        integration_name: "capo_amplifygen3.types.integration_name.IntegrationName",
        config_overrides: Optional[AmplifyGen3ClientConfig] = None,
        integration_type_id: Optional[
            "capo_amplifygen3.types.integration_type_id.IntegrationTypeId"
        ] = None,
        resource_configuration: Optional[
            "capo_amplifygen3.types.resource_configuration.ResourceConfiguration"
        ] = None,
        environment_variables: Optional[
            "capo_amplifygen3.types.integration_environment_variable_input_list.IntegrationEnvironmentVariableInputList"
        ] = None,
        remove_environment_variable_keys: Optional[
            "capo_amplifygen3.types.integration_environment_variable_key_list.IntegrationEnvironmentVariableKeyList"
        ] = None,
    ) -> "capo_amplifygen3.types.update_integration_configuration_response.UpdateIntegrationConfigurationResponse":
        """<p>Updates an integration configuration.</p>

        Args:
            integration_name (str): <p>The name of the integration.</p>
            integration_type_id (str, optional): <p>The ID of the integration type.</p>
            resource_configuration (capo_amplifygen3.types.resource_configuration.ResourceConfiguration, optional): <p>The resource configuration for the integration.</p>
            environment_variables (list[capo_amplifygen3.types.integration_environment_variable_input.IntegrationEnvironmentVariableInput], optional): <p>The environment variables.</p>
            remove_environment_variable_keys (list[str], optional): <p>The keys of the environment variables to remove.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_amplifygen3.types.update_integration_configuration_request.UpdateIntegrationConfigurationRequest]",
        ) -> OperationResponse[
            "capo_amplifygen3.types.update_integration_configuration_response.UpdateIntegrationConfigurationResponse"
        ]:
            import capo_amplifygen3._operations.omega.update_integration_configuration

            output, http_response = (
                capo_amplifygen3._operations.omega.update_integration_configuration.update_integration_configuration(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_amplifygen3.types.update_integration_configuration_request.UpdateIntegrationConfigurationRequest",
        ) -> dict[str, Any]:
            import capo_amplifygen3.types.update_integration_configuration_request

            return capo_amplifygen3.types.update_integration_configuration_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "UpdateIntegrationConfiguration", redact_input=_redact_input
            ),
        )
        input_: capo_amplifygen3.types.update_integration_configuration_request.UpdateIntegrationConfigurationRequest = {
            "integration_name": integration_name
        }
        if integration_type_id is not None:
            input_["integration_type_id"] = integration_type_id
        if resource_configuration is not None:
            input_["resource_configuration"] = resource_configuration
        if environment_variables is not None:
            input_["environment_variables"] = environment_variables
        if remove_environment_variable_keys is not None:
            input_["remove_environment_variable_keys"] = (
                remove_environment_variable_keys
            )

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
        integration_name: "capo_amplifygen3.types.integration_name.IntegrationName",
        config_overrides: Optional[AmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.delete_integration_configuration_response.DeleteIntegrationConfigurationResponse":
        """<p>Deletes an integration configuration.</p>

        Args:
            integration_name (str): <p>The name of the integration.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_amplifygen3.types.delete_integration_configuration_request.DeleteIntegrationConfigurationRequest]",
        ) -> OperationResponse[
            "capo_amplifygen3.types.delete_integration_configuration_response.DeleteIntegrationConfigurationResponse"
        ]:
            import capo_amplifygen3._operations.omega.delete_integration_configuration

            output, http_response = (
                capo_amplifygen3._operations.omega.delete_integration_configuration.delete_integration_configuration(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteIntegrationConfiguration")
        )
        input_: capo_amplifygen3.types.delete_integration_configuration_request.DeleteIntegrationConfigurationRequest = {
            "integration_name": integration_name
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
        config_overrides: Optional[AmplifyGen3ClientConfig] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "capo_amplifygen3.types.list_integration_configurations_response.ListIntegrationConfigurationsResponse":
        """<p>Returns a list of the integration configurations in the account.</p>

        Args:
            max_results (int, optional): <p>The maximum number of results to return in a single response.</p>
            next_token (str, optional): <p>The pagination token returned in a previous response, used to retrieve the next page of results.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_amplifygen3.types.list_integration_configurations_request.ListIntegrationConfigurationsRequest]",
        ) -> OperationResponse[
            "capo_amplifygen3.types.list_integration_configurations_response.ListIntegrationConfigurationsResponse"
        ]:
            import capo_amplifygen3._operations.omega.list_integration_configurations

            output, http_response = (
                capo_amplifygen3._operations.omega.list_integration_configurations.list_integration_configurations(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_amplifygen3.types.list_integration_configurations_response.ListIntegrationConfigurationsResponse",
        ) -> dict[str, Any]:
            import capo_amplifygen3.types.list_integration_configurations_response

            return capo_amplifygen3.types.list_integration_configurations_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "ListIntegrationConfigurations", redact_output=_redact_output
            ),
        )
        input_: capo_amplifygen3.types.list_integration_configurations_request.ListIntegrationConfigurationsRequest = {}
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


class AsyncIntegrationConfiguration:
    def __init__(self, service: AsyncAmplifyGen3Client) -> None:
        self._service = service

    async def put(
        self,
        *,
        integration_name: "capo_amplifygen3.types.integration_name.IntegrationName",
        integration_type_id: "capo_amplifygen3.types.integration_type_id.IntegrationTypeId",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        resource_configuration: Optional[
            "capo_amplifygen3.types.resource_configuration.ResourceConfiguration"
        ] = None,
        tags: Optional["capo_amplifygen3.types.tag_map.TagMap"] = None,
        environment_variables: Optional[
            "capo_amplifygen3.types.integration_environment_variable_input_list.IntegrationEnvironmentVariableInputList"
        ] = None,
    ) -> "capo_amplifygen3.types.create_integration_configuration_response.CreateIntegrationConfigurationResponse":
        """<p>Creates an integration configuration that makes an external resource available to app environments. Amplify Gen 3 handles IAM permissions and credential management automatically, so there are no role assumptions in your application code.</p>

        Args:
            integration_name (str): <p>The name of the integration.</p>
            integration_type_id (str): <p>The ID of the integration type.</p>
            resource_configuration (capo_amplifygen3.types.resource_configuration.ResourceConfiguration, optional): <p>The resource configuration for the integration.</p>
            tags (dict[str, str], optional): <p>The tags to apply to the resource.</p>
            environment_variables (list[capo_amplifygen3.types.integration_environment_variable_input.IntegrationEnvironmentVariableInput], optional): <p>The environment variables.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota for your account.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.create_integration_configuration_request.CreateIntegrationConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.create_integration_configuration_response.CreateIntegrationConfigurationResponse"
        ]:
            import capo_amplifygen3._operations.omega.create_integration_configuration

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.create_integration_configuration.async_create_integration_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_amplifygen3.types.create_integration_configuration_request.CreateIntegrationConfigurationRequest",
        ) -> dict[str, Any]:
            import capo_amplifygen3.types.create_integration_configuration_request

            return capo_amplifygen3.types.create_integration_configuration_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "CreateIntegrationConfiguration", redact_input=_redact_input
            ),
        )
        input_: capo_amplifygen3.types.create_integration_configuration_request.CreateIntegrationConfigurationRequest = {
            "integration_name": integration_name,
            "integration_type_id": integration_type_id,
        }
        if resource_configuration is not None:
            input_["resource_configuration"] = resource_configuration
        if tags is not None:
            input_["tags"] = tags
        if environment_variables is not None:
            input_["environment_variables"] = environment_variables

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
        integration_name: "capo_amplifygen3.types.integration_name.IntegrationName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.get_integration_configuration_response.GetIntegrationConfigurationResponse":
        """<p>Retrieves an integration configuration.</p>

        Args:
            integration_name (str): <p>The name of the integration.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.get_integration_configuration_request.GetIntegrationConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.get_integration_configuration_response.GetIntegrationConfigurationResponse"
        ]:
            import capo_amplifygen3._operations.omega.get_integration_configuration

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.get_integration_configuration.async_get_integration_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_amplifygen3.types.get_integration_configuration_response.GetIntegrationConfigurationResponse",
        ) -> dict[str, Any]:
            import capo_amplifygen3.types.get_integration_configuration_response

            return capo_amplifygen3.types.get_integration_configuration_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "GetIntegrationConfiguration", redact_output=_redact_output
            ),
        )
        input_: capo_amplifygen3.types.get_integration_configuration_request.GetIntegrationConfigurationRequest = {
            "integration_name": integration_name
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
        integration_name: "capo_amplifygen3.types.integration_name.IntegrationName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        integration_type_id: Optional[
            "capo_amplifygen3.types.integration_type_id.IntegrationTypeId"
        ] = None,
        resource_configuration: Optional[
            "capo_amplifygen3.types.resource_configuration.ResourceConfiguration"
        ] = None,
        environment_variables: Optional[
            "capo_amplifygen3.types.integration_environment_variable_input_list.IntegrationEnvironmentVariableInputList"
        ] = None,
        remove_environment_variable_keys: Optional[
            "capo_amplifygen3.types.integration_environment_variable_key_list.IntegrationEnvironmentVariableKeyList"
        ] = None,
    ) -> "capo_amplifygen3.types.update_integration_configuration_response.UpdateIntegrationConfigurationResponse":
        """<p>Updates an integration configuration.</p>

        Args:
            integration_name (str): <p>The name of the integration.</p>
            integration_type_id (str, optional): <p>The ID of the integration type.</p>
            resource_configuration (capo_amplifygen3.types.resource_configuration.ResourceConfiguration, optional): <p>The resource configuration for the integration.</p>
            environment_variables (list[capo_amplifygen3.types.integration_environment_variable_input.IntegrationEnvironmentVariableInput], optional): <p>The environment variables.</p>
            remove_environment_variable_keys (list[str], optional): <p>The keys of the environment variables to remove.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.update_integration_configuration_request.UpdateIntegrationConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.update_integration_configuration_response.UpdateIntegrationConfigurationResponse"
        ]:
            import capo_amplifygen3._operations.omega.update_integration_configuration

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.update_integration_configuration.async_update_integration_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_amplifygen3.types.update_integration_configuration_request.UpdateIntegrationConfigurationRequest",
        ) -> dict[str, Any]:
            import capo_amplifygen3.types.update_integration_configuration_request

            return capo_amplifygen3.types.update_integration_configuration_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "UpdateIntegrationConfiguration", redact_input=_redact_input
            ),
        )
        input_: capo_amplifygen3.types.update_integration_configuration_request.UpdateIntegrationConfigurationRequest = {
            "integration_name": integration_name
        }
        if integration_type_id is not None:
            input_["integration_type_id"] = integration_type_id
        if resource_configuration is not None:
            input_["resource_configuration"] = resource_configuration
        if environment_variables is not None:
            input_["environment_variables"] = environment_variables
        if remove_environment_variable_keys is not None:
            input_["remove_environment_variable_keys"] = (
                remove_environment_variable_keys
            )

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
        integration_name: "capo_amplifygen3.types.integration_name.IntegrationName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.delete_integration_configuration_response.DeleteIntegrationConfigurationResponse":
        """<p>Deletes an integration configuration.</p>

        Args:
            integration_name (str): <p>The name of the integration.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.delete_integration_configuration_request.DeleteIntegrationConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.delete_integration_configuration_response.DeleteIntegrationConfigurationResponse"
        ]:
            import capo_amplifygen3._operations.omega.delete_integration_configuration

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.delete_integration_configuration.async_delete_integration_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteIntegrationConfiguration")
        )
        input_: capo_amplifygen3.types.delete_integration_configuration_request.DeleteIntegrationConfigurationRequest = {
            "integration_name": integration_name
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
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "capo_amplifygen3.types.list_integration_configurations_response.ListIntegrationConfigurationsResponse":
        """<p>Returns a list of the integration configurations in the account.</p>

        Args:
            max_results (int, optional): <p>The maximum number of results to return in a single response.</p>
            next_token (str, optional): <p>The pagination token returned in a previous response, used to retrieve the next page of results.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.list_integration_configurations_request.ListIntegrationConfigurationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.list_integration_configurations_response.ListIntegrationConfigurationsResponse"
        ]:
            import capo_amplifygen3._operations.omega.list_integration_configurations

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.list_integration_configurations.async_list_integration_configurations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_amplifygen3.types.list_integration_configurations_response.ListIntegrationConfigurationsResponse",
        ) -> dict[str, Any]:
            import capo_amplifygen3.types.list_integration_configurations_response

            return capo_amplifygen3.types.list_integration_configurations_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "ListIntegrationConfigurations", redact_output=_redact_output
            ),
        )
        input_: capo_amplifygen3.types.list_integration_configurations_request.ListIntegrationConfigurationsRequest = {}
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
