from __future__ import annotations

from typing import TYPE_CHECKING, Optional

import capo_apiportal._auth._signers
import capo_apiportal._auth._sigv4
from capo_apiportal._services._pipeline import (
    AsyncOperationRequest,
    AsyncOperationResponse,
    OperationLogging,
    OperationRequest,
    OperationResponse,
    aexecute_pipeline,
    execute_pipeline,
)

if TYPE_CHECKING:
    import capo_apiportal.types.authorization
    import capo_apiportal.types.create_portal_preview_request
    import capo_apiportal.types.create_portal_request
    import capo_apiportal.types.create_portal_response
    import capo_apiportal.types.delete_portal_request
    import capo_apiportal.types.desired_publish_status
    import capo_apiportal.types.endpoint_configuration_request
    import capo_apiportal.types.get_portal_request
    import capo_apiportal.types.get_portal_response
    import capo_apiportal.types.included_product_arns
    import capo_apiportal.types.list_portals_request
    import capo_apiportal.types.list_portals_response
    import capo_apiportal.types.logo_uri
    import capo_apiportal.types.max_results
    import capo_apiportal.types.next_token
    import capo_apiportal.types.portal_content
    import capo_apiportal.types.portal_id
    import capo_apiportal.types.portal_summary
    import capo_apiportal.types.publish_description
    import capo_apiportal.types.rum_app_monitor_name
    import capo_apiportal.types.tags
    import capo_apiportal.types.update_portal_publish_status_request
    import capo_apiportal.types.update_portal_request
    import capo_apiportal.types.update_portal_response
    from capo_apiportal._services.api_portal import (
        APIPortalClient,
        APIPortalClientConfig,
    )
    from capo_apiportal._services.async_api_portal import (
        AsyncAPIPortalClient,
        AsyncAPIPortalClientConfig,
    )


class Portal:
    def __init__(self, service: APIPortalClient) -> None:
        self._service = service

    def create(
        self,
        *,
        portal_content: "capo_apiportal.types.portal_content.PortalContent",
        endpoint_configuration: "capo_apiportal.types.endpoint_configuration_request.EndpointConfigurationRequest",
        authorization: "capo_apiportal.types.authorization.Authorization",
        config_overrides: Optional[APIPortalClientConfig] = None,
        included_product_arns: Optional[
            "capo_apiportal.types.included_product_arns.IncludedProductArns"
        ] = None,
        logo_uri: Optional["capo_apiportal.types.logo_uri.LogoUri"] = None,
        rum_app_monitor_name: Optional[
            "capo_apiportal.types.rum_app_monitor_name.RUMAppMonitorName"
        ] = None,
        tags: Optional["capo_apiportal.types.tags.Tags"] = None,
    ) -> "capo_apiportal.types.create_portal_response.CreatePortalResponse":
        """Creates a portal that publishes documentation for the products it includes. Use UpdatePortalPublishStatus to publish it.

        Args:
            portal_content (capo_apiportal.types.portal_content.PortalContent): The portal's display name, description, and theme.
            authorization (capo_apiportal.types.authorization.Authorization): How readers sign in to the portal, and whether fine-grained access control is on.
            included_product_arns (list[str], optional): The ARNs of the products the portal includes, up to 200.
            logo_uri (str, optional): The S3 location of the portal logo, in the form `s3://bucket/key`.
            rum_app_monitor_name (str, optional): The name of the CloudWatch RUM app monitor that collects reader telemetry for the portal.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_apiportal.types.create_portal_request.CreatePortalRequest]",
        ) -> OperationResponse[
            "capo_apiportal.types.create_portal_response.CreatePortalResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.create_portal

            output, http_response = (
                capo_apiportal._operations.api_portal_control_service.create_portal.create_portal(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("CreatePortal")
        )
        input_: capo_apiportal.types.create_portal_request.CreatePortalRequest = {
            "portal_content": portal_content,
            "endpoint_configuration": endpoint_configuration,
            "authorization": authorization,
        }
        if included_product_arns is not None:
            input_["included_product_arns"] = included_product_arns
        if logo_uri is not None:
            input_["logo_uri"] = logo_uri
        if rum_app_monitor_name is not None:
            input_["rum_app_monitor_name"] = rum_app_monitor_name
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
        portal_id: "capo_apiportal.types.portal_id.PortalId",
        config_overrides: Optional[APIPortalClientConfig] = None,
    ) -> "capo_apiportal.types.get_portal_response.GetPortalResponse":
        """Returns the configuration, publish status, and preview status of a portal.

        Args:
            portal_id (str): The identifier of the portal.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_apiportal.types.get_portal_request.GetPortalRequest]",
        ) -> OperationResponse[
            "capo_apiportal.types.get_portal_response.GetPortalResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.get_portal

            output, http_response = (
                capo_apiportal._operations.api_portal_control_service.get_portal.get_portal(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetPortal")
        )
        input_: capo_apiportal.types.get_portal_request.GetPortalRequest = {
            "portal_id": portal_id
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
        portal_id: "capo_apiportal.types.portal_id.PortalId",
        config_overrides: Optional[APIPortalClientConfig] = None,
        portal_content: Optional[
            "capo_apiportal.types.portal_content.PortalContent"
        ] = None,
        endpoint_configuration: Optional[
            "capo_apiportal.types.endpoint_configuration_request.EndpointConfigurationRequest"
        ] = None,
        authorization: Optional[
            "capo_apiportal.types.authorization.Authorization"
        ] = None,
        rum_app_monitor_name: Optional[
            "capo_apiportal.types.rum_app_monitor_name.RUMAppMonitorName"
        ] = None,
        included_product_arns: Optional[
            "capo_apiportal.types.included_product_arns.IncludedProductArns"
        ] = None,
        logo_uri: Optional["capo_apiportal.types.logo_uri.LogoUri"] = None,
    ) -> "capo_apiportal.types.update_portal_response.UpdatePortalResponse":
        """Updates a portal. Only the fields supplied in the request are changed.

        Args:
            portal_id (str): The identifier of the portal.
            portal_content (capo_apiportal.types.portal_content.PortalContent, optional): The new display name, description, and theme. Omit it to keep the current values.
            authorization (capo_apiportal.types.authorization.Authorization, optional): The new authorization settings. Omit it to keep the current settings.
            rum_app_monitor_name (str, optional): The new CloudWatch RUM app monitor name. Omit it to keep the current value.
            included_product_arns (list[str], optional): The new list of product ARNs, up to 200. It replaces the current list. Omit it to keep the current list.
            logo_uri (str, optional): The new S3 location of the portal logo, in the form `s3://bucket/key`. An empty string removes the logo. Omit it to keep the current logo.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource, for example because another operation on it is still in progress.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_apiportal.types.update_portal_request.UpdatePortalRequest]",
        ) -> OperationResponse[
            "capo_apiportal.types.update_portal_response.UpdatePortalResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.update_portal

            output, http_response = (
                capo_apiportal._operations.api_portal_control_service.update_portal.update_portal(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("UpdatePortal")
        )
        input_: capo_apiportal.types.update_portal_request.UpdatePortalRequest = {
            "portal_id": portal_id
        }
        if portal_content is not None:
            input_["portal_content"] = portal_content
        if endpoint_configuration is not None:
            input_["endpoint_configuration"] = endpoint_configuration
        if authorization is not None:
            input_["authorization"] = authorization
        if rum_app_monitor_name is not None:
            input_["rum_app_monitor_name"] = rum_app_monitor_name
        if included_product_arns is not None:
            input_["included_product_arns"] = included_product_arns
        if logo_uri is not None:
            input_["logo_uri"] = logo_uri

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
        portal_id: "capo_apiportal.types.portal_id.PortalId",
        config_overrides: Optional[APIPortalClientConfig] = None,
    ) -> None:
        """Deletes a portal.

        Args:
            portal_id (str): The identifier of the portal.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource, for example because another operation on it is still in progress.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_apiportal.types.delete_portal_request.DeletePortalRequest]",
        ) -> OperationResponse[None]:
            import capo_apiportal._operations.api_portal_control_service.delete_portal

            output, http_response = (
                capo_apiportal._operations.api_portal_control_service.delete_portal.delete_portal(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeletePortal")
        )
        input_: capo_apiportal.types.delete_portal_request.DeletePortalRequest = {
            "portal_id": portal_id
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
        config_overrides: Optional[APIPortalClientConfig] = None,
        max_results: Optional["capo_apiportal.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_apiportal.types.next_token.NextToken"] = None,
    ) -> "capo_apiportal.types.list_portals_response.ListPortalsResponse":
        """Lists the portals in your account.

        Args:
            max_results (int, optional): The maximum number of results to return in one page, from 1 to 100.
            next_token (str, optional): The pagination token returned by a previous call. Omit it to get the first page.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_apiportal.types.list_portals_request.ListPortalsRequest]",
        ) -> OperationResponse[
            "capo_apiportal.types.list_portals_response.ListPortalsResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.list_portals

            output, http_response = (
                capo_apiportal._operations.api_portal_control_service.list_portals.list_portals(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListPortals")
        )
        input_: capo_apiportal.types.list_portals_request.ListPortalsRequest = {}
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

    def create_portal_preview(
        self,
        *,
        portal_id: "capo_apiportal.types.portal_id.PortalId",
        config_overrides: Optional[APIPortalClientConfig] = None,
    ) -> None:
        """Starts building a preview of the portal's current content. Use GetPortal to check the preview status and get the preview URL.

        Args:
            portal_id (str): The identifier of the portal.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource, for example because another operation on it is still in progress.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_apiportal.types.create_portal_preview_request.CreatePortalPreviewRequest]",
        ) -> OperationResponse[None]:
            import capo_apiportal._operations.api_portal_control_service.create_portal_preview

            output, http_response = (
                capo_apiportal._operations.api_portal_control_service.create_portal_preview.create_portal_preview(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("CreatePortalPreview")
        )
        input_: capo_apiportal.types.create_portal_preview_request.CreatePortalPreviewRequest = {
            "portal_id": portal_id
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def update_portal_publish_status(
        self,
        *,
        portal_id: "capo_apiportal.types.portal_id.PortalId",
        status: "capo_apiportal.types.desired_publish_status.DesiredPublishStatus",
        config_overrides: Optional[APIPortalClientConfig] = None,
        description: Optional[
            "capo_apiportal.types.publish_description.PublishDescription"
        ] = None,
    ) -> None:
        """Publishes or disables a portal. The change runs asynchronously. Use GetPortal to track `publishStatus`.

        Args:
            portal_id (str): The identifier of the portal.
            description (str, optional): A description of this publish request, up to 1024 characters.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource, for example because another operation on it is still in progress.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_apiportal.types.update_portal_publish_status_request.UpdatePortalPublishStatusRequest]",
        ) -> OperationResponse[None]:
            import capo_apiportal._operations.api_portal_control_service.update_portal_publish_status

            output, http_response = (
                capo_apiportal._operations.api_portal_control_service.update_portal_publish_status.update_portal_publish_status(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("UpdatePortalPublishStatus")
        )
        input_: capo_apiportal.types.update_portal_publish_status_request.UpdatePortalPublishStatusRequest = {
            "portal_id": portal_id,
            "status": status,
        }
        if description is not None:
            input_["description"] = description

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output


class AsyncPortal:
    def __init__(self, service: AsyncAPIPortalClient) -> None:
        self._service = service

    async def create(
        self,
        *,
        portal_content: "capo_apiportal.types.portal_content.PortalContent",
        endpoint_configuration: "capo_apiportal.types.endpoint_configuration_request.EndpointConfigurationRequest",
        authorization: "capo_apiportal.types.authorization.Authorization",
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
        included_product_arns: Optional[
            "capo_apiportal.types.included_product_arns.IncludedProductArns"
        ] = None,
        logo_uri: Optional["capo_apiportal.types.logo_uri.LogoUri"] = None,
        rum_app_monitor_name: Optional[
            "capo_apiportal.types.rum_app_monitor_name.RUMAppMonitorName"
        ] = None,
        tags: Optional["capo_apiportal.types.tags.Tags"] = None,
    ) -> "capo_apiportal.types.create_portal_response.CreatePortalResponse":
        """Creates a portal that publishes documentation for the products it includes. Use UpdatePortalPublishStatus to publish it.

        Args:
            portal_content (capo_apiportal.types.portal_content.PortalContent): The portal's display name, description, and theme.
            authorization (capo_apiportal.types.authorization.Authorization): How readers sign in to the portal, and whether fine-grained access control is on.
            included_product_arns (list[str], optional): The ARNs of the products the portal includes, up to 200.
            logo_uri (str, optional): The S3 location of the portal logo, in the form `s3://bucket/key`.
            rum_app_monitor_name (str, optional): The name of the CloudWatch RUM app monitor that collects reader telemetry for the portal.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.create_portal_request.CreatePortalRequest]",
        ) -> AsyncOperationResponse[
            "capo_apiportal.types.create_portal_response.CreatePortalResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.create_portal

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.create_portal.async_create_portal(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("CreatePortal")
        )
        input_: capo_apiportal.types.create_portal_request.CreatePortalRequest = {
            "portal_content": portal_content,
            "endpoint_configuration": endpoint_configuration,
            "authorization": authorization,
        }
        if included_product_arns is not None:
            input_["included_product_arns"] = included_product_arns
        if logo_uri is not None:
            input_["logo_uri"] = logo_uri
        if rum_app_monitor_name is not None:
            input_["rum_app_monitor_name"] = rum_app_monitor_name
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
        portal_id: "capo_apiportal.types.portal_id.PortalId",
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
    ) -> "capo_apiportal.types.get_portal_response.GetPortalResponse":
        """Returns the configuration, publish status, and preview status of a portal.

        Args:
            portal_id (str): The identifier of the portal.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.get_portal_request.GetPortalRequest]",
        ) -> AsyncOperationResponse[
            "capo_apiportal.types.get_portal_response.GetPortalResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.get_portal

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.get_portal.async_get_portal(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetPortal")
        )
        input_: capo_apiportal.types.get_portal_request.GetPortalRequest = {
            "portal_id": portal_id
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
        portal_id: "capo_apiportal.types.portal_id.PortalId",
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
        portal_content: Optional[
            "capo_apiportal.types.portal_content.PortalContent"
        ] = None,
        endpoint_configuration: Optional[
            "capo_apiportal.types.endpoint_configuration_request.EndpointConfigurationRequest"
        ] = None,
        authorization: Optional[
            "capo_apiportal.types.authorization.Authorization"
        ] = None,
        rum_app_monitor_name: Optional[
            "capo_apiportal.types.rum_app_monitor_name.RUMAppMonitorName"
        ] = None,
        included_product_arns: Optional[
            "capo_apiportal.types.included_product_arns.IncludedProductArns"
        ] = None,
        logo_uri: Optional["capo_apiportal.types.logo_uri.LogoUri"] = None,
    ) -> "capo_apiportal.types.update_portal_response.UpdatePortalResponse":
        """Updates a portal. Only the fields supplied in the request are changed.

        Args:
            portal_id (str): The identifier of the portal.
            portal_content (capo_apiportal.types.portal_content.PortalContent, optional): The new display name, description, and theme. Omit it to keep the current values.
            authorization (capo_apiportal.types.authorization.Authorization, optional): The new authorization settings. Omit it to keep the current settings.
            rum_app_monitor_name (str, optional): The new CloudWatch RUM app monitor name. Omit it to keep the current value.
            included_product_arns (list[str], optional): The new list of product ARNs, up to 200. It replaces the current list. Omit it to keep the current list.
            logo_uri (str, optional): The new S3 location of the portal logo, in the form `s3://bucket/key`. An empty string removes the logo. Omit it to keep the current logo.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource, for example because another operation on it is still in progress.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.update_portal_request.UpdatePortalRequest]",
        ) -> AsyncOperationResponse[
            "capo_apiportal.types.update_portal_response.UpdatePortalResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.update_portal

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.update_portal.async_update_portal(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("UpdatePortal")
        )
        input_: capo_apiportal.types.update_portal_request.UpdatePortalRequest = {
            "portal_id": portal_id
        }
        if portal_content is not None:
            input_["portal_content"] = portal_content
        if endpoint_configuration is not None:
            input_["endpoint_configuration"] = endpoint_configuration
        if authorization is not None:
            input_["authorization"] = authorization
        if rum_app_monitor_name is not None:
            input_["rum_app_monitor_name"] = rum_app_monitor_name
        if included_product_arns is not None:
            input_["included_product_arns"] = included_product_arns
        if logo_uri is not None:
            input_["logo_uri"] = logo_uri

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
        portal_id: "capo_apiportal.types.portal_id.PortalId",
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
    ) -> None:
        """Deletes a portal.

        Args:
            portal_id (str): The identifier of the portal.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource, for example because another operation on it is still in progress.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.delete_portal_request.DeletePortalRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_apiportal._operations.api_portal_control_service.delete_portal

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.delete_portal.async_delete_portal(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeletePortal")
        )
        input_: capo_apiportal.types.delete_portal_request.DeletePortalRequest = {
            "portal_id": portal_id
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
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
        max_results: Optional["capo_apiportal.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_apiportal.types.next_token.NextToken"] = None,
    ) -> "capo_apiportal.types.list_portals_response.ListPortalsResponse":
        """Lists the portals in your account.

        Args:
            max_results (int, optional): The maximum number of results to return in one page, from 1 to 100.
            next_token (str, optional): The pagination token returned by a previous call. Omit it to get the first page.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.list_portals_request.ListPortalsRequest]",
        ) -> AsyncOperationResponse[
            "capo_apiportal.types.list_portals_response.ListPortalsResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.list_portals

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.list_portals.async_list_portals(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListPortals")
        )
        input_: capo_apiportal.types.list_portals_request.ListPortalsRequest = {}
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

    async def create_portal_preview(
        self,
        *,
        portal_id: "capo_apiportal.types.portal_id.PortalId",
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
    ) -> None:
        """Starts building a preview of the portal's current content. Use GetPortal to check the preview status and get the preview URL.

        Args:
            portal_id (str): The identifier of the portal.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource, for example because another operation on it is still in progress.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.create_portal_preview_request.CreatePortalPreviewRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_apiportal._operations.api_portal_control_service.create_portal_preview

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.create_portal_preview.async_create_portal_preview(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("CreatePortalPreview")
        )
        input_: capo_apiportal.types.create_portal_preview_request.CreatePortalPreviewRequest = {
            "portal_id": portal_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_portal_publish_status(
        self,
        *,
        portal_id: "capo_apiportal.types.portal_id.PortalId",
        status: "capo_apiportal.types.desired_publish_status.DesiredPublishStatus",
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
        description: Optional[
            "capo_apiportal.types.publish_description.PublishDescription"
        ] = None,
    ) -> None:
        """Publishes or disables a portal. The change runs asynchronously. Use GetPortal to track `publishStatus`.

        Args:
            portal_id (str): The identifier of the portal.
            description (str, optional): A description of this publish request, up to 1024 characters.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource, for example because another operation on it is still in progress.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.update_portal_publish_status_request.UpdatePortalPublishStatusRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_apiportal._operations.api_portal_control_service.update_portal_publish_status

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.update_portal_publish_status.async_update_portal_publish_status(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("UpdatePortalPublishStatus")
        )
        input_: capo_apiportal.types.update_portal_publish_status_request.UpdatePortalPublishStatusRequest = {
            "portal_id": portal_id,
            "status": status,
        }
        if description is not None:
            input_["description"] = description

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output
