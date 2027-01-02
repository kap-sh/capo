from __future__ import annotations

import datetime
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
    import capo_apiportal.types.api_signature
    import capo_apiportal.types.create_managed_api_request
    import capo_apiportal.types.create_managed_api_response
    import capo_apiportal.types.delete_managed_api_request
    import capo_apiportal.types.delete_managed_api_response
    import capo_apiportal.types.get_managed_api_request
    import capo_apiportal.types.get_managed_api_response
    import capo_apiportal.types.list_managed_api_events_request
    import capo_apiportal.types.list_managed_api_events_response
    import capo_apiportal.types.list_managed_apis_request
    import capo_apiportal.types.list_managed_apis_response
    import capo_apiportal.types.managed_api_event_max_results
    import capo_apiportal.types.managed_api_event_summary
    import capo_apiportal.types.managed_api_id
    import capo_apiportal.types.managed_api_summary
    import capo_apiportal.types.max_results
    import capo_apiportal.types.next_token
    import capo_apiportal.types.product_id
    import capo_apiportal.types.tags
    from capo_apiportal._services.api_portal import (
        APIPortalClient,
        APIPortalClientConfig,
    )
    from capo_apiportal._services.async_api_portal import (
        AsyncAPIPortalClient,
        AsyncAPIPortalClientConfig,
    )


class ManagedApi:
    def __init__(self, service: APIPortalClient) -> None:
        self._service = service

    def create(
        self,
        *,
        api_signature: "capo_apiportal.types.api_signature.ApiSignature",
        config_overrides: Optional[APIPortalClientConfig] = None,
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

        def _handler(
            req: "OperationRequest[capo_apiportal.types.create_managed_api_request.CreateManagedApiRequest]",
        ) -> OperationResponse[
            "capo_apiportal.types.create_managed_api_response.CreateManagedApiResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.create_managed_api

            output, http_response = (
                capo_apiportal._operations.api_portal_control_service.create_managed_api.create_managed_api(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("CreateManagedApi")
        )
        input_: capo_apiportal.types.create_managed_api_request.CreateManagedApiRequest = {
            "api_signature": api_signature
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

    def read(
        self,
        *,
        managed_api_id: "capo_apiportal.types.managed_api_id.ManagedApiId",
        config_overrides: Optional[APIPortalClientConfig] = None,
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

        def _handler(
            req: "OperationRequest[capo_apiportal.types.get_managed_api_request.GetManagedApiRequest]",
        ) -> OperationResponse[
            "capo_apiportal.types.get_managed_api_response.GetManagedApiResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.get_managed_api

            output, http_response = (
                capo_apiportal._operations.api_portal_control_service.get_managed_api.get_managed_api(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetManagedApi")
        )
        input_: capo_apiportal.types.get_managed_api_request.GetManagedApiRequest = {
            "managed_api_id": managed_api_id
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
        managed_api_id: "capo_apiportal.types.managed_api_id.ManagedApiId",
        config_overrides: Optional[APIPortalClientConfig] = None,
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

        def _handler(
            req: "OperationRequest[capo_apiportal.types.delete_managed_api_request.DeleteManagedApiRequest]",
        ) -> OperationResponse[
            "capo_apiportal.types.delete_managed_api_response.DeleteManagedApiResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.delete_managed_api

            output, http_response = (
                capo_apiportal._operations.api_portal_control_service.delete_managed_api.delete_managed_api(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteManagedApi")
        )
        input_: capo_apiportal.types.delete_managed_api_request.DeleteManagedApiRequest = {
            "managed_api_id": managed_api_id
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

        def _handler(
            req: "OperationRequest[capo_apiportal.types.list_managed_apis_request.ListManagedApisRequest]",
        ) -> OperationResponse[
            "capo_apiportal.types.list_managed_apis_response.ListManagedApisResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.list_managed_apis

            output, http_response = (
                capo_apiportal._operations.api_portal_control_service.list_managed_apis.list_managed_apis(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListManagedApis")
        )
        input_: capo_apiportal.types.list_managed_apis_request.ListManagedApisRequest = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if product_id is not None:
            input_["product_id"] = product_id

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def list_managed_api_events(
        self,
        *,
        managed_api_id: "capo_apiportal.types.managed_api_id.ManagedApiId",
        config_overrides: Optional[APIPortalClientConfig] = None,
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

        def _handler(
            req: "OperationRequest[capo_apiportal.types.list_managed_api_events_request.ListManagedApiEventsRequest]",
        ) -> OperationResponse[
            "capo_apiportal.types.list_managed_api_events_response.ListManagedApiEventsResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.list_managed_api_events

            output, http_response = (
                capo_apiportal._operations.api_portal_control_service.list_managed_api_events.list_managed_api_events(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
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

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output


class AsyncManagedApi:
    def __init__(self, service: AsyncAPIPortalClient) -> None:
        self._service = service

    async def create(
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

        interceptors_, options_ = self._service._operation_options(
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

    async def read(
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

        interceptors_, options_ = self._service._operation_options(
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

    async def delete(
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

        interceptors_, options_ = self._service._operation_options(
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

    async def list(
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

        interceptors_, options_ = self._service._operation_options(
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

        interceptors_, options_ = self._service._operation_options(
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
