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
    import capo_partnercentral_selling.types.bulk_job_arn_or_identifier
    import capo_partnercentral_selling.types.bulk_job_result
    import capo_partnercentral_selling.types.bulk_record_status
    import capo_partnercentral_selling.types.bulk_report_type
    import capo_partnercentral_selling.types.catalog_identifier
    import capo_partnercentral_selling.types.client_token
    import capo_partnercentral_selling.types.customer_account_bulk_job_filter
    import capo_partnercentral_selling.types.customer_account_bulk_job_summary
    import capo_partnercentral_selling.types.file_uri
    import capo_partnercentral_selling.types.get_customer_account_bulk_job_report_url_request
    import capo_partnercentral_selling.types.get_customer_account_bulk_job_report_url_response
    import capo_partnercentral_selling.types.get_customer_account_bulk_job_request
    import capo_partnercentral_selling.types.get_customer_account_bulk_job_response
    import capo_partnercentral_selling.types.list_customer_account_bulk_job_results_request
    import capo_partnercentral_selling.types.list_customer_account_bulk_job_results_response
    import capo_partnercentral_selling.types.list_customer_account_bulk_jobs_request
    import capo_partnercentral_selling.types.list_customer_account_bulk_jobs_response
    import capo_partnercentral_selling.types.max_results
    import capo_partnercentral_selling.types.next_token
    import capo_partnercentral_selling.types.start_customer_account_bulk_job_request
    import capo_partnercentral_selling.types.start_customer_account_bulk_job_response
    from capo_partnercentral_selling._services.async_partner_central_selling import (
        AsyncPartnerCentralSellingClient,
        AsyncPartnerCentralSellingClientConfig,
    )
    from capo_partnercentral_selling._services.partner_central_selling import (
        PartnerCentralSellingClient,
        PartnerCentralSellingClientConfig,
    )


class CustomerAccountBulkJob:
    def __init__(self, service: PartnerCentralSellingClient) -> None:
        self._service = service

    def create(
        self,
        *,
        catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier",
        file_uri: "capo_partnercentral_selling.types.file_uri.FileUri",
        config_overrides: Optional[PartnerCentralSellingClientConfig] = None,
        client_token: Optional[
            "capo_partnercentral_selling.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_partnercentral_selling.types.start_customer_account_bulk_job_response.StartCustomerAccountBulkJobResponse":
        """<p>Use <code>StartCustomerAccountBulkJob</code> to create many customer accounts from a single file. The job starts processing as soon as it is created.</p> <p>Use <code>GetCustomerAccountBulkJob</code> to track progress, <code>ListCustomerAccountBulkJobResults</code> to review the outcome of each record, and <code>GetCustomerAccountBulkJobReportUrl</code> to download a report when the job finishes.</p>

        Args:
            catalog (str): <p>Specifies the catalog for the request. Valid values:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>
            client_token (str, optional): <p>Specifies a unique, case-sensitive identifier that you provide to make the request idempotent. If you retry a request with the same token, the operation returns the original job instead of starting another one.</p>
            file_uri (str): <p>Specifies the location of the file that contains the customer accounts to create.</p>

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
            req: "OperationRequest[capo_partnercentral_selling.types.start_customer_account_bulk_job_request.StartCustomerAccountBulkJobRequest]",
        ) -> OperationResponse[
            "capo_partnercentral_selling.types.start_customer_account_bulk_job_response.StartCustomerAccountBulkJobResponse"
        ]:
            import capo_partnercentral_selling._operations.aws_partner_central_selling.start_customer_account_bulk_job

            output, http_response = (
                capo_partnercentral_selling._operations.aws_partner_central_selling.start_customer_account_bulk_job.start_customer_account_bulk_job(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_partnercentral_selling.types.start_customer_account_bulk_job_request.StartCustomerAccountBulkJobRequest",
        ) -> dict[str, Any]:
            import capo_partnercentral_selling.types.start_customer_account_bulk_job_request

            return capo_partnercentral_selling.types.start_customer_account_bulk_job_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("StartCustomerAccountBulkJob", redact_input=_redact_input),
        )
        input_: capo_partnercentral_selling.types.start_customer_account_bulk_job_request.StartCustomerAccountBulkJobRequest = {
            "catalog": catalog,
            "client_token": client_token
            if client_token is not None
            else str(uuid.uuid4()),
            "file_uri": file_uri,
        }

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
        identifier: "capo_partnercentral_selling.types.bulk_job_arn_or_identifier.BulkJobArnOrIdentifier",
        config_overrides: Optional[PartnerCentralSellingClientConfig] = None,
    ) -> "capo_partnercentral_selling.types.get_customer_account_bulk_job_response.GetCustomerAccountBulkJobResponse":
        """<p>Use <code>GetCustomerAccountBulkJob</code> to retrieve the status and record counts of a bulk job.</p>

        Args:
            catalog (str): <p>Specifies the catalog for the request. Valid values:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>
            identifier (str): <p>Specifies the ARN or the identifier of the bulk job.</p>

        Raises:
            capo_partnercentral_selling.errors.access_denied_exception.AccessDeniedException: <p>This error occurs when you don't have permission to perform the requested action.</p> <p>You don’t have access to this action or resource. Review IAM policies or contact your AWS administrator for assistance.</p>
            capo_partnercentral_selling.errors.internal_server_exception.InternalServerException: <p>This error occurs when the specified resource can’t be found or doesn't exist. Resource ID and type might be incorrect.</p> <p>Suggested action: This is usually a transient error. Retry after the provided retry delay or a short interval. If the problem persists, contact AWS support.</p>
            capo_partnercentral_selling.errors.resource_not_found_exception.ResourceNotFoundException: <p>This error occurs when the specified resource can't be found. The resource might not exist, or isn't visible with the current credentials.</p> <p>Suggested action: Verify that the resource ID is correct and the resource is in the expected AWS region. Check IAM permissions for accessing the resource.</p>
            capo_partnercentral_selling.errors.throttling_exception.ThrottlingException: <p>This error occurs when there are too many requests sent. Review the provided quotas and adapt your usage to avoid throttling.</p> <p>This error occurs when there are too many requests sent. Review the provided <a href="https://docs.aws.amazon.com/partner-central/latest/selling-api/quotas.html">Quotas</a> and retry after the provided delay.</p>
            capo_partnercentral_selling.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service or business validation rules.</p> <p>Suggested action: Review the error message, including the failed fields and reasons, to correct the request payload.</p>
            capo_partnercentral_selling.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_partnercentral_selling.types.get_customer_account_bulk_job_request.GetCustomerAccountBulkJobRequest]",
        ) -> OperationResponse[
            "capo_partnercentral_selling.types.get_customer_account_bulk_job_response.GetCustomerAccountBulkJobResponse"
        ]:
            import capo_partnercentral_selling._operations.aws_partner_central_selling.get_customer_account_bulk_job

            output, http_response = (
                capo_partnercentral_selling._operations.aws_partner_central_selling.get_customer_account_bulk_job.get_customer_account_bulk_job(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetCustomerAccountBulkJob")
        )
        input_: capo_partnercentral_selling.types.get_customer_account_bulk_job_request.GetCustomerAccountBulkJobRequest = {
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
        filter: Optional[
            "capo_partnercentral_selling.types.customer_account_bulk_job_filter.CustomerAccountBulkJobFilter"
        ] = None,
        max_results: Optional[
            "capo_partnercentral_selling.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_partnercentral_selling.types.next_token.NextToken"
        ] = None,
    ) -> "capo_partnercentral_selling.types.list_customer_account_bulk_jobs_response.ListCustomerAccountBulkJobsResponse":
        """<p>Use <code>ListCustomerAccountBulkJobs</code> to list the bulk jobs in the specified catalog. You can filter the results by job identifier or status.</p> <p>Results are paginated. Use <code>NextToken</code> to retrieve additional results.</p>

        Args:
            catalog (str): <p>Specifies the catalog for the request. Valid values:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>
            filter (capo_partnercentral_selling.types.customer_account_bulk_job_filter.CustomerAccountBulkJobFilter, optional): <p>Specifies criteria to filter the bulk jobs, such as the job identifier or status.</p>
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
            req: "OperationRequest[capo_partnercentral_selling.types.list_customer_account_bulk_jobs_request.ListCustomerAccountBulkJobsRequest]",
        ) -> OperationResponse[
            "capo_partnercentral_selling.types.list_customer_account_bulk_jobs_response.ListCustomerAccountBulkJobsResponse"
        ]:
            import capo_partnercentral_selling._operations.aws_partner_central_selling.list_customer_account_bulk_jobs

            output, http_response = (
                capo_partnercentral_selling._operations.aws_partner_central_selling.list_customer_account_bulk_jobs.list_customer_account_bulk_jobs(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListCustomerAccountBulkJobs")
        )
        input_: capo_partnercentral_selling.types.list_customer_account_bulk_jobs_request.ListCustomerAccountBulkJobsRequest = {
            "catalog": catalog
        }
        if filter is not None:
            input_["filter"] = filter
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

    def get_customer_account_bulk_job_report_url(
        self,
        *,
        catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier",
        identifier: "capo_partnercentral_selling.types.bulk_job_arn_or_identifier.BulkJobArnOrIdentifier",
        config_overrides: Optional[PartnerCentralSellingClientConfig] = None,
        report_type: Optional[
            "capo_partnercentral_selling.types.bulk_report_type.BulkReportType"
        ] = None,
    ) -> "capo_partnercentral_selling.types.get_customer_account_bulk_job_report_url_response.GetCustomerAccountBulkJobReportUrlResponse":
        """<p>Use <code>GetCustomerAccountBulkJobReportUrl</code> to get a temporary URL for downloading the report of a bulk job, such as the list of records that failed. A report is available only after the job is <code>COMPLETED</code> or <code>FAILED</code>. For a job that is still running, the request fails with a <code>ConflictException</code>.</p> <p>The report is generated on request. If <code>ReportStatus</code> is not <code>AVAILABLE</code>, call the operation again later.</p>

        Args:
            catalog (str): <p>Specifies the catalog for the request. Valid values:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>
            identifier (str): <p>Specifies the ARN or the identifier of the bulk job.</p>
            report_type (capo_partnercentral_selling.types.bulk_report_type.BulkReportType, optional): <p>Specifies which records the report covers. If you omit this field, the report covers the records that failed.</p>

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
            req: "OperationRequest[capo_partnercentral_selling.types.get_customer_account_bulk_job_report_url_request.GetCustomerAccountBulkJobReportUrlRequest]",
        ) -> OperationResponse[
            "capo_partnercentral_selling.types.get_customer_account_bulk_job_report_url_response.GetCustomerAccountBulkJobReportUrlResponse"
        ]:
            import capo_partnercentral_selling._operations.aws_partner_central_selling.get_customer_account_bulk_job_report_url

            output, http_response = (
                capo_partnercentral_selling._operations.aws_partner_central_selling.get_customer_account_bulk_job_report_url.get_customer_account_bulk_job_report_url(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_partnercentral_selling.types.get_customer_account_bulk_job_report_url_response.GetCustomerAccountBulkJobReportUrlResponse",
        ) -> dict[str, Any]:
            import capo_partnercentral_selling.types.get_customer_account_bulk_job_report_url_response

            return capo_partnercentral_selling.types.get_customer_account_bulk_job_report_url_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "GetCustomerAccountBulkJobReportUrl", redact_output=_redact_output
            ),
        )
        input_: capo_partnercentral_selling.types.get_customer_account_bulk_job_report_url_request.GetCustomerAccountBulkJobReportUrlRequest = {
            "catalog": catalog,
            "identifier": identifier,
        }
        if report_type is not None:
            input_["report_type"] = report_type

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def list_customer_account_bulk_job_results(
        self,
        *,
        catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier",
        identifier: "capo_partnercentral_selling.types.bulk_job_arn_or_identifier.BulkJobArnOrIdentifier",
        config_overrides: Optional[PartnerCentralSellingClientConfig] = None,
        status: Optional[
            "capo_partnercentral_selling.types.bulk_record_status.BulkRecordStatus"
        ] = None,
        max_results: Optional[
            "capo_partnercentral_selling.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_partnercentral_selling.types.next_token.NextToken"
        ] = None,
    ) -> "capo_partnercentral_selling.types.list_customer_account_bulk_job_results_response.ListCustomerAccountBulkJobResultsResponse":
        """<p>Use <code>ListCustomerAccountBulkJobResults</code> to list the outcome of each record in a bulk job. You can filter the results to records that succeeded or failed. A job that failed before it processed any records returns an empty list.</p> <p>Results are paginated. Use <code>NextToken</code> to retrieve additional results.</p>

        Args:
            catalog (str): <p>Specifies the catalog for the request. Valid values:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>
            identifier (str): <p>Specifies the ARN or the identifier of the bulk job.</p>
            status (capo_partnercentral_selling.types.bulk_record_status.BulkRecordStatus, optional): <p>Filters the results to records with the specified outcome. If you omit this field, records with all outcomes are returned.</p>
            max_results (int, optional): <p>Specifies the maximum number of results to return in a single call. Use this value together with <code>NextToken</code> to control pagination.</p>
            next_token (str, optional): <p>Specifies the token for the next page of results. Use the <code>NextToken</code> value from a previous response to retrieve the next page.</p>

        Raises:
            capo_partnercentral_selling.errors.access_denied_exception.AccessDeniedException: <p>This error occurs when you don't have permission to perform the requested action.</p> <p>You don’t have access to this action or resource. Review IAM policies or contact your AWS administrator for assistance.</p>
            capo_partnercentral_selling.errors.internal_server_exception.InternalServerException: <p>This error occurs when the specified resource can’t be found or doesn't exist. Resource ID and type might be incorrect.</p> <p>Suggested action: This is usually a transient error. Retry after the provided retry delay or a short interval. If the problem persists, contact AWS support.</p>
            capo_partnercentral_selling.errors.resource_not_found_exception.ResourceNotFoundException: <p>This error occurs when the specified resource can't be found. The resource might not exist, or isn't visible with the current credentials.</p> <p>Suggested action: Verify that the resource ID is correct and the resource is in the expected AWS region. Check IAM permissions for accessing the resource.</p>
            capo_partnercentral_selling.errors.throttling_exception.ThrottlingException: <p>This error occurs when there are too many requests sent. Review the provided quotas and adapt your usage to avoid throttling.</p> <p>This error occurs when there are too many requests sent. Review the provided <a href="https://docs.aws.amazon.com/partner-central/latest/selling-api/quotas.html">Quotas</a> and retry after the provided delay.</p>
            capo_partnercentral_selling.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service or business validation rules.</p> <p>Suggested action: Review the error message, including the failed fields and reasons, to correct the request payload.</p>
            capo_partnercentral_selling.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_partnercentral_selling.types.list_customer_account_bulk_job_results_request.ListCustomerAccountBulkJobResultsRequest]",
        ) -> OperationResponse[
            "capo_partnercentral_selling.types.list_customer_account_bulk_job_results_response.ListCustomerAccountBulkJobResultsResponse"
        ]:
            import capo_partnercentral_selling._operations.aws_partner_central_selling.list_customer_account_bulk_job_results

            output, http_response = (
                capo_partnercentral_selling._operations.aws_partner_central_selling.list_customer_account_bulk_job_results.list_customer_account_bulk_job_results(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListCustomerAccountBulkJobResults")
        )
        input_: capo_partnercentral_selling.types.list_customer_account_bulk_job_results_request.ListCustomerAccountBulkJobResultsRequest = {
            "catalog": catalog,
            "identifier": identifier,
        }
        if status is not None:
            input_["status"] = status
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


class AsyncCustomerAccountBulkJob:
    def __init__(self, service: AsyncPartnerCentralSellingClient) -> None:
        self._service = service

    async def create(
        self,
        *,
        catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier",
        file_uri: "capo_partnercentral_selling.types.file_uri.FileUri",
        config_overrides: Optional[AsyncPartnerCentralSellingClientConfig] = None,
        client_token: Optional[
            "capo_partnercentral_selling.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_partnercentral_selling.types.start_customer_account_bulk_job_response.StartCustomerAccountBulkJobResponse":
        """<p>Use <code>StartCustomerAccountBulkJob</code> to create many customer accounts from a single file. The job starts processing as soon as it is created.</p> <p>Use <code>GetCustomerAccountBulkJob</code> to track progress, <code>ListCustomerAccountBulkJobResults</code> to review the outcome of each record, and <code>GetCustomerAccountBulkJobReportUrl</code> to download a report when the job finishes.</p>

        Args:
            catalog (str): <p>Specifies the catalog for the request. Valid values:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>
            client_token (str, optional): <p>Specifies a unique, case-sensitive identifier that you provide to make the request idempotent. If you retry a request with the same token, the operation returns the original job instead of starting another one.</p>
            file_uri (str): <p>Specifies the location of the file that contains the customer accounts to create.</p>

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
            req: "AsyncOperationRequest[capo_partnercentral_selling.types.start_customer_account_bulk_job_request.StartCustomerAccountBulkJobRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_selling.types.start_customer_account_bulk_job_response.StartCustomerAccountBulkJobResponse"
        ]:
            import capo_partnercentral_selling._operations.aws_partner_central_selling.start_customer_account_bulk_job

            (
                output,
                http_response,
            ) = await capo_partnercentral_selling._operations.aws_partner_central_selling.start_customer_account_bulk_job.async_start_customer_account_bulk_job(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_partnercentral_selling.types.start_customer_account_bulk_job_request.StartCustomerAccountBulkJobRequest",
        ) -> dict[str, Any]:
            import capo_partnercentral_selling.types.start_customer_account_bulk_job_request

            return capo_partnercentral_selling.types.start_customer_account_bulk_job_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("StartCustomerAccountBulkJob", redact_input=_redact_input),
        )
        input_: capo_partnercentral_selling.types.start_customer_account_bulk_job_request.StartCustomerAccountBulkJobRequest = {
            "catalog": catalog,
            "client_token": client_token
            if client_token is not None
            else str(uuid.uuid4()),
            "file_uri": file_uri,
        }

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
        identifier: "capo_partnercentral_selling.types.bulk_job_arn_or_identifier.BulkJobArnOrIdentifier",
        config_overrides: Optional[AsyncPartnerCentralSellingClientConfig] = None,
    ) -> "capo_partnercentral_selling.types.get_customer_account_bulk_job_response.GetCustomerAccountBulkJobResponse":
        """<p>Use <code>GetCustomerAccountBulkJob</code> to retrieve the status and record counts of a bulk job.</p>

        Args:
            catalog (str): <p>Specifies the catalog for the request. Valid values:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>
            identifier (str): <p>Specifies the ARN or the identifier of the bulk job.</p>

        Raises:
            capo_partnercentral_selling.errors.access_denied_exception.AccessDeniedException: <p>This error occurs when you don't have permission to perform the requested action.</p> <p>You don’t have access to this action or resource. Review IAM policies or contact your AWS administrator for assistance.</p>
            capo_partnercentral_selling.errors.internal_server_exception.InternalServerException: <p>This error occurs when the specified resource can’t be found or doesn't exist. Resource ID and type might be incorrect.</p> <p>Suggested action: This is usually a transient error. Retry after the provided retry delay or a short interval. If the problem persists, contact AWS support.</p>
            capo_partnercentral_selling.errors.resource_not_found_exception.ResourceNotFoundException: <p>This error occurs when the specified resource can't be found. The resource might not exist, or isn't visible with the current credentials.</p> <p>Suggested action: Verify that the resource ID is correct and the resource is in the expected AWS region. Check IAM permissions for accessing the resource.</p>
            capo_partnercentral_selling.errors.throttling_exception.ThrottlingException: <p>This error occurs when there are too many requests sent. Review the provided quotas and adapt your usage to avoid throttling.</p> <p>This error occurs when there are too many requests sent. Review the provided <a href="https://docs.aws.amazon.com/partner-central/latest/selling-api/quotas.html">Quotas</a> and retry after the provided delay.</p>
            capo_partnercentral_selling.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service or business validation rules.</p> <p>Suggested action: Review the error message, including the failed fields and reasons, to correct the request payload.</p>
            capo_partnercentral_selling.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_selling.types.get_customer_account_bulk_job_request.GetCustomerAccountBulkJobRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_selling.types.get_customer_account_bulk_job_response.GetCustomerAccountBulkJobResponse"
        ]:
            import capo_partnercentral_selling._operations.aws_partner_central_selling.get_customer_account_bulk_job

            (
                output,
                http_response,
            ) = await capo_partnercentral_selling._operations.aws_partner_central_selling.get_customer_account_bulk_job.async_get_customer_account_bulk_job(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetCustomerAccountBulkJob")
        )
        input_: capo_partnercentral_selling.types.get_customer_account_bulk_job_request.GetCustomerAccountBulkJobRequest = {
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
        filter: Optional[
            "capo_partnercentral_selling.types.customer_account_bulk_job_filter.CustomerAccountBulkJobFilter"
        ] = None,
        max_results: Optional[
            "capo_partnercentral_selling.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_partnercentral_selling.types.next_token.NextToken"
        ] = None,
    ) -> "capo_partnercentral_selling.types.list_customer_account_bulk_jobs_response.ListCustomerAccountBulkJobsResponse":
        """<p>Use <code>ListCustomerAccountBulkJobs</code> to list the bulk jobs in the specified catalog. You can filter the results by job identifier or status.</p> <p>Results are paginated. Use <code>NextToken</code> to retrieve additional results.</p>

        Args:
            catalog (str): <p>Specifies the catalog for the request. Valid values:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>
            filter (capo_partnercentral_selling.types.customer_account_bulk_job_filter.CustomerAccountBulkJobFilter, optional): <p>Specifies criteria to filter the bulk jobs, such as the job identifier or status.</p>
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
            req: "AsyncOperationRequest[capo_partnercentral_selling.types.list_customer_account_bulk_jobs_request.ListCustomerAccountBulkJobsRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_selling.types.list_customer_account_bulk_jobs_response.ListCustomerAccountBulkJobsResponse"
        ]:
            import capo_partnercentral_selling._operations.aws_partner_central_selling.list_customer_account_bulk_jobs

            (
                output,
                http_response,
            ) = await capo_partnercentral_selling._operations.aws_partner_central_selling.list_customer_account_bulk_jobs.async_list_customer_account_bulk_jobs(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListCustomerAccountBulkJobs")
        )
        input_: capo_partnercentral_selling.types.list_customer_account_bulk_jobs_request.ListCustomerAccountBulkJobsRequest = {
            "catalog": catalog
        }
        if filter is not None:
            input_["filter"] = filter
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

    async def get_customer_account_bulk_job_report_url(
        self,
        *,
        catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier",
        identifier: "capo_partnercentral_selling.types.bulk_job_arn_or_identifier.BulkJobArnOrIdentifier",
        config_overrides: Optional[AsyncPartnerCentralSellingClientConfig] = None,
        report_type: Optional[
            "capo_partnercentral_selling.types.bulk_report_type.BulkReportType"
        ] = None,
    ) -> "capo_partnercentral_selling.types.get_customer_account_bulk_job_report_url_response.GetCustomerAccountBulkJobReportUrlResponse":
        """<p>Use <code>GetCustomerAccountBulkJobReportUrl</code> to get a temporary URL for downloading the report of a bulk job, such as the list of records that failed. A report is available only after the job is <code>COMPLETED</code> or <code>FAILED</code>. For a job that is still running, the request fails with a <code>ConflictException</code>.</p> <p>The report is generated on request. If <code>ReportStatus</code> is not <code>AVAILABLE</code>, call the operation again later.</p>

        Args:
            catalog (str): <p>Specifies the catalog for the request. Valid values:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>
            identifier (str): <p>Specifies the ARN or the identifier of the bulk job.</p>
            report_type (capo_partnercentral_selling.types.bulk_report_type.BulkReportType, optional): <p>Specifies which records the report covers. If you omit this field, the report covers the records that failed.</p>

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
            req: "AsyncOperationRequest[capo_partnercentral_selling.types.get_customer_account_bulk_job_report_url_request.GetCustomerAccountBulkJobReportUrlRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_selling.types.get_customer_account_bulk_job_report_url_response.GetCustomerAccountBulkJobReportUrlResponse"
        ]:
            import capo_partnercentral_selling._operations.aws_partner_central_selling.get_customer_account_bulk_job_report_url

            (
                output,
                http_response,
            ) = await capo_partnercentral_selling._operations.aws_partner_central_selling.get_customer_account_bulk_job_report_url.async_get_customer_account_bulk_job_report_url(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_partnercentral_selling.types.get_customer_account_bulk_job_report_url_response.GetCustomerAccountBulkJobReportUrlResponse",
        ) -> dict[str, Any]:
            import capo_partnercentral_selling.types.get_customer_account_bulk_job_report_url_response

            return capo_partnercentral_selling.types.get_customer_account_bulk_job_report_url_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "GetCustomerAccountBulkJobReportUrl", redact_output=_redact_output
            ),
        )
        input_: capo_partnercentral_selling.types.get_customer_account_bulk_job_report_url_request.GetCustomerAccountBulkJobReportUrlRequest = {
            "catalog": catalog,
            "identifier": identifier,
        }
        if report_type is not None:
            input_["report_type"] = report_type

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_customer_account_bulk_job_results(
        self,
        *,
        catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier",
        identifier: "capo_partnercentral_selling.types.bulk_job_arn_or_identifier.BulkJobArnOrIdentifier",
        config_overrides: Optional[AsyncPartnerCentralSellingClientConfig] = None,
        status: Optional[
            "capo_partnercentral_selling.types.bulk_record_status.BulkRecordStatus"
        ] = None,
        max_results: Optional[
            "capo_partnercentral_selling.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_partnercentral_selling.types.next_token.NextToken"
        ] = None,
    ) -> "capo_partnercentral_selling.types.list_customer_account_bulk_job_results_response.ListCustomerAccountBulkJobResultsResponse":
        """<p>Use <code>ListCustomerAccountBulkJobResults</code> to list the outcome of each record in a bulk job. You can filter the results to records that succeeded or failed. A job that failed before it processed any records returns an empty list.</p> <p>Results are paginated. Use <code>NextToken</code> to retrieve additional results.</p>

        Args:
            catalog (str): <p>Specifies the catalog for the request. Valid values:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>
            identifier (str): <p>Specifies the ARN or the identifier of the bulk job.</p>
            status (capo_partnercentral_selling.types.bulk_record_status.BulkRecordStatus, optional): <p>Filters the results to records with the specified outcome. If you omit this field, records with all outcomes are returned.</p>
            max_results (int, optional): <p>Specifies the maximum number of results to return in a single call. Use this value together with <code>NextToken</code> to control pagination.</p>
            next_token (str, optional): <p>Specifies the token for the next page of results. Use the <code>NextToken</code> value from a previous response to retrieve the next page.</p>

        Raises:
            capo_partnercentral_selling.errors.access_denied_exception.AccessDeniedException: <p>This error occurs when you don't have permission to perform the requested action.</p> <p>You don’t have access to this action or resource. Review IAM policies or contact your AWS administrator for assistance.</p>
            capo_partnercentral_selling.errors.internal_server_exception.InternalServerException: <p>This error occurs when the specified resource can’t be found or doesn't exist. Resource ID and type might be incorrect.</p> <p>Suggested action: This is usually a transient error. Retry after the provided retry delay or a short interval. If the problem persists, contact AWS support.</p>
            capo_partnercentral_selling.errors.resource_not_found_exception.ResourceNotFoundException: <p>This error occurs when the specified resource can't be found. The resource might not exist, or isn't visible with the current credentials.</p> <p>Suggested action: Verify that the resource ID is correct and the resource is in the expected AWS region. Check IAM permissions for accessing the resource.</p>
            capo_partnercentral_selling.errors.throttling_exception.ThrottlingException: <p>This error occurs when there are too many requests sent. Review the provided quotas and adapt your usage to avoid throttling.</p> <p>This error occurs when there are too many requests sent. Review the provided <a href="https://docs.aws.amazon.com/partner-central/latest/selling-api/quotas.html">Quotas</a> and retry after the provided delay.</p>
            capo_partnercentral_selling.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service or business validation rules.</p> <p>Suggested action: Review the error message, including the failed fields and reasons, to correct the request payload.</p>
            capo_partnercentral_selling.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_selling.types.list_customer_account_bulk_job_results_request.ListCustomerAccountBulkJobResultsRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_selling.types.list_customer_account_bulk_job_results_response.ListCustomerAccountBulkJobResultsResponse"
        ]:
            import capo_partnercentral_selling._operations.aws_partner_central_selling.list_customer_account_bulk_job_results

            (
                output,
                http_response,
            ) = await capo_partnercentral_selling._operations.aws_partner_central_selling.list_customer_account_bulk_job_results.async_list_customer_account_bulk_job_results(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListCustomerAccountBulkJobResults")
        )
        input_: capo_partnercentral_selling.types.list_customer_account_bulk_job_results_request.ListCustomerAccountBulkJobResultsRequest = {
            "catalog": catalog,
            "identifier": identifier,
        }
        if status is not None:
            input_["status"] = status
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
