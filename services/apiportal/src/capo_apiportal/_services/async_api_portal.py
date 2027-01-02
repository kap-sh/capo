"""Generated from Smithy shape ``com.amazonaws.apiportal#APIPortalControlService``."""

import datetime
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_apiportal._auth._signers
import capo_apiportal._auth._sigv4
from capo_apiportal._auth._identity import Credentials
from capo_apiportal._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_apiportal._auth._zapros_handler import AuthMiddleware
from capo_apiportal._pagination import resolve_path as _resolve_path
from capo_apiportal._resources.api_portal_control_service.discovery_configuration import (
    AsyncDiscoveryConfiguration,
)
from capo_apiportal._resources.api_portal_control_service.managed_api import (
    AsyncManagedApi,
)
from capo_apiportal._resources.api_portal_control_service.organization_discovery_configuration import (
    AsyncOrganizationDiscoveryConfiguration,
)
from capo_apiportal._resources.api_portal_control_service.portal import AsyncPortal
from capo_apiportal._resources.api_portal_control_service.product import AsyncProduct
from capo_apiportal._services._aws_config import aaws_config
from capo_apiportal._services._pipeline import (
    AsyncInterceptor,
    AsyncOperationOptions,
    AsyncOperationRequest,
    AsyncOperationResponse,
    OperationLogging,
    RateLimiter,
    RetryQuota,
    aexecute_pipeline,
    alog_operation,
    arate_limit,
    aretry,
)

if TYPE_CHECKING:
    import capo_apiportal.types.account_id
    import capo_apiportal.types.api_inventory_filters
    import capo_apiportal.types.api_inventory_item
    import capo_apiportal.types.api_page_display_content
    import capo_apiportal.types.api_selection_configuration
    import capo_apiportal.types.api_signature
    import capo_apiportal.types.associate_managed_apis_request
    import capo_apiportal.types.associate_managed_apis_response
    import capo_apiportal.types.authorization
    import capo_apiportal.types.create_managed_api_request
    import capo_apiportal.types.create_managed_api_response
    import capo_apiportal.types.create_portal_preview_request
    import capo_apiportal.types.create_portal_request
    import capo_apiportal.types.create_portal_response
    import capo_apiportal.types.create_product_api_page_request
    import capo_apiportal.types.create_product_api_page_response
    import capo_apiportal.types.create_product_page_request
    import capo_apiportal.types.create_product_page_response
    import capo_apiportal.types.create_product_request
    import capo_apiportal.types.create_product_response
    import capo_apiportal.types.delete_discovery_configuration_request
    import capo_apiportal.types.delete_managed_api_request
    import capo_apiportal.types.delete_managed_api_response
    import capo_apiportal.types.delete_organization_discovery_configuration_request
    import capo_apiportal.types.delete_portal_request
    import capo_apiportal.types.delete_product_api_page_request
    import capo_apiportal.types.delete_product_page_request
    import capo_apiportal.types.delete_product_request
    import capo_apiportal.types.delete_product_sharing_policy_request
    import capo_apiportal.types.desired_publish_status
    import capo_apiportal.types.disassociate_managed_apis_request
    import capo_apiportal.types.disassociate_managed_apis_response
    import capo_apiportal.types.discovery_exclusion_filters
    import capo_apiportal.types.discovery_feature_list
    import capo_apiportal.types.discovery_source
    import capo_apiportal.types.discovery_status
    import capo_apiportal.types.display_content
    import capo_apiportal.types.display_order
    import capo_apiportal.types.endpoint_configuration_request
    import capo_apiportal.types.get_api_inventory_item_request
    import capo_apiportal.types.get_api_inventory_item_response
    import capo_apiportal.types.get_discovery_configuration_request
    import capo_apiportal.types.get_discovery_configuration_response
    import capo_apiportal.types.get_managed_api_request
    import capo_apiportal.types.get_managed_api_response
    import capo_apiportal.types.get_organization_discovery_configuration_request
    import capo_apiportal.types.get_organization_discovery_configuration_response
    import capo_apiportal.types.get_portal_request
    import capo_apiportal.types.get_portal_response
    import capo_apiportal.types.get_product_api_page_request
    import capo_apiportal.types.get_product_api_page_response
    import capo_apiportal.types.get_product_page_request
    import capo_apiportal.types.get_product_page_response
    import capo_apiportal.types.get_product_request
    import capo_apiportal.types.get_product_response
    import capo_apiportal.types.get_product_sharing_policy_request
    import capo_apiportal.types.get_product_sharing_policy_response
    import capo_apiportal.types.host
    import capo_apiportal.types.http_method
    import capo_apiportal.types.included_product_arns
    import capo_apiportal.types.list_api_inventory_items_request
    import capo_apiportal.types.list_api_inventory_items_response
    import capo_apiportal.types.list_discovery_statuses_request
    import capo_apiportal.types.list_discovery_statuses_response
    import capo_apiportal.types.list_managed_api_events_request
    import capo_apiportal.types.list_managed_api_events_response
    import capo_apiportal.types.list_managed_apis_request
    import capo_apiportal.types.list_managed_apis_response
    import capo_apiportal.types.list_portals_request
    import capo_apiportal.types.list_portals_response
    import capo_apiportal.types.list_product_api_pages_request
    import capo_apiportal.types.list_product_api_pages_response
    import capo_apiportal.types.list_product_pages_request
    import capo_apiportal.types.list_product_pages_response
    import capo_apiportal.types.list_products_request
    import capo_apiportal.types.list_products_response
    import capo_apiportal.types.list_tags_for_resource_request
    import capo_apiportal.types.list_tags_for_resource_response
    import capo_apiportal.types.logo_uri
    import capo_apiportal.types.managed_api_event_max_results
    import capo_apiportal.types.managed_api_event_summary
    import capo_apiportal.types.managed_api_id
    import capo_apiportal.types.managed_api_id_list
    import capo_apiportal.types.managed_api_summary
    import capo_apiportal.types.max_results
    import capo_apiportal.types.next_token
    import capo_apiportal.types.non_empty_discovery_source_list
    import capo_apiportal.types.organization_discovery_filters
    import capo_apiportal.types.path
    import capo_apiportal.types.policy_document
    import capo_apiportal.types.portal_content
    import capo_apiportal.types.portal_id
    import capo_apiportal.types.portal_summary
    import capo_apiportal.types.product_api_page_id
    import capo_apiportal.types.product_api_page_summary_no_body
    import capo_apiportal.types.product_description
    import capo_apiportal.types.product_id
    import capo_apiportal.types.product_name
    import capo_apiportal.types.product_page_id
    import capo_apiportal.types.product_page_summary_no_body
    import capo_apiportal.types.product_summary
    import capo_apiportal.types.publish_description
    import capo_apiportal.types.put_discovery_configuration_request
    import capo_apiportal.types.put_discovery_configuration_response
    import capo_apiportal.types.put_organization_discovery_configuration_request
    import capo_apiportal.types.put_organization_discovery_configuration_response
    import capo_apiportal.types.put_product_sharing_policy_request
    import capo_apiportal.types.resource_arn
    import capo_apiportal.types.resource_arn_list
    import capo_apiportal.types.resource_owner
    import capo_apiportal.types.rum_app_monitor_name
    import capo_apiportal.types.start_discovery_request
    import capo_apiportal.types.stop_discovery_request
    import capo_apiportal.types.string_with_length_between1_and1600
    import capo_apiportal.types.tag_keys
    import capo_apiportal.types.tag_resource_request
    import capo_apiportal.types.tag_resource_response
    import capo_apiportal.types.tags
    import capo_apiportal.types.try_it_state
    import capo_apiportal.types.untag_resource_request
    import capo_apiportal.types.untag_resource_response
    import capo_apiportal.types.update_portal_publish_status_request
    import capo_apiportal.types.update_portal_request
    import capo_apiportal.types.update_portal_response
    import capo_apiportal.types.update_product_api_page_request
    import capo_apiportal.types.update_product_api_page_response
    import capo_apiportal.types.update_product_page_request
    import capo_apiportal.types.update_product_page_response
    import capo_apiportal.types.update_product_request
    import capo_apiportal.types.update_product_response


class AsyncAPIPortalClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    region: str | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncAPIPortalClient:
    """A client for the ``APIPortal`` service.

    Args:
        http_handler: HTTP handler for sending requests. If not provided, creates a default handler.
        operation_interceptors: Interceptors that wrap every operation call. If not provided, defaults to an empty list.
        retry_max_attempts: Maximum number of times to retry a failed operation. Defaults to 3.
        retry_mode: ``"standard"`` (the default) or ``"adaptive"``, which also slows the whole client down when the service throttles it.
        region: The value of the ``AWS::Region`` endpoint parameter.
        use_dual_stack: The value of the ``AWS::UseDualStack`` endpoint parameter.
        use_fips: The value of the ``AWS::UseFIPS`` endpoint parameter.
        endpoint: The value of the ``SDK::Endpoint`` endpoint parameter.
        credentials: AWS credentials for request signing.
        credentials_provider: Provider that resolves AWS credentials. Takes precedence over ``credentials``.
        anonymous: Send requests unsigned, without resolving credentials, even for operations that require authentication.
    """

    def __init__(
        self,
        http_handler: AsyncBaseHandler | None = None,
        operation_interceptors: Iterable[AsyncInterceptor[Any, Any]] | None = None,
        retry_max_attempts: int | None = None,
        retry_mode: Literal["standard", "adaptive"] | None = None,
        region: str | None = None,
        use_dual_stack: bool | None = None,
        use_fips: bool | None = None,
        endpoint: str | None = None,
        credentials: Credentials | None = None,
        credentials_provider: CredentialsProvider | None = None,
        anonymous: bool | None = None,
    ):
        client = AsyncClient(http_handler)
        # The handler the user gave us, or the default one for this environment.
        # The SDK middlewares wrap it below, and the credential resolvers borrow
        # it for their one-off calls.
        raw_handler = client.handler
        self._client = client.wrap_with_middleware(lambda next: AuthMiddleware(next))
        # One retry quota for all of this client's operations.
        self._retry_quota = RetryQuota()
        # One send-rate limiter too, used when retry_mode is adaptive.
        self._rate_limiter = RateLimiter()
        if credentials is not None and credentials_provider is not None:
            warnings.warn(
                "Both credentials and credentials_provider given; provider takes precedence"
            )
        resolved_credentials_provider: IdentityProvider[Credentials] | None = (
            credentials_provider
        )
        if resolved_credentials_provider is None and credentials is not None:
            resolved_credentials_provider = StaticAwsCredentialsProvider(credentials)
        if resolved_credentials_provider is None and credentials is None:
            resolved_credentials_provider = default_aws_credentials_chain(
                AsyncClient(raw_handler), region=region
            )
        self._config = AsyncAPIPortalClientConfig(
            {
                "operation_interceptors": operation_interceptors or [],
                "retry_max_attempts": retry_max_attempts,
                "retry_mode": retry_mode,
                "region": region,
                "use_dual_stack": use_dual_stack,
                "use_fips": use_fips,
                "endpoint": endpoint,
                "credentials_provider": resolved_credentials_provider,
                "anonymous": anonymous,
            }
        )

        # resources
        self.discovery_configuration = AsyncDiscoveryConfiguration(self)
        self.managed_api = AsyncManagedApi(self)
        self.organization_discovery_configuration = (
            AsyncOrganizationDiscoveryConfiguration(self)
        )
        self.portal = AsyncPortal(self)
        self.product = AsyncProduct(self)

    def _operation_options(
        self,
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncAPIPortalClientConfig = config_overrides or {}
        interceptors_: list[AsyncInterceptor[Any, Any]] = [
            *overrides.get(
                "operation_interceptors", self._config.get("operation_interceptors", [])
            ),
            aaws_config(),
        ]
        if operation_logging is not None:
            interceptors_.append(alog_operation(operation_logging))
        interceptors_.append(aretry())
        interceptors_.append(arate_limit())
        options_: AsyncOperationOptions = AsyncOperationOptions(
            client=self._client,
            retry_quota=self._retry_quota,
            rate_limiter=self._rate_limiter,
            retry_max_attempts=overrides.get(
                "retry_max_attempts", self._config.get("retry_max_attempts")
            ),
            retry_mode=overrides.get("retry_mode", self._config.get("retry_mode")),
            region=overrides.get("region", self._config.get("region")),
            use_dual_stack=overrides.get(
                "use_dual_stack", self._config.get("use_dual_stack")
            ),
            use_fips=overrides.get("use_fips", self._config.get("use_fips")),
            endpoint=overrides.get("endpoint", self._config.get("endpoint")),
            credentials_provider=overrides.get(
                "credentials_provider", self._config.get("credentials_provider")
            ),
            anonymous=overrides.get("anonymous", self._config.get("anonymous")),
        )
        return interceptors_, options_

    async def get_api_inventory_item(
        self,
        *,
        method: "capo_apiportal.types.http_method.HttpMethod",
        host: "capo_apiportal.types.host.Host",
        port: int,
        path: "capo_apiportal.types.path.Path",
        resource_arn: "capo_apiportal.types.resource_arn.ResourceArn",
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
    ) -> "capo_apiportal.types.get_api_inventory_item_response.GetApiInventoryItemResponse":
        """Gets full details of a single API inventory item.

        Args:
            method (capo_apiportal.types.http_method.HttpMethod): The HTTP method of the API.
            port (int): The port the API listens on, from 0 to 65535.
            path (str): The request path of the API.
            resource_arn (str): The ARN of the resource that serves the API, such as an API Gateway stage or a load balancer.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.internal_server_exception.InternalServerException: The service encountered an internal error. Try the request again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.get_api_inventory_item_request.GetApiInventoryItemRequest]",
        ) -> AsyncOperationResponse[
            "capo_apiportal.types.get_api_inventory_item_response.GetApiInventoryItemResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.get_api_inventory_item

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.get_api_inventory_item.async_get_api_inventory_item(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetApiInventoryItem")
        )
        input_: capo_apiportal.types.get_api_inventory_item_request.GetApiInventoryItemRequest = {
            "method": method,
            "host": host,
            "port": port,
            "path": path,
            "resource_arn": resource_arn,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_api_inventory_items(
        self,
        *,
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
        filters: Optional[
            "capo_apiportal.types.api_inventory_filters.ApiInventoryFilters"
        ] = None,
        max_results: Optional["capo_apiportal.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_apiportal.types.next_token.NextToken"] = None,
    ) -> "capo_apiportal.types.list_api_inventory_items_response.ListApiInventoryItemsResponse":
        """Lists discovered API inventory items with filtering and pagination.

        Args:
            filters (capo_apiportal.types.api_inventory_filters.ApiInventoryFilters, optional): Filters that limit the results. Omit it to list every discovered API.
            max_results (int, optional): The maximum number of results to return in one page, from 1 to 100.
            next_token (str, optional): The pagination token returned by a previous call. Omit it to get the first page.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.internal_server_exception.InternalServerException: The service encountered an internal error. Try the request again.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.list_api_inventory_items_request.ListApiInventoryItemsRequest]",
        ) -> AsyncOperationResponse[
            "capo_apiportal.types.list_api_inventory_items_response.ListApiInventoryItemsResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.list_api_inventory_items

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.list_api_inventory_items.async_list_api_inventory_items(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListApiInventoryItems")
        )
        input_: capo_apiportal.types.list_api_inventory_items_request.ListApiInventoryItemsRequest = {}
        if filters is not None:
            input_["filters"] = filters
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

    async def iter_list_api_inventory_items(
        self,
        *,
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
        filters: Optional[
            "capo_apiportal.types.api_inventory_filters.ApiInventoryFilters"
        ] = None,
        max_results: Optional["capo_apiportal.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_apiportal.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_apiportal.types.api_inventory_item.ApiInventoryItem]":
        _token = next_token
        while True:
            _response = await self.list_api_inventory_items(
                config_overrides=config_overrides,
                filters=filters,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_discovery_statuses(
        self,
        *,
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
        discovery_source: Optional[
            "capo_apiportal.types.discovery_source.DiscoverySource"
        ] = None,
        max_results: Optional["capo_apiportal.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_apiportal.types.next_token.NextToken"] = None,
    ) -> "capo_apiportal.types.list_discovery_statuses_response.ListDiscoveryStatusesResponse":
        """Lists discovery statuses for services.

        Args:
            max_results (int, optional): The maximum number of results to return in one page, from 1 to 100.
            next_token (str, optional): The pagination token returned by a previous call. Omit it to get the first page.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.internal_server_exception.InternalServerException: The service encountered an internal error. Try the request again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.list_discovery_statuses_request.ListDiscoveryStatusesRequest]",
        ) -> AsyncOperationResponse[
            "capo_apiportal.types.list_discovery_statuses_response.ListDiscoveryStatusesResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.list_discovery_statuses

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.list_discovery_statuses.async_list_discovery_statuses(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListDiscoveryStatuses")
        )
        input_: capo_apiportal.types.list_discovery_statuses_request.ListDiscoveryStatusesRequest = {}
        if discovery_source is not None:
            input_["discovery_source"] = discovery_source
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

    async def iter_list_discovery_statuses(
        self,
        *,
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
        discovery_source: Optional[
            "capo_apiportal.types.discovery_source.DiscoverySource"
        ] = None,
        max_results: Optional["capo_apiportal.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_apiportal.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_apiportal.types.discovery_status.DiscoveryStatus]":
        _token = next_token
        while True:
            _response = await self.list_discovery_statuses(
                config_overrides=config_overrides,
                discovery_source=discovery_source,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_tags_for_resource(
        self,
        *,
        resource_arn: "capo_apiportal.types.resource_arn.ResourceArn",
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
    ) -> "capo_apiportal.types.list_tags_for_resource_response.ListTagsForResourceResponse":
        """Lists the tags for an API Portal resource. One of the three basic tagging operations generated for Tagris integration (ListTagsForResource / TagResource / UntagResource).

        Args:
            resource_arn (str): The ARN of the resource.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_apiportal.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_apiportal.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
            "resource_arn": resource_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_discovery(
        self,
        *,
        id: "capo_apiportal.types.string_with_length_between1_and1600.StringWithLengthBetween1And1600",
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
    ) -> None:
        """Starts the API discovery process.

        Args:
            id (str): Identifier of the discovery configuration to start. Required. Today this is the configuration ARN, which carries the owner account id so a delegated admin or org admin can start an org-scoped configuration that lives in a different account.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource, for example because another operation on it is still in progress.
            capo_apiportal.errors.internal_server_exception.InternalServerException: The service encountered an internal error. Try the request again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.start_discovery_request.StartDiscoveryRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_apiportal._operations.api_portal_control_service.start_discovery

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.start_discovery.async_start_discovery(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartDiscovery")
        )
        input_: capo_apiportal.types.start_discovery_request.StartDiscoveryRequest = {
            "id": id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def stop_discovery(
        self,
        *,
        id: "capo_apiportal.types.string_with_length_between1_and1600.StringWithLengthBetween1And1600",
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
    ) -> None:
        """Stops the running API discovery process.

        Args:
            id (str): Identifier of the discovery configuration to stop. Required. Today this is the configuration ARN, which carries the owner account id so a delegated admin or org admin can stop an org-scoped configuration that lives in a different account.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource, for example because another operation on it is still in progress.
            capo_apiportal.errors.internal_server_exception.InternalServerException: The service encountered an internal error. Try the request again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.stop_discovery_request.StopDiscoveryRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_apiportal._operations.api_portal_control_service.stop_discovery

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.stop_discovery.async_stop_discovery(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StopDiscovery")
        )
        input_: capo_apiportal.types.stop_discovery_request.StopDiscoveryRequest = {
            "id": id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def tag_resource(
        self,
        *,
        resource_arn: "capo_apiportal.types.resource_arn.ResourceArn",
        tags: "capo_apiportal.types.tags.Tags",
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
    ) -> "capo_apiportal.types.tag_resource_response.TagResourceResponse":
        """Adds or updates tags on an API Portal resource. One of the three basic tagging operations generated for Tagris integration (ListTagsForResource / TagResource / UntagResource).

        Args:
            resource_arn (str): The ARN of the resource.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.tag_resource_request.TagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_apiportal.types.tag_resource_response.TagResourceResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.tag_resource

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_apiportal.types.tag_resource_request.TagResourceRequest = {
            "resource_arn": resource_arn,
            "tags": tags,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def untag_resource(
        self,
        *,
        resource_arn: "capo_apiportal.types.resource_arn.ResourceArn",
        tag_keys: "capo_apiportal.types.tag_keys.TagKeys",
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
    ) -> "capo_apiportal.types.untag_resource_response.UntagResourceResponse":
        """Removes tags from an API Portal resource. One of the three basic tagging operations generated for Tagris integration (ListTagsForResource / TagResource / UntagResource). tagKeys is a query string parameter: for tag-based access control (TBAC/ABAC) to work correctly, API Gateway requires the keys to be removed to be passed as a query string parameter.

        Args:
            resource_arn (str): The ARN of the resource.
            tag_keys (list[str]): The keys of the tags to remove, up to 50.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.untag_resource_request.UntagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_apiportal.types.untag_resource_response.UntagResourceResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.untag_resource

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_apiportal.types.untag_resource_request.UntagResourceRequest = {
            "resource_arn": resource_arn,
            "tag_keys": tag_keys,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_discovery_configuration(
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

        interceptors_, options_ = self._operation_options(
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

    async def get_discovery_configuration(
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

        interceptors_, options_ = self._operation_options(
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

    async def delete_discovery_configuration(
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

        interceptors_, options_ = self._operation_options(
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

    async def create_managed_api(
        self,
        *,
        api_signature: "capo_apiportal.types.api_signature.ApiSignature",
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
        tags: Optional["capo_apiportal.types.tags.Tags"] = None,
    ) -> "capo_apiportal.types.create_managed_api_response.CreateManagedApiResponse":
        """Promote a discovered API in the API inventory into the managed API list.

        Args:
            api_signature (capo_apiportal.types.api_signature.ApiSignature): The resource, method, host, port, and path that identify the API.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource, for example because another operation on it is still in progress.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.create_managed_api_request.CreateManagedApiRequest]",
        ) -> AsyncOperationResponse[
            "capo_apiportal.types.create_managed_api_response.CreateManagedApiResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.create_managed_api

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.create_managed_api.async_create_managed_api(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateManagedApi")
        )
        input_: capo_apiportal.types.create_managed_api_request.CreateManagedApiRequest = {
            "api_signature": api_signature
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

    async def get_managed_api(
        self,
        *,
        managed_api_id: "capo_apiportal.types.managed_api_id.ManagedApiId",
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
    ) -> "capo_apiportal.types.get_managed_api_response.GetManagedApiResponse":
        """Returns a Managed API, including its security posture findings.

        Args:
            managed_api_id (str): The identifier of the Managed API.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.get_managed_api_request.GetManagedApiRequest]",
        ) -> AsyncOperationResponse[
            "capo_apiportal.types.get_managed_api_response.GetManagedApiResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.get_managed_api

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.get_managed_api.async_get_managed_api(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetManagedApi")
        )
        input_: capo_apiportal.types.get_managed_api_request.GetManagedApiRequest = {
            "managed_api_id": managed_api_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_managed_api(
        self,
        *,
        managed_api_id: "capo_apiportal.types.managed_api_id.ManagedApiId",
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
    ) -> "capo_apiportal.types.delete_managed_api_response.DeleteManagedApiResponse":
        """Deletes a Managed API.

        Args:
            managed_api_id (str): The identifier of the Managed API.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource, for example because another operation on it is still in progress.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.delete_managed_api_request.DeleteManagedApiRequest]",
        ) -> AsyncOperationResponse[
            "capo_apiportal.types.delete_managed_api_response.DeleteManagedApiResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.delete_managed_api

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.delete_managed_api.async_delete_managed_api(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteManagedApi")
        )
        input_: capo_apiportal.types.delete_managed_api_request.DeleteManagedApiRequest = {
            "managed_api_id": managed_api_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_managed_apis(
        self,
        *,
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
        max_results: Optional["capo_apiportal.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_apiportal.types.next_token.NextToken"] = None,
        product_id: Optional["capo_apiportal.types.product_id.ProductId"] = None,
    ) -> "capo_apiportal.types.list_managed_apis_response.ListManagedApisResponse":
        """Lists the Managed APIs in your account.

        Args:
            max_results (int, optional): The maximum number of results to return in one page, from 1 to 100.
            next_token (str, optional): The pagination token returned by a previous call. Omit it to get the first page.
            product_id (str, optional): Optional filter: when supplied, only Managed APIs associated with this product are returned.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.list_managed_apis_request.ListManagedApisRequest]",
        ) -> AsyncOperationResponse[
            "capo_apiportal.types.list_managed_apis_response.ListManagedApisResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.list_managed_apis

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.list_managed_apis.async_list_managed_apis(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListManagedApis")
        )
        input_: capo_apiportal.types.list_managed_apis_request.ListManagedApisRequest = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if product_id is not None:
            input_["product_id"] = product_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_managed_apis(
        self,
        *,
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
        max_results: Optional["capo_apiportal.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_apiportal.types.next_token.NextToken"] = None,
        product_id: Optional["capo_apiportal.types.product_id.ProductId"] = None,
    ) -> "AsyncIterator[capo_apiportal.types.managed_api_summary.ManagedApiSummary]":
        _token = next_token
        while True:
            _response = await self.list_managed_apis(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
                product_id=product_id,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_managed_api_events(
        self,
        *,
        managed_api_id: "capo_apiportal.types.managed_api_id.ManagedApiId",
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
        started_after: Optional[datetime.datetime] = None,
        started_before: Optional[datetime.datetime] = None,
        max_results: Optional[
            "capo_apiportal.types.managed_api_event_max_results.ManagedApiEventMaxResults"
        ] = None,
        next_token: Optional["capo_apiportal.types.next_token.NextToken"] = None,
    ) -> "capo_apiportal.types.list_managed_api_events_response.ListManagedApiEventsResponse":
        """Lists API-security events for a single managed API, most recent first. Returns up to 20 of the most recent events (not paginated).

        Args:
            managed_api_id (str): The identifier of the Managed API.
            started_after (datetime.datetime, optional): Inclusive lower bound on each event's start time; only events that started at or after this time are returned. Optional; defaults to 30 days before the current time.
            started_before (datetime.datetime, optional): Exclusive upper bound on each event's start time; only events that started before this time are returned. Optional; defaults to the current time.
            max_results (int, optional): The maximum number of results to return in one page, from 1 to 20.
            next_token (str, optional): The pagination token returned by a previous call. Omit it to get the first page.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.internal_server_exception.InternalServerException: The service encountered an internal error. Try the request again.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.list_managed_api_events_request.ListManagedApiEventsRequest]",
        ) -> AsyncOperationResponse[
            "capo_apiportal.types.list_managed_api_events_response.ListManagedApiEventsResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.list_managed_api_events

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.list_managed_api_events.async_list_managed_api_events(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListManagedApiEvents")
        )
        input_: capo_apiportal.types.list_managed_api_events_request.ListManagedApiEventsRequest = {
            "managed_api_id": managed_api_id
        }
        if started_after is not None:
            input_["started_after"] = started_after
        if started_before is not None:
            input_["started_before"] = started_before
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

    async def iter_list_managed_api_events(
        self,
        *,
        managed_api_id: "capo_apiportal.types.managed_api_id.ManagedApiId",
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
        started_after: Optional[datetime.datetime] = None,
        started_before: Optional[datetime.datetime] = None,
        max_results: Optional[
            "capo_apiportal.types.managed_api_event_max_results.ManagedApiEventMaxResults"
        ] = None,
        next_token: Optional["capo_apiportal.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_apiportal.types.managed_api_event_summary.ManagedApiEventSummary]":
        _token = next_token
        while True:
            _response = await self.list_managed_api_events(
                config_overrides=config_overrides,
                managed_api_id=managed_api_id,
                started_after=started_after,
                started_before=started_before,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def put_organization_discovery_configuration(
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

        interceptors_, options_ = self._operation_options(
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

    async def get_organization_discovery_configuration(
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

        interceptors_, options_ = self._operation_options(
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

    async def delete_organization_discovery_configuration(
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

        interceptors_, options_ = self._operation_options(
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

    async def create_portal(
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

        interceptors_, options_ = self._operation_options(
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

    async def get_portal(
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

        interceptors_, options_ = self._operation_options(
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

    async def update_portal(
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

        interceptors_, options_ = self._operation_options(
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

    async def delete_portal(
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

        interceptors_, options_ = self._operation_options(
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

    async def list_portals(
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

        interceptors_, options_ = self._operation_options(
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

    async def iter_list_portals(
        self,
        *,
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
        max_results: Optional["capo_apiportal.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_apiportal.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_apiportal.types.portal_summary.PortalSummary]":
        _token = next_token
        while True:
            _response = await self.list_portals(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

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

        interceptors_, options_ = self._operation_options(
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

        interceptors_, options_ = self._operation_options(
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

    async def create_product(
        self,
        *,
        display_name: "capo_apiportal.types.product_name.ProductName",
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
        description: Optional[
            "capo_apiportal.types.product_description.ProductDescription"
        ] = None,
        tags: Optional["capo_apiportal.types.tags.Tags"] = None,
        api_selection_configuration: Optional[
            "capo_apiportal.types.api_selection_configuration.ApiSelectionConfiguration"
        ] = None,
    ) -> "capo_apiportal.types.create_product_response.CreateProductResponse":
        """Creates a product. A product groups Managed APIs with their API pages and product pages so a portal can publish them together.

        Args:
            display_name (str): The name of the product, from 1 to 255 characters.
            description (str, optional): A description of the product, up to 1024 characters.
            api_selection_configuration (capo_apiportal.types.api_selection_configuration.ApiSelectionConfiguration, optional): How Managed APIs are selected for the product. The selection mode can't be changed after the product is created.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.create_product_request.CreateProductRequest]",
        ) -> AsyncOperationResponse[
            "capo_apiportal.types.create_product_response.CreateProductResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.create_product

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.create_product.async_create_product(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateProduct")
        )
        input_: capo_apiportal.types.create_product_request.CreateProductRequest = {
            "display_name": display_name
        }
        if description is not None:
            input_["description"] = description
        if tags is not None:
            input_["tags"] = tags
        if api_selection_configuration is not None:
            input_["api_selection_configuration"] = api_selection_configuration

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_product(
        self,
        *,
        product_id: "capo_apiportal.types.product_id.ProductId",
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
        resource_owner_account_id: Optional[
            "capo_apiportal.types.account_id.AccountId"
        ] = None,
    ) -> "capo_apiportal.types.get_product_response.GetProductResponse":
        """Returns a product. To read a product shared with you by another account, supply `resourceOwnerAccountId`.

        Args:
            product_id (str): The identifier of the product.
            resource_owner_account_id (str, optional): The AWS account ID that owns the product. Supply it to read a product shared with you by another account. Omit it for products in your own account.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.get_product_request.GetProductRequest]",
        ) -> AsyncOperationResponse[
            "capo_apiportal.types.get_product_response.GetProductResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.get_product

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.get_product.async_get_product(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetProduct")
        )
        input_: capo_apiportal.types.get_product_request.GetProductRequest = {
            "product_id": product_id
        }
        if resource_owner_account_id is not None:
            input_["resource_owner_account_id"] = resource_owner_account_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_product(
        self,
        *,
        product_id: "capo_apiportal.types.product_id.ProductId",
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
        display_name: Optional["capo_apiportal.types.product_name.ProductName"] = None,
        description: Optional[
            "capo_apiportal.types.product_description.ProductDescription"
        ] = None,
        display_order: Optional[
            "capo_apiportal.types.display_order.DisplayOrder"
        ] = None,
        api_selection_configuration: Optional[
            "capo_apiportal.types.api_selection_configuration.ApiSelectionConfiguration"
        ] = None,
    ) -> "capo_apiportal.types.update_product_response.UpdateProductResponse":
        """Updates a product. Only the fields supplied in the request are changed.

        Args:
            product_id (str): The identifier of the product.
            display_name (str, optional): The new name of the product. Omit it to keep the current name.
            description (str, optional): The new description of the product. Omit it to keep the current description.
            display_order (capo_apiportal.types.display_order.DisplayOrder, optional): The new page order. Omit it to keep the current order.
            api_selection_configuration (capo_apiportal.types.api_selection_configuration.ApiSelectionConfiguration, optional): The new API selection settings. The selection mode must match the mode the product was created with. Omit it to keep the current settings.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.update_product_request.UpdateProductRequest]",
        ) -> AsyncOperationResponse[
            "capo_apiportal.types.update_product_response.UpdateProductResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.update_product

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.update_product.async_update_product(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateProduct")
        )
        input_: capo_apiportal.types.update_product_request.UpdateProductRequest = {
            "product_id": product_id
        }
        if display_name is not None:
            input_["display_name"] = display_name
        if description is not None:
            input_["description"] = description
        if display_order is not None:
            input_["display_order"] = display_order
        if api_selection_configuration is not None:
            input_["api_selection_configuration"] = api_selection_configuration

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_product(
        self,
        *,
        product_id: "capo_apiportal.types.product_id.ProductId",
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
    ) -> None:
        """Deletes a product.

        Args:
            product_id (str): The identifier of the product.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.delete_product_request.DeleteProductRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_apiportal._operations.api_portal_control_service.delete_product

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.delete_product.async_delete_product(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteProduct")
        )
        input_: capo_apiportal.types.delete_product_request.DeleteProductRequest = {
            "product_id": product_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_products(
        self,
        *,
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
        max_results: Optional["capo_apiportal.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_apiportal.types.next_token.NextToken"] = None,
        resource_owner: Optional[
            "capo_apiportal.types.resource_owner.ResourceOwner"
        ] = None,
        managed_api_id: Optional[
            "capo_apiportal.types.managed_api_id.ManagedApiId"
        ] = None,
    ) -> "capo_apiportal.types.list_products_response.ListProductsResponse":
        """Lists products you own, products shared with you, or both.

        Args:
            max_results (int, optional): The maximum number of results to return in one page, from 1 to 100.
            next_token (str, optional): The pagination token returned by a previous call. Omit it to get the first page.
            resource_owner (capo_apiportal.types.resource_owner.ResourceOwner, optional): Whose products to return: `SELF` for your own, `OTHER_ACCOUNTS` for products shared with you, or `ALL`. Defaults to `ALL`, or to `SELF` when `managedApiId` is supplied.
            managed_api_id (str, optional): Optional filter: when supplied, only Products this Managed API is associated with are returned.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.list_products_request.ListProductsRequest]",
        ) -> AsyncOperationResponse[
            "capo_apiportal.types.list_products_response.ListProductsResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.list_products

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.list_products.async_list_products(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListProducts")
        )
        input_: capo_apiportal.types.list_products_request.ListProductsRequest = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if resource_owner is not None:
            input_["resource_owner"] = resource_owner
        if managed_api_id is not None:
            input_["managed_api_id"] = managed_api_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_products(
        self,
        *,
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
        max_results: Optional["capo_apiportal.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_apiportal.types.next_token.NextToken"] = None,
        resource_owner: Optional[
            "capo_apiportal.types.resource_owner.ResourceOwner"
        ] = None,
        managed_api_id: Optional[
            "capo_apiportal.types.managed_api_id.ManagedApiId"
        ] = None,
    ) -> "AsyncIterator[capo_apiportal.types.product_summary.ProductSummary]":
        _token = next_token
        while True:
            _response = await self.list_products(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
                resource_owner=resource_owner,
                managed_api_id=managed_api_id,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def associate_managed_apis(
        self,
        *,
        product_id: "capo_apiportal.types.product_id.ProductId",
        managed_api_ids: "capo_apiportal.types.managed_api_id_list.ManagedApiIdList",
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
    ) -> "capo_apiportal.types.associate_managed_apis_response.AssociateManagedApisResponse":
        """Associate one or more Managed APIs with a product. Best-effort — IDs that fail are returned in {@link AssociateManagedApisResponse#failedItems}; IDs that succeed are omitted. Associating an already-associated Managed API is a no-op (not reported as failure).

        Args:
            product_id (str): The identifier of the product to associate the Managed APIs with.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.associate_managed_apis_request.AssociateManagedApisRequest]",
        ) -> AsyncOperationResponse[
            "capo_apiportal.types.associate_managed_apis_response.AssociateManagedApisResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.associate_managed_apis

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.associate_managed_apis.async_associate_managed_apis(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateManagedApis")
        )
        input_: capo_apiportal.types.associate_managed_apis_request.AssociateManagedApisRequest = {
            "product_id": product_id,
            "managed_api_ids": managed_api_ids,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disassociate_managed_apis(
        self,
        *,
        product_id: "capo_apiportal.types.product_id.ProductId",
        managed_api_ids: "capo_apiportal.types.managed_api_id_list.ManagedApiIdList",
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
    ) -> "capo_apiportal.types.disassociate_managed_apis_response.DisassociateManagedApisResponse":
        """Disassociate one or more Managed APIs from a product. Best-effort — IDs that fail are returned in {@link DisassociateManagedApisResponse#failedItems}; IDs that succeed are omitted. Disassociating an unmapped Managed API is a no-op (not reported as failure).

        Args:
            product_id (str): The identifier of the product to disassociate the Managed APIs from.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.disassociate_managed_apis_request.DisassociateManagedApisRequest]",
        ) -> AsyncOperationResponse[
            "capo_apiportal.types.disassociate_managed_apis_response.DisassociateManagedApisResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.disassociate_managed_apis

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.disassociate_managed_apis.async_disassociate_managed_apis(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateManagedApis")
        )
        input_: capo_apiportal.types.disassociate_managed_apis_request.DisassociateManagedApisRequest = {
            "product_id": product_id,
            "managed_api_ids": managed_api_ids,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_product_api_page(
        self,
        *,
        product_id: "capo_apiportal.types.product_id.ProductId",
        managed_api_id: "capo_apiportal.types.managed_api_id.ManagedApiId",
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
        display_content: Optional[
            "capo_apiportal.types.api_page_display_content.ApiPageDisplayContent"
        ] = None,
        try_it_state: Optional["capo_apiportal.types.try_it_state.TryItState"] = None,
        tags: Optional["capo_apiportal.types.tags.Tags"] = None,
    ) -> "capo_apiportal.types.create_product_api_page_response.CreateProductApiPageResponse":
        """Creates an API page that documents a Managed API in a product. The page content is generated asynchronously. Use `status` to track it.

        Args:
            product_id (str): The identifier of the product.
            managed_api_id (str): The Managed API this page documents. It must already be associated with the product, and the page's API identifier is taken from the Managed API rather than supplied by the caller.
            try_it_state (capo_apiportal.types.try_it_state.TryItState, optional): Whether readers can call the API from the page with Try-It. Defaults to `DISABLED`. To enable it, the page's API URL must use HTTPS on a domain that supports Try-It.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.create_product_api_page_request.CreateProductApiPageRequest]",
        ) -> AsyncOperationResponse[
            "capo_apiportal.types.create_product_api_page_response.CreateProductApiPageResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.create_product_api_page

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.create_product_api_page.async_create_product_api_page(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateProductApiPage")
        )
        input_: capo_apiportal.types.create_product_api_page_request.CreateProductApiPageRequest = {
            "product_id": product_id,
            "managed_api_id": managed_api_id,
        }
        if display_content is not None:
            input_["display_content"] = display_content
        if try_it_state is not None:
            input_["try_it_state"] = try_it_state
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_product_api_page(
        self,
        *,
        product_id: "capo_apiportal.types.product_id.ProductId",
        product_api_page_id: "capo_apiportal.types.product_api_page_id.ProductApiPageId",
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
        resource_owner_account_id: Optional[
            "capo_apiportal.types.account_id.AccountId"
        ] = None,
        include_raw_display_content: Optional[bool] = None,
    ) -> "capo_apiportal.types.get_product_api_page_response.GetProductApiPageResponse":
        """Returns an API page, including its body.

        Args:
            product_id (str): The identifier of the product.
            product_api_page_id (str): The identifier of the API page.
            resource_owner_account_id (str, optional): The AWS account ID that owns the product. Supply it to read a product shared with you by another account. Omit it for products in your own account.
            include_raw_display_content (bool, optional): Set to `true` to also return the page body in `rawDisplayContent`.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.get_product_api_page_request.GetProductApiPageRequest]",
        ) -> AsyncOperationResponse[
            "capo_apiportal.types.get_product_api_page_response.GetProductApiPageResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.get_product_api_page

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.get_product_api_page.async_get_product_api_page(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetProductApiPage")
        )
        input_: capo_apiportal.types.get_product_api_page_request.GetProductApiPageRequest = {
            "product_id": product_id,
            "product_api_page_id": product_api_page_id,
        }
        if resource_owner_account_id is not None:
            input_["resource_owner_account_id"] = resource_owner_account_id
        if include_raw_display_content is not None:
            input_["include_raw_display_content"] = include_raw_display_content

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_product_api_page(
        self,
        *,
        product_id: "capo_apiportal.types.product_id.ProductId",
        product_api_page_id: "capo_apiportal.types.product_api_page_id.ProductApiPageId",
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
        display_content: Optional[
            "capo_apiportal.types.api_page_display_content.ApiPageDisplayContent"
        ] = None,
        try_it_state: Optional["capo_apiportal.types.try_it_state.TryItState"] = None,
    ) -> "capo_apiportal.types.update_product_api_page_response.UpdateProductApiPageResponse":
        """Updates an API page. Only the fields supplied in the request are changed.

        Args:
            product_id (str): The identifier of the product.
            product_api_page_id (str): The identifier of the API page.
            try_it_state (capo_apiportal.types.try_it_state.TryItState, optional): The new Try-It setting. Omit it to keep the current setting. To enable it, the page's API URL must use HTTPS on a domain that supports Try-It.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.update_product_api_page_request.UpdateProductApiPageRequest]",
        ) -> AsyncOperationResponse[
            "capo_apiportal.types.update_product_api_page_response.UpdateProductApiPageResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.update_product_api_page

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.update_product_api_page.async_update_product_api_page(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateProductApiPage")
        )
        input_: capo_apiportal.types.update_product_api_page_request.UpdateProductApiPageRequest = {
            "product_id": product_id,
            "product_api_page_id": product_api_page_id,
        }
        if display_content is not None:
            input_["display_content"] = display_content
        if try_it_state is not None:
            input_["try_it_state"] = try_it_state

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_product_api_page(
        self,
        *,
        product_id: "capo_apiportal.types.product_id.ProductId",
        product_api_page_id: "capo_apiportal.types.product_api_page_id.ProductApiPageId",
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
    ) -> None:
        """Deletes an API page.

        Args:
            product_id (str): The identifier of the product.
            product_api_page_id (str): The identifier of the API page.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.delete_product_api_page_request.DeleteProductApiPageRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_apiportal._operations.api_portal_control_service.delete_product_api_page

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.delete_product_api_page.async_delete_product_api_page(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteProductApiPage")
        )
        input_: capo_apiportal.types.delete_product_api_page_request.DeleteProductApiPageRequest = {
            "product_id": product_id,
            "product_api_page_id": product_api_page_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_product_api_pages(
        self,
        *,
        product_id: "capo_apiportal.types.product_id.ProductId",
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
        next_token: Optional["capo_apiportal.types.next_token.NextToken"] = None,
        max_results: Optional["capo_apiportal.types.max_results.MaxResults"] = None,
        resource_owner_account_id: Optional[
            "capo_apiportal.types.account_id.AccountId"
        ] = None,
    ) -> "capo_apiportal.types.list_product_api_pages_response.ListProductApiPagesResponse":
        """Lists the API pages in a product. The results do not include page bodies.

        Args:
            product_id (str): The identifier of the product.
            next_token (str, optional): The pagination token returned by a previous call. Omit it to get the first page.
            max_results (int, optional): The maximum number of results to return in one page, from 1 to 100.
            resource_owner_account_id (str, optional): The AWS account ID that owns the product. Supply it to read a product shared with you by another account. Omit it for products in your own account.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.list_product_api_pages_request.ListProductApiPagesRequest]",
        ) -> AsyncOperationResponse[
            "capo_apiportal.types.list_product_api_pages_response.ListProductApiPagesResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.list_product_api_pages

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.list_product_api_pages.async_list_product_api_pages(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListProductApiPages")
        )
        input_: capo_apiportal.types.list_product_api_pages_request.ListProductApiPagesRequest = {
            "product_id": product_id
        }
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results
        if resource_owner_account_id is not None:
            input_["resource_owner_account_id"] = resource_owner_account_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_product_api_pages(
        self,
        *,
        product_id: "capo_apiportal.types.product_id.ProductId",
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
        next_token: Optional["capo_apiportal.types.next_token.NextToken"] = None,
        max_results: Optional["capo_apiportal.types.max_results.MaxResults"] = None,
        resource_owner_account_id: Optional[
            "capo_apiportal.types.account_id.AccountId"
        ] = None,
    ) -> "AsyncIterator[capo_apiportal.types.product_api_page_summary_no_body.ProductApiPageSummaryNoBody]":
        _token = next_token
        while True:
            _response = await self.list_product_api_pages(
                config_overrides=config_overrides,
                product_id=product_id,
                next_token=_token,
                max_results=max_results,
                resource_owner_account_id=resource_owner_account_id,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def create_product_page(
        self,
        *,
        product_id: "capo_apiportal.types.product_id.ProductId",
        display_content: "capo_apiportal.types.display_content.DisplayContent",
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
        tags: Optional["capo_apiportal.types.tags.Tags"] = None,
    ) -> "capo_apiportal.types.create_product_page_response.CreateProductPageResponse":
        """Creates a product page with free-form documentation. A product can have up to 40 pages.

        Args:
            product_id (str): The identifier of the product.
            display_content (capo_apiportal.types.display_content.DisplayContent): The title and body of the page.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.create_product_page_request.CreateProductPageRequest]",
        ) -> AsyncOperationResponse[
            "capo_apiportal.types.create_product_page_response.CreateProductPageResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.create_product_page

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.create_product_page.async_create_product_page(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateProductPage")
        )
        input_: capo_apiportal.types.create_product_page_request.CreateProductPageRequest = {
            "product_id": product_id,
            "display_content": display_content,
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

    async def get_product_page(
        self,
        *,
        product_id: "capo_apiportal.types.product_id.ProductId",
        product_page_id: "capo_apiportal.types.product_page_id.ProductPageId",
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
        resource_owner_account_id: Optional[
            "capo_apiportal.types.account_id.AccountId"
        ] = None,
    ) -> "capo_apiportal.types.get_product_page_response.GetProductPageResponse":
        """Returns a product page, including its body.

        Args:
            product_id (str): The identifier of the product.
            product_page_id (str): The identifier of the product page.
            resource_owner_account_id (str, optional): The AWS account ID that owns the product. Supply it to read a product shared with you by another account. Omit it for products in your own account.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.get_product_page_request.GetProductPageRequest]",
        ) -> AsyncOperationResponse[
            "capo_apiportal.types.get_product_page_response.GetProductPageResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.get_product_page

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.get_product_page.async_get_product_page(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetProductPage")
        )
        input_: capo_apiportal.types.get_product_page_request.GetProductPageRequest = {
            "product_id": product_id,
            "product_page_id": product_page_id,
        }
        if resource_owner_account_id is not None:
            input_["resource_owner_account_id"] = resource_owner_account_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_product_page(
        self,
        *,
        product_id: "capo_apiportal.types.product_id.ProductId",
        product_page_id: "capo_apiportal.types.product_page_id.ProductPageId",
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
        display_content: Optional[
            "capo_apiportal.types.display_content.DisplayContent"
        ] = None,
    ) -> "capo_apiportal.types.update_product_page_response.UpdateProductPageResponse":
        """Updates a product page.

        Args:
            product_id (str): The identifier of the product.
            product_page_id (str): The identifier of the product page.
            display_content (capo_apiportal.types.display_content.DisplayContent, optional): The new title and body of the page. Omit it to keep the current content.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.update_product_page_request.UpdateProductPageRequest]",
        ) -> AsyncOperationResponse[
            "capo_apiportal.types.update_product_page_response.UpdateProductPageResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.update_product_page

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.update_product_page.async_update_product_page(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateProductPage")
        )
        input_: capo_apiportal.types.update_product_page_request.UpdateProductPageRequest = {
            "product_id": product_id,
            "product_page_id": product_page_id,
        }
        if display_content is not None:
            input_["display_content"] = display_content

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_product_page(
        self,
        *,
        product_id: "capo_apiportal.types.product_id.ProductId",
        product_page_id: "capo_apiportal.types.product_page_id.ProductPageId",
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
    ) -> None:
        """Deletes a product page.

        Args:
            product_id (str): The identifier of the product.
            product_page_id (str): The identifier of the product page.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.delete_product_page_request.DeleteProductPageRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_apiportal._operations.api_portal_control_service.delete_product_page

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.delete_product_page.async_delete_product_page(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteProductPage")
        )
        input_: capo_apiportal.types.delete_product_page_request.DeleteProductPageRequest = {
            "product_id": product_id,
            "product_page_id": product_page_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_product_pages(
        self,
        *,
        product_id: "capo_apiportal.types.product_id.ProductId",
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
        next_token: Optional["capo_apiportal.types.next_token.NextToken"] = None,
        max_results: Optional["capo_apiportal.types.max_results.MaxResults"] = None,
        resource_owner_account_id: Optional[
            "capo_apiportal.types.account_id.AccountId"
        ] = None,
    ) -> "capo_apiportal.types.list_product_pages_response.ListProductPagesResponse":
        """Lists the product pages in a product. The results do not include page bodies.

        Args:
            product_id (str): The identifier of the product.
            next_token (str, optional): The pagination token returned by a previous call. Omit it to get the first page.
            max_results (int, optional): The maximum number of results to return in one page, from 1 to 100.
            resource_owner_account_id (str, optional): The AWS account ID that owns the product. Supply it to read a product shared with you by another account. Omit it for products in your own account.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.list_product_pages_request.ListProductPagesRequest]",
        ) -> AsyncOperationResponse[
            "capo_apiportal.types.list_product_pages_response.ListProductPagesResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.list_product_pages

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.list_product_pages.async_list_product_pages(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListProductPages")
        )
        input_: capo_apiportal.types.list_product_pages_request.ListProductPagesRequest = {
            "product_id": product_id
        }
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results
        if resource_owner_account_id is not None:
            input_["resource_owner_account_id"] = resource_owner_account_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_product_pages(
        self,
        *,
        product_id: "capo_apiportal.types.product_id.ProductId",
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
        next_token: Optional["capo_apiportal.types.next_token.NextToken"] = None,
        max_results: Optional["capo_apiportal.types.max_results.MaxResults"] = None,
        resource_owner_account_id: Optional[
            "capo_apiportal.types.account_id.AccountId"
        ] = None,
    ) -> "AsyncIterator[capo_apiportal.types.product_page_summary_no_body.ProductPageSummaryNoBody]":
        _token = next_token
        while True:
            _response = await self.list_product_pages(
                config_overrides=config_overrides,
                product_id=product_id,
                next_token=_token,
                max_results=max_results,
                resource_owner_account_id=resource_owner_account_id,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def put_product_sharing_policy(
        self,
        *,
        product_id: "capo_apiportal.types.product_id.ProductId",
        policy_document: "capo_apiportal.types.policy_document.PolicyDocument",
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
        tags: Optional["capo_apiportal.types.tags.Tags"] = None,
    ) -> None:
        """Creates or replaces the sharing policy of a product. The policy controls which other accounts can read the product.

        Args:
            product_id (str): The identifier of the product.
            policy_document (str): The sharing policy as a JSON resource policy document.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.put_product_sharing_policy_request.PutProductSharingPolicyRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_apiportal._operations.api_portal_control_service.put_product_sharing_policy

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.put_product_sharing_policy.async_put_product_sharing_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutProductSharingPolicy")
        )
        input_: capo_apiportal.types.put_product_sharing_policy_request.PutProductSharingPolicyRequest = {
            "product_id": product_id,
            "policy_document": policy_document,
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

    async def get_product_sharing_policy(
        self,
        *,
        product_id: "capo_apiportal.types.product_id.ProductId",
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
    ) -> "capo_apiportal.types.get_product_sharing_policy_response.GetProductSharingPolicyResponse":
        """Returns the sharing policy of a product.

        Args:
            product_id (str): The identifier of the product.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.get_product_sharing_policy_request.GetProductSharingPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_apiportal.types.get_product_sharing_policy_response.GetProductSharingPolicyResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.get_product_sharing_policy

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.get_product_sharing_policy.async_get_product_sharing_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetProductSharingPolicy")
        )
        input_: capo_apiportal.types.get_product_sharing_policy_request.GetProductSharingPolicyRequest = {
            "product_id": product_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_product_sharing_policy(
        self,
        *,
        product_id: "capo_apiportal.types.product_id.ProductId",
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
    ) -> None:
        """Deletes the sharing policy of a product. The product is no longer shared.

        Args:
            product_id (str): The identifier of the product.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.delete_product_sharing_policy_request.DeleteProductSharingPolicyRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_apiportal._operations.api_portal_control_service.delete_product_sharing_policy

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.delete_product_sharing_policy.async_delete_product_sharing_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteProductSharingPolicy")
        )
        input_: capo_apiportal.types.delete_product_sharing_policy_request.DeleteProductSharingPolicyRequest = {
            "product_id": product_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, exc_type: Any, exc: Any, tb: Any):
        await self._client.aclose()
