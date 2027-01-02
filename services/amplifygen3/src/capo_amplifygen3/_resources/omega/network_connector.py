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
    import capo_amplifygen3.types.connector_reference_summary
    import capo_amplifygen3.types.create_network_connector_request
    import capo_amplifygen3.types.create_network_connector_response
    import capo_amplifygen3.types.delete_network_connector_request
    import capo_amplifygen3.types.delete_network_connector_response
    import capo_amplifygen3.types.get_environments_for_network_connector_request
    import capo_amplifygen3.types.get_environments_for_network_connector_response
    import capo_amplifygen3.types.get_network_connector_request
    import capo_amplifygen3.types.get_network_connector_response
    import capo_amplifygen3.types.list_network_connectors_request
    import capo_amplifygen3.types.list_network_connectors_response
    import capo_amplifygen3.types.max_results
    import capo_amplifygen3.types.network_connector_name
    import capo_amplifygen3.types.network_connector_role_arn
    import capo_amplifygen3.types.network_connector_status
    import capo_amplifygen3.types.network_connector_summary
    import capo_amplifygen3.types.next_token
    import capo_amplifygen3.types.security_group_id_list
    import capo_amplifygen3.types.subnet_id_list
    import capo_amplifygen3.types.tag_map
    import capo_amplifygen3.types.update_network_connector_request
    import capo_amplifygen3.types.update_network_connector_response
    from capo_amplifygen3._services.amplify_gen3 import (
        AmplifyGen3Client,
        AmplifyGen3ClientConfig,
    )
    from capo_amplifygen3._services.async_amplify_gen3 import (
        AsyncAmplifyGen3Client,
        AsyncAmplifyGen3ClientConfig,
    )


class NetworkConnector:
    def __init__(self, service: AmplifyGen3Client) -> None:
        self._service = service

    def read(
        self,
        *,
        network_connector_name: "capo_amplifygen3.types.network_connector_name.NetworkConnectorName",
        config_overrides: Optional[AmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.get_network_connector_response.GetNetworkConnectorResponse":
        """<p>Retrieves a network connector.</p>

        Args:
            network_connector_name (str): <p>The name of the network connector.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_amplifygen3.types.get_network_connector_request.GetNetworkConnectorRequest]",
        ) -> OperationResponse[
            "capo_amplifygen3.types.get_network_connector_response.GetNetworkConnectorResponse"
        ]:
            import capo_amplifygen3._operations.omega.get_network_connector

            output, http_response = (
                capo_amplifygen3._operations.omega.get_network_connector.get_network_connector(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetNetworkConnector")
        )
        input_: capo_amplifygen3.types.get_network_connector_request.GetNetworkConnectorRequest = {
            "network_connector_name": network_connector_name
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
        network_connector_name: "capo_amplifygen3.types.network_connector_name.NetworkConnectorName",
        config_overrides: Optional[AmplifyGen3ClientConfig] = None,
        subnet_ids: Optional[
            "capo_amplifygen3.types.subnet_id_list.SubnetIdList"
        ] = None,
        security_group_ids: Optional[
            "capo_amplifygen3.types.security_group_id_list.SecurityGroupIdList"
        ] = None,
        network_connector_role_arn: Optional[
            "capo_amplifygen3.types.network_connector_role_arn.NetworkConnectorRoleArn"
        ] = None,
    ) -> "capo_amplifygen3.types.update_network_connector_response.UpdateNetworkConnectorResponse":
        """<p>Updates a network connector.</p>

        Args:
            network_connector_name (str): <p>The name of the network connector.</p>
            subnet_ids (list[str], optional): <p>The IDs of the subnets.</p>
            security_group_ids (list[str], optional): <p>The IDs of the security groups.</p>
            network_connector_role_arn (str, optional): <p>The Amazon Resource Name (ARN) of the IAM role for the network connector.</p>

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
            req: "OperationRequest[capo_amplifygen3.types.update_network_connector_request.UpdateNetworkConnectorRequest]",
        ) -> OperationResponse[
            "capo_amplifygen3.types.update_network_connector_response.UpdateNetworkConnectorResponse"
        ]:
            import capo_amplifygen3._operations.omega.update_network_connector

            output, http_response = (
                capo_amplifygen3._operations.omega.update_network_connector.update_network_connector(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("UpdateNetworkConnector")
        )
        input_: capo_amplifygen3.types.update_network_connector_request.UpdateNetworkConnectorRequest = {
            "network_connector_name": network_connector_name
        }
        if subnet_ids is not None:
            input_["subnet_ids"] = subnet_ids
        if security_group_ids is not None:
            input_["security_group_ids"] = security_group_ids
        if network_connector_role_arn is not None:
            input_["network_connector_role_arn"] = network_connector_role_arn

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
        network_connector_name: "capo_amplifygen3.types.network_connector_name.NetworkConnectorName",
        config_overrides: Optional[AmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.delete_network_connector_response.DeleteNetworkConnectorResponse":
        """<p>Deletes a network connector.</p>

        Args:
            network_connector_name (str): <p>The name of the network connector.</p>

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
            req: "OperationRequest[capo_amplifygen3.types.delete_network_connector_request.DeleteNetworkConnectorRequest]",
        ) -> OperationResponse[
            "capo_amplifygen3.types.delete_network_connector_response.DeleteNetworkConnectorResponse"
        ]:
            import capo_amplifygen3._operations.omega.delete_network_connector

            output, http_response = (
                capo_amplifygen3._operations.omega.delete_network_connector.delete_network_connector(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteNetworkConnector")
        )
        input_: capo_amplifygen3.types.delete_network_connector_request.DeleteNetworkConnectorRequest = {
            "network_connector_name": network_connector_name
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
        status_filter: Optional[
            "capo_amplifygen3.types.network_connector_status.NetworkConnectorStatus"
        ] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "capo_amplifygen3.types.list_network_connectors_response.ListNetworkConnectorsResponse":
        """<p>Returns a list of the network connectors.</p>

        Args:
            status_filter (capo_amplifygen3.types.network_connector_status.NetworkConnectorStatus, optional): <p>Filters the results to network connectors with the specified status.</p>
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
            req: "OperationRequest[capo_amplifygen3.types.list_network_connectors_request.ListNetworkConnectorsRequest]",
        ) -> OperationResponse[
            "capo_amplifygen3.types.list_network_connectors_response.ListNetworkConnectorsResponse"
        ]:
            import capo_amplifygen3._operations.omega.list_network_connectors

            output, http_response = (
                capo_amplifygen3._operations.omega.list_network_connectors.list_network_connectors(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListNetworkConnectors")
        )
        input_: capo_amplifygen3.types.list_network_connectors_request.ListNetworkConnectorsRequest = {}
        if status_filter is not None:
            input_["status_filter"] = status_filter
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

    def create_network_connector(
        self,
        *,
        network_connector_name: "capo_amplifygen3.types.network_connector_name.NetworkConnectorName",
        subnet_ids: "capo_amplifygen3.types.subnet_id_list.SubnetIdList",
        security_group_ids: "capo_amplifygen3.types.security_group_id_list.SecurityGroupIdList",
        network_connector_role_arn: "capo_amplifygen3.types.network_connector_role_arn.NetworkConnectorRoleArn",
        config_overrides: Optional[AmplifyGen3ClientConfig] = None,
        tags: Optional["capo_amplifygen3.types.tag_map.TagMap"] = None,
    ) -> "capo_amplifygen3.types.create_network_connector_response.CreateNetworkConnectorResponse":
        """<p>Creates a network connector that provides a Gen 3 app with access to a virtual private cloud (VPC).</p>

        Args:
            network_connector_name (str): <p>The name of the network connector.</p>
            subnet_ids (list[str]): <p>The IDs of the subnets for the network connector. The network connector uses the virtual private cloud (VPC) that the subnets belong to.</p>
            security_group_ids (list[str]): <p>The IDs of the security groups for the network connector.</p>
            network_connector_role_arn (str): <p>The Amazon Resource Name (ARN) of the IAM role for the network connector.</p>
            tags (dict[str, str], optional): <p>The tags to apply to the resource.</p>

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
            req: "OperationRequest[capo_amplifygen3.types.create_network_connector_request.CreateNetworkConnectorRequest]",
        ) -> OperationResponse[
            "capo_amplifygen3.types.create_network_connector_response.CreateNetworkConnectorResponse"
        ]:
            import capo_amplifygen3._operations.omega.create_network_connector

            output, http_response = (
                capo_amplifygen3._operations.omega.create_network_connector.create_network_connector(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("CreateNetworkConnector")
        )
        input_: capo_amplifygen3.types.create_network_connector_request.CreateNetworkConnectorRequest = {
            "network_connector_name": network_connector_name,
            "subnet_ids": subnet_ids,
            "security_group_ids": security_group_ids,
            "network_connector_role_arn": network_connector_role_arn,
        }
        if tags is not None:
            input_["tags"] = tags

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def get_environments_for_network_connector(
        self,
        *,
        network_connector_name: "capo_amplifygen3.types.network_connector_name.NetworkConnectorName",
        config_overrides: Optional[AmplifyGen3ClientConfig] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "capo_amplifygen3.types.get_environments_for_network_connector_response.GetEnvironmentsForNetworkConnectorResponse":
        """<p>Returns a list of the environments that have a network connector.</p>

        Args:
            network_connector_name (str): <p>The name of the network connector.</p>
            max_results (int, optional): <p>The maximum number of results to return in a single response.</p>
            next_token (str, optional): <p>The pagination token returned in a previous response, used to retrieve the next page of results.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_amplifygen3.types.get_environments_for_network_connector_request.GetEnvironmentsForNetworkConnectorRequest]",
        ) -> OperationResponse[
            "capo_amplifygen3.types.get_environments_for_network_connector_response.GetEnvironmentsForNetworkConnectorResponse"
        ]:
            import capo_amplifygen3._operations.omega.get_environments_for_network_connector

            output, http_response = (
                capo_amplifygen3._operations.omega.get_environments_for_network_connector.get_environments_for_network_connector(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetEnvironmentsForNetworkConnector")
        )
        input_: capo_amplifygen3.types.get_environments_for_network_connector_request.GetEnvironmentsForNetworkConnectorRequest = {
            "network_connector_name": network_connector_name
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


class AsyncNetworkConnector:
    def __init__(self, service: AsyncAmplifyGen3Client) -> None:
        self._service = service

    async def read(
        self,
        *,
        network_connector_name: "capo_amplifygen3.types.network_connector_name.NetworkConnectorName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.get_network_connector_response.GetNetworkConnectorResponse":
        """<p>Retrieves a network connector.</p>

        Args:
            network_connector_name (str): <p>The name of the network connector.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.get_network_connector_request.GetNetworkConnectorRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.get_network_connector_response.GetNetworkConnectorResponse"
        ]:
            import capo_amplifygen3._operations.omega.get_network_connector

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.get_network_connector.async_get_network_connector(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetNetworkConnector")
        )
        input_: capo_amplifygen3.types.get_network_connector_request.GetNetworkConnectorRequest = {
            "network_connector_name": network_connector_name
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
        network_connector_name: "capo_amplifygen3.types.network_connector_name.NetworkConnectorName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        subnet_ids: Optional[
            "capo_amplifygen3.types.subnet_id_list.SubnetIdList"
        ] = None,
        security_group_ids: Optional[
            "capo_amplifygen3.types.security_group_id_list.SecurityGroupIdList"
        ] = None,
        network_connector_role_arn: Optional[
            "capo_amplifygen3.types.network_connector_role_arn.NetworkConnectorRoleArn"
        ] = None,
    ) -> "capo_amplifygen3.types.update_network_connector_response.UpdateNetworkConnectorResponse":
        """<p>Updates a network connector.</p>

        Args:
            network_connector_name (str): <p>The name of the network connector.</p>
            subnet_ids (list[str], optional): <p>The IDs of the subnets.</p>
            security_group_ids (list[str], optional): <p>The IDs of the security groups.</p>
            network_connector_role_arn (str, optional): <p>The Amazon Resource Name (ARN) of the IAM role for the network connector.</p>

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
            req: "AsyncOperationRequest[capo_amplifygen3.types.update_network_connector_request.UpdateNetworkConnectorRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.update_network_connector_response.UpdateNetworkConnectorResponse"
        ]:
            import capo_amplifygen3._operations.omega.update_network_connector

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.update_network_connector.async_update_network_connector(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("UpdateNetworkConnector")
        )
        input_: capo_amplifygen3.types.update_network_connector_request.UpdateNetworkConnectorRequest = {
            "network_connector_name": network_connector_name
        }
        if subnet_ids is not None:
            input_["subnet_ids"] = subnet_ids
        if security_group_ids is not None:
            input_["security_group_ids"] = security_group_ids
        if network_connector_role_arn is not None:
            input_["network_connector_role_arn"] = network_connector_role_arn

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
        network_connector_name: "capo_amplifygen3.types.network_connector_name.NetworkConnectorName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.delete_network_connector_response.DeleteNetworkConnectorResponse":
        """<p>Deletes a network connector.</p>

        Args:
            network_connector_name (str): <p>The name of the network connector.</p>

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
            req: "AsyncOperationRequest[capo_amplifygen3.types.delete_network_connector_request.DeleteNetworkConnectorRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.delete_network_connector_response.DeleteNetworkConnectorResponse"
        ]:
            import capo_amplifygen3._operations.omega.delete_network_connector

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.delete_network_connector.async_delete_network_connector(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteNetworkConnector")
        )
        input_: capo_amplifygen3.types.delete_network_connector_request.DeleteNetworkConnectorRequest = {
            "network_connector_name": network_connector_name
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
        status_filter: Optional[
            "capo_amplifygen3.types.network_connector_status.NetworkConnectorStatus"
        ] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "capo_amplifygen3.types.list_network_connectors_response.ListNetworkConnectorsResponse":
        """<p>Returns a list of the network connectors.</p>

        Args:
            status_filter (capo_amplifygen3.types.network_connector_status.NetworkConnectorStatus, optional): <p>Filters the results to network connectors with the specified status.</p>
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
            req: "AsyncOperationRequest[capo_amplifygen3.types.list_network_connectors_request.ListNetworkConnectorsRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.list_network_connectors_response.ListNetworkConnectorsResponse"
        ]:
            import capo_amplifygen3._operations.omega.list_network_connectors

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.list_network_connectors.async_list_network_connectors(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListNetworkConnectors")
        )
        input_: capo_amplifygen3.types.list_network_connectors_request.ListNetworkConnectorsRequest = {}
        if status_filter is not None:
            input_["status_filter"] = status_filter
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

    async def create_network_connector(
        self,
        *,
        network_connector_name: "capo_amplifygen3.types.network_connector_name.NetworkConnectorName",
        subnet_ids: "capo_amplifygen3.types.subnet_id_list.SubnetIdList",
        security_group_ids: "capo_amplifygen3.types.security_group_id_list.SecurityGroupIdList",
        network_connector_role_arn: "capo_amplifygen3.types.network_connector_role_arn.NetworkConnectorRoleArn",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        tags: Optional["capo_amplifygen3.types.tag_map.TagMap"] = None,
    ) -> "capo_amplifygen3.types.create_network_connector_response.CreateNetworkConnectorResponse":
        """<p>Creates a network connector that provides a Gen 3 app with access to a virtual private cloud (VPC).</p>

        Args:
            network_connector_name (str): <p>The name of the network connector.</p>
            subnet_ids (list[str]): <p>The IDs of the subnets for the network connector. The network connector uses the virtual private cloud (VPC) that the subnets belong to.</p>
            security_group_ids (list[str]): <p>The IDs of the security groups for the network connector.</p>
            network_connector_role_arn (str): <p>The Amazon Resource Name (ARN) of the IAM role for the network connector.</p>
            tags (dict[str, str], optional): <p>The tags to apply to the resource.</p>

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
            req: "AsyncOperationRequest[capo_amplifygen3.types.create_network_connector_request.CreateNetworkConnectorRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.create_network_connector_response.CreateNetworkConnectorResponse"
        ]:
            import capo_amplifygen3._operations.omega.create_network_connector

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.create_network_connector.async_create_network_connector(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("CreateNetworkConnector")
        )
        input_: capo_amplifygen3.types.create_network_connector_request.CreateNetworkConnectorRequest = {
            "network_connector_name": network_connector_name,
            "subnet_ids": subnet_ids,
            "security_group_ids": security_group_ids,
            "network_connector_role_arn": network_connector_role_arn,
        }
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_environments_for_network_connector(
        self,
        *,
        network_connector_name: "capo_amplifygen3.types.network_connector_name.NetworkConnectorName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "capo_amplifygen3.types.get_environments_for_network_connector_response.GetEnvironmentsForNetworkConnectorResponse":
        """<p>Returns a list of the environments that have a network connector.</p>

        Args:
            network_connector_name (str): <p>The name of the network connector.</p>
            max_results (int, optional): <p>The maximum number of results to return in a single response.</p>
            next_token (str, optional): <p>The pagination token returned in a previous response, used to retrieve the next page of results.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.get_environments_for_network_connector_request.GetEnvironmentsForNetworkConnectorRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.get_environments_for_network_connector_response.GetEnvironmentsForNetworkConnectorResponse"
        ]:
            import capo_amplifygen3._operations.omega.get_environments_for_network_connector

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.get_environments_for_network_connector.async_get_environments_for_network_connector(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetEnvironmentsForNetworkConnector")
        )
        input_: capo_amplifygen3.types.get_environments_for_network_connector_request.GetEnvironmentsForNetworkConnectorRequest = {
            "network_connector_name": network_connector_name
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
