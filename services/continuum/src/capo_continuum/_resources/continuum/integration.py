from __future__ import annotations

import uuid
from typing import TYPE_CHECKING, Any, Optional

import capo_continuum._auth._signers
import capo_continuum._auth._sigv4
from capo_continuum._services._pipeline import (
    AsyncOperationRequest,
    AsyncOperationResponse,
    OperationLogging,
    OperationRequest,
    OperationResponse,
    aexecute_pipeline,
    execute_pipeline,
)

if TYPE_CHECKING:
    import capo_continuum.types.create_integration_input
    import capo_continuum.types.create_integration_output
    import capo_continuum.types.delete_integration_input
    import capo_continuum.types.get_integration_input
    import capo_continuum.types.get_integration_output
    import capo_continuum.types.integration_client_token
    import capo_continuum.types.integration_id
    import capo_continuum.types.integration_name
    import capo_continuum.types.integration_summary
    import capo_continuum.types.kms_key_id
    import capo_continuum.types.list_integrations_input
    import capo_continuum.types.list_integrations_output
    import capo_continuum.types.max_results
    import capo_continuum.types.next_token
    import capo_continuum.types.provider_configuration
    import capo_continuum.types.tag_map
    import capo_continuum.types.update_integration_input
    import capo_continuum.types.update_integration_output
    import capo_continuum.types.update_provider_configuration
    from capo_continuum._services.async_continuum import (
        AsyncContinuumClient,
        AsyncContinuumClientConfig,
    )
    from capo_continuum._services.continuum import (
        ContinuumClient,
        ContinuumClientConfig,
    )


class Integration:
    def __init__(self, service: ContinuumClient) -> None:
        self._service = service

    def create(
        self,
        name: "capo_continuum.types.integration_name.IntegrationName",
        provider_configuration: "capo_continuum.types.provider_configuration.ProviderConfiguration",
        *,
        config_overrides: Optional[ContinuumClientConfig] = None,
        client_token: Optional[
            "capo_continuum.types.integration_client_token.IntegrationClientToken"
        ] = None,
        kms_key_id: Optional["capo_continuum.types.kms_key_id.KmsKeyId"] = None,
        tags: Optional["capo_continuum.types.tag_map.TagMap"] = None,
    ) -> "capo_continuum.types.create_integration_output.CreateIntegrationOutput":
        """Creates a Continuum Integration. The ContinuumControlPlane adapter Lambda forwards the API Gateway event (customer identity + FAS) to HoFES, which executes this operation.

        Args:
            client_token: Optional idempotency token identifying one create attempt within the caller's account, Region, and operation. The service treats requests with the same token and identical input as replays of the first attempt.
            name: Caller-provided name for the new integration. Unique per account.
            provider_configuration: Provider-specific configuration. Exactly one union member is set.
            kms_key_id: Optional customer managed KMS key ID. If present, Continuum provisions a Miyu CMK domain on this key and binds the integration's secrets to it.
            tags: Tags to add to the integration when it's created.

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the state of the resource and try again.</p>
            capo_continuum.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota. Request a quota increase or reduce your usage, then try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_continuum.types.create_integration_input.CreateIntegrationInput]",
        ) -> OperationResponse[
            "capo_continuum.types.create_integration_output.CreateIntegrationOutput"
        ]:
            import capo_continuum._operations.continuum.create_integration

            output, http_response = (
                capo_continuum._operations.continuum.create_integration.create_integration(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_continuum.types.create_integration_input.CreateIntegrationInput",
        ) -> dict[str, Any]:
            import capo_continuum.types.create_integration_input

            return capo_continuum.types.create_integration_input.redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service.operation_options(
            config_overrides,
            OperationLogging("CreateIntegration", redact_input=_redact_input),
        )
        input_: capo_continuum.types.create_integration_input.CreateIntegrationInput = {
            "name": name,
            "provider_configuration": provider_configuration,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if kms_key_id is not None:
            input_["kms_key_id"] = kms_key_id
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
        integration_id: "capo_continuum.types.integration_id.IntegrationId",
        *,
        config_overrides: Optional[ContinuumClientConfig] = None,
    ) -> "capo_continuum.types.get_integration_output.GetIntegrationOutput":
        """Reads a Continuum integration owned by the forwarded customer account.

        Args:
            integration_id: <p>The unique identifier of the integration to retrieve.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_continuum.types.get_integration_input.GetIntegrationInput]",
        ) -> OperationResponse[
            "capo_continuum.types.get_integration_output.GetIntegrationOutput"
        ]:
            import capo_continuum._operations.continuum.get_integration

            output, http_response = (
                capo_continuum._operations.continuum.get_integration.get_integration(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service.operation_options(
            config_overrides, OperationLogging("GetIntegration")
        )
        input_: capo_continuum.types.get_integration_input.GetIntegrationInput = {
            "integration_id": integration_id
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
        integration_id: "capo_continuum.types.integration_id.IntegrationId",
        provider_configuration: "capo_continuum.types.update_provider_configuration.UpdateProviderConfiguration",
        *,
        config_overrides: Optional[ContinuumClientConfig] = None,
    ) -> "capo_continuum.types.update_integration_output.UpdateIntegrationOutput":
        """Updates a Continuum integration. Only S3 integrations can be updated today; GitHub integrations cannot be modified. The integration's name, provider type, and bucket remain fixed.

        Args:
            integration_id: <p>The unique identifier of the S3 integration to update.</p>
            provider_configuration: Provider-specific changes to apply. The union member must match the integration's provider type, and only S3 integrations can be updated.

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the state of the resource and try again.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_continuum.types.update_integration_input.UpdateIntegrationInput]",
        ) -> OperationResponse[
            "capo_continuum.types.update_integration_output.UpdateIntegrationOutput"
        ]:
            import capo_continuum._operations.continuum.update_integration

            output, http_response = (
                capo_continuum._operations.continuum.update_integration.update_integration(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_continuum.types.update_integration_input.UpdateIntegrationInput",
        ) -> dict[str, Any]:
            import capo_continuum.types.update_integration_input

            return capo_continuum.types.update_integration_input.redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service.operation_options(
            config_overrides,
            OperationLogging("UpdateIntegration", redact_input=_redact_input),
        )
        input_: capo_continuum.types.update_integration_input.UpdateIntegrationInput = {
            "integration_id": integration_id,
            "provider_configuration": provider_configuration,
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def delete(
        self,
        integration_id: "capo_continuum.types.integration_id.IntegrationId",
        *,
        config_overrides: Optional[ContinuumClientConfig] = None,
    ) -> None:
        """Deletes a Continuum integration owned by the forwarded customer account.

        Args:
            integration_id: <p>The unique identifier of the integration to delete.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the state of the resource and try again.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_continuum.types.delete_integration_input.DeleteIntegrationInput]",
        ) -> OperationResponse[None]:
            import capo_continuum._operations.continuum.delete_integration

            output, http_response = (
                capo_continuum._operations.continuum.delete_integration.delete_integration(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service.operation_options(
            config_overrides, OperationLogging("DeleteIntegration")
        )
        input_: capo_continuum.types.delete_integration_input.DeleteIntegrationInput = {
            "integration_id": integration_id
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
        config_overrides: Optional[ContinuumClientConfig] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "capo_continuum.types.list_integrations_output.ListIntegrationsOutput":
        """Lists Continuum integrations owned by the forwarded customer account.

        Args:
            max_results: Maximum number of integrations to return per page.
            next_token: Pagination token returned by a previous call. Omit for the first request.

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_continuum.types.list_integrations_input.ListIntegrationsInput]",
        ) -> OperationResponse[
            "capo_continuum.types.list_integrations_output.ListIntegrationsOutput"
        ]:
            import capo_continuum._operations.continuum.list_integrations

            output, http_response = (
                capo_continuum._operations.continuum.list_integrations.list_integrations(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service.operation_options(
            config_overrides, OperationLogging("ListIntegrations")
        )
        input_: capo_continuum.types.list_integrations_input.ListIntegrationsInput = {}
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


class AsyncIntegration:
    def __init__(self, service: AsyncContinuumClient) -> None:
        self._service = service

    async def create(
        self,
        name: "capo_continuum.types.integration_name.IntegrationName",
        provider_configuration: "capo_continuum.types.provider_configuration.ProviderConfiguration",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        client_token: Optional[
            "capo_continuum.types.integration_client_token.IntegrationClientToken"
        ] = None,
        kms_key_id: Optional["capo_continuum.types.kms_key_id.KmsKeyId"] = None,
        tags: Optional["capo_continuum.types.tag_map.TagMap"] = None,
    ) -> "capo_continuum.types.create_integration_output.CreateIntegrationOutput":
        """Creates a Continuum Integration. The ContinuumControlPlane adapter Lambda forwards the API Gateway event (customer identity + FAS) to HoFES, which executes this operation.

        Args:
            client_token: Optional idempotency token identifying one create attempt within the caller's account, Region, and operation. The service treats requests with the same token and identical input as replays of the first attempt.
            name: Caller-provided name for the new integration. Unique per account.
            provider_configuration: Provider-specific configuration. Exactly one union member is set.
            kms_key_id: Optional customer managed KMS key ID. If present, Continuum provisions a Miyu CMK domain on this key and binds the integration's secrets to it.
            tags: Tags to add to the integration when it's created.

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the state of the resource and try again.</p>
            capo_continuum.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota. Request a quota increase or reduce your usage, then try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.create_integration_input.CreateIntegrationInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.create_integration_output.CreateIntegrationOutput"
        ]:
            import capo_continuum._operations.continuum.create_integration

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.create_integration.async_create_integration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_continuum.types.create_integration_input.CreateIntegrationInput",
        ) -> dict[str, Any]:
            import capo_continuum.types.create_integration_input

            return capo_continuum.types.create_integration_input.redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service.operation_options(
            config_overrides,
            OperationLogging("CreateIntegration", redact_input=_redact_input),
        )
        input_: capo_continuum.types.create_integration_input.CreateIntegrationInput = {
            "name": name,
            "provider_configuration": provider_configuration,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if kms_key_id is not None:
            input_["kms_key_id"] = kms_key_id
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
        integration_id: "capo_continuum.types.integration_id.IntegrationId",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.get_integration_output.GetIntegrationOutput":
        """Reads a Continuum integration owned by the forwarded customer account.

        Args:
            integration_id: <p>The unique identifier of the integration to retrieve.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.get_integration_input.GetIntegrationInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.get_integration_output.GetIntegrationOutput"
        ]:
            import capo_continuum._operations.continuum.get_integration

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.get_integration.async_get_integration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service.operation_options(
            config_overrides, OperationLogging("GetIntegration")
        )
        input_: capo_continuum.types.get_integration_input.GetIntegrationInput = {
            "integration_id": integration_id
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
        integration_id: "capo_continuum.types.integration_id.IntegrationId",
        provider_configuration: "capo_continuum.types.update_provider_configuration.UpdateProviderConfiguration",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.update_integration_output.UpdateIntegrationOutput":
        """Updates a Continuum integration. Only S3 integrations can be updated today; GitHub integrations cannot be modified. The integration's name, provider type, and bucket remain fixed.

        Args:
            integration_id: <p>The unique identifier of the S3 integration to update.</p>
            provider_configuration: Provider-specific changes to apply. The union member must match the integration's provider type, and only S3 integrations can be updated.

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the state of the resource and try again.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.update_integration_input.UpdateIntegrationInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.update_integration_output.UpdateIntegrationOutput"
        ]:
            import capo_continuum._operations.continuum.update_integration

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.update_integration.async_update_integration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_continuum.types.update_integration_input.UpdateIntegrationInput",
        ) -> dict[str, Any]:
            import capo_continuum.types.update_integration_input

            return capo_continuum.types.update_integration_input.redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service.operation_options(
            config_overrides,
            OperationLogging("UpdateIntegration", redact_input=_redact_input),
        )
        input_: capo_continuum.types.update_integration_input.UpdateIntegrationInput = {
            "integration_id": integration_id,
            "provider_configuration": provider_configuration,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete(
        self,
        integration_id: "capo_continuum.types.integration_id.IntegrationId",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> None:
        """Deletes a Continuum integration owned by the forwarded customer account.

        Args:
            integration_id: <p>The unique identifier of the integration to delete.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the state of the resource and try again.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.delete_integration_input.DeleteIntegrationInput]",
        ) -> AsyncOperationResponse[None]:
            import capo_continuum._operations.continuum.delete_integration

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.delete_integration.async_delete_integration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service.operation_options(
            config_overrides, OperationLogging("DeleteIntegration")
        )
        input_: capo_continuum.types.delete_integration_input.DeleteIntegrationInput = {
            "integration_id": integration_id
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
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "capo_continuum.types.list_integrations_output.ListIntegrationsOutput":
        """Lists Continuum integrations owned by the forwarded customer account.

        Args:
            max_results: Maximum number of integrations to return per page.
            next_token: Pagination token returned by a previous call. Omit for the first request.

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.list_integrations_input.ListIntegrationsInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.list_integrations_output.ListIntegrationsOutput"
        ]:
            import capo_continuum._operations.continuum.list_integrations

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.list_integrations.async_list_integrations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service.operation_options(
            config_overrides, OperationLogging("ListIntegrations")
        )
        input_: capo_continuum.types.list_integrations_input.ListIntegrationsInput = {}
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
