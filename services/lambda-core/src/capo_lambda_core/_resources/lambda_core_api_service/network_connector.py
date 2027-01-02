from __future__ import annotations

import uuid
from typing import TYPE_CHECKING, Optional

import capo_lambda_core._auth._signers
import capo_lambda_core._auth._sigv4
from capo_lambda_core._services._pipeline import (
    AsyncOperationRequest,
    AsyncOperationResponse,
    OperationLogging,
    OperationRequest,
    OperationResponse,
    aexecute_pipeline,
    execute_pipeline,
)

if TYPE_CHECKING:
    import capo_lambda_core.types.aws_gir_api_string
    import capo_lambda_core.types.client_token_string
    import capo_lambda_core.types.create_network_connector_request
    import capo_lambda_core.types.create_network_connector_response
    import capo_lambda_core.types.delete_network_connector_request
    import capo_lambda_core.types.delete_network_connector_response
    import capo_lambda_core.types.get_network_connector_request
    import capo_lambda_core.types.get_network_connector_response
    import capo_lambda_core.types.list_network_connector_versions_request
    import capo_lambda_core.types.list_network_connector_versions_response
    import capo_lambda_core.types.list_network_connectors_request
    import capo_lambda_core.types.list_network_connectors_response
    import capo_lambda_core.types.max_hundred_list_items
    import capo_lambda_core.types.network_connector_configuration
    import capo_lambda_core.types.network_connector_identifier
    import capo_lambda_core.types.network_connector_name
    import capo_lambda_core.types.network_connector_role_arn
    import capo_lambda_core.types.network_connector_state
    import capo_lambda_core.types.network_connector_summary
    import capo_lambda_core.types.network_connector_tags
    import capo_lambda_core.types.network_connector_version_summary
    import capo_lambda_core.types.update_network_connector_request
    import capo_lambda_core.types.update_network_connector_response
    from capo_lambda_core._services.async_lambda_core import (
        AsyncLambdaCoreClient,
        AsyncLambdaCoreClientConfig,
    )
    from capo_lambda_core._services.lambda_core import (
        LambdaCoreClient,
        LambdaCoreClientConfig,
    )


class NetworkConnector:
    def __init__(self, service: LambdaCoreClient) -> None:
        self._service = service

    def create(
        self,
        *,
        name: "capo_lambda_core.types.network_connector_name.NetworkConnectorName",
        configuration: "capo_lambda_core.types.network_connector_configuration.NetworkConnectorConfiguration",
        config_overrides: Optional[LambdaCoreClientConfig] = None,
        operator_role: Optional[
            "capo_lambda_core.types.network_connector_role_arn.NetworkConnectorRoleArn"
        ] = None,
        client_token: Optional[
            "capo_lambda_core.types.client_token_string.ClientTokenString"
        ] = None,
        tags: Optional[
            "capo_lambda_core.types.network_connector_tags.NetworkConnectorTags"
        ] = None,
    ) -> "capo_lambda_core.types.create_network_connector_response.CreateNetworkConnectorResponse":
        """<p>Creates a network connector that enables Lambda compute resources to route outbound traffic through your Amazon VPC. The network connector provisions elastic network interfaces (ENIs) in the subnets you specify, providing a managed network path to private resources such as databases, caches, and internal APIs.</p> <p>This operation is asynchronous. The network connector starts in <code>PENDING</code> state while ENIs are provisioned in your VPC (provisioning typically takes up to 10 minutes). Use <code>GetNetworkConnector</code> to poll the connector state until it reaches <code>ACTIVE</code>. Once active, you can attach the connector to supported Lambda compute resources — such as MicroVMs and WebFunctions — at run time. For how to attach a connector, see the documentation for the specific compute type.</p> <p>This operation is idempotent when you provide a <code>ClientToken</code> — if you retry a request that completed successfully using the same client token, the operation returns the existing connector without creating a duplicate.</p>

        Args:
            name (str): <p>A unique name for the network connector within your account and Region. You can use the name to identify the connector in subsequent API calls.</p>
            configuration (capo_lambda_core.types.network_connector_configuration.NetworkConnectorConfiguration): <p>The network configuration for the connector. Specify a <code>VpcEgressConfiguration</code> to enable outbound traffic routing through your VPC.</p>
            operator_role (str, optional): <p>The ARN of the IAM role that Lambda assumes to manage elastic network interfaces in your VPC. This role must have permissions for <code>ec2:CreateNetworkInterface</code>, <code>ec2:DeleteNetworkInterface</code>, and related describe operations.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you retry a request with the same client token, the API returns the existing connector without creating a duplicate.</p>
            tags (dict[str, str], optional): <p>A map of key-value pairs to associate with the network connector for organization, cost allocation, or access control.</p>

        Raises:
            capo_lambda_core.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p>One of the parameters in the request is not valid. Check the error message for details about which parameter failed validation.</p>
            capo_lambda_core.errors.network_connector_limit_exceeded_exception.NetworkConnectorLimitExceededException: <p>The request would exceed a network connector limit. For <code>CreateNetworkConnector</code>, the account has reached the maximum number of network connectors allowed. For <code>UpdateNetworkConnector</code>, the connector has reached the maximum number of versions allowed.</p>
            capo_lambda_core.errors.resource_conflict_exception.ResourceConflictException: <p>The request could not be completed due to a conflict with the current state of the resource. For example, attempting to modify a resource that is not in a state that permits the operation.</p>
            capo_lambda_core.errors.service_exception.ServiceException: <p>An internal service error occurred. Retry the request with exponential backoff.</p>
            capo_lambda_core.errors.too_many_requests_exception.TooManyRequestsException: <p>The request was throttled due to exceeding the allowed request rate. Retry the request after a brief wait using exponential backoff.</p>
            capo_lambda_core.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_lambda_core.types.create_network_connector_request.CreateNetworkConnectorRequest]",
        ) -> OperationResponse[
            "capo_lambda_core.types.create_network_connector_response.CreateNetworkConnectorResponse"
        ]:
            import capo_lambda_core._operations.lambda_core_api_service.create_network_connector

            output, http_response = (
                capo_lambda_core._operations.lambda_core_api_service.create_network_connector.create_network_connector(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("CreateNetworkConnector")
        )
        input_: capo_lambda_core.types.create_network_connector_request.CreateNetworkConnectorRequest = {
            "name": name,
            "configuration": configuration,
        }
        if operator_role is not None:
            input_["operator_role"] = operator_role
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
        identifier: "capo_lambda_core.types.network_connector_identifier.NetworkConnectorIdentifier",
        config_overrides: Optional[LambdaCoreClientConfig] = None,
    ) -> "capo_lambda_core.types.get_network_connector_response.GetNetworkConnectorResponse":
        """<p>Retrieves the current configuration, state, and metadata of a network connector. The <code>Identifier</code> parameter accepts the connector ID, name, or full ARN. Use this operation to poll connector state after creation or update, or to inspect the current VPC configuration and any failure reasons.</p> <p>The response includes the full connector configuration, current state, and — if the connector has been updated — the <code>LastUpdateStatus</code> and <code>LastUpdateStatusReasonCode</code> fields that indicate whether the most recent update succeeded or failed.</p>

        Args:
            identifier (str): <p>The identifier of the network connector to retrieve. You can specify the connector ID, name, or ARN. Provide an unqualified ARN (or an ID or name) to retrieve the connector's latest version, or a version-qualified ARN — one that includes the immutable version suffix — to retrieve a specific historical version.</p>

        Raises:
            capo_lambda_core.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p>One of the parameters in the request is not valid. Check the error message for details about which parameter failed validation.</p>
            capo_lambda_core.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource does not exist. Verify the identifier and Region.</p>
            capo_lambda_core.errors.service_exception.ServiceException: <p>An internal service error occurred. Retry the request with exponential backoff.</p>
            capo_lambda_core.errors.too_many_requests_exception.TooManyRequestsException: <p>The request was throttled due to exceeding the allowed request rate. Retry the request after a brief wait using exponential backoff.</p>
            capo_lambda_core.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_lambda_core.types.get_network_connector_request.GetNetworkConnectorRequest]",
        ) -> OperationResponse[
            "capo_lambda_core.types.get_network_connector_response.GetNetworkConnectorResponse"
        ]:
            import capo_lambda_core._operations.lambda_core_api_service.get_network_connector

            output, http_response = (
                capo_lambda_core._operations.lambda_core_api_service.get_network_connector.get_network_connector(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetNetworkConnector")
        )
        input_: capo_lambda_core.types.get_network_connector_request.GetNetworkConnectorRequest = {
            "identifier": identifier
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
        identifier: "capo_lambda_core.types.network_connector_identifier.NetworkConnectorIdentifier",
        config_overrides: Optional[LambdaCoreClientConfig] = None,
        configuration: Optional[
            "capo_lambda_core.types.network_connector_configuration.NetworkConnectorConfiguration"
        ] = None,
        operator_role: Optional[
            "capo_lambda_core.types.network_connector_role_arn.NetworkConnectorRoleArn"
        ] = None,
        client_token: Optional[
            "capo_lambda_core.types.client_token_string.ClientTokenString"
        ] = None,
    ) -> "capo_lambda_core.types.update_network_connector_response.UpdateNetworkConnectorResponse":
        """<p>Updates the VPC configuration or operator role of an existing network connector. You can modify the subnet IDs, security group IDs, network protocol, or operator role. The connector must be in <code>ACTIVE</code> state to accept updates.</p> <p>This operation is asynchronous. The connector remains in <code>ACTIVE</code> state during the update — existing workloads that reference this connector are not disrupted. Use <code>GetNetworkConnector</code> to monitor the <code>LastUpdateStatus</code> field, which transitions through <code>InProgress</code> to <code>Successful</code> or <code>Failed</code>. If the update fails, the <code>LastUpdateStatusReasonCode</code> field provides a specific error code for troubleshooting. This operation is idempotent when you provide a <code>ClientToken</code>.</p> <p>Each successful configuration change creates a new immutable version. A connector can have a limited number of versions; once that limit is reached, further updates fail with <code>NetworkConnectorLimitExceededException</code> until you delete older versions.</p>

        Args:
            identifier (str): <p>The identifier of the network connector to update. You can specify the connector ID, name, or full ARN.</p>
            configuration (capo_lambda_core.types.network_connector_configuration.NetworkConnectorConfiguration, optional): <p>The updated network configuration for the connector. Provide the full <code>VpcEgressConfiguration</code> including all subnet IDs and security group IDs — this replaces the existing configuration.</p>
            operator_role (str, optional): <p>The updated ARN of the IAM role that Lambda assumes to manage ENIs. Use this to change the operator role without recreating the connector.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier to ensure idempotency of the update request.</p>

        Raises:
            capo_lambda_core.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p>One of the parameters in the request is not valid. Check the error message for details about which parameter failed validation.</p>
            capo_lambda_core.errors.network_connector_limit_exceeded_exception.NetworkConnectorLimitExceededException: <p>The request would exceed a network connector limit. For <code>CreateNetworkConnector</code>, the account has reached the maximum number of network connectors allowed. For <code>UpdateNetworkConnector</code>, the connector has reached the maximum number of versions allowed.</p>
            capo_lambda_core.errors.resource_conflict_exception.ResourceConflictException: <p>The request could not be completed due to a conflict with the current state of the resource. For example, attempting to modify a resource that is not in a state that permits the operation.</p>
            capo_lambda_core.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource does not exist. Verify the identifier and Region.</p>
            capo_lambda_core.errors.service_exception.ServiceException: <p>An internal service error occurred. Retry the request with exponential backoff.</p>
            capo_lambda_core.errors.too_many_requests_exception.TooManyRequestsException: <p>The request was throttled due to exceeding the allowed request rate. Retry the request after a brief wait using exponential backoff.</p>
            capo_lambda_core.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_lambda_core.types.update_network_connector_request.UpdateNetworkConnectorRequest]",
        ) -> OperationResponse[
            "capo_lambda_core.types.update_network_connector_response.UpdateNetworkConnectorResponse"
        ]:
            import capo_lambda_core._operations.lambda_core_api_service.update_network_connector

            output, http_response = (
                capo_lambda_core._operations.lambda_core_api_service.update_network_connector.update_network_connector(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("UpdateNetworkConnector")
        )
        input_: capo_lambda_core.types.update_network_connector_request.UpdateNetworkConnectorRequest = {
            "identifier": identifier
        }
        if configuration is not None:
            input_["configuration"] = configuration
        if operator_role is not None:
            input_["operator_role"] = operator_role
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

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
        identifier: "capo_lambda_core.types.network_connector_identifier.NetworkConnectorIdentifier",
        config_overrides: Optional[LambdaCoreClientConfig] = None,
    ) -> "capo_lambda_core.types.delete_network_connector_response.DeleteNetworkConnectorResponse":
        """<p>Initiates deletion of a network connector. The connector transitions to <code>DELETING</code> state while elastic network interfaces are cleaned up asynchronously. After deletion completes, subsequent calls to <code>GetNetworkConnector</code> return <code>ResourceNotFoundException</code>.</p> <p>This operation is idempotent — calling delete on a connector that is already deleting or has been deleted succeeds without error. You can delete connectors in <code>ACTIVE</code> or <code>FAILED</code> states. Before deleting a connector, ensure that no Lambda compute resources are using it, as they will lose VPC egress connectivity immediately.</p> <p>Deleting with an unqualified identifier removes the connector and all of its versions. To remove a single historical version, supply its version-qualified ARN; the connector and its remaining versions are unaffected. You can't delete the latest version on its own — delete the connector to remove it.</p>

        Args:
            identifier (str): <p>The identifier of the network connector to delete. Provide an unqualified ARN (or an ID or name) to delete the entire connector and all of its versions, or a version-qualified ARN — one that includes the immutable version suffix — to delete a specific historical version. You can't delete the latest version with a version-qualified identifier; delete the connector instead.</p>

        Raises:
            capo_lambda_core.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p>One of the parameters in the request is not valid. Check the error message for details about which parameter failed validation.</p>
            capo_lambda_core.errors.resource_conflict_exception.ResourceConflictException: <p>The request could not be completed due to a conflict with the current state of the resource. For example, attempting to modify a resource that is not in a state that permits the operation.</p>
            capo_lambda_core.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource does not exist. Verify the identifier and Region.</p>
            capo_lambda_core.errors.service_exception.ServiceException: <p>An internal service error occurred. Retry the request with exponential backoff.</p>
            capo_lambda_core.errors.too_many_requests_exception.TooManyRequestsException: <p>The request was throttled due to exceeding the allowed request rate. Retry the request after a brief wait using exponential backoff.</p>
            capo_lambda_core.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_lambda_core.types.delete_network_connector_request.DeleteNetworkConnectorRequest]",
        ) -> OperationResponse[
            "capo_lambda_core.types.delete_network_connector_response.DeleteNetworkConnectorResponse"
        ]:
            import capo_lambda_core._operations.lambda_core_api_service.delete_network_connector

            output, http_response = (
                capo_lambda_core._operations.lambda_core_api_service.delete_network_connector.delete_network_connector(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteNetworkConnector")
        )
        input_: capo_lambda_core.types.delete_network_connector_request.DeleteNetworkConnectorRequest = {
            "identifier": identifier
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
        config_overrides: Optional[LambdaCoreClientConfig] = None,
        state: Optional[
            "capo_lambda_core.types.network_connector_state.NetworkConnectorState"
        ] = None,
        marker: Optional[
            "capo_lambda_core.types.aws_gir_api_string.AwsGirApiString"
        ] = None,
        max_items: Optional[
            "capo_lambda_core.types.max_hundred_list_items.MaxHundredListItems"
        ] = None,
    ) -> "capo_lambda_core.types.list_network_connectors_response.ListNetworkConnectorsResponse":
        """<p>Returns a paginated list of network connectors in your account for the current Region. You can optionally filter results by connector state. Use the <code>Marker</code> parameter from a previous response to retrieve the next page of results.</p> <p>Each item in the response includes the connector ARN, name, ID, type, current state, and last modified timestamp. To retrieve full configuration details for a specific connector, use <code>GetNetworkConnector</code>.</p>

        Args:
            state (capo_lambda_core.types.network_connector_state.NetworkConnectorState, optional): <p>Optional filter to return only connectors in the specified state (for example, <code>ACTIVE</code> or <code>FAILED</code>).</p>
            marker (str, optional): <p>The pagination token from a previous <code>ListNetworkConnectors</code> response. Use this value to retrieve the next page of results.</p>
            max_items (int, optional): <p>The maximum number of connectors to return per page. Valid range: 1 to 100.</p>

        Raises:
            capo_lambda_core.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p>One of the parameters in the request is not valid. Check the error message for details about which parameter failed validation.</p>
            capo_lambda_core.errors.service_exception.ServiceException: <p>An internal service error occurred. Retry the request with exponential backoff.</p>
            capo_lambda_core.errors.too_many_requests_exception.TooManyRequestsException: <p>The request was throttled due to exceeding the allowed request rate. Retry the request after a brief wait using exponential backoff.</p>
            capo_lambda_core.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_lambda_core.types.list_network_connectors_request.ListNetworkConnectorsRequest]",
        ) -> OperationResponse[
            "capo_lambda_core.types.list_network_connectors_response.ListNetworkConnectorsResponse"
        ]:
            import capo_lambda_core._operations.lambda_core_api_service.list_network_connectors

            output, http_response = (
                capo_lambda_core._operations.lambda_core_api_service.list_network_connectors.list_network_connectors(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListNetworkConnectors")
        )
        input_: capo_lambda_core.types.list_network_connectors_request.ListNetworkConnectorsRequest = {}
        if state is not None:
            input_["state"] = state
        if marker is not None:
            input_["marker"] = marker
        if max_items is not None:
            input_["max_items"] = max_items

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def list_network_connector_versions(
        self,
        *,
        identifier: "capo_lambda_core.types.network_connector_identifier.NetworkConnectorIdentifier",
        config_overrides: Optional[LambdaCoreClientConfig] = None,
        state: Optional[
            "capo_lambda_core.types.network_connector_state.NetworkConnectorState"
        ] = None,
        marker: Optional[
            "capo_lambda_core.types.aws_gir_api_string.AwsGirApiString"
        ] = None,
        max_items: Optional[
            "capo_lambda_core.types.max_hundred_list_items.MaxHundredListItems"
        ] = None,
    ) -> "capo_lambda_core.types.list_network_connector_versions_response.ListNetworkConnectorVersionsResponse":
        """<p>Returns a paginated list of the versions of a network connector. Each configuration update creates a new immutable version; this operation lists those versions for the connector you specify. You can optionally filter results by version state. Use the <code>Marker</code> parameter from a previous response to retrieve the next page of results.</p> <p>Each item in the response includes the version-qualified ARN, version number, current state, and last modified timestamp for that version. To retrieve the current (latest) configuration of the connector, use <code>GetNetworkConnector</code>; to inspect a specific version, call <code>GetNetworkConnector</code> with a version-qualified identifier.</p>

        Args:
            identifier (str): <p>The identifier of the network connector whose versions you want to list. You can specify the connector ID, name, or full ARN. Specify an unqualified identifier — this operation lists all versions of the connector, not a specific version.</p>
            state (capo_lambda_core.types.network_connector_state.NetworkConnectorState, optional): <p>Optional filter to return only versions in the specified state (for example, <code>ACTIVE</code> or <code>FAILED</code>).</p>
            marker (str, optional): <p>The pagination token from a previous <code>ListNetworkConnectorVersions</code> response. Use this value to retrieve the next page of results.</p>
            max_items (int, optional): <p>The maximum number of versions to return per page. Valid range: 1 to 100.</p>

        Raises:
            capo_lambda_core.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p>One of the parameters in the request is not valid. Check the error message for details about which parameter failed validation.</p>
            capo_lambda_core.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource does not exist. Verify the identifier and Region.</p>
            capo_lambda_core.errors.service_exception.ServiceException: <p>An internal service error occurred. Retry the request with exponential backoff.</p>
            capo_lambda_core.errors.too_many_requests_exception.TooManyRequestsException: <p>The request was throttled due to exceeding the allowed request rate. Retry the request after a brief wait using exponential backoff.</p>
            capo_lambda_core.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_lambda_core.types.list_network_connector_versions_request.ListNetworkConnectorVersionsRequest]",
        ) -> OperationResponse[
            "capo_lambda_core.types.list_network_connector_versions_response.ListNetworkConnectorVersionsResponse"
        ]:
            import capo_lambda_core._operations.lambda_core_api_service.list_network_connector_versions

            output, http_response = (
                capo_lambda_core._operations.lambda_core_api_service.list_network_connector_versions.list_network_connector_versions(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListNetworkConnectorVersions")
        )
        input_: capo_lambda_core.types.list_network_connector_versions_request.ListNetworkConnectorVersionsRequest = {
            "identifier": identifier
        }
        if state is not None:
            input_["state"] = state
        if marker is not None:
            input_["marker"] = marker
        if max_items is not None:
            input_["max_items"] = max_items

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output


class AsyncNetworkConnector:
    def __init__(self, service: AsyncLambdaCoreClient) -> None:
        self._service = service

    async def create(
        self,
        *,
        name: "capo_lambda_core.types.network_connector_name.NetworkConnectorName",
        configuration: "capo_lambda_core.types.network_connector_configuration.NetworkConnectorConfiguration",
        config_overrides: Optional[AsyncLambdaCoreClientConfig] = None,
        operator_role: Optional[
            "capo_lambda_core.types.network_connector_role_arn.NetworkConnectorRoleArn"
        ] = None,
        client_token: Optional[
            "capo_lambda_core.types.client_token_string.ClientTokenString"
        ] = None,
        tags: Optional[
            "capo_lambda_core.types.network_connector_tags.NetworkConnectorTags"
        ] = None,
    ) -> "capo_lambda_core.types.create_network_connector_response.CreateNetworkConnectorResponse":
        """<p>Creates a network connector that enables Lambda compute resources to route outbound traffic through your Amazon VPC. The network connector provisions elastic network interfaces (ENIs) in the subnets you specify, providing a managed network path to private resources such as databases, caches, and internal APIs.</p> <p>This operation is asynchronous. The network connector starts in <code>PENDING</code> state while ENIs are provisioned in your VPC (provisioning typically takes up to 10 minutes). Use <code>GetNetworkConnector</code> to poll the connector state until it reaches <code>ACTIVE</code>. Once active, you can attach the connector to supported Lambda compute resources — such as MicroVMs and WebFunctions — at run time. For how to attach a connector, see the documentation for the specific compute type.</p> <p>This operation is idempotent when you provide a <code>ClientToken</code> — if you retry a request that completed successfully using the same client token, the operation returns the existing connector without creating a duplicate.</p>

        Args:
            name (str): <p>A unique name for the network connector within your account and Region. You can use the name to identify the connector in subsequent API calls.</p>
            configuration (capo_lambda_core.types.network_connector_configuration.NetworkConnectorConfiguration): <p>The network configuration for the connector. Specify a <code>VpcEgressConfiguration</code> to enable outbound traffic routing through your VPC.</p>
            operator_role (str, optional): <p>The ARN of the IAM role that Lambda assumes to manage elastic network interfaces in your VPC. This role must have permissions for <code>ec2:CreateNetworkInterface</code>, <code>ec2:DeleteNetworkInterface</code>, and related describe operations.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you retry a request with the same client token, the API returns the existing connector without creating a duplicate.</p>
            tags (dict[str, str], optional): <p>A map of key-value pairs to associate with the network connector for organization, cost allocation, or access control.</p>

        Raises:
            capo_lambda_core.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p>One of the parameters in the request is not valid. Check the error message for details about which parameter failed validation.</p>
            capo_lambda_core.errors.network_connector_limit_exceeded_exception.NetworkConnectorLimitExceededException: <p>The request would exceed a network connector limit. For <code>CreateNetworkConnector</code>, the account has reached the maximum number of network connectors allowed. For <code>UpdateNetworkConnector</code>, the connector has reached the maximum number of versions allowed.</p>
            capo_lambda_core.errors.resource_conflict_exception.ResourceConflictException: <p>The request could not be completed due to a conflict with the current state of the resource. For example, attempting to modify a resource that is not in a state that permits the operation.</p>
            capo_lambda_core.errors.service_exception.ServiceException: <p>An internal service error occurred. Retry the request with exponential backoff.</p>
            capo_lambda_core.errors.too_many_requests_exception.TooManyRequestsException: <p>The request was throttled due to exceeding the allowed request rate. Retry the request after a brief wait using exponential backoff.</p>
            capo_lambda_core.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lambda_core.types.create_network_connector_request.CreateNetworkConnectorRequest]",
        ) -> AsyncOperationResponse[
            "capo_lambda_core.types.create_network_connector_response.CreateNetworkConnectorResponse"
        ]:
            import capo_lambda_core._operations.lambda_core_api_service.create_network_connector

            (
                output,
                http_response,
            ) = await capo_lambda_core._operations.lambda_core_api_service.create_network_connector.async_create_network_connector(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("CreateNetworkConnector")
        )
        input_: capo_lambda_core.types.create_network_connector_request.CreateNetworkConnectorRequest = {
            "name": name,
            "configuration": configuration,
        }
        if operator_role is not None:
            input_["operator_role"] = operator_role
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
        identifier: "capo_lambda_core.types.network_connector_identifier.NetworkConnectorIdentifier",
        config_overrides: Optional[AsyncLambdaCoreClientConfig] = None,
    ) -> "capo_lambda_core.types.get_network_connector_response.GetNetworkConnectorResponse":
        """<p>Retrieves the current configuration, state, and metadata of a network connector. The <code>Identifier</code> parameter accepts the connector ID, name, or full ARN. Use this operation to poll connector state after creation or update, or to inspect the current VPC configuration and any failure reasons.</p> <p>The response includes the full connector configuration, current state, and — if the connector has been updated — the <code>LastUpdateStatus</code> and <code>LastUpdateStatusReasonCode</code> fields that indicate whether the most recent update succeeded or failed.</p>

        Args:
            identifier (str): <p>The identifier of the network connector to retrieve. You can specify the connector ID, name, or ARN. Provide an unqualified ARN (or an ID or name) to retrieve the connector's latest version, or a version-qualified ARN — one that includes the immutable version suffix — to retrieve a specific historical version.</p>

        Raises:
            capo_lambda_core.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p>One of the parameters in the request is not valid. Check the error message for details about which parameter failed validation.</p>
            capo_lambda_core.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource does not exist. Verify the identifier and Region.</p>
            capo_lambda_core.errors.service_exception.ServiceException: <p>An internal service error occurred. Retry the request with exponential backoff.</p>
            capo_lambda_core.errors.too_many_requests_exception.TooManyRequestsException: <p>The request was throttled due to exceeding the allowed request rate. Retry the request after a brief wait using exponential backoff.</p>
            capo_lambda_core.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lambda_core.types.get_network_connector_request.GetNetworkConnectorRequest]",
        ) -> AsyncOperationResponse[
            "capo_lambda_core.types.get_network_connector_response.GetNetworkConnectorResponse"
        ]:
            import capo_lambda_core._operations.lambda_core_api_service.get_network_connector

            (
                output,
                http_response,
            ) = await capo_lambda_core._operations.lambda_core_api_service.get_network_connector.async_get_network_connector(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetNetworkConnector")
        )
        input_: capo_lambda_core.types.get_network_connector_request.GetNetworkConnectorRequest = {
            "identifier": identifier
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
        identifier: "capo_lambda_core.types.network_connector_identifier.NetworkConnectorIdentifier",
        config_overrides: Optional[AsyncLambdaCoreClientConfig] = None,
        configuration: Optional[
            "capo_lambda_core.types.network_connector_configuration.NetworkConnectorConfiguration"
        ] = None,
        operator_role: Optional[
            "capo_lambda_core.types.network_connector_role_arn.NetworkConnectorRoleArn"
        ] = None,
        client_token: Optional[
            "capo_lambda_core.types.client_token_string.ClientTokenString"
        ] = None,
    ) -> "capo_lambda_core.types.update_network_connector_response.UpdateNetworkConnectorResponse":
        """<p>Updates the VPC configuration or operator role of an existing network connector. You can modify the subnet IDs, security group IDs, network protocol, or operator role. The connector must be in <code>ACTIVE</code> state to accept updates.</p> <p>This operation is asynchronous. The connector remains in <code>ACTIVE</code> state during the update — existing workloads that reference this connector are not disrupted. Use <code>GetNetworkConnector</code> to monitor the <code>LastUpdateStatus</code> field, which transitions through <code>InProgress</code> to <code>Successful</code> or <code>Failed</code>. If the update fails, the <code>LastUpdateStatusReasonCode</code> field provides a specific error code for troubleshooting. This operation is idempotent when you provide a <code>ClientToken</code>.</p> <p>Each successful configuration change creates a new immutable version. A connector can have a limited number of versions; once that limit is reached, further updates fail with <code>NetworkConnectorLimitExceededException</code> until you delete older versions.</p>

        Args:
            identifier (str): <p>The identifier of the network connector to update. You can specify the connector ID, name, or full ARN.</p>
            configuration (capo_lambda_core.types.network_connector_configuration.NetworkConnectorConfiguration, optional): <p>The updated network configuration for the connector. Provide the full <code>VpcEgressConfiguration</code> including all subnet IDs and security group IDs — this replaces the existing configuration.</p>
            operator_role (str, optional): <p>The updated ARN of the IAM role that Lambda assumes to manage ENIs. Use this to change the operator role without recreating the connector.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier to ensure idempotency of the update request.</p>

        Raises:
            capo_lambda_core.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p>One of the parameters in the request is not valid. Check the error message for details about which parameter failed validation.</p>
            capo_lambda_core.errors.network_connector_limit_exceeded_exception.NetworkConnectorLimitExceededException: <p>The request would exceed a network connector limit. For <code>CreateNetworkConnector</code>, the account has reached the maximum number of network connectors allowed. For <code>UpdateNetworkConnector</code>, the connector has reached the maximum number of versions allowed.</p>
            capo_lambda_core.errors.resource_conflict_exception.ResourceConflictException: <p>The request could not be completed due to a conflict with the current state of the resource. For example, attempting to modify a resource that is not in a state that permits the operation.</p>
            capo_lambda_core.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource does not exist. Verify the identifier and Region.</p>
            capo_lambda_core.errors.service_exception.ServiceException: <p>An internal service error occurred. Retry the request with exponential backoff.</p>
            capo_lambda_core.errors.too_many_requests_exception.TooManyRequestsException: <p>The request was throttled due to exceeding the allowed request rate. Retry the request after a brief wait using exponential backoff.</p>
            capo_lambda_core.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lambda_core.types.update_network_connector_request.UpdateNetworkConnectorRequest]",
        ) -> AsyncOperationResponse[
            "capo_lambda_core.types.update_network_connector_response.UpdateNetworkConnectorResponse"
        ]:
            import capo_lambda_core._operations.lambda_core_api_service.update_network_connector

            (
                output,
                http_response,
            ) = await capo_lambda_core._operations.lambda_core_api_service.update_network_connector.async_update_network_connector(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("UpdateNetworkConnector")
        )
        input_: capo_lambda_core.types.update_network_connector_request.UpdateNetworkConnectorRequest = {
            "identifier": identifier
        }
        if configuration is not None:
            input_["configuration"] = configuration
        if operator_role is not None:
            input_["operator_role"] = operator_role
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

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
        identifier: "capo_lambda_core.types.network_connector_identifier.NetworkConnectorIdentifier",
        config_overrides: Optional[AsyncLambdaCoreClientConfig] = None,
    ) -> "capo_lambda_core.types.delete_network_connector_response.DeleteNetworkConnectorResponse":
        """<p>Initiates deletion of a network connector. The connector transitions to <code>DELETING</code> state while elastic network interfaces are cleaned up asynchronously. After deletion completes, subsequent calls to <code>GetNetworkConnector</code> return <code>ResourceNotFoundException</code>.</p> <p>This operation is idempotent — calling delete on a connector that is already deleting or has been deleted succeeds without error. You can delete connectors in <code>ACTIVE</code> or <code>FAILED</code> states. Before deleting a connector, ensure that no Lambda compute resources are using it, as they will lose VPC egress connectivity immediately.</p> <p>Deleting with an unqualified identifier removes the connector and all of its versions. To remove a single historical version, supply its version-qualified ARN; the connector and its remaining versions are unaffected. You can't delete the latest version on its own — delete the connector to remove it.</p>

        Args:
            identifier (str): <p>The identifier of the network connector to delete. Provide an unqualified ARN (or an ID or name) to delete the entire connector and all of its versions, or a version-qualified ARN — one that includes the immutable version suffix — to delete a specific historical version. You can't delete the latest version with a version-qualified identifier; delete the connector instead.</p>

        Raises:
            capo_lambda_core.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p>One of the parameters in the request is not valid. Check the error message for details about which parameter failed validation.</p>
            capo_lambda_core.errors.resource_conflict_exception.ResourceConflictException: <p>The request could not be completed due to a conflict with the current state of the resource. For example, attempting to modify a resource that is not in a state that permits the operation.</p>
            capo_lambda_core.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource does not exist. Verify the identifier and Region.</p>
            capo_lambda_core.errors.service_exception.ServiceException: <p>An internal service error occurred. Retry the request with exponential backoff.</p>
            capo_lambda_core.errors.too_many_requests_exception.TooManyRequestsException: <p>The request was throttled due to exceeding the allowed request rate. Retry the request after a brief wait using exponential backoff.</p>
            capo_lambda_core.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lambda_core.types.delete_network_connector_request.DeleteNetworkConnectorRequest]",
        ) -> AsyncOperationResponse[
            "capo_lambda_core.types.delete_network_connector_response.DeleteNetworkConnectorResponse"
        ]:
            import capo_lambda_core._operations.lambda_core_api_service.delete_network_connector

            (
                output,
                http_response,
            ) = await capo_lambda_core._operations.lambda_core_api_service.delete_network_connector.async_delete_network_connector(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteNetworkConnector")
        )
        input_: capo_lambda_core.types.delete_network_connector_request.DeleteNetworkConnectorRequest = {
            "identifier": identifier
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
        config_overrides: Optional[AsyncLambdaCoreClientConfig] = None,
        state: Optional[
            "capo_lambda_core.types.network_connector_state.NetworkConnectorState"
        ] = None,
        marker: Optional[
            "capo_lambda_core.types.aws_gir_api_string.AwsGirApiString"
        ] = None,
        max_items: Optional[
            "capo_lambda_core.types.max_hundred_list_items.MaxHundredListItems"
        ] = None,
    ) -> "capo_lambda_core.types.list_network_connectors_response.ListNetworkConnectorsResponse":
        """<p>Returns a paginated list of network connectors in your account for the current Region. You can optionally filter results by connector state. Use the <code>Marker</code> parameter from a previous response to retrieve the next page of results.</p> <p>Each item in the response includes the connector ARN, name, ID, type, current state, and last modified timestamp. To retrieve full configuration details for a specific connector, use <code>GetNetworkConnector</code>.</p>

        Args:
            state (capo_lambda_core.types.network_connector_state.NetworkConnectorState, optional): <p>Optional filter to return only connectors in the specified state (for example, <code>ACTIVE</code> or <code>FAILED</code>).</p>
            marker (str, optional): <p>The pagination token from a previous <code>ListNetworkConnectors</code> response. Use this value to retrieve the next page of results.</p>
            max_items (int, optional): <p>The maximum number of connectors to return per page. Valid range: 1 to 100.</p>

        Raises:
            capo_lambda_core.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p>One of the parameters in the request is not valid. Check the error message for details about which parameter failed validation.</p>
            capo_lambda_core.errors.service_exception.ServiceException: <p>An internal service error occurred. Retry the request with exponential backoff.</p>
            capo_lambda_core.errors.too_many_requests_exception.TooManyRequestsException: <p>The request was throttled due to exceeding the allowed request rate. Retry the request after a brief wait using exponential backoff.</p>
            capo_lambda_core.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lambda_core.types.list_network_connectors_request.ListNetworkConnectorsRequest]",
        ) -> AsyncOperationResponse[
            "capo_lambda_core.types.list_network_connectors_response.ListNetworkConnectorsResponse"
        ]:
            import capo_lambda_core._operations.lambda_core_api_service.list_network_connectors

            (
                output,
                http_response,
            ) = await capo_lambda_core._operations.lambda_core_api_service.list_network_connectors.async_list_network_connectors(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListNetworkConnectors")
        )
        input_: capo_lambda_core.types.list_network_connectors_request.ListNetworkConnectorsRequest = {}
        if state is not None:
            input_["state"] = state
        if marker is not None:
            input_["marker"] = marker
        if max_items is not None:
            input_["max_items"] = max_items

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_network_connector_versions(
        self,
        *,
        identifier: "capo_lambda_core.types.network_connector_identifier.NetworkConnectorIdentifier",
        config_overrides: Optional[AsyncLambdaCoreClientConfig] = None,
        state: Optional[
            "capo_lambda_core.types.network_connector_state.NetworkConnectorState"
        ] = None,
        marker: Optional[
            "capo_lambda_core.types.aws_gir_api_string.AwsGirApiString"
        ] = None,
        max_items: Optional[
            "capo_lambda_core.types.max_hundred_list_items.MaxHundredListItems"
        ] = None,
    ) -> "capo_lambda_core.types.list_network_connector_versions_response.ListNetworkConnectorVersionsResponse":
        """<p>Returns a paginated list of the versions of a network connector. Each configuration update creates a new immutable version; this operation lists those versions for the connector you specify. You can optionally filter results by version state. Use the <code>Marker</code> parameter from a previous response to retrieve the next page of results.</p> <p>Each item in the response includes the version-qualified ARN, version number, current state, and last modified timestamp for that version. To retrieve the current (latest) configuration of the connector, use <code>GetNetworkConnector</code>; to inspect a specific version, call <code>GetNetworkConnector</code> with a version-qualified identifier.</p>

        Args:
            identifier (str): <p>The identifier of the network connector whose versions you want to list. You can specify the connector ID, name, or full ARN. Specify an unqualified identifier — this operation lists all versions of the connector, not a specific version.</p>
            state (capo_lambda_core.types.network_connector_state.NetworkConnectorState, optional): <p>Optional filter to return only versions in the specified state (for example, <code>ACTIVE</code> or <code>FAILED</code>).</p>
            marker (str, optional): <p>The pagination token from a previous <code>ListNetworkConnectorVersions</code> response. Use this value to retrieve the next page of results.</p>
            max_items (int, optional): <p>The maximum number of versions to return per page. Valid range: 1 to 100.</p>

        Raises:
            capo_lambda_core.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p>One of the parameters in the request is not valid. Check the error message for details about which parameter failed validation.</p>
            capo_lambda_core.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource does not exist. Verify the identifier and Region.</p>
            capo_lambda_core.errors.service_exception.ServiceException: <p>An internal service error occurred. Retry the request with exponential backoff.</p>
            capo_lambda_core.errors.too_many_requests_exception.TooManyRequestsException: <p>The request was throttled due to exceeding the allowed request rate. Retry the request after a brief wait using exponential backoff.</p>
            capo_lambda_core.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lambda_core.types.list_network_connector_versions_request.ListNetworkConnectorVersionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_lambda_core.types.list_network_connector_versions_response.ListNetworkConnectorVersionsResponse"
        ]:
            import capo_lambda_core._operations.lambda_core_api_service.list_network_connector_versions

            (
                output,
                http_response,
            ) = await capo_lambda_core._operations.lambda_core_api_service.list_network_connector_versions.async_list_network_connector_versions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListNetworkConnectorVersions")
        )
        input_: capo_lambda_core.types.list_network_connector_versions_request.ListNetworkConnectorVersionsRequest = {
            "identifier": identifier
        }
        if state is not None:
            input_["state"] = state
        if marker is not None:
            input_["marker"] = marker
        if max_items is not None:
            input_["max_items"] = max_items

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output
