from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

from capo_interconnect._services._pipeline import (
    AsyncOperationRequest,
    AsyncOperationResponse,
    OperationLogging,
    OperationRequest,
    OperationResponse,
    aexecute_pipeline,
    execute_pipeline,
)

if TYPE_CHECKING:
    import capo_interconnect.types.get_partner_availability_search_request
    import capo_interconnect.types.get_partner_availability_search_response
    import capo_interconnect.types.list_partner_availability_searches_request
    import capo_interconnect.types.list_partner_availability_searches_response
    import capo_interconnect.types.max_results
    import capo_interconnect.types.next_token
    import capo_interconnect.types.partner_availability_search_summary
    import capo_interconnect.types.search_identifier
    from capo_interconnect._services.async_interconnect import (
        AsyncInterconnectClient,
        AsyncInterconnectClientConfig,
    )
    from capo_interconnect._services.interconnect import (
        InterconnectClient,
        InterconnectClientConfig,
    )


class PartnerAvailabilitySearchResource:
    def __init__(self, service: InterconnectClient) -> None:
        self._service = service

    def read(
        self,
        search_identifier: "capo_interconnect.types.search_identifier.SearchIdentifier",
        *,
        config_overrides: Optional[InterconnectClientConfig] = None,
    ) -> "capo_interconnect.types.get_partner_availability_search_response.GetPartnerAvailabilitySearchResponse":
        """<p>Retrieves the status and results of a partner availability search started with <a>StartPartnerAvailabilitySearch</a>.</p> <p>Partners add results as they respond. While the search is still running, the response contains the results received so far.</p> <p>The search and its results remain available for 24 hours after the search starts.</p>

        Args:
            search_identifier (str): <p>The identifier of the search, as returned by <a>StartPartnerAvailabilitySearch</a>.</p>

        Raises:
            capo_interconnect.errors.access_denied_exception.AccessDeniedException: <p>The calling principal is not allowed to access the specified resource, or the resource does not exist.</p>
            capo_interconnect.errors.conflict_exception.ConflictException: <p>The request was denied due to a conflict.</p>
            capo_interconnect.errors.interconnect_client_exception.InterconnectClientException: <p>The request was denied due to incorrect client supplied parameters.</p>
            capo_interconnect.errors.interconnect_server_exception.InterconnectServerException: <p>The request resulted in an exception internal to the service.</p>
            capo_interconnect.errors.interconnect_validation_exception.InterconnectValidationException: <p>The input fails to satisfy the constraints specified.</p>
            capo_interconnect.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request specifies a resource that does not exist on the server.</p>
            capo_interconnect.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The requested operation would result in the calling principal exceeding their allotted quota.</p>
            capo_interconnect.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_interconnect.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_interconnect.types.get_partner_availability_search_request.GetPartnerAvailabilitySearchRequest]",
        ) -> OperationResponse[
            "capo_interconnect.types.get_partner_availability_search_response.GetPartnerAvailabilitySearchResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_interconnect._operations.interconnect.aws_json1_0.get_partner_availability_search

                output, http_response = (
                    capo_interconnect._operations.interconnect.aws_json1_0.get_partner_availability_search.get_partner_availability_search(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_interconnect._operations.interconnect.rpcv2_cbor.get_partner_availability_search

                output, http_response = (
                    capo_interconnect._operations.interconnect.rpcv2_cbor.get_partner_availability_search.get_partner_availability_search(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_interconnect.types.get_partner_availability_search_response.GetPartnerAvailabilitySearchResponse",
        ) -> dict[str, Any]:
            import capo_interconnect.types.get_partner_availability_search_response

            return capo_interconnect.types.get_partner_availability_search_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "GetPartnerAvailabilitySearch", redact_output=_redact_output
            ),
        )
        input_: capo_interconnect.types.get_partner_availability_search_request.GetPartnerAvailabilitySearchRequest = {
            "search_identifier": search_identifier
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
        config_overrides: Optional[InterconnectClientConfig] = None,
        max_results: Optional["capo_interconnect.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_interconnect.types.next_token.NextToken"] = None,
    ) -> "capo_interconnect.types.list_partner_availability_searches_response.ListPartnerAvailabilitySearchesResponse":
        """<p>Lists the partner availability searches that you started in the last 24 hours. Each item is a summary that doesn't include the searched address. For more information about the address and the partner results, see <a>GetPartnerAvailabilitySearch</a>.</p> <p>We recommend using pagination to ensure that the operation returns quickly and successfully.</p>

        Args:
            max_results (int, optional): <p>The max number of list results in a single paginated response. The default is 100.</p>
            next_token (str, optional): <p>A pagination token from a previous paginated response indicating you wish to get the next page of results.</p>

        Raises:
            capo_interconnect.errors.access_denied_exception.AccessDeniedException: <p>The calling principal is not allowed to access the specified resource, or the resource does not exist.</p>
            capo_interconnect.errors.conflict_exception.ConflictException: <p>The request was denied due to a conflict.</p>
            capo_interconnect.errors.interconnect_client_exception.InterconnectClientException: <p>The request was denied due to incorrect client supplied parameters.</p>
            capo_interconnect.errors.interconnect_server_exception.InterconnectServerException: <p>The request resulted in an exception internal to the service.</p>
            capo_interconnect.errors.interconnect_validation_exception.InterconnectValidationException: <p>The input fails to satisfy the constraints specified.</p>
            capo_interconnect.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request specifies a resource that does not exist on the server.</p>
            capo_interconnect.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The requested operation would result in the calling principal exceeding their allotted quota.</p>
            capo_interconnect.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_interconnect.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_interconnect.types.list_partner_availability_searches_request.ListPartnerAvailabilitySearchesRequest]",
        ) -> OperationResponse[
            "capo_interconnect.types.list_partner_availability_searches_response.ListPartnerAvailabilitySearchesResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_interconnect._operations.interconnect.aws_json1_0.list_partner_availability_searches

                output, http_response = (
                    capo_interconnect._operations.interconnect.aws_json1_0.list_partner_availability_searches.list_partner_availability_searches(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_interconnect._operations.interconnect.rpcv2_cbor.list_partner_availability_searches

                output, http_response = (
                    capo_interconnect._operations.interconnect.rpcv2_cbor.list_partner_availability_searches.list_partner_availability_searches(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListPartnerAvailabilitySearches")
        )
        input_: capo_interconnect.types.list_partner_availability_searches_request.ListPartnerAvailabilitySearchesRequest = {}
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


class AsyncPartnerAvailabilitySearchResource:
    def __init__(self, service: AsyncInterconnectClient) -> None:
        self._service = service

    async def read(
        self,
        search_identifier: "capo_interconnect.types.search_identifier.SearchIdentifier",
        *,
        config_overrides: Optional[AsyncInterconnectClientConfig] = None,
    ) -> "capo_interconnect.types.get_partner_availability_search_response.GetPartnerAvailabilitySearchResponse":
        """<p>Retrieves the status and results of a partner availability search started with <a>StartPartnerAvailabilitySearch</a>.</p> <p>Partners add results as they respond. While the search is still running, the response contains the results received so far.</p> <p>The search and its results remain available for 24 hours after the search starts.</p>

        Args:
            search_identifier (str): <p>The identifier of the search, as returned by <a>StartPartnerAvailabilitySearch</a>.</p>

        Raises:
            capo_interconnect.errors.access_denied_exception.AccessDeniedException: <p>The calling principal is not allowed to access the specified resource, or the resource does not exist.</p>
            capo_interconnect.errors.conflict_exception.ConflictException: <p>The request was denied due to a conflict.</p>
            capo_interconnect.errors.interconnect_client_exception.InterconnectClientException: <p>The request was denied due to incorrect client supplied parameters.</p>
            capo_interconnect.errors.interconnect_server_exception.InterconnectServerException: <p>The request resulted in an exception internal to the service.</p>
            capo_interconnect.errors.interconnect_validation_exception.InterconnectValidationException: <p>The input fails to satisfy the constraints specified.</p>
            capo_interconnect.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request specifies a resource that does not exist on the server.</p>
            capo_interconnect.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The requested operation would result in the calling principal exceeding their allotted quota.</p>
            capo_interconnect.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_interconnect.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_interconnect.types.get_partner_availability_search_request.GetPartnerAvailabilitySearchRequest]",
        ) -> AsyncOperationResponse[
            "capo_interconnect.types.get_partner_availability_search_response.GetPartnerAvailabilitySearchResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_interconnect._operations.interconnect.aws_json1_0.get_partner_availability_search

                (
                    output,
                    http_response,
                ) = await capo_interconnect._operations.interconnect.aws_json1_0.get_partner_availability_search.async_get_partner_availability_search(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_interconnect._operations.interconnect.rpcv2_cbor.get_partner_availability_search

                (
                    output,
                    http_response,
                ) = await capo_interconnect._operations.interconnect.rpcv2_cbor.get_partner_availability_search.async_get_partner_availability_search(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_interconnect.types.get_partner_availability_search_response.GetPartnerAvailabilitySearchResponse",
        ) -> dict[str, Any]:
            import capo_interconnect.types.get_partner_availability_search_response

            return capo_interconnect.types.get_partner_availability_search_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "GetPartnerAvailabilitySearch", redact_output=_redact_output
            ),
        )
        input_: capo_interconnect.types.get_partner_availability_search_request.GetPartnerAvailabilitySearchRequest = {
            "search_identifier": search_identifier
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
        config_overrides: Optional[AsyncInterconnectClientConfig] = None,
        max_results: Optional["capo_interconnect.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_interconnect.types.next_token.NextToken"] = None,
    ) -> "capo_interconnect.types.list_partner_availability_searches_response.ListPartnerAvailabilitySearchesResponse":
        """<p>Lists the partner availability searches that you started in the last 24 hours. Each item is a summary that doesn't include the searched address. For more information about the address and the partner results, see <a>GetPartnerAvailabilitySearch</a>.</p> <p>We recommend using pagination to ensure that the operation returns quickly and successfully.</p>

        Args:
            max_results (int, optional): <p>The max number of list results in a single paginated response. The default is 100.</p>
            next_token (str, optional): <p>A pagination token from a previous paginated response indicating you wish to get the next page of results.</p>

        Raises:
            capo_interconnect.errors.access_denied_exception.AccessDeniedException: <p>The calling principal is not allowed to access the specified resource, or the resource does not exist.</p>
            capo_interconnect.errors.conflict_exception.ConflictException: <p>The request was denied due to a conflict.</p>
            capo_interconnect.errors.interconnect_client_exception.InterconnectClientException: <p>The request was denied due to incorrect client supplied parameters.</p>
            capo_interconnect.errors.interconnect_server_exception.InterconnectServerException: <p>The request resulted in an exception internal to the service.</p>
            capo_interconnect.errors.interconnect_validation_exception.InterconnectValidationException: <p>The input fails to satisfy the constraints specified.</p>
            capo_interconnect.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request specifies a resource that does not exist on the server.</p>
            capo_interconnect.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The requested operation would result in the calling principal exceeding their allotted quota.</p>
            capo_interconnect.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_interconnect.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_interconnect.types.list_partner_availability_searches_request.ListPartnerAvailabilitySearchesRequest]",
        ) -> AsyncOperationResponse[
            "capo_interconnect.types.list_partner_availability_searches_response.ListPartnerAvailabilitySearchesResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_interconnect._operations.interconnect.aws_json1_0.list_partner_availability_searches

                (
                    output,
                    http_response,
                ) = await capo_interconnect._operations.interconnect.aws_json1_0.list_partner_availability_searches.async_list_partner_availability_searches(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_interconnect._operations.interconnect.rpcv2_cbor.list_partner_availability_searches

                (
                    output,
                    http_response,
                ) = await capo_interconnect._operations.interconnect.rpcv2_cbor.list_partner_availability_searches.async_list_partner_availability_searches(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListPartnerAvailabilitySearches")
        )
        input_: capo_interconnect.types.list_partner_availability_searches_request.ListPartnerAvailabilitySearchesRequest = {}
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
