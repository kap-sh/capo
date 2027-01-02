from __future__ import annotations

import uuid
from typing import TYPE_CHECKING, Any, Optional

import capo_wickr._auth._signers
import capo_wickr._auth._sigv4
from capo_wickr._services._pipeline import (
    AsyncOperationRequest,
    AsyncOperationResponse,
    OperationLogging,
    OperationRequest,
    OperationResponse,
    aexecute_pipeline,
    execute_pipeline,
)

if TYPE_CHECKING:
    import capo_wickr.types.access_level
    import capo_wickr.types.client_token
    import capo_wickr.types.create_network_request
    import capo_wickr.types.create_network_response
    import capo_wickr.types.delete_network_request
    import capo_wickr.types.delete_network_response
    import capo_wickr.types.generic_string
    import capo_wickr.types.get_network_request
    import capo_wickr.types.get_network_response
    import capo_wickr.types.list_networks_request
    import capo_wickr.types.list_networks_response
    import capo_wickr.types.network
    import capo_wickr.types.network_id
    import capo_wickr.types.network_tags
    import capo_wickr.types.sort_direction
    import capo_wickr.types.update_network_request
    import capo_wickr.types.update_network_response
    from capo_wickr._services.async_wickr import (
        AsyncWickrClient,
        AsyncWickrClientConfig,
    )
    from capo_wickr._services.wickr import WickrClient, WickrClientConfig


class NetworkResource:
    def __init__(self, service: WickrClient) -> None:
        self._service = service

    def create(
        self,
        *,
        network_name: "capo_wickr.types.generic_string.GenericString",
        access_level: "capo_wickr.types.access_level.AccessLevel",
        config_overrides: Optional[WickrClientConfig] = None,
        enable_premium_free_trial: Optional[bool] = None,
        client_token: Optional["capo_wickr.types.client_token.ClientToken"] = None,
        encryption_key_arn: Optional[
            "capo_wickr.types.generic_string.GenericString"
        ] = None,
        tags: Optional["capo_wickr.types.network_tags.NetworkTags"] = None,
    ) -> "capo_wickr.types.create_network_response.CreateNetworkResponse":
        """<p>Creates a new Wickr network with specified access level and configuration. This operation provisions a new communication network for your organization.</p>

        Args:
            network_name (str): <p>The name for the new network. Must be between 1 and 20 characters.</p>
            access_level (capo_wickr.types.access_level.AccessLevel): <p>The access level for the network. Valid values are STANDARD or PREMIUM, which determine the features and capabilities available to network members.</p>
            enable_premium_free_trial (bool, optional): <p>Specifies whether to enable a premium free trial for the network. It is optional and has a default value as false. When set to true, the network starts with premium features for a limited trial period. </p>
            client_token (str, optional): A unique token used to make CreateNetwork idempotent. Requests using the same token and identical parameters return the original result for eight hours; reusing the token with different parameters returns a validation error.
            encryption_key_arn (str, optional): <p>The ARN of the Amazon Web Services KMS customer managed key to use for encrypting sensitive data in the network.</p>
            tags (dict[str, str], optional): <p>The tag key-value pairs to apply to the network when it is created. If you don't specify tags, the network is created without any.</p>

        Raises:
            capo_wickr.errors.bad_request_error.BadRequestError: <p>The request was invalid or malformed. This error occurs when the request parameters do not meet the API requirements, such as invalid field values, missing required parameters, or improperly formatted data.</p>
            capo_wickr.errors.forbidden_error.ForbiddenError: <p>Access to the requested resource is forbidden. This error occurs when the authenticated user does not have the necessary permissions to perform the requested operation, even though they are authenticated.</p>
            capo_wickr.errors.internal_server_error.InternalServerError: <p>An unexpected error occurred on the server while processing the request. This indicates a problem with the Wickr service itself rather than with the request. If this error persists, contact Amazon Web Services Support.</p>
            capo_wickr.errors.rate_limit_error.RateLimitError: <p>The request was throttled because too many requests were sent in a short period of time. Wait a moment and retry the request. Consider implementing exponential backoff in your application.</p>
            capo_wickr.errors.resource_not_found_error.ResourceNotFoundError: <p>The requested resource could not be found. This error occurs when you try to access or modify a network, user, bot, security group, or other resource that doesn't exist or has been deleted.</p>
            capo_wickr.errors.unauthorized_error.UnauthorizedError: <p>The request was not authenticated or the authentication credentials were invalid. This error occurs when the request lacks valid authentication credentials or the credentials have expired.</p>
            capo_wickr.errors.validation_error.ValidationError: <p>One or more fields in the request failed validation. This error provides detailed information about which fields were invalid and why, allowing you to correct the request and retry.</p>
            capo_wickr.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create network successfully

            >>> client.create(network_name='Production Network', access_level='PREMIUM', enable_premium_free_trial=False)
            Create network with free trial

            >>> client.create(network_name='Trial Network', access_level='PREMIUM', enable_premium_free_trial=True)
            Create network - invalid name

            >>> client.create(network_name='This network name is way too long', access_level='STANDARD')
        """

        def _handler(
            req: "OperationRequest[capo_wickr.types.create_network_request.CreateNetworkRequest]",
        ) -> OperationResponse[
            "capo_wickr.types.create_network_response.CreateNetworkResponse"
        ]:
            import capo_wickr._operations.wickr_admin_api.create_network

            output, http_response = (
                capo_wickr._operations.wickr_admin_api.create_network.create_network(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_wickr.types.create_network_request.CreateNetworkRequest",
        ) -> dict[str, Any]:
            import capo_wickr.types.create_network_request

            return capo_wickr.types.create_network_request._redact_sensitive(input_)

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("CreateNetwork", redact_input=_redact_input),
        )
        input_: capo_wickr.types.create_network_request.CreateNetworkRequest = {
            "network_name": network_name,
            "access_level": access_level,
        }
        if enable_premium_free_trial is not None:
            input_["enable_premium_free_trial"] = enable_premium_free_trial
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if encryption_key_arn is not None:
            input_["encryption_key_arn"] = encryption_key_arn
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
        network_id: "capo_wickr.types.network_id.NetworkId",
        config_overrides: Optional[WickrClientConfig] = None,
    ) -> "capo_wickr.types.get_network_response.GetNetworkResponse":
        """<p>Retrieves detailed information about a specific Wickr network, including its configuration, access level, and status.</p>

        Args:
            network_id (str): <p>The ID of the Wickr network to retrieve.</p>

        Raises:
            capo_wickr.errors.bad_request_error.BadRequestError: <p>The request was invalid or malformed. This error occurs when the request parameters do not meet the API requirements, such as invalid field values, missing required parameters, or improperly formatted data.</p>
            capo_wickr.errors.forbidden_error.ForbiddenError: <p>Access to the requested resource is forbidden. This error occurs when the authenticated user does not have the necessary permissions to perform the requested operation, even though they are authenticated.</p>
            capo_wickr.errors.internal_server_error.InternalServerError: <p>An unexpected error occurred on the server while processing the request. This indicates a problem with the Wickr service itself rather than with the request. If this error persists, contact Amazon Web Services Support.</p>
            capo_wickr.errors.rate_limit_error.RateLimitError: <p>The request was throttled because too many requests were sent in a short period of time. Wait a moment and retry the request. Consider implementing exponential backoff in your application.</p>
            capo_wickr.errors.resource_not_found_error.ResourceNotFoundError: <p>The requested resource could not be found. This error occurs when you try to access or modify a network, user, bot, security group, or other resource that doesn't exist or has been deleted.</p>
            capo_wickr.errors.unauthorized_error.UnauthorizedError: <p>The request was not authenticated or the authentication credentials were invalid. This error occurs when the request lacks valid authentication credentials or the credentials have expired.</p>
            capo_wickr.errors.validation_error.ValidationError: <p>One or more fields in the request failed validation. This error provides detailed information about which fields were invalid and why, allowing you to correct the request and retry.</p>
            capo_wickr.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get network successfully

            >>> client.read(network_id='12345678')
            Get network - not found

            >>> client.read(network_id='99999999')
        """

        def _handler(
            req: "OperationRequest[capo_wickr.types.get_network_request.GetNetworkRequest]",
        ) -> OperationResponse[
            "capo_wickr.types.get_network_response.GetNetworkResponse"
        ]:
            import capo_wickr._operations.wickr_admin_api.get_network

            output, http_response = (
                capo_wickr._operations.wickr_admin_api.get_network.get_network(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetNetwork")
        )
        input_: capo_wickr.types.get_network_request.GetNetworkRequest = {
            "network_id": network_id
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
        network_id: "capo_wickr.types.network_id.NetworkId",
        network_name: "capo_wickr.types.generic_string.GenericString",
        config_overrides: Optional[WickrClientConfig] = None,
        client_token: Optional["capo_wickr.types.client_token.ClientToken"] = None,
        encryption_key_arn: Optional[
            "capo_wickr.types.generic_string.GenericString"
        ] = None,
    ) -> "capo_wickr.types.update_network_response.UpdateNetworkResponse":
        """<p>Updates the properties of an existing Wickr network, such as its name or encryption key configuration.</p>

        Args:
            network_id (str): <p>The ID of the Wickr network to update.</p>
            network_name (str): <p>The new name for the network. Must be between 1 and 20 characters.</p>
            client_token (str, optional): <p>A unique identifier for this request to ensure idempotency.</p>
            encryption_key_arn (str, optional): <p>The ARN of the Amazon Web Services KMS customer managed key to use for encrypting sensitive data in the network.</p>

        Raises:
            capo_wickr.errors.bad_request_error.BadRequestError: <p>The request was invalid or malformed. This error occurs when the request parameters do not meet the API requirements, such as invalid field values, missing required parameters, or improperly formatted data.</p>
            capo_wickr.errors.forbidden_error.ForbiddenError: <p>Access to the requested resource is forbidden. This error occurs when the authenticated user does not have the necessary permissions to perform the requested operation, even though they are authenticated.</p>
            capo_wickr.errors.internal_server_error.InternalServerError: <p>An unexpected error occurred on the server while processing the request. This indicates a problem with the Wickr service itself rather than with the request. If this error persists, contact Amazon Web Services Support.</p>
            capo_wickr.errors.rate_limit_error.RateLimitError: <p>The request was throttled because too many requests were sent in a short period of time. Wait a moment and retry the request. Consider implementing exponential backoff in your application.</p>
            capo_wickr.errors.resource_not_found_error.ResourceNotFoundError: <p>The requested resource could not be found. This error occurs when you try to access or modify a network, user, bot, security group, or other resource that doesn't exist or has been deleted.</p>
            capo_wickr.errors.unauthorized_error.UnauthorizedError: <p>The request was not authenticated or the authentication credentials were invalid. This error occurs when the request lacks valid authentication credentials or the credentials have expired.</p>
            capo_wickr.errors.validation_error.ValidationError: <p>One or more fields in the request failed validation. This error provides detailed information about which fields were invalid and why, allowing you to correct the request and retry.</p>
            capo_wickr.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Update network name successfully

            >>> client.update(network_id='12345678', network_name='Updated Network Name')
            Update network - invalid name

            >>> client.update(network_id='12345678', network_name='This name is way too long for a network')
            Update network - not found

            >>> client.update(network_id='99999999', network_name='New Name')
        """

        def _handler(
            req: "OperationRequest[capo_wickr.types.update_network_request.UpdateNetworkRequest]",
        ) -> OperationResponse[
            "capo_wickr.types.update_network_response.UpdateNetworkResponse"
        ]:
            import capo_wickr._operations.wickr_admin_api.update_network

            output, http_response = (
                capo_wickr._operations.wickr_admin_api.update_network.update_network(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_wickr.types.update_network_request.UpdateNetworkRequest",
        ) -> dict[str, Any]:
            import capo_wickr.types.update_network_request

            return capo_wickr.types.update_network_request._redact_sensitive(input_)

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("UpdateNetwork", redact_input=_redact_input),
        )
        input_: capo_wickr.types.update_network_request.UpdateNetworkRequest = {
            "network_id": network_id,
            "network_name": network_name,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if encryption_key_arn is not None:
            input_["encryption_key_arn"] = encryption_key_arn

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
        network_id: "capo_wickr.types.network_id.NetworkId",
        config_overrides: Optional[WickrClientConfig] = None,
        client_token: Optional["capo_wickr.types.client_token.ClientToken"] = None,
    ) -> "capo_wickr.types.delete_network_response.DeleteNetworkResponse":
        """<p>Deletes a Wickr network and all its associated resources, including users, bots, security groups, and settings. This operation is permanent and cannot be undone.</p>

        Args:
            network_id (str): <p>The ID of the Wickr network to delete.</p>
            client_token (str, optional): <p>A unique identifier for this request to ensure idempotency. If you retry a request with the same client token, the service will return the same response without attempting to delete the network again.</p>

        Raises:
            capo_wickr.errors.bad_request_error.BadRequestError: <p>The request was invalid or malformed. This error occurs when the request parameters do not meet the API requirements, such as invalid field values, missing required parameters, or improperly formatted data.</p>
            capo_wickr.errors.forbidden_error.ForbiddenError: <p>Access to the requested resource is forbidden. This error occurs when the authenticated user does not have the necessary permissions to perform the requested operation, even though they are authenticated.</p>
            capo_wickr.errors.internal_server_error.InternalServerError: <p>An unexpected error occurred on the server while processing the request. This indicates a problem with the Wickr service itself rather than with the request. If this error persists, contact Amazon Web Services Support.</p>
            capo_wickr.errors.rate_limit_error.RateLimitError: <p>The request was throttled because too many requests were sent in a short period of time. Wait a moment and retry the request. Consider implementing exponential backoff in your application.</p>
            capo_wickr.errors.resource_not_found_error.ResourceNotFoundError: <p>The requested resource could not be found. This error occurs when you try to access or modify a network, user, bot, security group, or other resource that doesn't exist or has been deleted.</p>
            capo_wickr.errors.unauthorized_error.UnauthorizedError: <p>The request was not authenticated or the authentication credentials were invalid. This error occurs when the request lacks valid authentication credentials or the credentials have expired.</p>
            capo_wickr.errors.validation_error.ValidationError: <p>One or more fields in the request failed validation. This error provides detailed information about which fields were invalid and why, allowing you to correct the request and retry.</p>
            capo_wickr.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete network successfully

            >>> client.delete(network_id='12345678')
            Delete network - not found

            >>> client.delete(network_id='99999999')
        """

        def _handler(
            req: "OperationRequest[capo_wickr.types.delete_network_request.DeleteNetworkRequest]",
        ) -> OperationResponse[
            "capo_wickr.types.delete_network_response.DeleteNetworkResponse"
        ]:
            import capo_wickr._operations.wickr_admin_api.delete_network

            output, http_response = (
                capo_wickr._operations.wickr_admin_api.delete_network.delete_network(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_wickr.types.delete_network_request.DeleteNetworkRequest",
        ) -> dict[str, Any]:
            import capo_wickr.types.delete_network_request

            return capo_wickr.types.delete_network_request._redact_sensitive(input_)

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("DeleteNetwork", redact_input=_redact_input),
        )
        input_: capo_wickr.types.delete_network_request.DeleteNetworkRequest = {
            "network_id": network_id
        }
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

    def list(
        self,
        *,
        config_overrides: Optional[WickrClientConfig] = None,
        max_results: Optional[int] = None,
        sort_fields: Optional["capo_wickr.types.generic_string.GenericString"] = None,
        sort_direction: Optional[
            "capo_wickr.types.sort_direction.SortDirection"
        ] = None,
        next_token: Optional["capo_wickr.types.generic_string.GenericString"] = None,
    ) -> "capo_wickr.types.list_networks_response.ListNetworksResponse":
        """<p>Retrieves a paginated list of all Wickr networks associated with your Amazon Web Services account. You can sort the results by network ID or name.</p>

        Args:
            max_results (int, optional): <p>The maximum number of networks to return in a single page. Valid range is 1-100. Default is 10.</p>
            sort_fields (str, optional): <p>The field to sort networks by. Accepted values are 'networkId' and 'networkName'. Default is 'networkId'.</p>
            sort_direction (capo_wickr.types.sort_direction.SortDirection, optional): <p>The direction to sort results. Valid values are 'ASC' (ascending) or 'DESC' (descending). Default is 'DESC'.</p>
            next_token (str, optional): <p>The token for retrieving the next page of results. This is returned from a previous request when there are more results available.</p>

        Raises:
            capo_wickr.errors.bad_request_error.BadRequestError: <p>The request was invalid or malformed. This error occurs when the request parameters do not meet the API requirements, such as invalid field values, missing required parameters, or improperly formatted data.</p>
            capo_wickr.errors.forbidden_error.ForbiddenError: <p>Access to the requested resource is forbidden. This error occurs when the authenticated user does not have the necessary permissions to perform the requested operation, even though they are authenticated.</p>
            capo_wickr.errors.internal_server_error.InternalServerError: <p>An unexpected error occurred on the server while processing the request. This indicates a problem with the Wickr service itself rather than with the request. If this error persists, contact Amazon Web Services Support.</p>
            capo_wickr.errors.rate_limit_error.RateLimitError: <p>The request was throttled because too many requests were sent in a short period of time. Wait a moment and retry the request. Consider implementing exponential backoff in your application.</p>
            capo_wickr.errors.unauthorized_error.UnauthorizedError: <p>The request was not authenticated or the authentication credentials were invalid. This error occurs when the request lacks valid authentication credentials or the credentials have expired.</p>
            capo_wickr.errors.validation_error.ValidationError: <p>One or more fields in the request failed validation. This error provides detailed information about which fields were invalid and why, allowing you to correct the request and retry.</p>
            capo_wickr.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List networks with pagination

            >>> client.list(max_results=10, sort_fields='networkName', sort_direction='ASC')
            List networks - first page

            >>> client.list(max_results=10)
        """

        def _handler(
            req: "OperationRequest[capo_wickr.types.list_networks_request.ListNetworksRequest]",
        ) -> OperationResponse[
            "capo_wickr.types.list_networks_response.ListNetworksResponse"
        ]:
            import capo_wickr._operations.wickr_admin_api.list_networks

            output, http_response = (
                capo_wickr._operations.wickr_admin_api.list_networks.list_networks(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListNetworks")
        )
        input_: capo_wickr.types.list_networks_request.ListNetworksRequest = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if sort_fields is not None:
            input_["sort_fields"] = sort_fields
        if sort_direction is not None:
            input_["sort_direction"] = sort_direction
        if next_token is not None:
            input_["next_token"] = next_token

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output


class AsyncNetworkResource:
    def __init__(self, service: AsyncWickrClient) -> None:
        self._service = service

    async def create(
        self,
        *,
        network_name: "capo_wickr.types.generic_string.GenericString",
        access_level: "capo_wickr.types.access_level.AccessLevel",
        config_overrides: Optional[AsyncWickrClientConfig] = None,
        enable_premium_free_trial: Optional[bool] = None,
        client_token: Optional["capo_wickr.types.client_token.ClientToken"] = None,
        encryption_key_arn: Optional[
            "capo_wickr.types.generic_string.GenericString"
        ] = None,
        tags: Optional["capo_wickr.types.network_tags.NetworkTags"] = None,
    ) -> "capo_wickr.types.create_network_response.CreateNetworkResponse":
        """<p>Creates a new Wickr network with specified access level and configuration. This operation provisions a new communication network for your organization.</p>

        Args:
            network_name (str): <p>The name for the new network. Must be between 1 and 20 characters.</p>
            access_level (capo_wickr.types.access_level.AccessLevel): <p>The access level for the network. Valid values are STANDARD or PREMIUM, which determine the features and capabilities available to network members.</p>
            enable_premium_free_trial (bool, optional): <p>Specifies whether to enable a premium free trial for the network. It is optional and has a default value as false. When set to true, the network starts with premium features for a limited trial period. </p>
            client_token (str, optional): A unique token used to make CreateNetwork idempotent. Requests using the same token and identical parameters return the original result for eight hours; reusing the token with different parameters returns a validation error.
            encryption_key_arn (str, optional): <p>The ARN of the Amazon Web Services KMS customer managed key to use for encrypting sensitive data in the network.</p>
            tags (dict[str, str], optional): <p>The tag key-value pairs to apply to the network when it is created. If you don't specify tags, the network is created without any.</p>

        Raises:
            capo_wickr.errors.bad_request_error.BadRequestError: <p>The request was invalid or malformed. This error occurs when the request parameters do not meet the API requirements, such as invalid field values, missing required parameters, or improperly formatted data.</p>
            capo_wickr.errors.forbidden_error.ForbiddenError: <p>Access to the requested resource is forbidden. This error occurs when the authenticated user does not have the necessary permissions to perform the requested operation, even though they are authenticated.</p>
            capo_wickr.errors.internal_server_error.InternalServerError: <p>An unexpected error occurred on the server while processing the request. This indicates a problem with the Wickr service itself rather than with the request. If this error persists, contact Amazon Web Services Support.</p>
            capo_wickr.errors.rate_limit_error.RateLimitError: <p>The request was throttled because too many requests were sent in a short period of time. Wait a moment and retry the request. Consider implementing exponential backoff in your application.</p>
            capo_wickr.errors.resource_not_found_error.ResourceNotFoundError: <p>The requested resource could not be found. This error occurs when you try to access or modify a network, user, bot, security group, or other resource that doesn't exist or has been deleted.</p>
            capo_wickr.errors.unauthorized_error.UnauthorizedError: <p>The request was not authenticated or the authentication credentials were invalid. This error occurs when the request lacks valid authentication credentials or the credentials have expired.</p>
            capo_wickr.errors.validation_error.ValidationError: <p>One or more fields in the request failed validation. This error provides detailed information about which fields were invalid and why, allowing you to correct the request and retry.</p>
            capo_wickr.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create network successfully

            >>> await client.create(network_name='Production Network', access_level='PREMIUM', enable_premium_free_trial=False)
            Create network with free trial

            >>> await client.create(network_name='Trial Network', access_level='PREMIUM', enable_premium_free_trial=True)
            Create network - invalid name

            >>> await client.create(network_name='This network name is way too long', access_level='STANDARD')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_wickr.types.create_network_request.CreateNetworkRequest]",
        ) -> AsyncOperationResponse[
            "capo_wickr.types.create_network_response.CreateNetworkResponse"
        ]:
            import capo_wickr._operations.wickr_admin_api.create_network

            (
                output,
                http_response,
            ) = await capo_wickr._operations.wickr_admin_api.create_network.async_create_network(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_wickr.types.create_network_request.CreateNetworkRequest",
        ) -> dict[str, Any]:
            import capo_wickr.types.create_network_request

            return capo_wickr.types.create_network_request._redact_sensitive(input_)

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("CreateNetwork", redact_input=_redact_input),
        )
        input_: capo_wickr.types.create_network_request.CreateNetworkRequest = {
            "network_name": network_name,
            "access_level": access_level,
        }
        if enable_premium_free_trial is not None:
            input_["enable_premium_free_trial"] = enable_premium_free_trial
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if encryption_key_arn is not None:
            input_["encryption_key_arn"] = encryption_key_arn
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
        network_id: "capo_wickr.types.network_id.NetworkId",
        config_overrides: Optional[AsyncWickrClientConfig] = None,
    ) -> "capo_wickr.types.get_network_response.GetNetworkResponse":
        """<p>Retrieves detailed information about a specific Wickr network, including its configuration, access level, and status.</p>

        Args:
            network_id (str): <p>The ID of the Wickr network to retrieve.</p>

        Raises:
            capo_wickr.errors.bad_request_error.BadRequestError: <p>The request was invalid or malformed. This error occurs when the request parameters do not meet the API requirements, such as invalid field values, missing required parameters, or improperly formatted data.</p>
            capo_wickr.errors.forbidden_error.ForbiddenError: <p>Access to the requested resource is forbidden. This error occurs when the authenticated user does not have the necessary permissions to perform the requested operation, even though they are authenticated.</p>
            capo_wickr.errors.internal_server_error.InternalServerError: <p>An unexpected error occurred on the server while processing the request. This indicates a problem with the Wickr service itself rather than with the request. If this error persists, contact Amazon Web Services Support.</p>
            capo_wickr.errors.rate_limit_error.RateLimitError: <p>The request was throttled because too many requests were sent in a short period of time. Wait a moment and retry the request. Consider implementing exponential backoff in your application.</p>
            capo_wickr.errors.resource_not_found_error.ResourceNotFoundError: <p>The requested resource could not be found. This error occurs when you try to access or modify a network, user, bot, security group, or other resource that doesn't exist or has been deleted.</p>
            capo_wickr.errors.unauthorized_error.UnauthorizedError: <p>The request was not authenticated or the authentication credentials were invalid. This error occurs when the request lacks valid authentication credentials or the credentials have expired.</p>
            capo_wickr.errors.validation_error.ValidationError: <p>One or more fields in the request failed validation. This error provides detailed information about which fields were invalid and why, allowing you to correct the request and retry.</p>
            capo_wickr.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get network successfully

            >>> await client.read(network_id='12345678')
            Get network - not found

            >>> await client.read(network_id='99999999')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_wickr.types.get_network_request.GetNetworkRequest]",
        ) -> AsyncOperationResponse[
            "capo_wickr.types.get_network_response.GetNetworkResponse"
        ]:
            import capo_wickr._operations.wickr_admin_api.get_network

            (
                output,
                http_response,
            ) = await capo_wickr._operations.wickr_admin_api.get_network.async_get_network(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetNetwork")
        )
        input_: capo_wickr.types.get_network_request.GetNetworkRequest = {
            "network_id": network_id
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
        network_id: "capo_wickr.types.network_id.NetworkId",
        network_name: "capo_wickr.types.generic_string.GenericString",
        config_overrides: Optional[AsyncWickrClientConfig] = None,
        client_token: Optional["capo_wickr.types.client_token.ClientToken"] = None,
        encryption_key_arn: Optional[
            "capo_wickr.types.generic_string.GenericString"
        ] = None,
    ) -> "capo_wickr.types.update_network_response.UpdateNetworkResponse":
        """<p>Updates the properties of an existing Wickr network, such as its name or encryption key configuration.</p>

        Args:
            network_id (str): <p>The ID of the Wickr network to update.</p>
            network_name (str): <p>The new name for the network. Must be between 1 and 20 characters.</p>
            client_token (str, optional): <p>A unique identifier for this request to ensure idempotency.</p>
            encryption_key_arn (str, optional): <p>The ARN of the Amazon Web Services KMS customer managed key to use for encrypting sensitive data in the network.</p>

        Raises:
            capo_wickr.errors.bad_request_error.BadRequestError: <p>The request was invalid or malformed. This error occurs when the request parameters do not meet the API requirements, such as invalid field values, missing required parameters, or improperly formatted data.</p>
            capo_wickr.errors.forbidden_error.ForbiddenError: <p>Access to the requested resource is forbidden. This error occurs when the authenticated user does not have the necessary permissions to perform the requested operation, even though they are authenticated.</p>
            capo_wickr.errors.internal_server_error.InternalServerError: <p>An unexpected error occurred on the server while processing the request. This indicates a problem with the Wickr service itself rather than with the request. If this error persists, contact Amazon Web Services Support.</p>
            capo_wickr.errors.rate_limit_error.RateLimitError: <p>The request was throttled because too many requests were sent in a short period of time. Wait a moment and retry the request. Consider implementing exponential backoff in your application.</p>
            capo_wickr.errors.resource_not_found_error.ResourceNotFoundError: <p>The requested resource could not be found. This error occurs when you try to access or modify a network, user, bot, security group, or other resource that doesn't exist or has been deleted.</p>
            capo_wickr.errors.unauthorized_error.UnauthorizedError: <p>The request was not authenticated or the authentication credentials were invalid. This error occurs when the request lacks valid authentication credentials or the credentials have expired.</p>
            capo_wickr.errors.validation_error.ValidationError: <p>One or more fields in the request failed validation. This error provides detailed information about which fields were invalid and why, allowing you to correct the request and retry.</p>
            capo_wickr.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Update network name successfully

            >>> await client.update(network_id='12345678', network_name='Updated Network Name')
            Update network - invalid name

            >>> await client.update(network_id='12345678', network_name='This name is way too long for a network')
            Update network - not found

            >>> await client.update(network_id='99999999', network_name='New Name')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_wickr.types.update_network_request.UpdateNetworkRequest]",
        ) -> AsyncOperationResponse[
            "capo_wickr.types.update_network_response.UpdateNetworkResponse"
        ]:
            import capo_wickr._operations.wickr_admin_api.update_network

            (
                output,
                http_response,
            ) = await capo_wickr._operations.wickr_admin_api.update_network.async_update_network(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_wickr.types.update_network_request.UpdateNetworkRequest",
        ) -> dict[str, Any]:
            import capo_wickr.types.update_network_request

            return capo_wickr.types.update_network_request._redact_sensitive(input_)

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("UpdateNetwork", redact_input=_redact_input),
        )
        input_: capo_wickr.types.update_network_request.UpdateNetworkRequest = {
            "network_id": network_id,
            "network_name": network_name,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if encryption_key_arn is not None:
            input_["encryption_key_arn"] = encryption_key_arn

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
        network_id: "capo_wickr.types.network_id.NetworkId",
        config_overrides: Optional[AsyncWickrClientConfig] = None,
        client_token: Optional["capo_wickr.types.client_token.ClientToken"] = None,
    ) -> "capo_wickr.types.delete_network_response.DeleteNetworkResponse":
        """<p>Deletes a Wickr network and all its associated resources, including users, bots, security groups, and settings. This operation is permanent and cannot be undone.</p>

        Args:
            network_id (str): <p>The ID of the Wickr network to delete.</p>
            client_token (str, optional): <p>A unique identifier for this request to ensure idempotency. If you retry a request with the same client token, the service will return the same response without attempting to delete the network again.</p>

        Raises:
            capo_wickr.errors.bad_request_error.BadRequestError: <p>The request was invalid or malformed. This error occurs when the request parameters do not meet the API requirements, such as invalid field values, missing required parameters, or improperly formatted data.</p>
            capo_wickr.errors.forbidden_error.ForbiddenError: <p>Access to the requested resource is forbidden. This error occurs when the authenticated user does not have the necessary permissions to perform the requested operation, even though they are authenticated.</p>
            capo_wickr.errors.internal_server_error.InternalServerError: <p>An unexpected error occurred on the server while processing the request. This indicates a problem with the Wickr service itself rather than with the request. If this error persists, contact Amazon Web Services Support.</p>
            capo_wickr.errors.rate_limit_error.RateLimitError: <p>The request was throttled because too many requests were sent in a short period of time. Wait a moment and retry the request. Consider implementing exponential backoff in your application.</p>
            capo_wickr.errors.resource_not_found_error.ResourceNotFoundError: <p>The requested resource could not be found. This error occurs when you try to access or modify a network, user, bot, security group, or other resource that doesn't exist or has been deleted.</p>
            capo_wickr.errors.unauthorized_error.UnauthorizedError: <p>The request was not authenticated or the authentication credentials were invalid. This error occurs when the request lacks valid authentication credentials or the credentials have expired.</p>
            capo_wickr.errors.validation_error.ValidationError: <p>One or more fields in the request failed validation. This error provides detailed information about which fields were invalid and why, allowing you to correct the request and retry.</p>
            capo_wickr.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete network successfully

            >>> await client.delete(network_id='12345678')
            Delete network - not found

            >>> await client.delete(network_id='99999999')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_wickr.types.delete_network_request.DeleteNetworkRequest]",
        ) -> AsyncOperationResponse[
            "capo_wickr.types.delete_network_response.DeleteNetworkResponse"
        ]:
            import capo_wickr._operations.wickr_admin_api.delete_network

            (
                output,
                http_response,
            ) = await capo_wickr._operations.wickr_admin_api.delete_network.async_delete_network(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_wickr.types.delete_network_request.DeleteNetworkRequest",
        ) -> dict[str, Any]:
            import capo_wickr.types.delete_network_request

            return capo_wickr.types.delete_network_request._redact_sensitive(input_)

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("DeleteNetwork", redact_input=_redact_input),
        )
        input_: capo_wickr.types.delete_network_request.DeleteNetworkRequest = {
            "network_id": network_id
        }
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

    async def list(
        self,
        *,
        config_overrides: Optional[AsyncWickrClientConfig] = None,
        max_results: Optional[int] = None,
        sort_fields: Optional["capo_wickr.types.generic_string.GenericString"] = None,
        sort_direction: Optional[
            "capo_wickr.types.sort_direction.SortDirection"
        ] = None,
        next_token: Optional["capo_wickr.types.generic_string.GenericString"] = None,
    ) -> "capo_wickr.types.list_networks_response.ListNetworksResponse":
        """<p>Retrieves a paginated list of all Wickr networks associated with your Amazon Web Services account. You can sort the results by network ID or name.</p>

        Args:
            max_results (int, optional): <p>The maximum number of networks to return in a single page. Valid range is 1-100. Default is 10.</p>
            sort_fields (str, optional): <p>The field to sort networks by. Accepted values are 'networkId' and 'networkName'. Default is 'networkId'.</p>
            sort_direction (capo_wickr.types.sort_direction.SortDirection, optional): <p>The direction to sort results. Valid values are 'ASC' (ascending) or 'DESC' (descending). Default is 'DESC'.</p>
            next_token (str, optional): <p>The token for retrieving the next page of results. This is returned from a previous request when there are more results available.</p>

        Raises:
            capo_wickr.errors.bad_request_error.BadRequestError: <p>The request was invalid or malformed. This error occurs when the request parameters do not meet the API requirements, such as invalid field values, missing required parameters, or improperly formatted data.</p>
            capo_wickr.errors.forbidden_error.ForbiddenError: <p>Access to the requested resource is forbidden. This error occurs when the authenticated user does not have the necessary permissions to perform the requested operation, even though they are authenticated.</p>
            capo_wickr.errors.internal_server_error.InternalServerError: <p>An unexpected error occurred on the server while processing the request. This indicates a problem with the Wickr service itself rather than with the request. If this error persists, contact Amazon Web Services Support.</p>
            capo_wickr.errors.rate_limit_error.RateLimitError: <p>The request was throttled because too many requests were sent in a short period of time. Wait a moment and retry the request. Consider implementing exponential backoff in your application.</p>
            capo_wickr.errors.unauthorized_error.UnauthorizedError: <p>The request was not authenticated or the authentication credentials were invalid. This error occurs when the request lacks valid authentication credentials or the credentials have expired.</p>
            capo_wickr.errors.validation_error.ValidationError: <p>One or more fields in the request failed validation. This error provides detailed information about which fields were invalid and why, allowing you to correct the request and retry.</p>
            capo_wickr.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List networks with pagination

            >>> await client.list(max_results=10, sort_fields='networkName', sort_direction='ASC')
            List networks - first page

            >>> await client.list(max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_wickr.types.list_networks_request.ListNetworksRequest]",
        ) -> AsyncOperationResponse[
            "capo_wickr.types.list_networks_response.ListNetworksResponse"
        ]:
            import capo_wickr._operations.wickr_admin_api.list_networks

            (
                output,
                http_response,
            ) = await capo_wickr._operations.wickr_admin_api.list_networks.async_list_networks(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListNetworks")
        )
        input_: capo_wickr.types.list_networks_request.ListNetworksRequest = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if sort_fields is not None:
            input_["sort_fields"] = sort_fields
        if sort_direction is not None:
            input_["sort_direction"] = sort_direction
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output
