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
    import capo_partnercentral_selling.types.bulk_file_format
    import capo_partnercentral_selling.types.bulk_job_id
    import capo_partnercentral_selling.types.bulk_job_result
    import capo_partnercentral_selling.types.bulk_job_status
    import capo_partnercentral_selling.types.bulk_record_status
    import capo_partnercentral_selling.types.bulk_report_type
    import capo_partnercentral_selling.types.catalog_identifier
    import capo_partnercentral_selling.types.client_token
    import capo_partnercentral_selling.types.file_uri
    import capo_partnercentral_selling.types.get_opportunity_bulk_job_report_url_request
    import capo_partnercentral_selling.types.get_opportunity_bulk_job_report_url_response
    import capo_partnercentral_selling.types.list_opportunity_bulk_job_results_request
    import capo_partnercentral_selling.types.list_opportunity_bulk_job_results_response
    import capo_partnercentral_selling.types.list_opportunity_bulk_jobs_request
    import capo_partnercentral_selling.types.list_opportunity_bulk_jobs_response
    import capo_partnercentral_selling.types.opportunity_bulk_job_summary
    import capo_partnercentral_selling.types.page_size
    import capo_partnercentral_selling.types.start_opportunity_bulk_job_request
    import capo_partnercentral_selling.types.start_opportunity_bulk_job_response
    from capo_partnercentral_selling._services.async_partner_central_selling import (
        AsyncPartnerCentralSellingClient,
        AsyncPartnerCentralSellingClientConfig,
    )
    from capo_partnercentral_selling._services.partner_central_selling import (
        PartnerCentralSellingClient,
        PartnerCentralSellingClientConfig,
    )


class OpportunityBulkJob:
    def __init__(self, service: PartnerCentralSellingClient) -> None:
        self._service = service

    def list(
        self,
        *,
        catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier",
        config_overrides: Optional[PartnerCentralSellingClientConfig] = None,
        max_results: Optional[
            "capo_partnercentral_selling.types.page_size.PageSize"
        ] = None,
        next_token: Optional[str] = None,
        job_id: Optional[
            "capo_partnercentral_selling.types.bulk_job_id.BulkJobId"
        ] = None,
        status: Optional[
            "capo_partnercentral_selling.types.bulk_job_status.BulkJobStatus"
        ] = None,
    ) -> "capo_partnercentral_selling.types.list_opportunity_bulk_jobs_response.ListOpportunityBulkJobsResponse":
        """<p>Lists the opportunity bulk jobs in the specified catalog, newest first. You can filter the results by job identifier or status.</p> <p>Results are paginated. Use <code>NextToken</code> to retrieve additional results.</p>

        Args:
            catalog (str): <p>Specifies the catalog for the request. Valid values:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>
            max_results (int, optional): <p>Specifies the maximum number of results to return in a single call.</p> <p>Default: 20</p>
            next_token (str, optional): <p>A pagination token used to retrieve the next set of results in subsequent calls. This token is included in the response only if there are additional result pages available.</p>
            job_id (str, optional): <p>Filters the results to the bulk job with this identifier.</p>
            status (capo_partnercentral_selling.types.bulk_job_status.BulkJobStatus, optional): <p>Filters the results to bulk jobs with this status.</p>

        Raises:
            capo_partnercentral_selling.errors.access_denied_exception.AccessDeniedException: <p>This error occurs when you don't have permission to perform the requested action.</p> <p>You don’t have access to this action or resource. Review IAM policies or contact your AWS administrator for assistance.</p>
            capo_partnercentral_selling.errors.internal_server_exception.InternalServerException: <p>This error occurs when the specified resource can’t be found or doesn't exist. Resource ID and type might be incorrect.</p> <p>Suggested action: This is usually a transient error. Retry after the provided retry delay or a short interval. If the problem persists, contact AWS support.</p>
            capo_partnercentral_selling.errors.resource_not_found_exception.ResourceNotFoundException: <p>This error occurs when the specified resource can't be found. The resource might not exist, or isn't visible with the current credentials.</p> <p>Suggested action: Verify that the resource ID is correct and the resource is in the expected AWS region. Check IAM permissions for accessing the resource.</p>
            capo_partnercentral_selling.errors.throttling_exception.ThrottlingException: <p>This error occurs when there are too many requests sent. Review the provided quotas and adapt your usage to avoid throttling.</p> <p>This error occurs when there are too many requests sent. Review the provided <a href="https://docs.aws.amazon.com/partner-central/latest/selling-api/quotas.html">Quotas</a> and retry after the provided delay.</p>
            capo_partnercentral_selling.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service or business validation rules.</p> <p>Suggested action: Review the error message, including the failed fields and reasons, to correct the request payload.</p>
            capo_partnercentral_selling.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_partnercentral_selling.types.list_opportunity_bulk_jobs_request.ListOpportunityBulkJobsRequest]",
        ) -> OperationResponse[
            "capo_partnercentral_selling.types.list_opportunity_bulk_jobs_response.ListOpportunityBulkJobsResponse"
        ]:
            import capo_partnercentral_selling._operations.aws_partner_central_selling.list_opportunity_bulk_jobs

            output, http_response = (
                capo_partnercentral_selling._operations.aws_partner_central_selling.list_opportunity_bulk_jobs.list_opportunity_bulk_jobs(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListOpportunityBulkJobs")
        )
        input_: capo_partnercentral_selling.types.list_opportunity_bulk_jobs_request.ListOpportunityBulkJobsRequest = {
            "catalog": catalog
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if job_id is not None:
            input_["job_id"] = job_id
        if status is not None:
            input_["status"] = status

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def get_opportunity_bulk_job_report_url(
        self,
        *,
        catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier",
        job_id: "capo_partnercentral_selling.types.bulk_job_id.BulkJobId",
        report_format: "capo_partnercentral_selling.types.bulk_file_format.BulkFileFormat",
        config_overrides: Optional[PartnerCentralSellingClientConfig] = None,
        report_type: Optional[
            "capo_partnercentral_selling.types.bulk_report_type.BulkReportType"
        ] = None,
    ) -> "capo_partnercentral_selling.types.get_opportunity_bulk_job_report_url_response.GetOpportunityBulkJobReportUrlResponse":
        """<p>Gets the status of the failed-records report for a finished opportunity bulk job and, when the report is ready, a temporary URL to download it.</p> <p>A report is available only after the job is <code>COMPLETED</code> or <code>FAILED</code>. The URL expires after 15 minutes, and the report expires after about 7 days.</p>

        Args:
            catalog (str): <p>Specifies the catalog for the request. Valid values:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>
            job_id (str): <p>Specifies the identifier of the bulk job.</p>
            report_format (capo_partnercentral_selling.types.bulk_file_format.BulkFileFormat): <p>Specifies the format of the report. The only supported value is <code>CSV</code>.</p>
            report_type (capo_partnercentral_selling.types.bulk_report_type.BulkReportType, optional): <p>Specifies which records the report covers. If you omit this field, the report covers the records that failed. <code>ALL_RECORDS</code> isn't supported yet, and a request for it fails with a <code>ValidationException</code>.</p>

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
            req: "OperationRequest[capo_partnercentral_selling.types.get_opportunity_bulk_job_report_url_request.GetOpportunityBulkJobReportUrlRequest]",
        ) -> OperationResponse[
            "capo_partnercentral_selling.types.get_opportunity_bulk_job_report_url_response.GetOpportunityBulkJobReportUrlResponse"
        ]:
            import capo_partnercentral_selling._operations.aws_partner_central_selling.get_opportunity_bulk_job_report_url

            output, http_response = (
                capo_partnercentral_selling._operations.aws_partner_central_selling.get_opportunity_bulk_job_report_url.get_opportunity_bulk_job_report_url(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_partnercentral_selling.types.get_opportunity_bulk_job_report_url_response.GetOpportunityBulkJobReportUrlResponse",
        ) -> dict[str, Any]:
            import capo_partnercentral_selling.types.get_opportunity_bulk_job_report_url_response

            return capo_partnercentral_selling.types.get_opportunity_bulk_job_report_url_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "GetOpportunityBulkJobReportUrl", redact_output=_redact_output
            ),
        )
        input_: capo_partnercentral_selling.types.get_opportunity_bulk_job_report_url_request.GetOpportunityBulkJobReportUrlRequest = {
            "catalog": catalog,
            "job_id": job_id,
            "report_format": report_format,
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

    def list_opportunity_bulk_job_results(
        self,
        *,
        catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier",
        job_id: "capo_partnercentral_selling.types.bulk_job_id.BulkJobId",
        config_overrides: Optional[PartnerCentralSellingClientConfig] = None,
        max_results: Optional[
            "capo_partnercentral_selling.types.page_size.PageSize"
        ] = None,
        next_token: Optional[str] = None,
        status: Optional[
            "capo_partnercentral_selling.types.bulk_record_status.BulkRecordStatus"
        ] = None,
    ) -> "capo_partnercentral_selling.types.list_opportunity_bulk_job_results_response.ListOpportunityBulkJobResultsResponse":
        """<p>Lists the outcome of each record in an opportunity bulk job. You can filter the results by record status.</p> <p>Results are paginated. Use <code>NextToken</code> to retrieve additional results.</p>

        Args:
            catalog (str): <p>Specifies the catalog for the request. Valid values:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>
            max_results (int, optional): <p>Specifies the maximum number of results to return in a single call.</p> <p>Default: 20</p>
            next_token (str, optional): <p>A pagination token used to retrieve the next set of results in subsequent calls. This token is included in the response only if there are additional result pages available.</p>
            job_id (str): <p>Specifies the identifier of the bulk job.</p>
            status (capo_partnercentral_selling.types.bulk_record_status.BulkRecordStatus, optional): <p>Filters the results to records with this status.</p>

        Raises:
            capo_partnercentral_selling.errors.access_denied_exception.AccessDeniedException: <p>This error occurs when you don't have permission to perform the requested action.</p> <p>You don’t have access to this action or resource. Review IAM policies or contact your AWS administrator for assistance.</p>
            capo_partnercentral_selling.errors.internal_server_exception.InternalServerException: <p>This error occurs when the specified resource can’t be found or doesn't exist. Resource ID and type might be incorrect.</p> <p>Suggested action: This is usually a transient error. Retry after the provided retry delay or a short interval. If the problem persists, contact AWS support.</p>
            capo_partnercentral_selling.errors.resource_not_found_exception.ResourceNotFoundException: <p>This error occurs when the specified resource can't be found. The resource might not exist, or isn't visible with the current credentials.</p> <p>Suggested action: Verify that the resource ID is correct and the resource is in the expected AWS region. Check IAM permissions for accessing the resource.</p>
            capo_partnercentral_selling.errors.throttling_exception.ThrottlingException: <p>This error occurs when there are too many requests sent. Review the provided quotas and adapt your usage to avoid throttling.</p> <p>This error occurs when there are too many requests sent. Review the provided <a href="https://docs.aws.amazon.com/partner-central/latest/selling-api/quotas.html">Quotas</a> and retry after the provided delay.</p>
            capo_partnercentral_selling.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service or business validation rules.</p> <p>Suggested action: Review the error message, including the failed fields and reasons, to correct the request payload.</p>
            capo_partnercentral_selling.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_partnercentral_selling.types.list_opportunity_bulk_job_results_request.ListOpportunityBulkJobResultsRequest]",
        ) -> OperationResponse[
            "capo_partnercentral_selling.types.list_opportunity_bulk_job_results_response.ListOpportunityBulkJobResultsResponse"
        ]:
            import capo_partnercentral_selling._operations.aws_partner_central_selling.list_opportunity_bulk_job_results

            output, http_response = (
                capo_partnercentral_selling._operations.aws_partner_central_selling.list_opportunity_bulk_job_results.list_opportunity_bulk_job_results(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListOpportunityBulkJobResults")
        )
        input_: capo_partnercentral_selling.types.list_opportunity_bulk_job_results_request.ListOpportunityBulkJobResultsRequest = {
            "catalog": catalog,
            "job_id": job_id,
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if status is not None:
            input_["status"] = status

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def start_opportunity_bulk_job(
        self,
        *,
        catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier",
        file_uri: "capo_partnercentral_selling.types.file_uri.FileUri",
        file_format: "capo_partnercentral_selling.types.bulk_file_format.BulkFileFormat",
        config_overrides: Optional[PartnerCentralSellingClientConfig] = None,
        client_token: Optional[
            "capo_partnercentral_selling.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_partnercentral_selling.types.start_opportunity_bulk_job_response.StartOpportunityBulkJobResponse":
        """<p>The <code>StartOpportunityBulkJob</code> operation creates or updates many opportunities in AWS Partner Central (Partner Central) from a single CSV file. The column headers in the file determine whether the job creates or updates opportunities.</p> <p>Returns a <code>JobId</code> for the job. Use <code>ListOpportunityBulkJobs</code> to track the job, <code>ListOpportunityBulkJobResults</code> to review each record, and <code>GetOpportunityBulkJobReportUrl</code> to download a report of the failed records.</p>

        Args:
            catalog (str): <p>Specifies the catalog for the request. Valid values:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the operation completes no more than one time. If this token matches a previous request with the same parameters, the operation returns the <code>JobId</code> of the original job. If you reuse the token with different parameters, the request fails with a <code>ConflictException</code>.</p>
            file_uri (str): <p>Specifies the location of the CSV file that contains the opportunities to create or update. Use one of the following:</p> <ul> <li> <p>An <code>s3://</code> URI of a file that you uploaded to Partner Central for your account. You can add only the <code>versionId</code> query parameter.</p> </li> <li> <p>An <code>https://</code> presigned Amazon S3 URL</p> </li> </ul> <p>The file must be a plain-text CSV file no larger than 100 MB.</p>
            file_format (capo_partnercentral_selling.types.bulk_file_format.BulkFileFormat): <p>Specifies the format of the input file. The only supported value is <code>CSV</code>.</p>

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
            req: "OperationRequest[capo_partnercentral_selling.types.start_opportunity_bulk_job_request.StartOpportunityBulkJobRequest]",
        ) -> OperationResponse[
            "capo_partnercentral_selling.types.start_opportunity_bulk_job_response.StartOpportunityBulkJobResponse"
        ]:
            import capo_partnercentral_selling._operations.aws_partner_central_selling.start_opportunity_bulk_job

            output, http_response = (
                capo_partnercentral_selling._operations.aws_partner_central_selling.start_opportunity_bulk_job.start_opportunity_bulk_job(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_partnercentral_selling.types.start_opportunity_bulk_job_request.StartOpportunityBulkJobRequest",
        ) -> dict[str, Any]:
            import capo_partnercentral_selling.types.start_opportunity_bulk_job_request

            return capo_partnercentral_selling.types.start_opportunity_bulk_job_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("StartOpportunityBulkJob", redact_input=_redact_input),
        )
        input_: capo_partnercentral_selling.types.start_opportunity_bulk_job_request.StartOpportunityBulkJobRequest = {
            "catalog": catalog,
            "client_token": client_token
            if client_token is not None
            else str(uuid.uuid4()),
            "file_uri": file_uri,
            "file_format": file_format,
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output


class AsyncOpportunityBulkJob:
    def __init__(self, service: AsyncPartnerCentralSellingClient) -> None:
        self._service = service

    async def list(
        self,
        *,
        catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier",
        config_overrides: Optional[AsyncPartnerCentralSellingClientConfig] = None,
        max_results: Optional[
            "capo_partnercentral_selling.types.page_size.PageSize"
        ] = None,
        next_token: Optional[str] = None,
        job_id: Optional[
            "capo_partnercentral_selling.types.bulk_job_id.BulkJobId"
        ] = None,
        status: Optional[
            "capo_partnercentral_selling.types.bulk_job_status.BulkJobStatus"
        ] = None,
    ) -> "capo_partnercentral_selling.types.list_opportunity_bulk_jobs_response.ListOpportunityBulkJobsResponse":
        """<p>Lists the opportunity bulk jobs in the specified catalog, newest first. You can filter the results by job identifier or status.</p> <p>Results are paginated. Use <code>NextToken</code> to retrieve additional results.</p>

        Args:
            catalog (str): <p>Specifies the catalog for the request. Valid values:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>
            max_results (int, optional): <p>Specifies the maximum number of results to return in a single call.</p> <p>Default: 20</p>
            next_token (str, optional): <p>A pagination token used to retrieve the next set of results in subsequent calls. This token is included in the response only if there are additional result pages available.</p>
            job_id (str, optional): <p>Filters the results to the bulk job with this identifier.</p>
            status (capo_partnercentral_selling.types.bulk_job_status.BulkJobStatus, optional): <p>Filters the results to bulk jobs with this status.</p>

        Raises:
            capo_partnercentral_selling.errors.access_denied_exception.AccessDeniedException: <p>This error occurs when you don't have permission to perform the requested action.</p> <p>You don’t have access to this action or resource. Review IAM policies or contact your AWS administrator for assistance.</p>
            capo_partnercentral_selling.errors.internal_server_exception.InternalServerException: <p>This error occurs when the specified resource can’t be found or doesn't exist. Resource ID and type might be incorrect.</p> <p>Suggested action: This is usually a transient error. Retry after the provided retry delay or a short interval. If the problem persists, contact AWS support.</p>
            capo_partnercentral_selling.errors.resource_not_found_exception.ResourceNotFoundException: <p>This error occurs when the specified resource can't be found. The resource might not exist, or isn't visible with the current credentials.</p> <p>Suggested action: Verify that the resource ID is correct and the resource is in the expected AWS region. Check IAM permissions for accessing the resource.</p>
            capo_partnercentral_selling.errors.throttling_exception.ThrottlingException: <p>This error occurs when there are too many requests sent. Review the provided quotas and adapt your usage to avoid throttling.</p> <p>This error occurs when there are too many requests sent. Review the provided <a href="https://docs.aws.amazon.com/partner-central/latest/selling-api/quotas.html">Quotas</a> and retry after the provided delay.</p>
            capo_partnercentral_selling.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service or business validation rules.</p> <p>Suggested action: Review the error message, including the failed fields and reasons, to correct the request payload.</p>
            capo_partnercentral_selling.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_selling.types.list_opportunity_bulk_jobs_request.ListOpportunityBulkJobsRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_selling.types.list_opportunity_bulk_jobs_response.ListOpportunityBulkJobsResponse"
        ]:
            import capo_partnercentral_selling._operations.aws_partner_central_selling.list_opportunity_bulk_jobs

            (
                output,
                http_response,
            ) = await capo_partnercentral_selling._operations.aws_partner_central_selling.list_opportunity_bulk_jobs.async_list_opportunity_bulk_jobs(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListOpportunityBulkJobs")
        )
        input_: capo_partnercentral_selling.types.list_opportunity_bulk_jobs_request.ListOpportunityBulkJobsRequest = {
            "catalog": catalog
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if job_id is not None:
            input_["job_id"] = job_id
        if status is not None:
            input_["status"] = status

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_opportunity_bulk_job_report_url(
        self,
        *,
        catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier",
        job_id: "capo_partnercentral_selling.types.bulk_job_id.BulkJobId",
        report_format: "capo_partnercentral_selling.types.bulk_file_format.BulkFileFormat",
        config_overrides: Optional[AsyncPartnerCentralSellingClientConfig] = None,
        report_type: Optional[
            "capo_partnercentral_selling.types.bulk_report_type.BulkReportType"
        ] = None,
    ) -> "capo_partnercentral_selling.types.get_opportunity_bulk_job_report_url_response.GetOpportunityBulkJobReportUrlResponse":
        """<p>Gets the status of the failed-records report for a finished opportunity bulk job and, when the report is ready, a temporary URL to download it.</p> <p>A report is available only after the job is <code>COMPLETED</code> or <code>FAILED</code>. The URL expires after 15 minutes, and the report expires after about 7 days.</p>

        Args:
            catalog (str): <p>Specifies the catalog for the request. Valid values:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>
            job_id (str): <p>Specifies the identifier of the bulk job.</p>
            report_format (capo_partnercentral_selling.types.bulk_file_format.BulkFileFormat): <p>Specifies the format of the report. The only supported value is <code>CSV</code>.</p>
            report_type (capo_partnercentral_selling.types.bulk_report_type.BulkReportType, optional): <p>Specifies which records the report covers. If you omit this field, the report covers the records that failed. <code>ALL_RECORDS</code> isn't supported yet, and a request for it fails with a <code>ValidationException</code>.</p>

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
            req: "AsyncOperationRequest[capo_partnercentral_selling.types.get_opportunity_bulk_job_report_url_request.GetOpportunityBulkJobReportUrlRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_selling.types.get_opportunity_bulk_job_report_url_response.GetOpportunityBulkJobReportUrlResponse"
        ]:
            import capo_partnercentral_selling._operations.aws_partner_central_selling.get_opportunity_bulk_job_report_url

            (
                output,
                http_response,
            ) = await capo_partnercentral_selling._operations.aws_partner_central_selling.get_opportunity_bulk_job_report_url.async_get_opportunity_bulk_job_report_url(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_partnercentral_selling.types.get_opportunity_bulk_job_report_url_response.GetOpportunityBulkJobReportUrlResponse",
        ) -> dict[str, Any]:
            import capo_partnercentral_selling.types.get_opportunity_bulk_job_report_url_response

            return capo_partnercentral_selling.types.get_opportunity_bulk_job_report_url_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "GetOpportunityBulkJobReportUrl", redact_output=_redact_output
            ),
        )
        input_: capo_partnercentral_selling.types.get_opportunity_bulk_job_report_url_request.GetOpportunityBulkJobReportUrlRequest = {
            "catalog": catalog,
            "job_id": job_id,
            "report_format": report_format,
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

    async def list_opportunity_bulk_job_results(
        self,
        *,
        catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier",
        job_id: "capo_partnercentral_selling.types.bulk_job_id.BulkJobId",
        config_overrides: Optional[AsyncPartnerCentralSellingClientConfig] = None,
        max_results: Optional[
            "capo_partnercentral_selling.types.page_size.PageSize"
        ] = None,
        next_token: Optional[str] = None,
        status: Optional[
            "capo_partnercentral_selling.types.bulk_record_status.BulkRecordStatus"
        ] = None,
    ) -> "capo_partnercentral_selling.types.list_opportunity_bulk_job_results_response.ListOpportunityBulkJobResultsResponse":
        """<p>Lists the outcome of each record in an opportunity bulk job. You can filter the results by record status.</p> <p>Results are paginated. Use <code>NextToken</code> to retrieve additional results.</p>

        Args:
            catalog (str): <p>Specifies the catalog for the request. Valid values:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>
            max_results (int, optional): <p>Specifies the maximum number of results to return in a single call.</p> <p>Default: 20</p>
            next_token (str, optional): <p>A pagination token used to retrieve the next set of results in subsequent calls. This token is included in the response only if there are additional result pages available.</p>
            job_id (str): <p>Specifies the identifier of the bulk job.</p>
            status (capo_partnercentral_selling.types.bulk_record_status.BulkRecordStatus, optional): <p>Filters the results to records with this status.</p>

        Raises:
            capo_partnercentral_selling.errors.access_denied_exception.AccessDeniedException: <p>This error occurs when you don't have permission to perform the requested action.</p> <p>You don’t have access to this action or resource. Review IAM policies or contact your AWS administrator for assistance.</p>
            capo_partnercentral_selling.errors.internal_server_exception.InternalServerException: <p>This error occurs when the specified resource can’t be found or doesn't exist. Resource ID and type might be incorrect.</p> <p>Suggested action: This is usually a transient error. Retry after the provided retry delay or a short interval. If the problem persists, contact AWS support.</p>
            capo_partnercentral_selling.errors.resource_not_found_exception.ResourceNotFoundException: <p>This error occurs when the specified resource can't be found. The resource might not exist, or isn't visible with the current credentials.</p> <p>Suggested action: Verify that the resource ID is correct and the resource is in the expected AWS region. Check IAM permissions for accessing the resource.</p>
            capo_partnercentral_selling.errors.throttling_exception.ThrottlingException: <p>This error occurs when there are too many requests sent. Review the provided quotas and adapt your usage to avoid throttling.</p> <p>This error occurs when there are too many requests sent. Review the provided <a href="https://docs.aws.amazon.com/partner-central/latest/selling-api/quotas.html">Quotas</a> and retry after the provided delay.</p>
            capo_partnercentral_selling.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service or business validation rules.</p> <p>Suggested action: Review the error message, including the failed fields and reasons, to correct the request payload.</p>
            capo_partnercentral_selling.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_selling.types.list_opportunity_bulk_job_results_request.ListOpportunityBulkJobResultsRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_selling.types.list_opportunity_bulk_job_results_response.ListOpportunityBulkJobResultsResponse"
        ]:
            import capo_partnercentral_selling._operations.aws_partner_central_selling.list_opportunity_bulk_job_results

            (
                output,
                http_response,
            ) = await capo_partnercentral_selling._operations.aws_partner_central_selling.list_opportunity_bulk_job_results.async_list_opportunity_bulk_job_results(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListOpportunityBulkJobResults")
        )
        input_: capo_partnercentral_selling.types.list_opportunity_bulk_job_results_request.ListOpportunityBulkJobResultsRequest = {
            "catalog": catalog,
            "job_id": job_id,
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if status is not None:
            input_["status"] = status

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_opportunity_bulk_job(
        self,
        *,
        catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier",
        file_uri: "capo_partnercentral_selling.types.file_uri.FileUri",
        file_format: "capo_partnercentral_selling.types.bulk_file_format.BulkFileFormat",
        config_overrides: Optional[AsyncPartnerCentralSellingClientConfig] = None,
        client_token: Optional[
            "capo_partnercentral_selling.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_partnercentral_selling.types.start_opportunity_bulk_job_response.StartOpportunityBulkJobResponse":
        """<p>The <code>StartOpportunityBulkJob</code> operation creates or updates many opportunities in AWS Partner Central (Partner Central) from a single CSV file. The column headers in the file determine whether the job creates or updates opportunities.</p> <p>Returns a <code>JobId</code> for the job. Use <code>ListOpportunityBulkJobs</code> to track the job, <code>ListOpportunityBulkJobResults</code> to review each record, and <code>GetOpportunityBulkJobReportUrl</code> to download a report of the failed records.</p>

        Args:
            catalog (str): <p>Specifies the catalog for the request. Valid values:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the operation completes no more than one time. If this token matches a previous request with the same parameters, the operation returns the <code>JobId</code> of the original job. If you reuse the token with different parameters, the request fails with a <code>ConflictException</code>.</p>
            file_uri (str): <p>Specifies the location of the CSV file that contains the opportunities to create or update. Use one of the following:</p> <ul> <li> <p>An <code>s3://</code> URI of a file that you uploaded to Partner Central for your account. You can add only the <code>versionId</code> query parameter.</p> </li> <li> <p>An <code>https://</code> presigned Amazon S3 URL</p> </li> </ul> <p>The file must be a plain-text CSV file no larger than 100 MB.</p>
            file_format (capo_partnercentral_selling.types.bulk_file_format.BulkFileFormat): <p>Specifies the format of the input file. The only supported value is <code>CSV</code>.</p>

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
            req: "AsyncOperationRequest[capo_partnercentral_selling.types.start_opportunity_bulk_job_request.StartOpportunityBulkJobRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_selling.types.start_opportunity_bulk_job_response.StartOpportunityBulkJobResponse"
        ]:
            import capo_partnercentral_selling._operations.aws_partner_central_selling.start_opportunity_bulk_job

            (
                output,
                http_response,
            ) = await capo_partnercentral_selling._operations.aws_partner_central_selling.start_opportunity_bulk_job.async_start_opportunity_bulk_job(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_partnercentral_selling.types.start_opportunity_bulk_job_request.StartOpportunityBulkJobRequest",
        ) -> dict[str, Any]:
            import capo_partnercentral_selling.types.start_opportunity_bulk_job_request

            return capo_partnercentral_selling.types.start_opportunity_bulk_job_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("StartOpportunityBulkJob", redact_input=_redact_input),
        )
        input_: capo_partnercentral_selling.types.start_opportunity_bulk_job_request.StartOpportunityBulkJobRequest = {
            "catalog": catalog,
            "client_token": client_token
            if client_token is not None
            else str(uuid.uuid4()),
            "file_uri": file_uri,
            "file_format": file_format,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output
