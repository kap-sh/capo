from __future__ import annotations

from typing import TYPE_CHECKING, Optional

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
    import capo_partnercentral_selling.types.catalog_identifier
    import capo_partnercentral_selling.types.engagement_group_identifiers
    import capo_partnercentral_selling.types.engagement_group_sort
    import capo_partnercentral_selling.types.engagement_group_summary
    import capo_partnercentral_selling.types.leads_next_token
    import capo_partnercentral_selling.types.list_engagement_groups_request
    import capo_partnercentral_selling.types.list_engagement_groups_response
    import capo_partnercentral_selling.types.page_size
    import capo_partnercentral_selling.types.readiness_level
    from capo_partnercentral_selling._services.async_partner_central_selling import (
        AsyncPartnerCentralSellingClient,
        AsyncPartnerCentralSellingClientConfig,
    )
    from capo_partnercentral_selling._services.partner_central_selling import (
        PartnerCentralSellingClient,
        PartnerCentralSellingClientConfig,
    )


class EngagementGroup:
    def __init__(self, service: PartnerCentralSellingClient) -> None:
        self._service = service

    def list(
        self,
        *,
        catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier",
        config_overrides: Optional[PartnerCentralSellingClientConfig] = None,
        readiness_level: Optional[
            "capo_partnercentral_selling.types.readiness_level.ReadinessLevel"
        ] = None,
        sort: Optional[
            "capo_partnercentral_selling.types.engagement_group_sort.EngagementGroupSort"
        ] = None,
        engagement_group_identifiers: Optional[
            "capo_partnercentral_selling.types.engagement_group_identifiers.EngagementGroupIdentifiers"
        ] = None,
        max_results: Optional[
            "capo_partnercentral_selling.types.page_size.PageSize"
        ] = None,
        next_token: Optional[
            "capo_partnercentral_selling.types.leads_next_token.LeadsNextToken"
        ] = None,
    ) -> "capo_partnercentral_selling.types.list_engagement_groups_response.ListEngagementGroupsResponse":
        """<p>Lists the active, fully curated AWS Partner Central engagement groups that are available to you in the specified catalog. An engagement group is a curated set of engagements that share common characteristics, such as customer geography, industry, or solution category. To retrieve the engagements in a group, pass the group <code>Id</code> to <code>SearchEngagements</code> as <code>GroupId</code>, and use <code>NextToken</code> to retrieve additional pages of groups.</p>

        Args:
            catalog (str): <p>Specifies the catalog in which to list engagement groups. The following values are valid:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>
            readiness_level (capo_partnercentral_selling.types.readiness_level.ReadinessLevel, optional): <p>Filters the results to engagement groups with the specified readiness level. If you omit this field, the operation returns groups of all readiness levels.</p>
            sort (capo_partnercentral_selling.types.engagement_group_sort.EngagementGroupSort, optional): <p>Specifies the field and direction used to sort the results. You can sort by <code>Count</code> or <code>UpdatedAt</code>. If you omit this field, the operation returns groups in recommended order.</p>
            engagement_group_identifiers (list[str], optional): <p>Filters the results to the specified engagement groups. Each entry can be an engagement group identifier or an engagement group ARN. You can specify 1 to 10 entries. Identifiers that don't match an active group available to you are ignored.</p>
            max_results (int, optional): <p>Specifies the maximum number of results to return in a single call. If you omit this value, the operation returns up to 20 results. Use this value to control pagination together with <code>NextToken</code>.</p>
            next_token (str, optional): <p>A pagination token returned by a previous call. Pass it in a subsequent call to retrieve the next page of results. Omit it on the first call.</p>

        Raises:
            capo_partnercentral_selling.errors.access_denied_exception.AccessDeniedException: <p>This error occurs when you don't have permission to perform the requested action.</p> <p>You don’t have access to this action or resource. Review IAM policies or contact your AWS administrator for assistance.</p>
            capo_partnercentral_selling.errors.internal_server_exception.InternalServerException: <p>This error occurs when the specified resource can’t be found or doesn't exist. Resource ID and type might be incorrect.</p> <p>Suggested action: This is usually a transient error. Retry after the provided retry delay or a short interval. If the problem persists, contact AWS support.</p>
            capo_partnercentral_selling.errors.throttling_exception.ThrottlingException: <p>This error occurs when there are too many requests sent. Review the provided quotas and adapt your usage to avoid throttling.</p> <p>This error occurs when there are too many requests sent. Review the provided <a href="https://docs.aws.amazon.com/partner-central/latest/selling-api/quotas.html">Quotas</a> and retry after the provided delay.</p>
            capo_partnercentral_selling.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service or business validation rules.</p> <p>Suggested action: Review the error message, including the failed fields and reasons, to correct the request payload.</p>
            capo_partnercentral_selling.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List sales-ready engagement groups
            Returns the sales-ready engagement groups available in the AWS catalog, largest first.

            >>> client.list(catalog='AWS', readiness_level='SalesReady', sort={'SortBy': 'Count', 'SortOrder': 'DESCENDING'}, max_results=10)
        """

        def _handler(
            req: "OperationRequest[capo_partnercentral_selling.types.list_engagement_groups_request.ListEngagementGroupsRequest]",
        ) -> OperationResponse[
            "capo_partnercentral_selling.types.list_engagement_groups_response.ListEngagementGroupsResponse"
        ]:
            import capo_partnercentral_selling._operations.aws_partner_central_selling.list_engagement_groups

            output, http_response = (
                capo_partnercentral_selling._operations.aws_partner_central_selling.list_engagement_groups.list_engagement_groups(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListEngagementGroups")
        )
        input_: capo_partnercentral_selling.types.list_engagement_groups_request.ListEngagementGroupsRequest = {
            "catalog": catalog
        }
        if readiness_level is not None:
            input_["readiness_level"] = readiness_level
        if sort is not None:
            input_["sort"] = sort
        if engagement_group_identifiers is not None:
            input_["engagement_group_identifiers"] = engagement_group_identifiers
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


class AsyncEngagementGroup:
    def __init__(self, service: AsyncPartnerCentralSellingClient) -> None:
        self._service = service

    async def list(
        self,
        *,
        catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier",
        config_overrides: Optional[AsyncPartnerCentralSellingClientConfig] = None,
        readiness_level: Optional[
            "capo_partnercentral_selling.types.readiness_level.ReadinessLevel"
        ] = None,
        sort: Optional[
            "capo_partnercentral_selling.types.engagement_group_sort.EngagementGroupSort"
        ] = None,
        engagement_group_identifiers: Optional[
            "capo_partnercentral_selling.types.engagement_group_identifiers.EngagementGroupIdentifiers"
        ] = None,
        max_results: Optional[
            "capo_partnercentral_selling.types.page_size.PageSize"
        ] = None,
        next_token: Optional[
            "capo_partnercentral_selling.types.leads_next_token.LeadsNextToken"
        ] = None,
    ) -> "capo_partnercentral_selling.types.list_engagement_groups_response.ListEngagementGroupsResponse":
        """<p>Lists the active, fully curated AWS Partner Central engagement groups that are available to you in the specified catalog. An engagement group is a curated set of engagements that share common characteristics, such as customer geography, industry, or solution category. To retrieve the engagements in a group, pass the group <code>Id</code> to <code>SearchEngagements</code> as <code>GroupId</code>, and use <code>NextToken</code> to retrieve additional pages of groups.</p>

        Args:
            catalog (str): <p>Specifies the catalog in which to list engagement groups. The following values are valid:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>
            readiness_level (capo_partnercentral_selling.types.readiness_level.ReadinessLevel, optional): <p>Filters the results to engagement groups with the specified readiness level. If you omit this field, the operation returns groups of all readiness levels.</p>
            sort (capo_partnercentral_selling.types.engagement_group_sort.EngagementGroupSort, optional): <p>Specifies the field and direction used to sort the results. You can sort by <code>Count</code> or <code>UpdatedAt</code>. If you omit this field, the operation returns groups in recommended order.</p>
            engagement_group_identifiers (list[str], optional): <p>Filters the results to the specified engagement groups. Each entry can be an engagement group identifier or an engagement group ARN. You can specify 1 to 10 entries. Identifiers that don't match an active group available to you are ignored.</p>
            max_results (int, optional): <p>Specifies the maximum number of results to return in a single call. If you omit this value, the operation returns up to 20 results. Use this value to control pagination together with <code>NextToken</code>.</p>
            next_token (str, optional): <p>A pagination token returned by a previous call. Pass it in a subsequent call to retrieve the next page of results. Omit it on the first call.</p>

        Raises:
            capo_partnercentral_selling.errors.access_denied_exception.AccessDeniedException: <p>This error occurs when you don't have permission to perform the requested action.</p> <p>You don’t have access to this action or resource. Review IAM policies or contact your AWS administrator for assistance.</p>
            capo_partnercentral_selling.errors.internal_server_exception.InternalServerException: <p>This error occurs when the specified resource can’t be found or doesn't exist. Resource ID and type might be incorrect.</p> <p>Suggested action: This is usually a transient error. Retry after the provided retry delay or a short interval. If the problem persists, contact AWS support.</p>
            capo_partnercentral_selling.errors.throttling_exception.ThrottlingException: <p>This error occurs when there are too many requests sent. Review the provided quotas and adapt your usage to avoid throttling.</p> <p>This error occurs when there are too many requests sent. Review the provided <a href="https://docs.aws.amazon.com/partner-central/latest/selling-api/quotas.html">Quotas</a> and retry after the provided delay.</p>
            capo_partnercentral_selling.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service or business validation rules.</p> <p>Suggested action: Review the error message, including the failed fields and reasons, to correct the request payload.</p>
            capo_partnercentral_selling.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List sales-ready engagement groups
            Returns the sales-ready engagement groups available in the AWS catalog, largest first.

            >>> await client.list(catalog='AWS', readiness_level='SalesReady', sort={'SortBy': 'Count', 'SortOrder': 'DESCENDING'}, max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_selling.types.list_engagement_groups_request.ListEngagementGroupsRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_selling.types.list_engagement_groups_response.ListEngagementGroupsResponse"
        ]:
            import capo_partnercentral_selling._operations.aws_partner_central_selling.list_engagement_groups

            (
                output,
                http_response,
            ) = await capo_partnercentral_selling._operations.aws_partner_central_selling.list_engagement_groups.async_list_engagement_groups(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListEngagementGroups")
        )
        input_: capo_partnercentral_selling.types.list_engagement_groups_request.ListEngagementGroupsRequest = {
            "catalog": catalog
        }
        if readiness_level is not None:
            input_["readiness_level"] = readiness_level
        if sort is not None:
            input_["sort"] = sort
        if engagement_group_identifiers is not None:
            input_["engagement_group_identifiers"] = engagement_group_identifiers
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
