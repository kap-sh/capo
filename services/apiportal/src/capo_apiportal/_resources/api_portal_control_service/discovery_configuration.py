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
    import capo_apiportal.types.delete_discovery_configuration_request
    import capo_apiportal.types.discovery_feature_list
    import capo_apiportal.types.get_discovery_configuration_request
    import capo_apiportal.types.get_discovery_configuration_response
    import capo_apiportal.types.non_empty_discovery_source_list
    import capo_apiportal.types.put_discovery_configuration_request
    import capo_apiportal.types.put_discovery_configuration_response
    import capo_apiportal.types.resource_arn_list
    import capo_apiportal.types.tags
    from capo_apiportal._services.api_portal import (
        APIPortalClient,
        APIPortalClientConfig,
    )
    from capo_apiportal._services.async_api_portal import (
        AsyncAPIPortalClient,
        AsyncAPIPortalClientConfig,
    )


class DiscoveryConfiguration:
    def __init__(self, service: APIPortalClient) -> None:
        self._service = service

    def put(
        self,
        *,
        config_overrides: Optional[APIPortalClientConfig] = None,
        discovery_sources: Optional[
            "capo_apiportal.types.non_empty_discovery_source_list.NonEmptyDiscoverySourceList"
        ] = None,
        excluded_resources: Optional[
            "capo_apiportal.types.resource_arn_list.ResourceArnList"
        ] = None,
        features: Optional[
            "capo_apiportal.types.discovery_feature_list.DiscoveryFeatureList"
        ] = None,
        tags: Optional["capo_apiportal.types.tags.Tags"] = None,
    ) -> "capo_apiportal.types.put_discovery_configuration_response.PutDiscoveryConfigurationResponse":
        """Creates or updates the discovery configuration

        Args:
            discovery_sources (list[capo_apiportal.types.discovery_source.DiscoverySource], optional): The sources to discover APIs from. Omitting it removes all sources, which stops discovery for this configuration.
            excluded_resources (list[str], optional): The ARNs of resources to leave out of discovery, up to 50.
            features (list[capo_apiportal.types.discovery_feature.DiscoveryFeature], optional): Optional capabilities to enable. Omitting it disables all of them, as with the other fields.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.internal_server_exception.InternalServerException: The service encountered an internal error. Try the request again.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_apiportal.types.put_discovery_configuration_request.PutDiscoveryConfigurationRequest]",
        ) -> OperationResponse[
            "capo_apiportal.types.put_discovery_configuration_response.PutDiscoveryConfigurationResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.put_discovery_configuration

            output, http_response = (
                capo_apiportal._operations.api_portal_control_service.put_discovery_configuration.put_discovery_configuration(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("PutDiscoveryConfiguration")
        )
        input_: capo_apiportal.types.put_discovery_configuration_request.PutDiscoveryConfigurationRequest = {}
        if discovery_sources is not None:
            input_["discovery_sources"] = discovery_sources
        if excluded_resources is not None:
            input_["excluded_resources"] = excluded_resources
        if features is not None:
            input_["features"] = features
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
        self, *, config_overrides: Optional[APIPortalClientConfig] = None
    ) -> "capo_apiportal.types.get_discovery_configuration_response.GetDiscoveryConfigurationResponse":
        """Retrieves the discovery configuration for the account and region.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.internal_server_exception.InternalServerException: The service encountered an internal error. Try the request again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_apiportal.types.get_discovery_configuration_request.GetDiscoveryConfigurationRequest]",
        ) -> OperationResponse[
            "capo_apiportal.types.get_discovery_configuration_response.GetDiscoveryConfigurationResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.get_discovery_configuration

            output, http_response = (
                capo_apiportal._operations.api_portal_control_service.get_discovery_configuration.get_discovery_configuration(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetDiscoveryConfiguration")
        )
        input_: capo_apiportal.types.get_discovery_configuration_request.GetDiscoveryConfigurationRequest = {}

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def delete(
        self, *, config_overrides: Optional[APIPortalClientConfig] = None
    ) -> None:
        """Deletes the discovery configuration and stops any running discovery.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.internal_server_exception.InternalServerException: The service encountered an internal error. Try the request again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_apiportal.types.delete_discovery_configuration_request.DeleteDiscoveryConfigurationRequest]",
        ) -> OperationResponse[None]:
            import capo_apiportal._operations.api_portal_control_service.delete_discovery_configuration

            output, http_response = (
                capo_apiportal._operations.api_portal_control_service.delete_discovery_configuration.delete_discovery_configuration(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteDiscoveryConfiguration")
        )
        input_: capo_apiportal.types.delete_discovery_configuration_request.DeleteDiscoveryConfigurationRequest = {}

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output


class AsyncDiscoveryConfiguration:
    def __init__(self, service: AsyncAPIPortalClient) -> None:
        self._service = service

    async def put(
        self,
        *,
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
        discovery_sources: Optional[
            "capo_apiportal.types.non_empty_discovery_source_list.NonEmptyDiscoverySourceList"
        ] = None,
        excluded_resources: Optional[
            "capo_apiportal.types.resource_arn_list.ResourceArnList"
        ] = None,
        features: Optional[
            "capo_apiportal.types.discovery_feature_list.DiscoveryFeatureList"
        ] = None,
        tags: Optional["capo_apiportal.types.tags.Tags"] = None,
    ) -> "capo_apiportal.types.put_discovery_configuration_response.PutDiscoveryConfigurationResponse":
        """Creates or updates the discovery configuration

        Args:
            discovery_sources (list[capo_apiportal.types.discovery_source.DiscoverySource], optional): The sources to discover APIs from. Omitting it removes all sources, which stops discovery for this configuration.
            excluded_resources (list[str], optional): The ARNs of resources to leave out of discovery, up to 50.
            features (list[capo_apiportal.types.discovery_feature.DiscoveryFeature], optional): Optional capabilities to enable. Omitting it disables all of them, as with the other fields.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.internal_server_exception.InternalServerException: The service encountered an internal error. Try the request again.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.put_discovery_configuration_request.PutDiscoveryConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_apiportal.types.put_discovery_configuration_response.PutDiscoveryConfigurationResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.put_discovery_configuration

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.put_discovery_configuration.async_put_discovery_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("PutDiscoveryConfiguration")
        )
        input_: capo_apiportal.types.put_discovery_configuration_request.PutDiscoveryConfigurationRequest = {}
        if discovery_sources is not None:
            input_["discovery_sources"] = discovery_sources
        if excluded_resources is not None:
            input_["excluded_resources"] = excluded_resources
        if features is not None:
            input_["features"] = features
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
        self, *, config_overrides: Optional[AsyncAPIPortalClientConfig] = None
    ) -> "capo_apiportal.types.get_discovery_configuration_response.GetDiscoveryConfigurationResponse":
        """Retrieves the discovery configuration for the account and region.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.internal_server_exception.InternalServerException: The service encountered an internal error. Try the request again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.get_discovery_configuration_request.GetDiscoveryConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_apiportal.types.get_discovery_configuration_response.GetDiscoveryConfigurationResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.get_discovery_configuration

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.get_discovery_configuration.async_get_discovery_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetDiscoveryConfiguration")
        )
        input_: capo_apiportal.types.get_discovery_configuration_request.GetDiscoveryConfigurationRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete(
        self, *, config_overrides: Optional[AsyncAPIPortalClientConfig] = None
    ) -> None:
        """Deletes the discovery configuration and stops any running discovery.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.internal_server_exception.InternalServerException: The service encountered an internal error. Try the request again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.delete_discovery_configuration_request.DeleteDiscoveryConfigurationRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_apiportal._operations.api_portal_control_service.delete_discovery_configuration

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.delete_discovery_configuration.async_delete_discovery_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteDiscoveryConfiguration")
        )
        input_: capo_apiportal.types.delete_discovery_configuration_request.DeleteDiscoveryConfigurationRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output
