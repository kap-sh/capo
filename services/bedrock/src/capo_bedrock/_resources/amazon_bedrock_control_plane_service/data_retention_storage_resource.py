from __future__ import annotations

from typing import TYPE_CHECKING, Optional

import capo_bedrock._auth._signers
import capo_bedrock._auth._sigv4
from capo_bedrock._services._pipeline import (
    AsyncOperationRequest,
    AsyncOperationResponse,
    OperationLogging,
    OperationRequest,
    OperationResponse,
    aexecute_pipeline,
    execute_pipeline,
)

if TYPE_CHECKING:
    import capo_bedrock.types.data_retention_storage_configuration
    import capo_bedrock.types.data_retention_storage_destination
    import capo_bedrock.types.data_retention_storage_model_provider
    import capo_bedrock.types.delete_account_data_retention_storage_request
    import capo_bedrock.types.delete_account_data_retention_storage_response
    import capo_bedrock.types.delete_organization_data_retention_storage_request
    import capo_bedrock.types.delete_organization_data_retention_storage_response
    import capo_bedrock.types.delete_project_data_retention_storage_request
    import capo_bedrock.types.delete_project_data_retention_storage_response
    import capo_bedrock.types.get_account_data_retention_storage_request
    import capo_bedrock.types.get_account_data_retention_storage_response
    import capo_bedrock.types.get_organization_data_retention_storage_request
    import capo_bedrock.types.get_organization_data_retention_storage_response
    import capo_bedrock.types.get_project_data_retention_storage_request
    import capo_bedrock.types.get_project_data_retention_storage_response
    import capo_bedrock.types.project_identifier
    import capo_bedrock.types.put_account_data_retention_storage_request
    import capo_bedrock.types.put_account_data_retention_storage_response
    import capo_bedrock.types.put_organization_data_retention_storage_request
    import capo_bedrock.types.put_organization_data_retention_storage_response
    import capo_bedrock.types.put_project_data_retention_storage_request
    import capo_bedrock.types.put_project_data_retention_storage_response
    from capo_bedrock._services.async_bedrock import (
        AsyncBedrockClient,
        AsyncBedrockClientConfig,
    )
    from capo_bedrock._services.bedrock import BedrockClient, BedrockClientConfig


class DataRetentionStorageResource:
    def __init__(self, service: BedrockClient) -> None:
        self._service = service

    def delete_account_data_retention_storage(
        self,
        *,
        model_provider: "capo_bedrock.types.data_retention_storage_model_provider.DataRetentionStorageModelProvider",
        config_overrides: Optional[BedrockClientConfig] = None,
    ) -> "capo_bedrock.types.delete_account_data_retention_storage_response.DeleteAccountDataRetentionStorageResponse":
        """<p>Deletes your account's retention storage configuration for a model provider. Deleting an absent configuration succeeds. You do not need to participate in the program to delete the configuration. You can delete it even if your account is ineligible or its eligibility is revoked.</p>

        Args:
            model_provider (capo_bedrock.types.data_retention_storage_model_provider.DataRetentionStorageModelProvider): <p>The model provider whose retention storage configuration is addressed by this request.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_bedrock.types.delete_account_data_retention_storage_request.DeleteAccountDataRetentionStorageRequest]",
        ) -> OperationResponse[
            "capo_bedrock.types.delete_account_data_retention_storage_response.DeleteAccountDataRetentionStorageResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.delete_account_data_retention_storage

            output, http_response = (
                capo_bedrock._operations.amazon_bedrock_control_plane_service.delete_account_data_retention_storage.delete_account_data_retention_storage(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteAccountDataRetentionStorage")
        )
        input_: capo_bedrock.types.delete_account_data_retention_storage_request.DeleteAccountDataRetentionStorageRequest = {
            "model_provider": model_provider
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def delete_organization_data_retention_storage(
        self,
        *,
        model_provider: "capo_bedrock.types.data_retention_storage_model_provider.DataRetentionStorageModelProvider",
        config_overrides: Optional[BedrockClientConfig] = None,
    ) -> "capo_bedrock.types.delete_organization_data_retention_storage_response.DeleteOrganizationDataRetentionStorageResponse":
        """<p>Deletes the organization's retention storage configuration for a model provider. The caller must be the organization's management account or a delegated administrator. Deleting an absent configuration succeeds; no program participation is required to delete.</p>

        Args:
            model_provider (capo_bedrock.types.data_retention_storage_model_provider.DataRetentionStorageModelProvider): <p>The model provider whose retention storage configuration is addressed by this request.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_bedrock.types.delete_organization_data_retention_storage_request.DeleteOrganizationDataRetentionStorageRequest]",
        ) -> OperationResponse[
            "capo_bedrock.types.delete_organization_data_retention_storage_response.DeleteOrganizationDataRetentionStorageResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.delete_organization_data_retention_storage

            output, http_response = (
                capo_bedrock._operations.amazon_bedrock_control_plane_service.delete_organization_data_retention_storage.delete_organization_data_retention_storage(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteOrganizationDataRetentionStorage")
        )
        input_: capo_bedrock.types.delete_organization_data_retention_storage_request.DeleteOrganizationDataRetentionStorageRequest = {
            "model_provider": model_provider
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def delete_project_data_retention_storage(
        self,
        project_identifier: "capo_bedrock.types.project_identifier.ProjectIdentifier",
        *,
        model_provider: "capo_bedrock.types.data_retention_storage_model_provider.DataRetentionStorageModelProvider",
        config_overrides: Optional[BedrockClientConfig] = None,
    ) -> "capo_bedrock.types.delete_project_data_retention_storage_response.DeleteProjectDataRetentionStorageResponse":
        """<p>Deletes a project's retention storage configuration for a model provider. Deleting an absent configuration on an active project succeeds. If the project does not exist or your account does not own it, the operation returns <code>ResourceNotFoundException</code>. For an archived project, the operation returns <code>ValidationException</code>. You can read the archived project's stored configuration until Amazon Bedrock purges the project. You do not need to participate in the program to delete the configuration.</p>

        Args:
            project_identifier (str): <p>The ID or ARN of a named project owned by the calling account in this AWS Region. The default project is not supported; use the account-level retention storage operations instead.</p>
            model_provider (capo_bedrock.types.data_retention_storage_model_provider.DataRetentionStorageModelProvider): <p>The model provider whose retention storage configuration is addressed by this request.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_bedrock.types.delete_project_data_retention_storage_request.DeleteProjectDataRetentionStorageRequest]",
        ) -> OperationResponse[
            "capo_bedrock.types.delete_project_data_retention_storage_response.DeleteProjectDataRetentionStorageResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.delete_project_data_retention_storage

            output, http_response = (
                capo_bedrock._operations.amazon_bedrock_control_plane_service.delete_project_data_retention_storage.delete_project_data_retention_storage(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteProjectDataRetentionStorage")
        )
        input_: capo_bedrock.types.delete_project_data_retention_storage_request.DeleteProjectDataRetentionStorageRequest = {
            "project_identifier": project_identifier,
            "model_provider": model_provider,
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def get_account_data_retention_storage(
        self,
        *,
        model_provider: "capo_bedrock.types.data_retention_storage_model_provider.DataRetentionStorageModelProvider",
        config_overrides: Optional[BedrockClientConfig] = None,
    ) -> "capo_bedrock.types.get_account_data_retention_storage_response.GetAccountDataRetentionStorageResponse":
        """<p>Returns your account's stored retention storage configuration for a model provider. Amazon Bedrock determines whether the configuration applies when processing an inference request. Returns <code>ResourceNotFoundException</code> when no configuration exists.</p>

        Args:
            model_provider (capo_bedrock.types.data_retention_storage_model_provider.DataRetentionStorageModelProvider): <p>The model provider whose retention storage configuration is addressed by this request.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_bedrock.types.get_account_data_retention_storage_request.GetAccountDataRetentionStorageRequest]",
        ) -> OperationResponse[
            "capo_bedrock.types.get_account_data_retention_storage_response.GetAccountDataRetentionStorageResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.get_account_data_retention_storage

            output, http_response = (
                capo_bedrock._operations.amazon_bedrock_control_plane_service.get_account_data_retention_storage.get_account_data_retention_storage(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetAccountDataRetentionStorage")
        )
        input_: capo_bedrock.types.get_account_data_retention_storage_request.GetAccountDataRetentionStorageRequest = {
            "model_provider": model_provider
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def get_organization_data_retention_storage(
        self,
        *,
        model_provider: "capo_bedrock.types.data_retention_storage_model_provider.DataRetentionStorageModelProvider",
        config_overrides: Optional[BedrockClientConfig] = None,
    ) -> "capo_bedrock.types.get_organization_data_retention_storage_response.GetOrganizationDataRetentionStorageResponse":
        """<p>Returns the organization's retention storage configuration for a model provider. The caller must be the organization's management account or a delegated administrator. Returns ResourceNotFoundException when no configuration exists.</p>

        Args:
            model_provider (capo_bedrock.types.data_retention_storage_model_provider.DataRetentionStorageModelProvider): <p>The model provider whose retention storage configuration is addressed by this request.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_bedrock.types.get_organization_data_retention_storage_request.GetOrganizationDataRetentionStorageRequest]",
        ) -> OperationResponse[
            "capo_bedrock.types.get_organization_data_retention_storage_response.GetOrganizationDataRetentionStorageResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.get_organization_data_retention_storage

            output, http_response = (
                capo_bedrock._operations.amazon_bedrock_control_plane_service.get_organization_data_retention_storage.get_organization_data_retention_storage(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetOrganizationDataRetentionStorage")
        )
        input_: capo_bedrock.types.get_organization_data_retention_storage_request.GetOrganizationDataRetentionStorageRequest = {
            "model_provider": model_provider
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def get_project_data_retention_storage(
        self,
        project_identifier: "capo_bedrock.types.project_identifier.ProjectIdentifier",
        *,
        model_provider: "capo_bedrock.types.data_retention_storage_model_provider.DataRetentionStorageModelProvider",
        config_overrides: Optional[BedrockClientConfig] = None,
    ) -> "capo_bedrock.types.get_project_data_retention_storage_response.GetProjectDataRetentionStorageResponse":
        """<p>Returns a project's retention storage configuration for a model provider. Returns ResourceNotFoundException when the project does not exist, is not owned by the calling account, or has no configuration.</p>

        Args:
            project_identifier (str): <p>The ID or ARN of a named project owned by the calling account in this AWS Region. The default project is not supported; use the account-level retention storage operations instead.</p>
            model_provider (capo_bedrock.types.data_retention_storage_model_provider.DataRetentionStorageModelProvider): <p>The model provider whose retention storage configuration is addressed by this request.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_bedrock.types.get_project_data_retention_storage_request.GetProjectDataRetentionStorageRequest]",
        ) -> OperationResponse[
            "capo_bedrock.types.get_project_data_retention_storage_response.GetProjectDataRetentionStorageResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.get_project_data_retention_storage

            output, http_response = (
                capo_bedrock._operations.amazon_bedrock_control_plane_service.get_project_data_retention_storage.get_project_data_retention_storage(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetProjectDataRetentionStorage")
        )
        input_: capo_bedrock.types.get_project_data_retention_storage_request.GetProjectDataRetentionStorageRequest = {
            "project_identifier": project_identifier,
            "model_provider": model_provider,
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def put_account_data_retention_storage(
        self,
        *,
        model_provider: "capo_bedrock.types.data_retention_storage_model_provider.DataRetentionStorageModelProvider",
        storage_destination: "capo_bedrock.types.data_retention_storage_destination.DataRetentionStorageDestination",
        config_overrides: Optional[BedrockClientConfig] = None,
        storage_configuration: Optional[
            "capo_bedrock.types.data_retention_storage_configuration.DataRetentionStorageConfiguration"
        ] = None,
    ) -> "capo_bedrock.types.put_account_data_retention_storage_response.PutAccountDataRetentionStorageResponse":
        """<p>Creates or replaces the calling account's retention storage record for a model provider. Amazon Bedrock identifies the account from your authenticated request. Requires resolved trusted access eligibility for a storage-capable program of the provider at a covering scope; otherwise returns ConflictException. Writes replace the whole record; the last write wins.</p> <p>For <code>customer_managed</code> destinations, Amazon Bedrock validates the caller's and service's access to the bucket and key before saving the configuration. The bucket and key must be in the AWS Region where you register the configuration. Validation failures reject the write.</p>

        Args:
            model_provider (capo_bedrock.types.data_retention_storage_model_provider.DataRetentionStorageModelProvider): <p>The model provider whose retention storage configuration is addressed by this request.</p>
            storage_destination (capo_bedrock.types.data_retention_storage_destination.DataRetentionStorageDestination): <p>Where retained data is delivered for this scope. customer_managed requires storageConfiguration; amazon_managed forbids it.</p>
            storage_configuration (capo_bedrock.types.data_retention_storage_configuration.DataRetentionStorageConfiguration, optional): <p>Destination bucket and key. Required when storageDestination is customer_managed; rejected with ValidationException when amazon_managed.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.conflict_exception.ConflictException: <p>Error occurred because of a conflict while performing an operation.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_bedrock.types.put_account_data_retention_storage_request.PutAccountDataRetentionStorageRequest]",
        ) -> OperationResponse[
            "capo_bedrock.types.put_account_data_retention_storage_response.PutAccountDataRetentionStorageResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.put_account_data_retention_storage

            output, http_response = (
                capo_bedrock._operations.amazon_bedrock_control_plane_service.put_account_data_retention_storage.put_account_data_retention_storage(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("PutAccountDataRetentionStorage")
        )
        input_: capo_bedrock.types.put_account_data_retention_storage_request.PutAccountDataRetentionStorageRequest = {
            "model_provider": model_provider,
            "storage_destination": storage_destination,
        }
        if storage_configuration is not None:
            input_["storage_configuration"] = storage_configuration

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def put_organization_data_retention_storage(
        self,
        *,
        model_provider: "capo_bedrock.types.data_retention_storage_model_provider.DataRetentionStorageModelProvider",
        storage_destination: "capo_bedrock.types.data_retention_storage_destination.DataRetentionStorageDestination",
        config_overrides: Optional[BedrockClientConfig] = None,
        storage_configuration: Optional[
            "capo_bedrock.types.data_retention_storage_configuration.DataRetentionStorageConfiguration"
        ] = None,
    ) -> "capo_bedrock.types.put_organization_data_retention_storage_response.PutOrganizationDataRetentionStorageResponse":
        """<p>Creates or replaces the organization's retention storage record for a model provider. The organization is resolved from the authenticated caller's management context; the caller must be the organization's management account or a delegated administrator. Requires resolved organization-scope trusted access eligibility for a storage-capable program of the provider; otherwise returns ConflictException. Writes replace the whole record; the last write wins.</p> <p>For <code>customer_managed</code> destinations, Amazon Bedrock validates the caller's and service's access to the bucket and key before saving the configuration. The bucket and key must be in the AWS Region where you register the configuration. Validation failures reject the write.</p>

        Args:
            model_provider (capo_bedrock.types.data_retention_storage_model_provider.DataRetentionStorageModelProvider): <p>The model provider whose retention storage configuration is addressed by this request.</p>
            storage_destination (capo_bedrock.types.data_retention_storage_destination.DataRetentionStorageDestination): <p>Where retained data is delivered for this scope. customer_managed requires storageConfiguration; amazon_managed forbids it.</p>
            storage_configuration (capo_bedrock.types.data_retention_storage_configuration.DataRetentionStorageConfiguration, optional): <p>Destination bucket and key. Required when storageDestination is customer_managed; rejected with ValidationException when amazon_managed.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.conflict_exception.ConflictException: <p>Error occurred because of a conflict while performing an operation.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_bedrock.types.put_organization_data_retention_storage_request.PutOrganizationDataRetentionStorageRequest]",
        ) -> OperationResponse[
            "capo_bedrock.types.put_organization_data_retention_storage_response.PutOrganizationDataRetentionStorageResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.put_organization_data_retention_storage

            output, http_response = (
                capo_bedrock._operations.amazon_bedrock_control_plane_service.put_organization_data_retention_storage.put_organization_data_retention_storage(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("PutOrganizationDataRetentionStorage")
        )
        input_: capo_bedrock.types.put_organization_data_retention_storage_request.PutOrganizationDataRetentionStorageRequest = {
            "model_provider": model_provider,
            "storage_destination": storage_destination,
        }
        if storage_configuration is not None:
            input_["storage_configuration"] = storage_configuration

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def put_project_data_retention_storage(
        self,
        project_identifier: "capo_bedrock.types.project_identifier.ProjectIdentifier",
        *,
        model_provider: "capo_bedrock.types.data_retention_storage_model_provider.DataRetentionStorageModelProvider",
        storage_destination: "capo_bedrock.types.data_retention_storage_destination.DataRetentionStorageDestination",
        config_overrides: Optional[BedrockClientConfig] = None,
        storage_configuration: Optional[
            "capo_bedrock.types.data_retention_storage_configuration.DataRetentionStorageConfiguration"
        ] = None,
    ) -> "capo_bedrock.types.put_project_data_retention_storage_response.PutProjectDataRetentionStorageResponse":
        """<p>Creates or replaces a project's retention storage record for a model provider. The project must be active in this AWS Region and owned by the calling account. A missing or unowned project returns <code>ResourceNotFoundException</code>; an archived project returns <code>ValidationException</code>.</p> <p>Requires applicable project, account, or organization approval for a storage-capable trusted access program of the provider, with no applicable revocation. Otherwise, the operation returns <code>ConflictException</code>. Enrollment is not required to save the configuration.</p> <p>The request replaces the complete stored configuration. The last successful write wins.</p> <p>For <code>customer_managed</code> destinations, Amazon Bedrock validates the caller's and service's access to the bucket and key before saving the configuration. The bucket and key must be in the AWS Region where you register the configuration. Validation failures reject the write.</p>

        Args:
            project_identifier (str): <p>The ID or ARN of a named project owned by the calling account in this AWS Region. The default project is not supported; use the account-level retention storage operations instead.</p>
            model_provider (capo_bedrock.types.data_retention_storage_model_provider.DataRetentionStorageModelProvider): <p>The model provider whose retention storage configuration is addressed by this request.</p>
            storage_destination (capo_bedrock.types.data_retention_storage_destination.DataRetentionStorageDestination): <p>Where retained data is delivered for this scope. customer_managed requires storageConfiguration; amazon_managed forbids it.</p>
            storage_configuration (capo_bedrock.types.data_retention_storage_configuration.DataRetentionStorageConfiguration, optional): <p>Destination bucket and key. Required when storageDestination is customer_managed; rejected with ValidationException when amazon_managed.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.conflict_exception.ConflictException: <p>Error occurred because of a conflict while performing an operation.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_bedrock.types.put_project_data_retention_storage_request.PutProjectDataRetentionStorageRequest]",
        ) -> OperationResponse[
            "capo_bedrock.types.put_project_data_retention_storage_response.PutProjectDataRetentionStorageResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.put_project_data_retention_storage

            output, http_response = (
                capo_bedrock._operations.amazon_bedrock_control_plane_service.put_project_data_retention_storage.put_project_data_retention_storage(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("PutProjectDataRetentionStorage")
        )
        input_: capo_bedrock.types.put_project_data_retention_storage_request.PutProjectDataRetentionStorageRequest = {
            "project_identifier": project_identifier,
            "model_provider": model_provider,
            "storage_destination": storage_destination,
        }
        if storage_configuration is not None:
            input_["storage_configuration"] = storage_configuration

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output


class AsyncDataRetentionStorageResource:
    def __init__(self, service: AsyncBedrockClient) -> None:
        self._service = service

    async def delete_account_data_retention_storage(
        self,
        *,
        model_provider: "capo_bedrock.types.data_retention_storage_model_provider.DataRetentionStorageModelProvider",
        config_overrides: Optional[AsyncBedrockClientConfig] = None,
    ) -> "capo_bedrock.types.delete_account_data_retention_storage_response.DeleteAccountDataRetentionStorageResponse":
        """<p>Deletes your account's retention storage configuration for a model provider. Deleting an absent configuration succeeds. You do not need to participate in the program to delete the configuration. You can delete it even if your account is ineligible or its eligibility is revoked.</p>

        Args:
            model_provider (capo_bedrock.types.data_retention_storage_model_provider.DataRetentionStorageModelProvider): <p>The model provider whose retention storage configuration is addressed by this request.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock.types.delete_account_data_retention_storage_request.DeleteAccountDataRetentionStorageRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock.types.delete_account_data_retention_storage_response.DeleteAccountDataRetentionStorageResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.delete_account_data_retention_storage

            (
                output,
                http_response,
            ) = await capo_bedrock._operations.amazon_bedrock_control_plane_service.delete_account_data_retention_storage.async_delete_account_data_retention_storage(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteAccountDataRetentionStorage")
        )
        input_: capo_bedrock.types.delete_account_data_retention_storage_request.DeleteAccountDataRetentionStorageRequest = {
            "model_provider": model_provider
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_organization_data_retention_storage(
        self,
        *,
        model_provider: "capo_bedrock.types.data_retention_storage_model_provider.DataRetentionStorageModelProvider",
        config_overrides: Optional[AsyncBedrockClientConfig] = None,
    ) -> "capo_bedrock.types.delete_organization_data_retention_storage_response.DeleteOrganizationDataRetentionStorageResponse":
        """<p>Deletes the organization's retention storage configuration for a model provider. The caller must be the organization's management account or a delegated administrator. Deleting an absent configuration succeeds; no program participation is required to delete.</p>

        Args:
            model_provider (capo_bedrock.types.data_retention_storage_model_provider.DataRetentionStorageModelProvider): <p>The model provider whose retention storage configuration is addressed by this request.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock.types.delete_organization_data_retention_storage_request.DeleteOrganizationDataRetentionStorageRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock.types.delete_organization_data_retention_storage_response.DeleteOrganizationDataRetentionStorageResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.delete_organization_data_retention_storage

            (
                output,
                http_response,
            ) = await capo_bedrock._operations.amazon_bedrock_control_plane_service.delete_organization_data_retention_storage.async_delete_organization_data_retention_storage(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteOrganizationDataRetentionStorage")
        )
        input_: capo_bedrock.types.delete_organization_data_retention_storage_request.DeleteOrganizationDataRetentionStorageRequest = {
            "model_provider": model_provider
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_project_data_retention_storage(
        self,
        project_identifier: "capo_bedrock.types.project_identifier.ProjectIdentifier",
        *,
        model_provider: "capo_bedrock.types.data_retention_storage_model_provider.DataRetentionStorageModelProvider",
        config_overrides: Optional[AsyncBedrockClientConfig] = None,
    ) -> "capo_bedrock.types.delete_project_data_retention_storage_response.DeleteProjectDataRetentionStorageResponse":
        """<p>Deletes a project's retention storage configuration for a model provider. Deleting an absent configuration on an active project succeeds. If the project does not exist or your account does not own it, the operation returns <code>ResourceNotFoundException</code>. For an archived project, the operation returns <code>ValidationException</code>. You can read the archived project's stored configuration until Amazon Bedrock purges the project. You do not need to participate in the program to delete the configuration.</p>

        Args:
            project_identifier (str): <p>The ID or ARN of a named project owned by the calling account in this AWS Region. The default project is not supported; use the account-level retention storage operations instead.</p>
            model_provider (capo_bedrock.types.data_retention_storage_model_provider.DataRetentionStorageModelProvider): <p>The model provider whose retention storage configuration is addressed by this request.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock.types.delete_project_data_retention_storage_request.DeleteProjectDataRetentionStorageRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock.types.delete_project_data_retention_storage_response.DeleteProjectDataRetentionStorageResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.delete_project_data_retention_storage

            (
                output,
                http_response,
            ) = await capo_bedrock._operations.amazon_bedrock_control_plane_service.delete_project_data_retention_storage.async_delete_project_data_retention_storage(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteProjectDataRetentionStorage")
        )
        input_: capo_bedrock.types.delete_project_data_retention_storage_request.DeleteProjectDataRetentionStorageRequest = {
            "project_identifier": project_identifier,
            "model_provider": model_provider,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_account_data_retention_storage(
        self,
        *,
        model_provider: "capo_bedrock.types.data_retention_storage_model_provider.DataRetentionStorageModelProvider",
        config_overrides: Optional[AsyncBedrockClientConfig] = None,
    ) -> "capo_bedrock.types.get_account_data_retention_storage_response.GetAccountDataRetentionStorageResponse":
        """<p>Returns your account's stored retention storage configuration for a model provider. Amazon Bedrock determines whether the configuration applies when processing an inference request. Returns <code>ResourceNotFoundException</code> when no configuration exists.</p>

        Args:
            model_provider (capo_bedrock.types.data_retention_storage_model_provider.DataRetentionStorageModelProvider): <p>The model provider whose retention storage configuration is addressed by this request.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock.types.get_account_data_retention_storage_request.GetAccountDataRetentionStorageRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock.types.get_account_data_retention_storage_response.GetAccountDataRetentionStorageResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.get_account_data_retention_storage

            (
                output,
                http_response,
            ) = await capo_bedrock._operations.amazon_bedrock_control_plane_service.get_account_data_retention_storage.async_get_account_data_retention_storage(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetAccountDataRetentionStorage")
        )
        input_: capo_bedrock.types.get_account_data_retention_storage_request.GetAccountDataRetentionStorageRequest = {
            "model_provider": model_provider
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_organization_data_retention_storage(
        self,
        *,
        model_provider: "capo_bedrock.types.data_retention_storage_model_provider.DataRetentionStorageModelProvider",
        config_overrides: Optional[AsyncBedrockClientConfig] = None,
    ) -> "capo_bedrock.types.get_organization_data_retention_storage_response.GetOrganizationDataRetentionStorageResponse":
        """<p>Returns the organization's retention storage configuration for a model provider. The caller must be the organization's management account or a delegated administrator. Returns ResourceNotFoundException when no configuration exists.</p>

        Args:
            model_provider (capo_bedrock.types.data_retention_storage_model_provider.DataRetentionStorageModelProvider): <p>The model provider whose retention storage configuration is addressed by this request.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock.types.get_organization_data_retention_storage_request.GetOrganizationDataRetentionStorageRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock.types.get_organization_data_retention_storage_response.GetOrganizationDataRetentionStorageResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.get_organization_data_retention_storage

            (
                output,
                http_response,
            ) = await capo_bedrock._operations.amazon_bedrock_control_plane_service.get_organization_data_retention_storage.async_get_organization_data_retention_storage(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetOrganizationDataRetentionStorage")
        )
        input_: capo_bedrock.types.get_organization_data_retention_storage_request.GetOrganizationDataRetentionStorageRequest = {
            "model_provider": model_provider
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_project_data_retention_storage(
        self,
        project_identifier: "capo_bedrock.types.project_identifier.ProjectIdentifier",
        *,
        model_provider: "capo_bedrock.types.data_retention_storage_model_provider.DataRetentionStorageModelProvider",
        config_overrides: Optional[AsyncBedrockClientConfig] = None,
    ) -> "capo_bedrock.types.get_project_data_retention_storage_response.GetProjectDataRetentionStorageResponse":
        """<p>Returns a project's retention storage configuration for a model provider. Returns ResourceNotFoundException when the project does not exist, is not owned by the calling account, or has no configuration.</p>

        Args:
            project_identifier (str): <p>The ID or ARN of a named project owned by the calling account in this AWS Region. The default project is not supported; use the account-level retention storage operations instead.</p>
            model_provider (capo_bedrock.types.data_retention_storage_model_provider.DataRetentionStorageModelProvider): <p>The model provider whose retention storage configuration is addressed by this request.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock.types.get_project_data_retention_storage_request.GetProjectDataRetentionStorageRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock.types.get_project_data_retention_storage_response.GetProjectDataRetentionStorageResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.get_project_data_retention_storage

            (
                output,
                http_response,
            ) = await capo_bedrock._operations.amazon_bedrock_control_plane_service.get_project_data_retention_storage.async_get_project_data_retention_storage(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetProjectDataRetentionStorage")
        )
        input_: capo_bedrock.types.get_project_data_retention_storage_request.GetProjectDataRetentionStorageRequest = {
            "project_identifier": project_identifier,
            "model_provider": model_provider,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_account_data_retention_storage(
        self,
        *,
        model_provider: "capo_bedrock.types.data_retention_storage_model_provider.DataRetentionStorageModelProvider",
        storage_destination: "capo_bedrock.types.data_retention_storage_destination.DataRetentionStorageDestination",
        config_overrides: Optional[AsyncBedrockClientConfig] = None,
        storage_configuration: Optional[
            "capo_bedrock.types.data_retention_storage_configuration.DataRetentionStorageConfiguration"
        ] = None,
    ) -> "capo_bedrock.types.put_account_data_retention_storage_response.PutAccountDataRetentionStorageResponse":
        """<p>Creates or replaces the calling account's retention storage record for a model provider. Amazon Bedrock identifies the account from your authenticated request. Requires resolved trusted access eligibility for a storage-capable program of the provider at a covering scope; otherwise returns ConflictException. Writes replace the whole record; the last write wins.</p> <p>For <code>customer_managed</code> destinations, Amazon Bedrock validates the caller's and service's access to the bucket and key before saving the configuration. The bucket and key must be in the AWS Region where you register the configuration. Validation failures reject the write.</p>

        Args:
            model_provider (capo_bedrock.types.data_retention_storage_model_provider.DataRetentionStorageModelProvider): <p>The model provider whose retention storage configuration is addressed by this request.</p>
            storage_destination (capo_bedrock.types.data_retention_storage_destination.DataRetentionStorageDestination): <p>Where retained data is delivered for this scope. customer_managed requires storageConfiguration; amazon_managed forbids it.</p>
            storage_configuration (capo_bedrock.types.data_retention_storage_configuration.DataRetentionStorageConfiguration, optional): <p>Destination bucket and key. Required when storageDestination is customer_managed; rejected with ValidationException when amazon_managed.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.conflict_exception.ConflictException: <p>Error occurred because of a conflict while performing an operation.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock.types.put_account_data_retention_storage_request.PutAccountDataRetentionStorageRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock.types.put_account_data_retention_storage_response.PutAccountDataRetentionStorageResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.put_account_data_retention_storage

            (
                output,
                http_response,
            ) = await capo_bedrock._operations.amazon_bedrock_control_plane_service.put_account_data_retention_storage.async_put_account_data_retention_storage(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("PutAccountDataRetentionStorage")
        )
        input_: capo_bedrock.types.put_account_data_retention_storage_request.PutAccountDataRetentionStorageRequest = {
            "model_provider": model_provider,
            "storage_destination": storage_destination,
        }
        if storage_configuration is not None:
            input_["storage_configuration"] = storage_configuration

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_organization_data_retention_storage(
        self,
        *,
        model_provider: "capo_bedrock.types.data_retention_storage_model_provider.DataRetentionStorageModelProvider",
        storage_destination: "capo_bedrock.types.data_retention_storage_destination.DataRetentionStorageDestination",
        config_overrides: Optional[AsyncBedrockClientConfig] = None,
        storage_configuration: Optional[
            "capo_bedrock.types.data_retention_storage_configuration.DataRetentionStorageConfiguration"
        ] = None,
    ) -> "capo_bedrock.types.put_organization_data_retention_storage_response.PutOrganizationDataRetentionStorageResponse":
        """<p>Creates or replaces the organization's retention storage record for a model provider. The organization is resolved from the authenticated caller's management context; the caller must be the organization's management account or a delegated administrator. Requires resolved organization-scope trusted access eligibility for a storage-capable program of the provider; otherwise returns ConflictException. Writes replace the whole record; the last write wins.</p> <p>For <code>customer_managed</code> destinations, Amazon Bedrock validates the caller's and service's access to the bucket and key before saving the configuration. The bucket and key must be in the AWS Region where you register the configuration. Validation failures reject the write.</p>

        Args:
            model_provider (capo_bedrock.types.data_retention_storage_model_provider.DataRetentionStorageModelProvider): <p>The model provider whose retention storage configuration is addressed by this request.</p>
            storage_destination (capo_bedrock.types.data_retention_storage_destination.DataRetentionStorageDestination): <p>Where retained data is delivered for this scope. customer_managed requires storageConfiguration; amazon_managed forbids it.</p>
            storage_configuration (capo_bedrock.types.data_retention_storage_configuration.DataRetentionStorageConfiguration, optional): <p>Destination bucket and key. Required when storageDestination is customer_managed; rejected with ValidationException when amazon_managed.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.conflict_exception.ConflictException: <p>Error occurred because of a conflict while performing an operation.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock.types.put_organization_data_retention_storage_request.PutOrganizationDataRetentionStorageRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock.types.put_organization_data_retention_storage_response.PutOrganizationDataRetentionStorageResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.put_organization_data_retention_storage

            (
                output,
                http_response,
            ) = await capo_bedrock._operations.amazon_bedrock_control_plane_service.put_organization_data_retention_storage.async_put_organization_data_retention_storage(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("PutOrganizationDataRetentionStorage")
        )
        input_: capo_bedrock.types.put_organization_data_retention_storage_request.PutOrganizationDataRetentionStorageRequest = {
            "model_provider": model_provider,
            "storage_destination": storage_destination,
        }
        if storage_configuration is not None:
            input_["storage_configuration"] = storage_configuration

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_project_data_retention_storage(
        self,
        project_identifier: "capo_bedrock.types.project_identifier.ProjectIdentifier",
        *,
        model_provider: "capo_bedrock.types.data_retention_storage_model_provider.DataRetentionStorageModelProvider",
        storage_destination: "capo_bedrock.types.data_retention_storage_destination.DataRetentionStorageDestination",
        config_overrides: Optional[AsyncBedrockClientConfig] = None,
        storage_configuration: Optional[
            "capo_bedrock.types.data_retention_storage_configuration.DataRetentionStorageConfiguration"
        ] = None,
    ) -> "capo_bedrock.types.put_project_data_retention_storage_response.PutProjectDataRetentionStorageResponse":
        """<p>Creates or replaces a project's retention storage record for a model provider. The project must be active in this AWS Region and owned by the calling account. A missing or unowned project returns <code>ResourceNotFoundException</code>; an archived project returns <code>ValidationException</code>.</p> <p>Requires applicable project, account, or organization approval for a storage-capable trusted access program of the provider, with no applicable revocation. Otherwise, the operation returns <code>ConflictException</code>. Enrollment is not required to save the configuration.</p> <p>The request replaces the complete stored configuration. The last successful write wins.</p> <p>For <code>customer_managed</code> destinations, Amazon Bedrock validates the caller's and service's access to the bucket and key before saving the configuration. The bucket and key must be in the AWS Region where you register the configuration. Validation failures reject the write.</p>

        Args:
            project_identifier (str): <p>The ID or ARN of a named project owned by the calling account in this AWS Region. The default project is not supported; use the account-level retention storage operations instead.</p>
            model_provider (capo_bedrock.types.data_retention_storage_model_provider.DataRetentionStorageModelProvider): <p>The model provider whose retention storage configuration is addressed by this request.</p>
            storage_destination (capo_bedrock.types.data_retention_storage_destination.DataRetentionStorageDestination): <p>Where retained data is delivered for this scope. customer_managed requires storageConfiguration; amazon_managed forbids it.</p>
            storage_configuration (capo_bedrock.types.data_retention_storage_configuration.DataRetentionStorageConfiguration, optional): <p>Destination bucket and key. Required when storageDestination is customer_managed; rejected with ValidationException when amazon_managed.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.conflict_exception.ConflictException: <p>Error occurred because of a conflict while performing an operation.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock.types.put_project_data_retention_storage_request.PutProjectDataRetentionStorageRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock.types.put_project_data_retention_storage_response.PutProjectDataRetentionStorageResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.put_project_data_retention_storage

            (
                output,
                http_response,
            ) = await capo_bedrock._operations.amazon_bedrock_control_plane_service.put_project_data_retention_storage.async_put_project_data_retention_storage(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("PutProjectDataRetentionStorage")
        )
        input_: capo_bedrock.types.put_project_data_retention_storage_request.PutProjectDataRetentionStorageRequest = {
            "project_identifier": project_identifier,
            "model_provider": model_provider,
            "storage_destination": storage_destination,
        }
        if storage_configuration is not None:
            input_["storage_configuration"] = storage_configuration

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output
