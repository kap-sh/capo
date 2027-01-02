from __future__ import annotations

from typing import TYPE_CHECKING, Optional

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
    import capo_amplifygen3.types.connection_id
    import capo_amplifygen3.types.create_integration_connection_request
    import capo_amplifygen3.types.create_integration_connection_response
    import capo_amplifygen3.types.delete_integration_connection_request
    import capo_amplifygen3.types.delete_integration_connection_response
    import capo_amplifygen3.types.environment_arn
    import capo_amplifygen3.types.get_integration_connection_request
    import capo_amplifygen3.types.get_integration_connection_response
    import capo_amplifygen3.types.integration_arn
    import capo_amplifygen3.types.integration_connection_summary
    import capo_amplifygen3.types.list_integration_connections_request
    import capo_amplifygen3.types.list_integration_connections_response
    import capo_amplifygen3.types.max_results
    import capo_amplifygen3.types.next_token
    from capo_amplifygen3._services.amplify_gen3 import (
        AmplifyGen3Client,
        AmplifyGen3ClientConfig,
    )
    from capo_amplifygen3._services.async_amplify_gen3 import (
        AsyncAmplifyGen3Client,
        AsyncAmplifyGen3ClientConfig,
    )


class IntegrationConnection:
    def __init__(self, service: AmplifyGen3Client) -> None:
        self._service = service

    def create(
        self,
        *,
        integration_arn: "capo_amplifygen3.types.integration_arn.IntegrationArn",
        environment_arn: "capo_amplifygen3.types.environment_arn.EnvironmentArn",
        config_overrides: Optional[AmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.create_integration_connection_response.CreateIntegrationConnectionResponse":
        """<p>Creates a connection between an integration configuration and an environment.</p>

        Args:
            integration_arn (str): <p>The Amazon Resource Name (ARN) of the integration configuration to connect.</p>
            environment_arn (str): <p>The Amazon Resource Name (ARN) of the environment to connect the integration to.</p>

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
            req: "OperationRequest[capo_amplifygen3.types.create_integration_connection_request.CreateIntegrationConnectionRequest]",
        ) -> OperationResponse[
            "capo_amplifygen3.types.create_integration_connection_response.CreateIntegrationConnectionResponse"
        ]:
            import capo_amplifygen3._operations.omega.create_integration_connection

            output, http_response = (
                capo_amplifygen3._operations.omega.create_integration_connection.create_integration_connection(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("CreateIntegrationConnection")
        )
        input_: capo_amplifygen3.types.create_integration_connection_request.CreateIntegrationConnectionRequest = {
            "integration_arn": integration_arn,
            "environment_arn": environment_arn,
        }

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
        connection_id: "capo_amplifygen3.types.connection_id.ConnectionId",
        config_overrides: Optional[AmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.get_integration_connection_response.GetIntegrationConnectionResponse":
        """<p>Retrieves an integration connection.</p>

        Args:
            connection_id (str): <p>The ID of the integration connection.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_amplifygen3.types.get_integration_connection_request.GetIntegrationConnectionRequest]",
        ) -> OperationResponse[
            "capo_amplifygen3.types.get_integration_connection_response.GetIntegrationConnectionResponse"
        ]:
            import capo_amplifygen3._operations.omega.get_integration_connection

            output, http_response = (
                capo_amplifygen3._operations.omega.get_integration_connection.get_integration_connection(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetIntegrationConnection")
        )
        input_: capo_amplifygen3.types.get_integration_connection_request.GetIntegrationConnectionRequest = {
            "connection_id": connection_id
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
        connection_id: "capo_amplifygen3.types.connection_id.ConnectionId",
        config_overrides: Optional[AmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.delete_integration_connection_response.DeleteIntegrationConnectionResponse":
        """<p>Deletes an integration connection.</p>

        Args:
            connection_id (str): <p>The ID of the integration connection.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_amplifygen3.types.delete_integration_connection_request.DeleteIntegrationConnectionRequest]",
        ) -> OperationResponse[
            "capo_amplifygen3.types.delete_integration_connection_response.DeleteIntegrationConnectionResponse"
        ]:
            import capo_amplifygen3._operations.omega.delete_integration_connection

            output, http_response = (
                capo_amplifygen3._operations.omega.delete_integration_connection.delete_integration_connection(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteIntegrationConnection")
        )
        input_: capo_amplifygen3.types.delete_integration_connection_request.DeleteIntegrationConnectionRequest = {
            "connection_id": connection_id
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
        integration_arn: Optional[
            "capo_amplifygen3.types.integration_arn.IntegrationArn"
        ] = None,
        environment_arn: Optional[
            "capo_amplifygen3.types.environment_arn.EnvironmentArn"
        ] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "capo_amplifygen3.types.list_integration_connections_response.ListIntegrationConnectionsResponse":
        """<p>Returns a list of the integration connections.</p>

        Args:
            integration_arn (str, optional): <p>The Amazon Resource Name (ARN) of the integration.</p>
            environment_arn (str, optional): <p>The Amazon Resource Name (ARN) of the environment.</p>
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
            req: "OperationRequest[capo_amplifygen3.types.list_integration_connections_request.ListIntegrationConnectionsRequest]",
        ) -> OperationResponse[
            "capo_amplifygen3.types.list_integration_connections_response.ListIntegrationConnectionsResponse"
        ]:
            import capo_amplifygen3._operations.omega.list_integration_connections

            output, http_response = (
                capo_amplifygen3._operations.omega.list_integration_connections.list_integration_connections(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListIntegrationConnections")
        )
        input_: capo_amplifygen3.types.list_integration_connections_request.ListIntegrationConnectionsRequest = {}
        if integration_arn is not None:
            input_["integration_arn"] = integration_arn
        if environment_arn is not None:
            input_["environment_arn"] = environment_arn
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


class AsyncIntegrationConnection:
    def __init__(self, service: AsyncAmplifyGen3Client) -> None:
        self._service = service

    async def create(
        self,
        *,
        integration_arn: "capo_amplifygen3.types.integration_arn.IntegrationArn",
        environment_arn: "capo_amplifygen3.types.environment_arn.EnvironmentArn",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.create_integration_connection_response.CreateIntegrationConnectionResponse":
        """<p>Creates a connection between an integration configuration and an environment.</p>

        Args:
            integration_arn (str): <p>The Amazon Resource Name (ARN) of the integration configuration to connect.</p>
            environment_arn (str): <p>The Amazon Resource Name (ARN) of the environment to connect the integration to.</p>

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
            req: "AsyncOperationRequest[capo_amplifygen3.types.create_integration_connection_request.CreateIntegrationConnectionRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.create_integration_connection_response.CreateIntegrationConnectionResponse"
        ]:
            import capo_amplifygen3._operations.omega.create_integration_connection

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.create_integration_connection.async_create_integration_connection(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("CreateIntegrationConnection")
        )
        input_: capo_amplifygen3.types.create_integration_connection_request.CreateIntegrationConnectionRequest = {
            "integration_arn": integration_arn,
            "environment_arn": environment_arn,
        }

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
        connection_id: "capo_amplifygen3.types.connection_id.ConnectionId",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.get_integration_connection_response.GetIntegrationConnectionResponse":
        """<p>Retrieves an integration connection.</p>

        Args:
            connection_id (str): <p>The ID of the integration connection.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.get_integration_connection_request.GetIntegrationConnectionRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.get_integration_connection_response.GetIntegrationConnectionResponse"
        ]:
            import capo_amplifygen3._operations.omega.get_integration_connection

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.get_integration_connection.async_get_integration_connection(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetIntegrationConnection")
        )
        input_: capo_amplifygen3.types.get_integration_connection_request.GetIntegrationConnectionRequest = {
            "connection_id": connection_id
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
        connection_id: "capo_amplifygen3.types.connection_id.ConnectionId",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.delete_integration_connection_response.DeleteIntegrationConnectionResponse":
        """<p>Deletes an integration connection.</p>

        Args:
            connection_id (str): <p>The ID of the integration connection.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.delete_integration_connection_request.DeleteIntegrationConnectionRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.delete_integration_connection_response.DeleteIntegrationConnectionResponse"
        ]:
            import capo_amplifygen3._operations.omega.delete_integration_connection

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.delete_integration_connection.async_delete_integration_connection(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteIntegrationConnection")
        )
        input_: capo_amplifygen3.types.delete_integration_connection_request.DeleteIntegrationConnectionRequest = {
            "connection_id": connection_id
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
        integration_arn: Optional[
            "capo_amplifygen3.types.integration_arn.IntegrationArn"
        ] = None,
        environment_arn: Optional[
            "capo_amplifygen3.types.environment_arn.EnvironmentArn"
        ] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "capo_amplifygen3.types.list_integration_connections_response.ListIntegrationConnectionsResponse":
        """<p>Returns a list of the integration connections.</p>

        Args:
            integration_arn (str, optional): <p>The Amazon Resource Name (ARN) of the integration.</p>
            environment_arn (str, optional): <p>The Amazon Resource Name (ARN) of the environment.</p>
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
            req: "AsyncOperationRequest[capo_amplifygen3.types.list_integration_connections_request.ListIntegrationConnectionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.list_integration_connections_response.ListIntegrationConnectionsResponse"
        ]:
            import capo_amplifygen3._operations.omega.list_integration_connections

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.list_integration_connections.async_list_integration_connections(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListIntegrationConnections")
        )
        input_: capo_amplifygen3.types.list_integration_connections_request.ListIntegrationConnectionsRequest = {}
        if integration_arn is not None:
            input_["integration_arn"] = integration_arn
        if environment_arn is not None:
            input_["environment_arn"] = environment_arn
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
