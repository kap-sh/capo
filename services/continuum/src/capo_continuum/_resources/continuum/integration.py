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
        *,
        name: "capo_continuum.types.integration_name.IntegrationName",
        provider_configuration: "capo_continuum.types.provider_configuration.ProviderConfiguration",
        config_overrides: Optional[ContinuumClientConfig] = None,
        client_token: Optional[
            "capo_continuum.types.integration_client_token.IntegrationClientToken"
        ] = None,
        kms_key_id: Optional["capo_continuum.types.kms_key_id.KmsKeyId"] = None,
        tags: Optional["capo_continuum.types.tag_map.TagMap"] = None,
    ) -> "capo_continuum.types.create_integration_output.CreateIntegrationOutput":
        """<p>Creates a new integration with an external source provider. Repeating an identical request with the same clientToken returns the original integrationId, integrationArn, and createdAt. Token records are retained for eight hours after success or terminal failure, including after the integration is deleted; replaying a deleted integration's token does not recreate it. An identical request with a retained terminal failure returns the recorded error.</p> <p>Reusing a token with different parameters returns ValidationException. A fresh token starts a new create attempt; if the name is already owned by another integration, ConflictException includes that integration's identifier. An attempt still in progress may return ThrottlingException with retryAfterSeconds set to 1; retry with the same token and identical parameters.</p> <p>GitHub authorization codes are single use. Retry an unresolved attempt with its original token and unchanged parameters first. If the service reports a terminal failure, an expired attempt, or a successful token exchange whose integration could not be saved, restart GitHub authorization with a fresh token and authorization code. The service does not checkpoint provider results for recovery by another request.</p>

        Args:
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>
            name (str): <p>The name of the resource.</p>
            provider_configuration (capo_continuum.types.provider_configuration.ProviderConfiguration): <p>Provider-specific configuration. Exactly one union member is set.</p>
            kms_key_id (str, optional): <p>Identifies a customer managed KMS key. On create, accepts a key ID, key ARN, alias name, or alias ARN. On read, the service returns the resolved key ARN.</p>
            tags (dict[str, str], optional): <p>The tags on a resource, as a map of tag keys to tag values. A resource carries at most 50 tags of your own, plus up to 3 <code>aws:cloudformation:</code> tags when a CloudFormation stack creates it.</p>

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

            return capo_continuum.types.create_integration_input._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service._operation_options(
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
        *,
        integration_id: "capo_continuum.types.integration_id.IntegrationId",
        config_overrides: Optional[ContinuumClientConfig] = None,
    ) -> "capo_continuum.types.get_integration_output.GetIntegrationOutput":
        """<p>Retrieves information about an integration.</p>

        Args:
            integration_id (str): <p>The identifier of the integration.</p>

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

        interceptors_, options_ = self._service._operation_options(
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
        *,
        integration_id: "capo_continuum.types.integration_id.IntegrationId",
        provider_configuration: "capo_continuum.types.update_provider_configuration.UpdateProviderConfiguration",
        config_overrides: Optional[ContinuumClientConfig] = None,
    ) -> "capo_continuum.types.update_integration_output.UpdateIntegrationOutput":
        """<p>Rotates the credentials used by an Amazon S3 integration. Only S3 integrations can be updated; GitHub integrations cannot be modified. The integration's name, provider type, and bucket remain fixed.</p> <p>The caller must have iam:PassRole permission for the supplied role, including when only the external ID changes. Continuum verifies that the role can be assumed with the requested external ID and can access the existing bucket before saving both credentials atomically. Omitting externalId preserves its current value. Repeating both current credentials leaves updatedAt unchanged, but still requires authorization and access validation.</p>

        Args:
            integration_id (str): <p>The identifier of the integration.</p>
            provider_configuration (capo_continuum.types.update_provider_configuration.UpdateProviderConfiguration): <p>Provider-specific changes to apply. The union member must match the integration's provider type, and only S3 integrations can be updated.</p>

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

            return capo_continuum.types.update_integration_input._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service._operation_options(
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
        *,
        integration_id: "capo_continuum.types.integration_id.IntegrationId",
        config_overrides: Optional[ContinuumClientConfig] = None,
    ) -> None:
        """<p>Deletes an integration and releases its name and account quota. Its retained CreateIntegration token receipt can still replay the original result without recreating the integration. Shared provider registrations are retained: deleting one integration does not remove provider access used by another integration. A fresh GitHub CreateIntegration attempt requires a fresh OAuth authorization code and a new clientToken.</p>

        Args:
            integration_id (str): <p>The identifier of the integration.</p>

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

        interceptors_, options_ = self._service._operation_options(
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
        """<p>Lists the integrations in your account in descending integrationId order.</p>

        Args:
            max_results (int, optional): <p>The maximum number of results to return in a single call. Must be between 1 and 100.</p>
            next_token (str, optional): <p>A pagination token returned by a previous call, used to retrieve the next page of results.</p>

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

        interceptors_, options_ = self._service._operation_options(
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
        *,
        name: "capo_continuum.types.integration_name.IntegrationName",
        provider_configuration: "capo_continuum.types.provider_configuration.ProviderConfiguration",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        client_token: Optional[
            "capo_continuum.types.integration_client_token.IntegrationClientToken"
        ] = None,
        kms_key_id: Optional["capo_continuum.types.kms_key_id.KmsKeyId"] = None,
        tags: Optional["capo_continuum.types.tag_map.TagMap"] = None,
    ) -> "capo_continuum.types.create_integration_output.CreateIntegrationOutput":
        """<p>Creates a new integration with an external source provider. Repeating an identical request with the same clientToken returns the original integrationId, integrationArn, and createdAt. Token records are retained for eight hours after success or terminal failure, including after the integration is deleted; replaying a deleted integration's token does not recreate it. An identical request with a retained terminal failure returns the recorded error.</p> <p>Reusing a token with different parameters returns ValidationException. A fresh token starts a new create attempt; if the name is already owned by another integration, ConflictException includes that integration's identifier. An attempt still in progress may return ThrottlingException with retryAfterSeconds set to 1; retry with the same token and identical parameters.</p> <p>GitHub authorization codes are single use. Retry an unresolved attempt with its original token and unchanged parameters first. If the service reports a terminal failure, an expired attempt, or a successful token exchange whose integration could not be saved, restart GitHub authorization with a fresh token and authorization code. The service does not checkpoint provider results for recovery by another request.</p>

        Args:
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>
            name (str): <p>The name of the resource.</p>
            provider_configuration (capo_continuum.types.provider_configuration.ProviderConfiguration): <p>Provider-specific configuration. Exactly one union member is set.</p>
            kms_key_id (str, optional): <p>Identifies a customer managed KMS key. On create, accepts a key ID, key ARN, alias name, or alias ARN. On read, the service returns the resolved key ARN.</p>
            tags (dict[str, str], optional): <p>The tags on a resource, as a map of tag keys to tag values. A resource carries at most 50 tags of your own, plus up to 3 <code>aws:cloudformation:</code> tags when a CloudFormation stack creates it.</p>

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

            return capo_continuum.types.create_integration_input._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service._operation_options(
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
        *,
        integration_id: "capo_continuum.types.integration_id.IntegrationId",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.get_integration_output.GetIntegrationOutput":
        """<p>Retrieves information about an integration.</p>

        Args:
            integration_id (str): <p>The identifier of the integration.</p>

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

        interceptors_, options_ = self._service._operation_options(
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
        *,
        integration_id: "capo_continuum.types.integration_id.IntegrationId",
        provider_configuration: "capo_continuum.types.update_provider_configuration.UpdateProviderConfiguration",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.update_integration_output.UpdateIntegrationOutput":
        """<p>Rotates the credentials used by an Amazon S3 integration. Only S3 integrations can be updated; GitHub integrations cannot be modified. The integration's name, provider type, and bucket remain fixed.</p> <p>The caller must have iam:PassRole permission for the supplied role, including when only the external ID changes. Continuum verifies that the role can be assumed with the requested external ID and can access the existing bucket before saving both credentials atomically. Omitting externalId preserves its current value. Repeating both current credentials leaves updatedAt unchanged, but still requires authorization and access validation.</p>

        Args:
            integration_id (str): <p>The identifier of the integration.</p>
            provider_configuration (capo_continuum.types.update_provider_configuration.UpdateProviderConfiguration): <p>Provider-specific changes to apply. The union member must match the integration's provider type, and only S3 integrations can be updated.</p>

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

            return capo_continuum.types.update_integration_input._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service._operation_options(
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
        *,
        integration_id: "capo_continuum.types.integration_id.IntegrationId",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> None:
        """<p>Deletes an integration and releases its name and account quota. Its retained CreateIntegration token receipt can still replay the original result without recreating the integration. Shared provider registrations are retained: deleting one integration does not remove provider access used by another integration. A fresh GitHub CreateIntegration attempt requires a fresh OAuth authorization code and a new clientToken.</p>

        Args:
            integration_id (str): <p>The identifier of the integration.</p>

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

        interceptors_, options_ = self._service._operation_options(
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
        """<p>Lists the integrations in your account in descending integrationId order.</p>

        Args:
            max_results (int, optional): <p>The maximum number of results to return in a single call. Must be between 1 and 100.</p>
            next_token (str, optional): <p>A pagination token returned by a previous call, used to retrieve the next page of results.</p>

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

        interceptors_, options_ = self._service._operation_options(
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
