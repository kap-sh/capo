from __future__ import annotations

import uuid
from typing import TYPE_CHECKING, Any, Optional

from capo_partnercentral_selling._services._pipeline import (
    AsyncOperationRequest,
    AsyncOperationResponse,
    OperationLogging,
    OperationRequest,
    OperationResponse,
    aexecute_pipeline,
    execute_pipeline,
)

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.aggregation_request_list
    import capo_partnercentral_selling.types.catalog_identifier
    import capo_partnercentral_selling.types.client_token
    import capo_partnercentral_selling.types.create_customer_account_request
    import capo_partnercentral_selling.types.create_customer_account_response
    import capo_partnercentral_selling.types.customer_account_arn_or_identifier
    import capo_partnercentral_selling.types.customer_account_data
    import capo_partnercentral_selling.types.customer_account_sort
    import capo_partnercentral_selling.types.customer_account_summary
    import capo_partnercentral_selling.types.customer_account_tag_list
    import capo_partnercentral_selling.types.date_time
    import capo_partnercentral_selling.types.delete_customer_account_request
    import capo_partnercentral_selling.types.delete_customer_account_response
    import capo_partnercentral_selling.types.filter
    import capo_partnercentral_selling.types.get_customer_account_request
    import capo_partnercentral_selling.types.get_customer_account_response
    import capo_partnercentral_selling.types.get_customer_account_statistics_request
    import capo_partnercentral_selling.types.get_customer_account_statistics_response
    import capo_partnercentral_selling.types.next_token
    import capo_partnercentral_selling.types.partner_account_identifier
    import capo_partnercentral_selling.types.search_customer_accounts_request
    import capo_partnercentral_selling.types.search_customer_accounts_response
    import capo_partnercentral_selling.types.update_customer_account_request
    import capo_partnercentral_selling.types.update_customer_account_response
    from capo_partnercentral_selling._services.async_partner_central_selling import (
        AsyncPartnerCentralSellingClient,
        AsyncPartnerCentralSellingClientConfig,
    )
    from capo_partnercentral_selling._services.partner_central_selling import (
        PartnerCentralSellingClient,
        PartnerCentralSellingClientConfig,
    )


class CustomerAccount:
    def __init__(self, service: PartnerCentralSellingClient) -> None:
        self._service = service

    def create(
        self,
        *,
        catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier",
        account: "capo_partnercentral_selling.types.customer_account_data.CustomerAccountData",
        config_overrides: Optional[PartnerCentralSellingClientConfig] = None,
        partner_account_identifier: Optional[
            "capo_partnercentral_selling.types.partner_account_identifier.PartnerAccountIdentifier"
        ] = None,
        tags: Optional[
            "capo_partnercentral_selling.types.customer_account_tag_list.CustomerAccountTagList"
        ] = None,
        client_token: Optional[
            "capo_partnercentral_selling.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_partnercentral_selling.types.create_customer_account_response.CreateCustomerAccountResponse":
        """<p>Use <code>CreateCustomerAccount</code> to map a customer account from your records to an AWS customer. Provide details about the customer, such as the company name and website. AWS then matches the account to a customer and adds enrichment information about it.</p> <p>Matching runs asynchronously. The response returns the new customer account with a status of <code>PENDING</code>. Use <code>GetCustomerAccount</code> to check the result and read the enrichment information.</p>

        Args:
            catalog (str): <p>Specifies the catalog for the request. Valid values:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>
            account (capo_partnercentral_selling.types.customer_account_data.CustomerAccountData): <p>Specifies the details of the customer, such as the company name, website, and address. AWS uses these details to match the account to a customer.</p>
            partner_account_identifier (str, optional): <p>Specifies your own identifier for the customer account, such as the account ID in your CRM system. Use it to correlate the customer account with your records.</p>
            tags (list[capo_partnercentral_selling.types.tag.Tag], optional): <p>Specifies the tags to add to the customer account. Each tag is a key-value pair.</p>
            client_token (str, optional): <p>Specifies a unique, case-sensitive identifier that you provide to make the request idempotent. If you retry a request with the same token, the operation returns the result of the original request instead of creating another customer account.</p>

        Raises:
            capo_partnercentral_selling.errors.access_denied_exception.AccessDeniedException: <p>This error occurs when you don't have permission to perform the requested action.</p> <p>You don’t have access to this action or resource. Review IAM policies or contact your AWS administrator for assistance.</p>
            capo_partnercentral_selling.errors.conflict_exception.ConflictException: <p>This error occurs when the request can’t be processed due to a conflict with the target resource's current state, which could result from updating or deleting the resource.</p> <p>Suggested action: Fetch the latest state of the resource, verify the state, and retry the request.</p>
            capo_partnercentral_selling.errors.internal_server_exception.InternalServerException: <p>This error occurs when the specified resource can’t be found or doesn't exist. Resource ID and type might be incorrect.</p> <p>Suggested action: This is usually a transient error. Retry after the provided retry delay or a short interval. If the problem persists, contact AWS support.</p>
            capo_partnercentral_selling.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>This error occurs when the request would cause a service quota to be exceeded. Service quotas represent the maximum allowed use of a specific resource, and this error indicates that the request would surpass that limit.</p> <p>Suggested action: Review the <a href="https://docs.aws.amazon.com/partner-central/latest/selling-api/quotas.html">Quotas</a> for the resource, and either reduce usage or request a quota increase.</p>
            capo_partnercentral_selling.errors.throttling_exception.ThrottlingException: <p>This error occurs when there are too many requests sent. Review the provided quotas and adapt your usage to avoid throttling.</p> <p>This error occurs when there are too many requests sent. Review the provided <a href="https://docs.aws.amazon.com/partner-central/latest/selling-api/quotas.html">Quotas</a> and retry after the provided delay.</p>
            capo_partnercentral_selling.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service or business validation rules.</p> <p>Suggested action: Review the error message, including the failed fields and reasons, to correct the request payload.</p>
            capo_partnercentral_selling.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_partnercentral_selling.types.create_customer_account_request.CreateCustomerAccountRequest]",
        ) -> OperationResponse[
            "capo_partnercentral_selling.types.create_customer_account_response.CreateCustomerAccountResponse"
        ]:
            import capo_partnercentral_selling._operations.aws_partner_central_selling.create_customer_account

            output, http_response = (
                capo_partnercentral_selling._operations.aws_partner_central_selling.create_customer_account.create_customer_account(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_partnercentral_selling.types.create_customer_account_request.CreateCustomerAccountRequest",
        ) -> dict[str, Any]:
            import capo_partnercentral_selling.types.create_customer_account_request

            return capo_partnercentral_selling.types.create_customer_account_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("CreateCustomerAccount", redact_input=_redact_input),
        )
        input_: capo_partnercentral_selling.types.create_customer_account_request.CreateCustomerAccountRequest = {
            "catalog": catalog,
            "account": account,
        }
        if partner_account_identifier is not None:
            input_["partner_account_identifier"] = partner_account_identifier
        if tags is not None:
            input_["tags"] = tags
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

    def read(
        self,
        *,
        catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier",
        identifier: "capo_partnercentral_selling.types.customer_account_arn_or_identifier.CustomerAccountArnOrIdentifier",
        config_overrides: Optional[PartnerCentralSellingClientConfig] = None,
    ) -> "capo_partnercentral_selling.types.get_customer_account_response.GetCustomerAccountResponse":
        """<p>Use <code>GetCustomerAccount</code> to retrieve the details of a customer account, including the customer information that you provided, the enrichment status, and the enrichment information that AWS provides when the status is <code>ENRICHED</code>.</p>

        Args:
            catalog (str): <p>Specifies the catalog for the request. Valid values:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>
            identifier (str): <p>Specifies the ARN or the identifier of the customer account.</p>

        Raises:
            capo_partnercentral_selling.errors.access_denied_exception.AccessDeniedException: <p>This error occurs when you don't have permission to perform the requested action.</p> <p>You don’t have access to this action or resource. Review IAM policies or contact your AWS administrator for assistance.</p>
            capo_partnercentral_selling.errors.internal_server_exception.InternalServerException: <p>This error occurs when the specified resource can’t be found or doesn't exist. Resource ID and type might be incorrect.</p> <p>Suggested action: This is usually a transient error. Retry after the provided retry delay or a short interval. If the problem persists, contact AWS support.</p>
            capo_partnercentral_selling.errors.resource_not_found_exception.ResourceNotFoundException: <p>This error occurs when the specified resource can't be found. The resource might not exist, or isn't visible with the current credentials.</p> <p>Suggested action: Verify that the resource ID is correct and the resource is in the expected AWS region. Check IAM permissions for accessing the resource.</p>
            capo_partnercentral_selling.errors.throttling_exception.ThrottlingException: <p>This error occurs when there are too many requests sent. Review the provided quotas and adapt your usage to avoid throttling.</p> <p>This error occurs when there are too many requests sent. Review the provided <a href="https://docs.aws.amazon.com/partner-central/latest/selling-api/quotas.html">Quotas</a> and retry after the provided delay.</p>
            capo_partnercentral_selling.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service or business validation rules.</p> <p>Suggested action: Review the error message, including the failed fields and reasons, to correct the request payload.</p>
            capo_partnercentral_selling.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_partnercentral_selling.types.get_customer_account_request.GetCustomerAccountRequest]",
        ) -> OperationResponse[
            "capo_partnercentral_selling.types.get_customer_account_response.GetCustomerAccountResponse"
        ]:
            import capo_partnercentral_selling._operations.aws_partner_central_selling.get_customer_account

            output, http_response = (
                capo_partnercentral_selling._operations.aws_partner_central_selling.get_customer_account.get_customer_account(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_partnercentral_selling.types.get_customer_account_response.GetCustomerAccountResponse",
        ) -> dict[str, Any]:
            import capo_partnercentral_selling.types.get_customer_account_response

            return capo_partnercentral_selling.types.get_customer_account_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("GetCustomerAccount", redact_output=_redact_output),
        )
        input_: capo_partnercentral_selling.types.get_customer_account_request.GetCustomerAccountRequest = {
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

    def update(
        self,
        *,
        catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier",
        identifier: "capo_partnercentral_selling.types.customer_account_arn_or_identifier.CustomerAccountArnOrIdentifier",
        account: "capo_partnercentral_selling.types.customer_account_data.CustomerAccountData",
        last_modified_date: "capo_partnercentral_selling.types.date_time.DateTime",
        config_overrides: Optional[PartnerCentralSellingClientConfig] = None,
        partner_account_identifier: Optional[
            "capo_partnercentral_selling.types.partner_account_identifier.PartnerAccountIdentifier"
        ] = None,
    ) -> "capo_partnercentral_selling.types.update_customer_account_response.UpdateCustomerAccountResponse":
        """<p>Use <code>UpdateCustomerAccount</code> to replace the customer information on an existing customer account. AWS matches the account again with the updated information.</p> <p>To prevent concurrent changes from overwriting each other, specify the <code>LastModifiedDate</code> value that you last read for the account. If the account changed since then, the request fails with a <code>ConflictException</code>.</p>

        Args:
            catalog (str): <p>Specifies the catalog for the request. Valid values:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>
            identifier (str): <p>Specifies the ARN or the identifier of the customer account.</p>
            account (capo_partnercentral_selling.types.customer_account_data.CustomerAccountData): <p>Specifies the complete, updated details of the customer. These details replace the existing details on the customer account.</p>
            partner_account_identifier (str, optional): <p>Specifies your own identifier for the customer account, such as the account ID in your CRM system. Use it to correlate the customer account with your records.</p>
            last_modified_date (datetime.datetime): <p>Specifies the <code>LastModifiedDate</code> of the customer account as you last read it. If it doesn't match the current value, the request fails with a <code>ConflictException</code>.</p>

        Raises:
            capo_partnercentral_selling.errors.access_denied_exception.AccessDeniedException: <p>This error occurs when you don't have permission to perform the requested action.</p> <p>You don’t have access to this action or resource. Review IAM policies or contact your AWS administrator for assistance.</p>
            capo_partnercentral_selling.errors.conflict_exception.ConflictException: <p>This error occurs when the request can’t be processed due to a conflict with the target resource's current state, which could result from updating or deleting the resource.</p> <p>Suggested action: Fetch the latest state of the resource, verify the state, and retry the request.</p>
            capo_partnercentral_selling.errors.internal_server_exception.InternalServerException: <p>This error occurs when the specified resource can’t be found or doesn't exist. Resource ID and type might be incorrect.</p> <p>Suggested action: This is usually a transient error. Retry after the provided retry delay or a short interval. If the problem persists, contact AWS support.</p>
            capo_partnercentral_selling.errors.resource_not_found_exception.ResourceNotFoundException: <p>This error occurs when the specified resource can't be found. The resource might not exist, or isn't visible with the current credentials.</p> <p>Suggested action: Verify that the resource ID is correct and the resource is in the expected AWS region. Check IAM permissions for accessing the resource.</p>
            capo_partnercentral_selling.errors.throttling_exception.ThrottlingException: <p>This error occurs when there are too many requests sent. Review the provided quotas and adapt your usage to avoid throttling.</p> <p>This error occurs when there are too many requests sent. Review the provided <a href="https://docs.aws.amazon.com/partner-central/latest/selling-api/quotas.html">Quotas</a> and retry after the provided delay.</p>
            capo_partnercentral_selling.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service or business validation rules.</p> <p>Suggested action: Review the error message, including the failed fields and reasons, to correct the request payload.</p>
            capo_partnercentral_selling.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_partnercentral_selling.types.update_customer_account_request.UpdateCustomerAccountRequest]",
        ) -> OperationResponse[
            "capo_partnercentral_selling.types.update_customer_account_response.UpdateCustomerAccountResponse"
        ]:
            import capo_partnercentral_selling._operations.aws_partner_central_selling.update_customer_account

            output, http_response = (
                capo_partnercentral_selling._operations.aws_partner_central_selling.update_customer_account.update_customer_account(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_partnercentral_selling.types.update_customer_account_request.UpdateCustomerAccountRequest",
        ) -> dict[str, Any]:
            import capo_partnercentral_selling.types.update_customer_account_request

            return capo_partnercentral_selling.types.update_customer_account_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("UpdateCustomerAccount", redact_input=_redact_input),
        )
        input_: capo_partnercentral_selling.types.update_customer_account_request.UpdateCustomerAccountRequest = {
            "catalog": catalog,
            "identifier": identifier,
            "account": account,
            "last_modified_date": last_modified_date,
        }
        if partner_account_identifier is not None:
            input_["partner_account_identifier"] = partner_account_identifier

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
        catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier",
        identifier: "capo_partnercentral_selling.types.customer_account_arn_or_identifier.CustomerAccountArnOrIdentifier",
        config_overrides: Optional[PartnerCentralSellingClientConfig] = None,
    ) -> "capo_partnercentral_selling.types.delete_customer_account_response.DeleteCustomerAccountResponse":
        """<p>Use <code>DeleteCustomerAccount</code> to delete a customer account. This operation is idempotent. Deleting a customer account that was already deleted succeeds.</p>

        Args:
            catalog (str): <p>Specifies the catalog for the request. Valid values:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>
            identifier (str): <p>Specifies the ARN or the identifier of the customer account.</p>

        Raises:
            capo_partnercentral_selling.errors.access_denied_exception.AccessDeniedException: <p>This error occurs when you don't have permission to perform the requested action.</p> <p>You don’t have access to this action or resource. Review IAM policies or contact your AWS administrator for assistance.</p>
            capo_partnercentral_selling.errors.internal_server_exception.InternalServerException: <p>This error occurs when the specified resource can’t be found or doesn't exist. Resource ID and type might be incorrect.</p> <p>Suggested action: This is usually a transient error. Retry after the provided retry delay or a short interval. If the problem persists, contact AWS support.</p>
            capo_partnercentral_selling.errors.throttling_exception.ThrottlingException: <p>This error occurs when there are too many requests sent. Review the provided quotas and adapt your usage to avoid throttling.</p> <p>This error occurs when there are too many requests sent. Review the provided <a href="https://docs.aws.amazon.com/partner-central/latest/selling-api/quotas.html">Quotas</a> and retry after the provided delay.</p>
            capo_partnercentral_selling.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service or business validation rules.</p> <p>Suggested action: Review the error message, including the failed fields and reasons, to correct the request payload.</p>
            capo_partnercentral_selling.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_partnercentral_selling.types.delete_customer_account_request.DeleteCustomerAccountRequest]",
        ) -> OperationResponse[
            "capo_partnercentral_selling.types.delete_customer_account_response.DeleteCustomerAccountResponse"
        ]:
            import capo_partnercentral_selling._operations.aws_partner_central_selling.delete_customer_account

            output, http_response = (
                capo_partnercentral_selling._operations.aws_partner_central_selling.delete_customer_account.delete_customer_account(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteCustomerAccount")
        )
        input_: capo_partnercentral_selling.types.delete_customer_account_request.DeleteCustomerAccountRequest = {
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
        catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier",
        config_overrides: Optional[PartnerCentralSellingClientConfig] = None,
        filter: Optional["capo_partnercentral_selling.types.filter.Filter"] = None,
        sort: Optional[
            "capo_partnercentral_selling.types.customer_account_sort.CustomerAccountSort"
        ] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_partnercentral_selling.types.next_token.NextToken"
        ] = None,
    ) -> "capo_partnercentral_selling.types.search_customer_accounts_response.SearchCustomerAccountsResponse":
        """<p>Use <code>SearchCustomerAccounts</code> to find customer accounts in the specified catalog. You can filter the results by fields such as enrichment status, industry, geography, and creation date, and sort them by company name, date, or score.</p> <p>Results are paginated. Use <code>NextToken</code> to retrieve additional results.</p>

        Args:
            catalog (str): <p>Specifies the catalog for the request. Valid values:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>
            filter (capo_partnercentral_selling.types.filter.Filter, optional): <p>Specifies a filter tree that narrows the customer accounts. Each node either combines child filters or compares a single field to a value.</p>
            sort (capo_partnercentral_selling.types.customer_account_sort.CustomerAccountSort, optional): <p>Specifies the field and direction used to sort the results.</p>
            max_results (int, optional): <p>Specifies the maximum number of results to return in a single call. Use this value together with <code>NextToken</code> to control pagination.</p>
            next_token (str, optional): <p>Specifies the token for the next page of results. Use the <code>NextToken</code> value from a previous response to retrieve the next page.</p>

        Raises:
            capo_partnercentral_selling.errors.access_denied_exception.AccessDeniedException: <p>This error occurs when you don't have permission to perform the requested action.</p> <p>You don’t have access to this action or resource. Review IAM policies or contact your AWS administrator for assistance.</p>
            capo_partnercentral_selling.errors.internal_server_exception.InternalServerException: <p>This error occurs when the specified resource can’t be found or doesn't exist. Resource ID and type might be incorrect.</p> <p>Suggested action: This is usually a transient error. Retry after the provided retry delay or a short interval. If the problem persists, contact AWS support.</p>
            capo_partnercentral_selling.errors.throttling_exception.ThrottlingException: <p>This error occurs when there are too many requests sent. Review the provided quotas and adapt your usage to avoid throttling.</p> <p>This error occurs when there are too many requests sent. Review the provided <a href="https://docs.aws.amazon.com/partner-central/latest/selling-api/quotas.html">Quotas</a> and retry after the provided delay.</p>
            capo_partnercentral_selling.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service or business validation rules.</p> <p>Suggested action: Review the error message, including the failed fields and reasons, to correct the request payload.</p>
            capo_partnercentral_selling.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_partnercentral_selling.types.search_customer_accounts_request.SearchCustomerAccountsRequest]",
        ) -> OperationResponse[
            "capo_partnercentral_selling.types.search_customer_accounts_response.SearchCustomerAccountsResponse"
        ]:
            import capo_partnercentral_selling._operations.aws_partner_central_selling.search_customer_accounts

            output, http_response = (
                capo_partnercentral_selling._operations.aws_partner_central_selling.search_customer_accounts.search_customer_accounts(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_partnercentral_selling.types.search_customer_accounts_response.SearchCustomerAccountsResponse",
        ) -> dict[str, Any]:
            import capo_partnercentral_selling.types.search_customer_accounts_response

            return capo_partnercentral_selling.types.search_customer_accounts_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("SearchCustomerAccounts", redact_output=_redact_output),
        )
        input_: capo_partnercentral_selling.types.search_customer_accounts_request.SearchCustomerAccountsRequest = {
            "catalog": catalog
        }
        if filter is not None:
            input_["filter"] = filter
        if sort is not None:
            input_["sort"] = sort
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

    def get_customer_account_statistics(
        self,
        *,
        catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier",
        config_overrides: Optional[PartnerCentralSellingClientConfig] = None,
        filter: Optional["capo_partnercentral_selling.types.filter.Filter"] = None,
        aggregations: Optional[
            "capo_partnercentral_selling.types.aggregation_request_list.AggregationRequestList"
        ] = None,
        include_missing: Optional[bool] = None,
    ) -> "capo_partnercentral_selling.types.get_customer_account_statistics_response.GetCustomerAccountStatisticsResponse":
        """<p>Use <code>GetCustomerAccountStatistics</code> to count your customer accounts and group them by fields such as industry, geography, or enrichment status. You can use the same filters as <code>SearchCustomerAccounts</code>.</p>

        Args:
            catalog (str): <p>Specifies the catalog for the request. Valid values:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>
            filter (capo_partnercentral_selling.types.filter.Filter, optional): <p>Specifies a filter tree that narrows the customer accounts. Each node either combines child filters or compares a single field to a value. If you omit this field, the statistics cover all of your customer accounts.</p>
            aggregations (list[capo_partnercentral_selling.types.aggregation_request.AggregationRequest], optional): <p>Specifies how to group the customer accounts. Each aggregation returns the number of accounts for each value of a field.</p>
            include_missing (bool, optional): <p>Specifies whether to include a group for customer accounts that have no value for the grouped field.</p>

        Raises:
            capo_partnercentral_selling.errors.access_denied_exception.AccessDeniedException: <p>This error occurs when you don't have permission to perform the requested action.</p> <p>You don’t have access to this action or resource. Review IAM policies or contact your AWS administrator for assistance.</p>
            capo_partnercentral_selling.errors.internal_server_exception.InternalServerException: <p>This error occurs when the specified resource can’t be found or doesn't exist. Resource ID and type might be incorrect.</p> <p>Suggested action: This is usually a transient error. Retry after the provided retry delay or a short interval. If the problem persists, contact AWS support.</p>
            capo_partnercentral_selling.errors.throttling_exception.ThrottlingException: <p>This error occurs when there are too many requests sent. Review the provided quotas and adapt your usage to avoid throttling.</p> <p>This error occurs when there are too many requests sent. Review the provided <a href="https://docs.aws.amazon.com/partner-central/latest/selling-api/quotas.html">Quotas</a> and retry after the provided delay.</p>
            capo_partnercentral_selling.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service or business validation rules.</p> <p>Suggested action: Review the error message, including the failed fields and reasons, to correct the request payload.</p>
            capo_partnercentral_selling.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_partnercentral_selling.types.get_customer_account_statistics_request.GetCustomerAccountStatisticsRequest]",
        ) -> OperationResponse[
            "capo_partnercentral_selling.types.get_customer_account_statistics_response.GetCustomerAccountStatisticsResponse"
        ]:
            import capo_partnercentral_selling._operations.aws_partner_central_selling.get_customer_account_statistics

            output, http_response = (
                capo_partnercentral_selling._operations.aws_partner_central_selling.get_customer_account_statistics.get_customer_account_statistics(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetCustomerAccountStatistics")
        )
        input_: capo_partnercentral_selling.types.get_customer_account_statistics_request.GetCustomerAccountStatisticsRequest = {
            "catalog": catalog
        }
        if filter is not None:
            input_["filter"] = filter
        if aggregations is not None:
            input_["aggregations"] = aggregations
        if include_missing is not None:
            input_["include_missing"] = include_missing

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output


class AsyncCustomerAccount:
    def __init__(self, service: AsyncPartnerCentralSellingClient) -> None:
        self._service = service

    async def create(
        self,
        *,
        catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier",
        account: "capo_partnercentral_selling.types.customer_account_data.CustomerAccountData",
        config_overrides: Optional[AsyncPartnerCentralSellingClientConfig] = None,
        partner_account_identifier: Optional[
            "capo_partnercentral_selling.types.partner_account_identifier.PartnerAccountIdentifier"
        ] = None,
        tags: Optional[
            "capo_partnercentral_selling.types.customer_account_tag_list.CustomerAccountTagList"
        ] = None,
        client_token: Optional[
            "capo_partnercentral_selling.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_partnercentral_selling.types.create_customer_account_response.CreateCustomerAccountResponse":
        """<p>Use <code>CreateCustomerAccount</code> to map a customer account from your records to an AWS customer. Provide details about the customer, such as the company name and website. AWS then matches the account to a customer and adds enrichment information about it.</p> <p>Matching runs asynchronously. The response returns the new customer account with a status of <code>PENDING</code>. Use <code>GetCustomerAccount</code> to check the result and read the enrichment information.</p>

        Args:
            catalog (str): <p>Specifies the catalog for the request. Valid values:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>
            account (capo_partnercentral_selling.types.customer_account_data.CustomerAccountData): <p>Specifies the details of the customer, such as the company name, website, and address. AWS uses these details to match the account to a customer.</p>
            partner_account_identifier (str, optional): <p>Specifies your own identifier for the customer account, such as the account ID in your CRM system. Use it to correlate the customer account with your records.</p>
            tags (list[capo_partnercentral_selling.types.tag.Tag], optional): <p>Specifies the tags to add to the customer account. Each tag is a key-value pair.</p>
            client_token (str, optional): <p>Specifies a unique, case-sensitive identifier that you provide to make the request idempotent. If you retry a request with the same token, the operation returns the result of the original request instead of creating another customer account.</p>

        Raises:
            capo_partnercentral_selling.errors.access_denied_exception.AccessDeniedException: <p>This error occurs when you don't have permission to perform the requested action.</p> <p>You don’t have access to this action or resource. Review IAM policies or contact your AWS administrator for assistance.</p>
            capo_partnercentral_selling.errors.conflict_exception.ConflictException: <p>This error occurs when the request can’t be processed due to a conflict with the target resource's current state, which could result from updating or deleting the resource.</p> <p>Suggested action: Fetch the latest state of the resource, verify the state, and retry the request.</p>
            capo_partnercentral_selling.errors.internal_server_exception.InternalServerException: <p>This error occurs when the specified resource can’t be found or doesn't exist. Resource ID and type might be incorrect.</p> <p>Suggested action: This is usually a transient error. Retry after the provided retry delay or a short interval. If the problem persists, contact AWS support.</p>
            capo_partnercentral_selling.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>This error occurs when the request would cause a service quota to be exceeded. Service quotas represent the maximum allowed use of a specific resource, and this error indicates that the request would surpass that limit.</p> <p>Suggested action: Review the <a href="https://docs.aws.amazon.com/partner-central/latest/selling-api/quotas.html">Quotas</a> for the resource, and either reduce usage or request a quota increase.</p>
            capo_partnercentral_selling.errors.throttling_exception.ThrottlingException: <p>This error occurs when there are too many requests sent. Review the provided quotas and adapt your usage to avoid throttling.</p> <p>This error occurs when there are too many requests sent. Review the provided <a href="https://docs.aws.amazon.com/partner-central/latest/selling-api/quotas.html">Quotas</a> and retry after the provided delay.</p>
            capo_partnercentral_selling.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service or business validation rules.</p> <p>Suggested action: Review the error message, including the failed fields and reasons, to correct the request payload.</p>
            capo_partnercentral_selling.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_selling.types.create_customer_account_request.CreateCustomerAccountRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_selling.types.create_customer_account_response.CreateCustomerAccountResponse"
        ]:
            import capo_partnercentral_selling._operations.aws_partner_central_selling.create_customer_account

            (
                output,
                http_response,
            ) = await capo_partnercentral_selling._operations.aws_partner_central_selling.create_customer_account.async_create_customer_account(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_partnercentral_selling.types.create_customer_account_request.CreateCustomerAccountRequest",
        ) -> dict[str, Any]:
            import capo_partnercentral_selling.types.create_customer_account_request

            return capo_partnercentral_selling.types.create_customer_account_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("CreateCustomerAccount", redact_input=_redact_input),
        )
        input_: capo_partnercentral_selling.types.create_customer_account_request.CreateCustomerAccountRequest = {
            "catalog": catalog,
            "account": account,
        }
        if partner_account_identifier is not None:
            input_["partner_account_identifier"] = partner_account_identifier
        if tags is not None:
            input_["tags"] = tags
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

    async def read(
        self,
        *,
        catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier",
        identifier: "capo_partnercentral_selling.types.customer_account_arn_or_identifier.CustomerAccountArnOrIdentifier",
        config_overrides: Optional[AsyncPartnerCentralSellingClientConfig] = None,
    ) -> "capo_partnercentral_selling.types.get_customer_account_response.GetCustomerAccountResponse":
        """<p>Use <code>GetCustomerAccount</code> to retrieve the details of a customer account, including the customer information that you provided, the enrichment status, and the enrichment information that AWS provides when the status is <code>ENRICHED</code>.</p>

        Args:
            catalog (str): <p>Specifies the catalog for the request. Valid values:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>
            identifier (str): <p>Specifies the ARN or the identifier of the customer account.</p>

        Raises:
            capo_partnercentral_selling.errors.access_denied_exception.AccessDeniedException: <p>This error occurs when you don't have permission to perform the requested action.</p> <p>You don’t have access to this action or resource. Review IAM policies or contact your AWS administrator for assistance.</p>
            capo_partnercentral_selling.errors.internal_server_exception.InternalServerException: <p>This error occurs when the specified resource can’t be found or doesn't exist. Resource ID and type might be incorrect.</p> <p>Suggested action: This is usually a transient error. Retry after the provided retry delay or a short interval. If the problem persists, contact AWS support.</p>
            capo_partnercentral_selling.errors.resource_not_found_exception.ResourceNotFoundException: <p>This error occurs when the specified resource can't be found. The resource might not exist, or isn't visible with the current credentials.</p> <p>Suggested action: Verify that the resource ID is correct and the resource is in the expected AWS region. Check IAM permissions for accessing the resource.</p>
            capo_partnercentral_selling.errors.throttling_exception.ThrottlingException: <p>This error occurs when there are too many requests sent. Review the provided quotas and adapt your usage to avoid throttling.</p> <p>This error occurs when there are too many requests sent. Review the provided <a href="https://docs.aws.amazon.com/partner-central/latest/selling-api/quotas.html">Quotas</a> and retry after the provided delay.</p>
            capo_partnercentral_selling.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service or business validation rules.</p> <p>Suggested action: Review the error message, including the failed fields and reasons, to correct the request payload.</p>
            capo_partnercentral_selling.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_selling.types.get_customer_account_request.GetCustomerAccountRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_selling.types.get_customer_account_response.GetCustomerAccountResponse"
        ]:
            import capo_partnercentral_selling._operations.aws_partner_central_selling.get_customer_account

            (
                output,
                http_response,
            ) = await capo_partnercentral_selling._operations.aws_partner_central_selling.get_customer_account.async_get_customer_account(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_partnercentral_selling.types.get_customer_account_response.GetCustomerAccountResponse",
        ) -> dict[str, Any]:
            import capo_partnercentral_selling.types.get_customer_account_response

            return capo_partnercentral_selling.types.get_customer_account_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("GetCustomerAccount", redact_output=_redact_output),
        )
        input_: capo_partnercentral_selling.types.get_customer_account_request.GetCustomerAccountRequest = {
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

    async def update(
        self,
        *,
        catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier",
        identifier: "capo_partnercentral_selling.types.customer_account_arn_or_identifier.CustomerAccountArnOrIdentifier",
        account: "capo_partnercentral_selling.types.customer_account_data.CustomerAccountData",
        last_modified_date: "capo_partnercentral_selling.types.date_time.DateTime",
        config_overrides: Optional[AsyncPartnerCentralSellingClientConfig] = None,
        partner_account_identifier: Optional[
            "capo_partnercentral_selling.types.partner_account_identifier.PartnerAccountIdentifier"
        ] = None,
    ) -> "capo_partnercentral_selling.types.update_customer_account_response.UpdateCustomerAccountResponse":
        """<p>Use <code>UpdateCustomerAccount</code> to replace the customer information on an existing customer account. AWS matches the account again with the updated information.</p> <p>To prevent concurrent changes from overwriting each other, specify the <code>LastModifiedDate</code> value that you last read for the account. If the account changed since then, the request fails with a <code>ConflictException</code>.</p>

        Args:
            catalog (str): <p>Specifies the catalog for the request. Valid values:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>
            identifier (str): <p>Specifies the ARN or the identifier of the customer account.</p>
            account (capo_partnercentral_selling.types.customer_account_data.CustomerAccountData): <p>Specifies the complete, updated details of the customer. These details replace the existing details on the customer account.</p>
            partner_account_identifier (str, optional): <p>Specifies your own identifier for the customer account, such as the account ID in your CRM system. Use it to correlate the customer account with your records.</p>
            last_modified_date (datetime.datetime): <p>Specifies the <code>LastModifiedDate</code> of the customer account as you last read it. If it doesn't match the current value, the request fails with a <code>ConflictException</code>.</p>

        Raises:
            capo_partnercentral_selling.errors.access_denied_exception.AccessDeniedException: <p>This error occurs when you don't have permission to perform the requested action.</p> <p>You don’t have access to this action or resource. Review IAM policies or contact your AWS administrator for assistance.</p>
            capo_partnercentral_selling.errors.conflict_exception.ConflictException: <p>This error occurs when the request can’t be processed due to a conflict with the target resource's current state, which could result from updating or deleting the resource.</p> <p>Suggested action: Fetch the latest state of the resource, verify the state, and retry the request.</p>
            capo_partnercentral_selling.errors.internal_server_exception.InternalServerException: <p>This error occurs when the specified resource can’t be found or doesn't exist. Resource ID and type might be incorrect.</p> <p>Suggested action: This is usually a transient error. Retry after the provided retry delay or a short interval. If the problem persists, contact AWS support.</p>
            capo_partnercentral_selling.errors.resource_not_found_exception.ResourceNotFoundException: <p>This error occurs when the specified resource can't be found. The resource might not exist, or isn't visible with the current credentials.</p> <p>Suggested action: Verify that the resource ID is correct and the resource is in the expected AWS region. Check IAM permissions for accessing the resource.</p>
            capo_partnercentral_selling.errors.throttling_exception.ThrottlingException: <p>This error occurs when there are too many requests sent. Review the provided quotas and adapt your usage to avoid throttling.</p> <p>This error occurs when there are too many requests sent. Review the provided <a href="https://docs.aws.amazon.com/partner-central/latest/selling-api/quotas.html">Quotas</a> and retry after the provided delay.</p>
            capo_partnercentral_selling.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service or business validation rules.</p> <p>Suggested action: Review the error message, including the failed fields and reasons, to correct the request payload.</p>
            capo_partnercentral_selling.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_selling.types.update_customer_account_request.UpdateCustomerAccountRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_selling.types.update_customer_account_response.UpdateCustomerAccountResponse"
        ]:
            import capo_partnercentral_selling._operations.aws_partner_central_selling.update_customer_account

            (
                output,
                http_response,
            ) = await capo_partnercentral_selling._operations.aws_partner_central_selling.update_customer_account.async_update_customer_account(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_partnercentral_selling.types.update_customer_account_request.UpdateCustomerAccountRequest",
        ) -> dict[str, Any]:
            import capo_partnercentral_selling.types.update_customer_account_request

            return capo_partnercentral_selling.types.update_customer_account_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("UpdateCustomerAccount", redact_input=_redact_input),
        )
        input_: capo_partnercentral_selling.types.update_customer_account_request.UpdateCustomerAccountRequest = {
            "catalog": catalog,
            "identifier": identifier,
            "account": account,
            "last_modified_date": last_modified_date,
        }
        if partner_account_identifier is not None:
            input_["partner_account_identifier"] = partner_account_identifier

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
        catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier",
        identifier: "capo_partnercentral_selling.types.customer_account_arn_or_identifier.CustomerAccountArnOrIdentifier",
        config_overrides: Optional[AsyncPartnerCentralSellingClientConfig] = None,
    ) -> "capo_partnercentral_selling.types.delete_customer_account_response.DeleteCustomerAccountResponse":
        """<p>Use <code>DeleteCustomerAccount</code> to delete a customer account. This operation is idempotent. Deleting a customer account that was already deleted succeeds.</p>

        Args:
            catalog (str): <p>Specifies the catalog for the request. Valid values:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>
            identifier (str): <p>Specifies the ARN or the identifier of the customer account.</p>

        Raises:
            capo_partnercentral_selling.errors.access_denied_exception.AccessDeniedException: <p>This error occurs when you don't have permission to perform the requested action.</p> <p>You don’t have access to this action or resource. Review IAM policies or contact your AWS administrator for assistance.</p>
            capo_partnercentral_selling.errors.internal_server_exception.InternalServerException: <p>This error occurs when the specified resource can’t be found or doesn't exist. Resource ID and type might be incorrect.</p> <p>Suggested action: This is usually a transient error. Retry after the provided retry delay or a short interval. If the problem persists, contact AWS support.</p>
            capo_partnercentral_selling.errors.throttling_exception.ThrottlingException: <p>This error occurs when there are too many requests sent. Review the provided quotas and adapt your usage to avoid throttling.</p> <p>This error occurs when there are too many requests sent. Review the provided <a href="https://docs.aws.amazon.com/partner-central/latest/selling-api/quotas.html">Quotas</a> and retry after the provided delay.</p>
            capo_partnercentral_selling.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service or business validation rules.</p> <p>Suggested action: Review the error message, including the failed fields and reasons, to correct the request payload.</p>
            capo_partnercentral_selling.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_selling.types.delete_customer_account_request.DeleteCustomerAccountRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_selling.types.delete_customer_account_response.DeleteCustomerAccountResponse"
        ]:
            import capo_partnercentral_selling._operations.aws_partner_central_selling.delete_customer_account

            (
                output,
                http_response,
            ) = await capo_partnercentral_selling._operations.aws_partner_central_selling.delete_customer_account.async_delete_customer_account(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteCustomerAccount")
        )
        input_: capo_partnercentral_selling.types.delete_customer_account_request.DeleteCustomerAccountRequest = {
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
        catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier",
        config_overrides: Optional[AsyncPartnerCentralSellingClientConfig] = None,
        filter: Optional["capo_partnercentral_selling.types.filter.Filter"] = None,
        sort: Optional[
            "capo_partnercentral_selling.types.customer_account_sort.CustomerAccountSort"
        ] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_partnercentral_selling.types.next_token.NextToken"
        ] = None,
    ) -> "capo_partnercentral_selling.types.search_customer_accounts_response.SearchCustomerAccountsResponse":
        """<p>Use <code>SearchCustomerAccounts</code> to find customer accounts in the specified catalog. You can filter the results by fields such as enrichment status, industry, geography, and creation date, and sort them by company name, date, or score.</p> <p>Results are paginated. Use <code>NextToken</code> to retrieve additional results.</p>

        Args:
            catalog (str): <p>Specifies the catalog for the request. Valid values:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>
            filter (capo_partnercentral_selling.types.filter.Filter, optional): <p>Specifies a filter tree that narrows the customer accounts. Each node either combines child filters or compares a single field to a value.</p>
            sort (capo_partnercentral_selling.types.customer_account_sort.CustomerAccountSort, optional): <p>Specifies the field and direction used to sort the results.</p>
            max_results (int, optional): <p>Specifies the maximum number of results to return in a single call. Use this value together with <code>NextToken</code> to control pagination.</p>
            next_token (str, optional): <p>Specifies the token for the next page of results. Use the <code>NextToken</code> value from a previous response to retrieve the next page.</p>

        Raises:
            capo_partnercentral_selling.errors.access_denied_exception.AccessDeniedException: <p>This error occurs when you don't have permission to perform the requested action.</p> <p>You don’t have access to this action or resource. Review IAM policies or contact your AWS administrator for assistance.</p>
            capo_partnercentral_selling.errors.internal_server_exception.InternalServerException: <p>This error occurs when the specified resource can’t be found or doesn't exist. Resource ID and type might be incorrect.</p> <p>Suggested action: This is usually a transient error. Retry after the provided retry delay or a short interval. If the problem persists, contact AWS support.</p>
            capo_partnercentral_selling.errors.throttling_exception.ThrottlingException: <p>This error occurs when there are too many requests sent. Review the provided quotas and adapt your usage to avoid throttling.</p> <p>This error occurs when there are too many requests sent. Review the provided <a href="https://docs.aws.amazon.com/partner-central/latest/selling-api/quotas.html">Quotas</a> and retry after the provided delay.</p>
            capo_partnercentral_selling.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service or business validation rules.</p> <p>Suggested action: Review the error message, including the failed fields and reasons, to correct the request payload.</p>
            capo_partnercentral_selling.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_selling.types.search_customer_accounts_request.SearchCustomerAccountsRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_selling.types.search_customer_accounts_response.SearchCustomerAccountsResponse"
        ]:
            import capo_partnercentral_selling._operations.aws_partner_central_selling.search_customer_accounts

            (
                output,
                http_response,
            ) = await capo_partnercentral_selling._operations.aws_partner_central_selling.search_customer_accounts.async_search_customer_accounts(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_partnercentral_selling.types.search_customer_accounts_response.SearchCustomerAccountsResponse",
        ) -> dict[str, Any]:
            import capo_partnercentral_selling.types.search_customer_accounts_response

            return capo_partnercentral_selling.types.search_customer_accounts_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("SearchCustomerAccounts", redact_output=_redact_output),
        )
        input_: capo_partnercentral_selling.types.search_customer_accounts_request.SearchCustomerAccountsRequest = {
            "catalog": catalog
        }
        if filter is not None:
            input_["filter"] = filter
        if sort is not None:
            input_["sort"] = sort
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

    async def get_customer_account_statistics(
        self,
        *,
        catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier",
        config_overrides: Optional[AsyncPartnerCentralSellingClientConfig] = None,
        filter: Optional["capo_partnercentral_selling.types.filter.Filter"] = None,
        aggregations: Optional[
            "capo_partnercentral_selling.types.aggregation_request_list.AggregationRequestList"
        ] = None,
        include_missing: Optional[bool] = None,
    ) -> "capo_partnercentral_selling.types.get_customer_account_statistics_response.GetCustomerAccountStatisticsResponse":
        """<p>Use <code>GetCustomerAccountStatistics</code> to count your customer accounts and group them by fields such as industry, geography, or enrichment status. You can use the same filters as <code>SearchCustomerAccounts</code>.</p>

        Args:
            catalog (str): <p>Specifies the catalog for the request. Valid values:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>
            filter (capo_partnercentral_selling.types.filter.Filter, optional): <p>Specifies a filter tree that narrows the customer accounts. Each node either combines child filters or compares a single field to a value. If you omit this field, the statistics cover all of your customer accounts.</p>
            aggregations (list[capo_partnercentral_selling.types.aggregation_request.AggregationRequest], optional): <p>Specifies how to group the customer accounts. Each aggregation returns the number of accounts for each value of a field.</p>
            include_missing (bool, optional): <p>Specifies whether to include a group for customer accounts that have no value for the grouped field.</p>

        Raises:
            capo_partnercentral_selling.errors.access_denied_exception.AccessDeniedException: <p>This error occurs when you don't have permission to perform the requested action.</p> <p>You don’t have access to this action or resource. Review IAM policies or contact your AWS administrator for assistance.</p>
            capo_partnercentral_selling.errors.internal_server_exception.InternalServerException: <p>This error occurs when the specified resource can’t be found or doesn't exist. Resource ID and type might be incorrect.</p> <p>Suggested action: This is usually a transient error. Retry after the provided retry delay or a short interval. If the problem persists, contact AWS support.</p>
            capo_partnercentral_selling.errors.throttling_exception.ThrottlingException: <p>This error occurs when there are too many requests sent. Review the provided quotas and adapt your usage to avoid throttling.</p> <p>This error occurs when there are too many requests sent. Review the provided <a href="https://docs.aws.amazon.com/partner-central/latest/selling-api/quotas.html">Quotas</a> and retry after the provided delay.</p>
            capo_partnercentral_selling.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service or business validation rules.</p> <p>Suggested action: Review the error message, including the failed fields and reasons, to correct the request payload.</p>
            capo_partnercentral_selling.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_selling.types.get_customer_account_statistics_request.GetCustomerAccountStatisticsRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_selling.types.get_customer_account_statistics_response.GetCustomerAccountStatisticsResponse"
        ]:
            import capo_partnercentral_selling._operations.aws_partner_central_selling.get_customer_account_statistics

            (
                output,
                http_response,
            ) = await capo_partnercentral_selling._operations.aws_partner_central_selling.get_customer_account_statistics.async_get_customer_account_statistics(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetCustomerAccountStatistics")
        )
        input_: capo_partnercentral_selling.types.get_customer_account_statistics_request.GetCustomerAccountStatisticsRequest = {
            "catalog": catalog
        }
        if filter is not None:
            input_["filter"] = filter
        if aggregations is not None:
            input_["aggregations"] = aggregations
        if include_missing is not None:
            input_["include_missing"] = include_missing

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output
