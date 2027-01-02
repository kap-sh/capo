from __future__ import annotations

import uuid
from typing import TYPE_CHECKING, Any, Optional

from capo_partnercentral_channel._services._pipeline import (
    AsyncOperationRequest,
    AsyncOperationResponse,
    OperationLogging,
    OperationRequest,
    OperationResponse,
    aexecute_pipeline,
    execute_pipeline,
)

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.cancel_channel_contract_request
    import capo_partnercentral_channel.types.cancel_channel_contract_response
    import capo_partnercentral_channel.types.cancellation_reason
    import capo_partnercentral_channel.types.catalog
    import capo_partnercentral_channel.types.channel_contract_identifier
    import capo_partnercentral_channel.types.channel_contract_payload
    import capo_partnercentral_channel.types.channel_contract_status_filter_list
    import capo_partnercentral_channel.types.channel_contract_summary
    import capo_partnercentral_channel.types.channel_contract_type
    import capo_partnercentral_channel.types.client_token
    import capo_partnercentral_channel.types.create_channel_contract_request
    import capo_partnercentral_channel.types.create_channel_contract_response
    import capo_partnercentral_channel.types.get_channel_contract_request
    import capo_partnercentral_channel.types.get_channel_contract_response
    import capo_partnercentral_channel.types.list_channel_contracts_request
    import capo_partnercentral_channel.types.list_channel_contracts_response
    import capo_partnercentral_channel.types.list_channel_contracts_type_filters
    import capo_partnercentral_channel.types.list_channel_contracts_type_sort
    import capo_partnercentral_channel.types.next_token
    import capo_partnercentral_channel.types.tag_list
    from capo_partnercentral_channel._services.async_partner_central_channel import (
        AsyncPartnerCentralChannelClient,
        AsyncPartnerCentralChannelClientConfig,
    )
    from capo_partnercentral_channel._services.partner_central_channel import (
        PartnerCentralChannelClient,
        PartnerCentralChannelClientConfig,
    )


class ChannelContractResource:
    def __init__(self, service: PartnerCentralChannelClient) -> None:
        self._service = service

    def create(
        self,
        *,
        contract_type: "capo_partnercentral_channel.types.channel_contract_type.ChannelContractType",
        catalog: "capo_partnercentral_channel.types.catalog.Catalog",
        payload: "capo_partnercentral_channel.types.channel_contract_payload.ChannelContractPayload",
        config_overrides: Optional[PartnerCentralChannelClientConfig] = None,
        client_token: Optional[
            "capo_partnercentral_channel.types.client_token.ClientToken"
        ] = None,
        tags: Optional["capo_partnercentral_channel.types.tag_list.TagList"] = None,
    ) -> "capo_partnercentral_channel.types.create_channel_contract_response.CreateChannelContractResponse":
        """<p>Creates a new channel contract and sends it to the signatory for signature. In the Sandbox catalog, the channel contract is accepted automatically.</p>

        Args:
            contract_type (capo_partnercentral_channel.types.channel_contract_type.ChannelContractType): <p>The type of channel contract to create (for example, managed services attestation).</p>
            catalog (str): <p>The catalog identifier for the channel contract.</p>
            payload (capo_partnercentral_channel.types.channel_contract_payload.ChannelContractPayload): <p>The payload containing specific details for the contract type.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier to ensure idempotency of the request.</p>
            tags (list[capo_partnercentral_channel.types.tag.Tag], optional): <p>Key-value pairs to associate with the channel contract.</p>

        Raises:
            capo_partnercentral_channel.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions.</p>
            capo_partnercentral_channel.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request.</p>
            capo_partnercentral_channel.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_partnercentral_channel.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period.</p>
            capo_partnercentral_channel.errors.validation_exception.ValidationException: <p>The request failed validation due to invalid input parameters.</p>
            capo_partnercentral_channel.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource.</p>
            capo_partnercentral_channel.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota limit.</p>
            capo_partnercentral_channel.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example for CreateChannelContract - MANAGED_SERVICES_ATTESTATION

            >>> client.create(contract_type='MANAGED_SERVICES_ATTESTATION', catalog='AWS', payload={'managedServicesAttestationPayload': {'legalEntityName': 'Example Partner Corp', 'signatoryName': 'Mary Major', 'signatoryEmail': 'mary.major@example.com', 'programManagementAccountIdentifier': 'pma-abcdef123456g', 'relationshipIdentifier': 'rs-abc123def456g', 'endDate': '2027-03-31T00:00:00Z', 'supportedServices': ['MONITORING', 'SECURITY'], 'memberAccountIds': ['111122224444'], 'legalEntityAddress': {'addressLine': '123 Any Street', 'addressLine2': 'Suite 100', 'city': 'Anytown', 'stateOrRegion': 'WA', 'postalCode': '98101', 'countryCode': 'US'}}}, client_token='clientToken')
        """

        def _handler(
            req: "OperationRequest[capo_partnercentral_channel.types.create_channel_contract_request.CreateChannelContractRequest]",
        ) -> OperationResponse[
            "capo_partnercentral_channel.types.create_channel_contract_response.CreateChannelContractResponse"
        ]:
            import capo_partnercentral_channel._operations.partner_central_channel.create_channel_contract

            output, http_response = (
                capo_partnercentral_channel._operations.partner_central_channel.create_channel_contract.create_channel_contract(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_partnercentral_channel.types.create_channel_contract_request.CreateChannelContractRequest",
        ) -> dict[str, Any]:
            import capo_partnercentral_channel.types.create_channel_contract_request

            return capo_partnercentral_channel.types.create_channel_contract_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("CreateChannelContract", redact_input=_redact_input),
        )
        input_: capo_partnercentral_channel.types.create_channel_contract_request.CreateChannelContractRequest = {
            "contract_type": contract_type,
            "catalog": catalog,
            "payload": payload,
        }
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
        catalog: "capo_partnercentral_channel.types.catalog.Catalog",
        identifier: "capo_partnercentral_channel.types.channel_contract_identifier.ChannelContractIdentifier",
        config_overrides: Optional[PartnerCentralChannelClientConfig] = None,
    ) -> "capo_partnercentral_channel.types.get_channel_contract_response.GetChannelContractResponse":
        """<p>Retrieves details of a specific channel contract.</p>

        Args:
            catalog (str): <p>The catalog identifier for the channel contract.</p>
            identifier (str): <p>The unique identifier of the channel contract to retrieve.</p>

        Raises:
            capo_partnercentral_channel.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions.</p>
            capo_partnercentral_channel.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request.</p>
            capo_partnercentral_channel.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_partnercentral_channel.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period.</p>
            capo_partnercentral_channel.errors.validation_exception.ValidationException: <p>The request failed validation due to invalid input parameters.</p>
            capo_partnercentral_channel.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example for GetChannelContract - MANAGED_SERVICES_ATTESTATION

            >>> client.read(catalog='AWS', identifier='cc-4fj3bd2o3vb91')
            Example for GetChannelContract - CANCELED

            >>> client.read(catalog='AWS', identifier='cc-9xq4rt6w2zp81')
        """

        def _handler(
            req: "OperationRequest[capo_partnercentral_channel.types.get_channel_contract_request.GetChannelContractRequest]",
        ) -> OperationResponse[
            "capo_partnercentral_channel.types.get_channel_contract_response.GetChannelContractResponse"
        ]:
            import capo_partnercentral_channel._operations.partner_central_channel.get_channel_contract

            output, http_response = (
                capo_partnercentral_channel._operations.partner_central_channel.get_channel_contract.get_channel_contract(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_partnercentral_channel.types.get_channel_contract_response.GetChannelContractResponse",
        ) -> dict[str, Any]:
            import capo_partnercentral_channel.types.get_channel_contract_response

            return capo_partnercentral_channel.types.get_channel_contract_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("GetChannelContract", redact_output=_redact_output),
        )
        input_: capo_partnercentral_channel.types.get_channel_contract_request.GetChannelContractRequest = {
            "catalog": catalog,
            "identifier": identifier,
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
        catalog: "capo_partnercentral_channel.types.catalog.Catalog",
        contract_type: "capo_partnercentral_channel.types.channel_contract_type.ChannelContractType",
        config_overrides: Optional[PartnerCentralChannelClientConfig] = None,
        statuses: Optional[
            "capo_partnercentral_channel.types.channel_contract_status_filter_list.ChannelContractStatusFilterList"
        ] = None,
        contract_type_filters: Optional[
            "capo_partnercentral_channel.types.list_channel_contracts_type_filters.ListChannelContractsTypeFilters"
        ] = None,
        contract_type_sort: Optional[
            "capo_partnercentral_channel.types.list_channel_contracts_type_sort.ListChannelContractsTypeSort"
        ] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_partnercentral_channel.types.next_token.NextToken"
        ] = None,
    ) -> "capo_partnercentral_channel.types.list_channel_contracts_response.ListChannelContractsResponse":
        """<p>Lists channel contracts based on specified criteria.</p>

        Args:
            catalog (str): <p>The catalog identifier to filter channel contracts.</p>
            contract_type (capo_partnercentral_channel.types.channel_contract_type.ChannelContractType): <p>Filter results by contract type.</p>
            statuses (list[capo_partnercentral_channel.types.channel_contract_status.ChannelContractStatus], optional): <p>Filter results by channel contract status.</p>
            contract_type_filters (capo_partnercentral_channel.types.list_channel_contracts_type_filters.ListChannelContractsTypeFilters, optional): <p>Type-specific filters for channel contracts.</p>
            contract_type_sort (capo_partnercentral_channel.types.list_channel_contracts_type_sort.ListChannelContractsTypeSort, optional): <p>Type-specific sorting options for channel contracts.</p>
            max_results (int, optional): <p>The maximum number of results to return in a single call.</p>
            next_token (str, optional): <p>Token for retrieving the next page of results.</p>

        Raises:
            capo_partnercentral_channel.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions.</p>
            capo_partnercentral_channel.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request.</p>
            capo_partnercentral_channel.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_partnercentral_channel.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period.</p>
            capo_partnercentral_channel.errors.validation_exception.ValidationException: <p>The request failed validation due to invalid input parameters.</p>
            capo_partnercentral_channel.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example for ListChannelContracts - MANAGED_SERVICES_ATTESTATION

            >>> client.list(catalog='AWS', contract_type='MANAGED_SERVICES_ATTESTATION', statuses=['PENDING'], contract_type_filters={'managedServicesAttestationTypeFilters': {'relationshipIdentifiers': ['rs-abc123def456g'], 'legalEntityNames': ['Example Partner Corp']}}, contract_type_sort={'managedServicesAttestationTypeSort': {'sortBy': 'UpdatedAt', 'sortOrder': 'Descending'}}, max_results=20)
        """

        def _handler(
            req: "OperationRequest[capo_partnercentral_channel.types.list_channel_contracts_request.ListChannelContractsRequest]",
        ) -> OperationResponse[
            "capo_partnercentral_channel.types.list_channel_contracts_response.ListChannelContractsResponse"
        ]:
            import capo_partnercentral_channel._operations.partner_central_channel.list_channel_contracts

            output, http_response = (
                capo_partnercentral_channel._operations.partner_central_channel.list_channel_contracts.list_channel_contracts(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_partnercentral_channel.types.list_channel_contracts_request.ListChannelContractsRequest",
        ) -> dict[str, Any]:
            import capo_partnercentral_channel.types.list_channel_contracts_request

            return capo_partnercentral_channel.types.list_channel_contracts_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_partnercentral_channel.types.list_channel_contracts_response.ListChannelContractsResponse",
        ) -> dict[str, Any]:
            import capo_partnercentral_channel.types.list_channel_contracts_response

            return capo_partnercentral_channel.types.list_channel_contracts_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "ListChannelContracts",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_partnercentral_channel.types.list_channel_contracts_request.ListChannelContractsRequest = {
            "catalog": catalog,
            "contract_type": contract_type,
        }
        if statuses is not None:
            input_["statuses"] = statuses
        if contract_type_filters is not None:
            input_["contract_type_filters"] = contract_type_filters
        if contract_type_sort is not None:
            input_["contract_type_sort"] = contract_type_sort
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

    def cancel_channel_contract(
        self,
        *,
        catalog: "capo_partnercentral_channel.types.catalog.Catalog",
        identifier: "capo_partnercentral_channel.types.channel_contract_identifier.ChannelContractIdentifier",
        config_overrides: Optional[PartnerCentralChannelClientConfig] = None,
        reason: Optional[
            "capo_partnercentral_channel.types.cancellation_reason.CancellationReason"
        ] = None,
        client_token: Optional[
            "capo_partnercentral_channel.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_partnercentral_channel.types.cancel_channel_contract_response.CancelChannelContractResponse":
        """<p>Cancels a pending channel contract created within the last 30 days. A request for a channel contract that isn't PENDING, including one that is already CANCELED, fails with a ValidationException.</p>

        Args:
            catalog (str): <p>The catalog identifier for the channel contract.</p>
            identifier (str): <p>The unique identifier of the channel contract to cancel.</p>
            reason (str, optional): <p>The reason for canceling the channel contract. Later requests don't change or remove it.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier to ensure idempotency of the request.</p>

        Raises:
            capo_partnercentral_channel.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions.</p>
            capo_partnercentral_channel.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request.</p>
            capo_partnercentral_channel.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_partnercentral_channel.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period.</p>
            capo_partnercentral_channel.errors.validation_exception.ValidationException: <p>The request failed validation due to invalid input parameters.</p>
            capo_partnercentral_channel.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource.</p>
            capo_partnercentral_channel.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example for CancelChannelContract

            >>> client.cancel_channel_contract(catalog='AWS', identifier='cc-4fj3bd2o3vb91', reason='No longer providing managed services for this customer', client_token='clientToken')
        """

        def _handler(
            req: "OperationRequest[capo_partnercentral_channel.types.cancel_channel_contract_request.CancelChannelContractRequest]",
        ) -> OperationResponse[
            "capo_partnercentral_channel.types.cancel_channel_contract_response.CancelChannelContractResponse"
        ]:
            import capo_partnercentral_channel._operations.partner_central_channel.cancel_channel_contract

            output, http_response = (
                capo_partnercentral_channel._operations.partner_central_channel.cancel_channel_contract.cancel_channel_contract(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("CancelChannelContract")
        )
        input_: capo_partnercentral_channel.types.cancel_channel_contract_request.CancelChannelContractRequest = {
            "catalog": catalog,
            "identifier": identifier,
        }
        if reason is not None:
            input_["reason"] = reason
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


class AsyncChannelContractResource:
    def __init__(self, service: AsyncPartnerCentralChannelClient) -> None:
        self._service = service

    async def create(
        self,
        *,
        contract_type: "capo_partnercentral_channel.types.channel_contract_type.ChannelContractType",
        catalog: "capo_partnercentral_channel.types.catalog.Catalog",
        payload: "capo_partnercentral_channel.types.channel_contract_payload.ChannelContractPayload",
        config_overrides: Optional[AsyncPartnerCentralChannelClientConfig] = None,
        client_token: Optional[
            "capo_partnercentral_channel.types.client_token.ClientToken"
        ] = None,
        tags: Optional["capo_partnercentral_channel.types.tag_list.TagList"] = None,
    ) -> "capo_partnercentral_channel.types.create_channel_contract_response.CreateChannelContractResponse":
        """<p>Creates a new channel contract and sends it to the signatory for signature. In the Sandbox catalog, the channel contract is accepted automatically.</p>

        Args:
            contract_type (capo_partnercentral_channel.types.channel_contract_type.ChannelContractType): <p>The type of channel contract to create (for example, managed services attestation).</p>
            catalog (str): <p>The catalog identifier for the channel contract.</p>
            payload (capo_partnercentral_channel.types.channel_contract_payload.ChannelContractPayload): <p>The payload containing specific details for the contract type.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier to ensure idempotency of the request.</p>
            tags (list[capo_partnercentral_channel.types.tag.Tag], optional): <p>Key-value pairs to associate with the channel contract.</p>

        Raises:
            capo_partnercentral_channel.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions.</p>
            capo_partnercentral_channel.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request.</p>
            capo_partnercentral_channel.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_partnercentral_channel.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period.</p>
            capo_partnercentral_channel.errors.validation_exception.ValidationException: <p>The request failed validation due to invalid input parameters.</p>
            capo_partnercentral_channel.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource.</p>
            capo_partnercentral_channel.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota limit.</p>
            capo_partnercentral_channel.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example for CreateChannelContract - MANAGED_SERVICES_ATTESTATION

            >>> await client.create(contract_type='MANAGED_SERVICES_ATTESTATION', catalog='AWS', payload={'managedServicesAttestationPayload': {'legalEntityName': 'Example Partner Corp', 'signatoryName': 'Mary Major', 'signatoryEmail': 'mary.major@example.com', 'programManagementAccountIdentifier': 'pma-abcdef123456g', 'relationshipIdentifier': 'rs-abc123def456g', 'endDate': '2027-03-31T00:00:00Z', 'supportedServices': ['MONITORING', 'SECURITY'], 'memberAccountIds': ['111122224444'], 'legalEntityAddress': {'addressLine': '123 Any Street', 'addressLine2': 'Suite 100', 'city': 'Anytown', 'stateOrRegion': 'WA', 'postalCode': '98101', 'countryCode': 'US'}}}, client_token='clientToken')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_channel.types.create_channel_contract_request.CreateChannelContractRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_channel.types.create_channel_contract_response.CreateChannelContractResponse"
        ]:
            import capo_partnercentral_channel._operations.partner_central_channel.create_channel_contract

            (
                output,
                http_response,
            ) = await capo_partnercentral_channel._operations.partner_central_channel.create_channel_contract.async_create_channel_contract(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_partnercentral_channel.types.create_channel_contract_request.CreateChannelContractRequest",
        ) -> dict[str, Any]:
            import capo_partnercentral_channel.types.create_channel_contract_request

            return capo_partnercentral_channel.types.create_channel_contract_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("CreateChannelContract", redact_input=_redact_input),
        )
        input_: capo_partnercentral_channel.types.create_channel_contract_request.CreateChannelContractRequest = {
            "contract_type": contract_type,
            "catalog": catalog,
            "payload": payload,
        }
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
        catalog: "capo_partnercentral_channel.types.catalog.Catalog",
        identifier: "capo_partnercentral_channel.types.channel_contract_identifier.ChannelContractIdentifier",
        config_overrides: Optional[AsyncPartnerCentralChannelClientConfig] = None,
    ) -> "capo_partnercentral_channel.types.get_channel_contract_response.GetChannelContractResponse":
        """<p>Retrieves details of a specific channel contract.</p>

        Args:
            catalog (str): <p>The catalog identifier for the channel contract.</p>
            identifier (str): <p>The unique identifier of the channel contract to retrieve.</p>

        Raises:
            capo_partnercentral_channel.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions.</p>
            capo_partnercentral_channel.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request.</p>
            capo_partnercentral_channel.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_partnercentral_channel.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period.</p>
            capo_partnercentral_channel.errors.validation_exception.ValidationException: <p>The request failed validation due to invalid input parameters.</p>
            capo_partnercentral_channel.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example for GetChannelContract - MANAGED_SERVICES_ATTESTATION

            >>> await client.read(catalog='AWS', identifier='cc-4fj3bd2o3vb91')
            Example for GetChannelContract - CANCELED

            >>> await client.read(catalog='AWS', identifier='cc-9xq4rt6w2zp81')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_channel.types.get_channel_contract_request.GetChannelContractRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_channel.types.get_channel_contract_response.GetChannelContractResponse"
        ]:
            import capo_partnercentral_channel._operations.partner_central_channel.get_channel_contract

            (
                output,
                http_response,
            ) = await capo_partnercentral_channel._operations.partner_central_channel.get_channel_contract.async_get_channel_contract(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_partnercentral_channel.types.get_channel_contract_response.GetChannelContractResponse",
        ) -> dict[str, Any]:
            import capo_partnercentral_channel.types.get_channel_contract_response

            return capo_partnercentral_channel.types.get_channel_contract_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("GetChannelContract", redact_output=_redact_output),
        )
        input_: capo_partnercentral_channel.types.get_channel_contract_request.GetChannelContractRequest = {
            "catalog": catalog,
            "identifier": identifier,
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
        catalog: "capo_partnercentral_channel.types.catalog.Catalog",
        contract_type: "capo_partnercentral_channel.types.channel_contract_type.ChannelContractType",
        config_overrides: Optional[AsyncPartnerCentralChannelClientConfig] = None,
        statuses: Optional[
            "capo_partnercentral_channel.types.channel_contract_status_filter_list.ChannelContractStatusFilterList"
        ] = None,
        contract_type_filters: Optional[
            "capo_partnercentral_channel.types.list_channel_contracts_type_filters.ListChannelContractsTypeFilters"
        ] = None,
        contract_type_sort: Optional[
            "capo_partnercentral_channel.types.list_channel_contracts_type_sort.ListChannelContractsTypeSort"
        ] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_partnercentral_channel.types.next_token.NextToken"
        ] = None,
    ) -> "capo_partnercentral_channel.types.list_channel_contracts_response.ListChannelContractsResponse":
        """<p>Lists channel contracts based on specified criteria.</p>

        Args:
            catalog (str): <p>The catalog identifier to filter channel contracts.</p>
            contract_type (capo_partnercentral_channel.types.channel_contract_type.ChannelContractType): <p>Filter results by contract type.</p>
            statuses (list[capo_partnercentral_channel.types.channel_contract_status.ChannelContractStatus], optional): <p>Filter results by channel contract status.</p>
            contract_type_filters (capo_partnercentral_channel.types.list_channel_contracts_type_filters.ListChannelContractsTypeFilters, optional): <p>Type-specific filters for channel contracts.</p>
            contract_type_sort (capo_partnercentral_channel.types.list_channel_contracts_type_sort.ListChannelContractsTypeSort, optional): <p>Type-specific sorting options for channel contracts.</p>
            max_results (int, optional): <p>The maximum number of results to return in a single call.</p>
            next_token (str, optional): <p>Token for retrieving the next page of results.</p>

        Raises:
            capo_partnercentral_channel.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions.</p>
            capo_partnercentral_channel.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request.</p>
            capo_partnercentral_channel.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_partnercentral_channel.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period.</p>
            capo_partnercentral_channel.errors.validation_exception.ValidationException: <p>The request failed validation due to invalid input parameters.</p>
            capo_partnercentral_channel.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example for ListChannelContracts - MANAGED_SERVICES_ATTESTATION

            >>> await client.list(catalog='AWS', contract_type='MANAGED_SERVICES_ATTESTATION', statuses=['PENDING'], contract_type_filters={'managedServicesAttestationTypeFilters': {'relationshipIdentifiers': ['rs-abc123def456g'], 'legalEntityNames': ['Example Partner Corp']}}, contract_type_sort={'managedServicesAttestationTypeSort': {'sortBy': 'UpdatedAt', 'sortOrder': 'Descending'}}, max_results=20)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_channel.types.list_channel_contracts_request.ListChannelContractsRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_channel.types.list_channel_contracts_response.ListChannelContractsResponse"
        ]:
            import capo_partnercentral_channel._operations.partner_central_channel.list_channel_contracts

            (
                output,
                http_response,
            ) = await capo_partnercentral_channel._operations.partner_central_channel.list_channel_contracts.async_list_channel_contracts(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_partnercentral_channel.types.list_channel_contracts_request.ListChannelContractsRequest",
        ) -> dict[str, Any]:
            import capo_partnercentral_channel.types.list_channel_contracts_request

            return capo_partnercentral_channel.types.list_channel_contracts_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_partnercentral_channel.types.list_channel_contracts_response.ListChannelContractsResponse",
        ) -> dict[str, Any]:
            import capo_partnercentral_channel.types.list_channel_contracts_response

            return capo_partnercentral_channel.types.list_channel_contracts_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "ListChannelContracts",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_partnercentral_channel.types.list_channel_contracts_request.ListChannelContractsRequest = {
            "catalog": catalog,
            "contract_type": contract_type,
        }
        if statuses is not None:
            input_["statuses"] = statuses
        if contract_type_filters is not None:
            input_["contract_type_filters"] = contract_type_filters
        if contract_type_sort is not None:
            input_["contract_type_sort"] = contract_type_sort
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

    async def cancel_channel_contract(
        self,
        *,
        catalog: "capo_partnercentral_channel.types.catalog.Catalog",
        identifier: "capo_partnercentral_channel.types.channel_contract_identifier.ChannelContractIdentifier",
        config_overrides: Optional[AsyncPartnerCentralChannelClientConfig] = None,
        reason: Optional[
            "capo_partnercentral_channel.types.cancellation_reason.CancellationReason"
        ] = None,
        client_token: Optional[
            "capo_partnercentral_channel.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_partnercentral_channel.types.cancel_channel_contract_response.CancelChannelContractResponse":
        """<p>Cancels a pending channel contract created within the last 30 days. A request for a channel contract that isn't PENDING, including one that is already CANCELED, fails with a ValidationException.</p>

        Args:
            catalog (str): <p>The catalog identifier for the channel contract.</p>
            identifier (str): <p>The unique identifier of the channel contract to cancel.</p>
            reason (str, optional): <p>The reason for canceling the channel contract. Later requests don't change or remove it.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier to ensure idempotency of the request.</p>

        Raises:
            capo_partnercentral_channel.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions.</p>
            capo_partnercentral_channel.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request.</p>
            capo_partnercentral_channel.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_partnercentral_channel.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period.</p>
            capo_partnercentral_channel.errors.validation_exception.ValidationException: <p>The request failed validation due to invalid input parameters.</p>
            capo_partnercentral_channel.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource.</p>
            capo_partnercentral_channel.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example for CancelChannelContract

            >>> await client.cancel_channel_contract(catalog='AWS', identifier='cc-4fj3bd2o3vb91', reason='No longer providing managed services for this customer', client_token='clientToken')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_channel.types.cancel_channel_contract_request.CancelChannelContractRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_channel.types.cancel_channel_contract_response.CancelChannelContractResponse"
        ]:
            import capo_partnercentral_channel._operations.partner_central_channel.cancel_channel_contract

            (
                output,
                http_response,
            ) = await capo_partnercentral_channel._operations.partner_central_channel.cancel_channel_contract.async_cancel_channel_contract(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("CancelChannelContract")
        )
        input_: capo_partnercentral_channel.types.cancel_channel_contract_request.CancelChannelContractRequest = {
            "catalog": catalog,
            "identifier": identifier,
        }
        if reason is not None:
            input_["reason"] = reason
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
