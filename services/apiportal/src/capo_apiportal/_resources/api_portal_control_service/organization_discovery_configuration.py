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
    import capo_apiportal.types.delete_organization_discovery_configuration_request
    import capo_apiportal.types.discovery_exclusion_filters
    import capo_apiportal.types.discovery_feature_list
    import capo_apiportal.types.get_organization_discovery_configuration_request
    import capo_apiportal.types.get_organization_discovery_configuration_response
    import capo_apiportal.types.non_empty_discovery_source_list
    import capo_apiportal.types.organization_discovery_filters
    import capo_apiportal.types.put_organization_discovery_configuration_request
    import capo_apiportal.types.put_organization_discovery_configuration_response
    import capo_apiportal.types.tags
    from capo_apiportal._services.api_portal import (
        APIPortalClient,
        APIPortalClientConfig,
    )
    from capo_apiportal._services.async_api_portal import (
        AsyncAPIPortalClient,
        AsyncAPIPortalClientConfig,
    )


class OrganizationDiscoveryConfiguration:
    def __init__(self, service: APIPortalClient) -> None:
        self._service = service

    def put(
        self,
        *,
        config_overrides: Optional[APIPortalClientConfig] = None,
        discovery_sources: Optional[
            "capo_apiportal.types.non_empty_discovery_source_list.NonEmptyDiscoverySourceList"
        ] = None,
        exclusion_filters: Optional[
            "capo_apiportal.types.discovery_exclusion_filters.DiscoveryExclusionFilters"
        ] = None,
        discovery_filters: Optional[
            "capo_apiportal.types.organization_discovery_filters.OrganizationDiscoveryFilters"
        ] = None,
        features: Optional[
            "capo_apiportal.types.discovery_feature_list.DiscoveryFeatureList"
        ] = None,
        tags: Optional["capo_apiportal.types.tags.Tags"] = None,
    ) -> "capo_apiportal.types.put_organization_discovery_configuration_response.PutOrganizationDiscoveryConfigurationResponse":
        """Creates or updates the organization-wide discovery configuration. This is a singleton per organization. Only the organization management account and registered delegated administrators may call this operation.

        Args:
            discovery_sources (list[capo_apiportal.types.discovery_source.DiscoverySource], optional): The sources to discover APIs from. Omitting it removes all sources, which stops discovery for this configuration.
            exclusion_filters (capo_apiportal.types.discovery_exclusion_filters.DiscoveryExclusionFilters, optional): Exclusion filters for organization-scoped discovery. @deprecated. Remove this once client (Console) moves to discoveryFilters
            discovery_filters (capo_apiportal.types.organization_discovery_filters.OrganizationDiscoveryFilters, optional): The accounts or organizational units to include in or exclude from discovery.
            features (list[capo_apiportal.types.discovery_feature.DiscoveryFeature], optional): Optional capabilities to enable. Omitting it disables all of them, as with the other fields.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource, for example because another operation on it is still in progress.
            capo_apiportal.errors.internal_server_exception.InternalServerException: The service encountered an internal error. Try the request again.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_apiportal.types.put_organization_discovery_configuration_request.PutOrganizationDiscoveryConfigurationRequest]",
        ) -> OperationResponse[
            "capo_apiportal.types.put_organization_discovery_configuration_response.PutOrganizationDiscoveryConfigurationResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.put_organization_discovery_configuration

            output, http_response = (
                capo_apiportal._operations.api_portal_control_service.put_organization_discovery_configuration.put_organization_discovery_configuration(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("PutOrganizationDiscoveryConfiguration")
        )
        input_: capo_apiportal.types.put_organization_discovery_configuration_request.PutOrganizationDiscoveryConfigurationRequest = {}
        if discovery_sources is not None:
            input_["discovery_sources"] = discovery_sources
        if exclusion_filters is not None:
            input_["exclusion_filters"] = exclusion_filters
        if discovery_filters is not None:
            input_["discovery_filters"] = discovery_filters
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
    ) -> "capo_apiportal.types.get_organization_discovery_configuration_response.GetOrganizationDiscoveryConfigurationResponse":
        """Retrieves the organization-wide discovery configuration. Only the organization management account and registered delegated administrators may call this operation.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.internal_server_exception.InternalServerException: The service encountered an internal error. Try the request again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_apiportal.types.get_organization_discovery_configuration_request.GetOrganizationDiscoveryConfigurationRequest]",
        ) -> OperationResponse[
            "capo_apiportal.types.get_organization_discovery_configuration_response.GetOrganizationDiscoveryConfigurationResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.get_organization_discovery_configuration

            output, http_response = (
                capo_apiportal._operations.api_portal_control_service.get_organization_discovery_configuration.get_organization_discovery_configuration(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetOrganizationDiscoveryConfiguration")
        )
        input_: capo_apiportal.types.get_organization_discovery_configuration_request.GetOrganizationDiscoveryConfigurationRequest = {}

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
        """Deletes the organization-wide discovery configuration and stops any running discovery across the organization. Only the organization management account may call this operation.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.internal_server_exception.InternalServerException: The service encountered an internal error. Try the request again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_apiportal.types.delete_organization_discovery_configuration_request.DeleteOrganizationDiscoveryConfigurationRequest]",
        ) -> OperationResponse[None]:
            import capo_apiportal._operations.api_portal_control_service.delete_organization_discovery_configuration

            output, http_response = (
                capo_apiportal._operations.api_portal_control_service.delete_organization_discovery_configuration.delete_organization_discovery_configuration(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("DeleteOrganizationDiscoveryConfiguration"),
        )
        input_: capo_apiportal.types.delete_organization_discovery_configuration_request.DeleteOrganizationDiscoveryConfigurationRequest = {}

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output


class AsyncOrganizationDiscoveryConfiguration:
    def __init__(self, service: AsyncAPIPortalClient) -> None:
        self._service = service

    async def put(
        self,
        *,
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
        discovery_sources: Optional[
            "capo_apiportal.types.non_empty_discovery_source_list.NonEmptyDiscoverySourceList"
        ] = None,
        exclusion_filters: Optional[
            "capo_apiportal.types.discovery_exclusion_filters.DiscoveryExclusionFilters"
        ] = None,
        discovery_filters: Optional[
            "capo_apiportal.types.organization_discovery_filters.OrganizationDiscoveryFilters"
        ] = None,
        features: Optional[
            "capo_apiportal.types.discovery_feature_list.DiscoveryFeatureList"
        ] = None,
        tags: Optional["capo_apiportal.types.tags.Tags"] = None,
    ) -> "capo_apiportal.types.put_organization_discovery_configuration_response.PutOrganizationDiscoveryConfigurationResponse":
        """Creates or updates the organization-wide discovery configuration. This is a singleton per organization. Only the organization management account and registered delegated administrators may call this operation.

        Args:
            discovery_sources (list[capo_apiportal.types.discovery_source.DiscoverySource], optional): The sources to discover APIs from. Omitting it removes all sources, which stops discovery for this configuration.
            exclusion_filters (capo_apiportal.types.discovery_exclusion_filters.DiscoveryExclusionFilters, optional): Exclusion filters for organization-scoped discovery. @deprecated. Remove this once client (Console) moves to discoveryFilters
            discovery_filters (capo_apiportal.types.organization_discovery_filters.OrganizationDiscoveryFilters, optional): The accounts or organizational units to include in or exclude from discovery.
            features (list[capo_apiportal.types.discovery_feature.DiscoveryFeature], optional): Optional capabilities to enable. Omitting it disables all of them, as with the other fields.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource, for example because another operation on it is still in progress.
            capo_apiportal.errors.internal_server_exception.InternalServerException: The service encountered an internal error. Try the request again.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.put_organization_discovery_configuration_request.PutOrganizationDiscoveryConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_apiportal.types.put_organization_discovery_configuration_response.PutOrganizationDiscoveryConfigurationResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.put_organization_discovery_configuration

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.put_organization_discovery_configuration.async_put_organization_discovery_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("PutOrganizationDiscoveryConfiguration")
        )
        input_: capo_apiportal.types.put_organization_discovery_configuration_request.PutOrganizationDiscoveryConfigurationRequest = {}
        if discovery_sources is not None:
            input_["discovery_sources"] = discovery_sources
        if exclusion_filters is not None:
            input_["exclusion_filters"] = exclusion_filters
        if discovery_filters is not None:
            input_["discovery_filters"] = discovery_filters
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
    ) -> "capo_apiportal.types.get_organization_discovery_configuration_response.GetOrganizationDiscoveryConfigurationResponse":
        """Retrieves the organization-wide discovery configuration. Only the organization management account and registered delegated administrators may call this operation.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.internal_server_exception.InternalServerException: The service encountered an internal error. Try the request again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.get_organization_discovery_configuration_request.GetOrganizationDiscoveryConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_apiportal.types.get_organization_discovery_configuration_response.GetOrganizationDiscoveryConfigurationResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.get_organization_discovery_configuration

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.get_organization_discovery_configuration.async_get_organization_discovery_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetOrganizationDiscoveryConfiguration")
        )
        input_: capo_apiportal.types.get_organization_discovery_configuration_request.GetOrganizationDiscoveryConfigurationRequest = {}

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
        """Deletes the organization-wide discovery configuration and stops any running discovery across the organization. Only the organization management account may call this operation.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.internal_server_exception.InternalServerException: The service encountered an internal error. Try the request again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.delete_organization_discovery_configuration_request.DeleteOrganizationDiscoveryConfigurationRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_apiportal._operations.api_portal_control_service.delete_organization_discovery_configuration

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.delete_organization_discovery_configuration.async_delete_organization_discovery_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("DeleteOrganizationDiscoveryConfiguration"),
        )
        input_: capo_apiportal.types.delete_organization_discovery_configuration_request.DeleteOrganizationDiscoveryConfigurationRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output
