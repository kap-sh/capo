"""Generated from Smithy shape ``com.amazonaws.textract#Textract``."""

import uuid
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_textract._auth._signers
import capo_textract._auth._sigv4
from capo_textract._auth._identity import Credentials
from capo_textract._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_textract._auth._zapros_handler import AuthMiddleware
from capo_textract._pagination import resolve_path as _resolve_path
from capo_textract._services._aws_config import aaws_config
from capo_textract._services._pipeline import (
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
    import capo_textract.types.adapter_description
    import capo_textract.types.adapter_id
    import capo_textract.types.adapter_name
    import capo_textract.types.adapter_overview
    import capo_textract.types.adapter_version
    import capo_textract.types.adapter_version_dataset_config
    import capo_textract.types.adapter_version_overview
    import capo_textract.types.adapters_config
    import capo_textract.types.amazon_resource_name
    import capo_textract.types.analyze_document_request
    import capo_textract.types.analyze_document_response
    import capo_textract.types.analyze_expense_request
    import capo_textract.types.analyze_expense_response
    import capo_textract.types.analyze_id_request
    import capo_textract.types.analyze_id_response
    import capo_textract.types.auto_update
    import capo_textract.types.blueprint_arn
    import capo_textract.types.blueprint_filter
    import capo_textract.types.blueprint_items
    import capo_textract.types.blueprint_name
    import capo_textract.types.blueprint_schema
    import capo_textract.types.blueprint_summary
    import capo_textract.types.blueprint_version
    import capo_textract.types.client_request_token
    import capo_textract.types.create_adapter_request
    import capo_textract.types.create_adapter_response
    import capo_textract.types.create_adapter_version_request
    import capo_textract.types.create_adapter_version_response
    import capo_textract.types.create_blueprint_request
    import capo_textract.types.create_blueprint_response
    import capo_textract.types.create_blueprint_version_request
    import capo_textract.types.create_blueprint_version_response
    import capo_textract.types.create_project_request
    import capo_textract.types.create_project_response
    import capo_textract.types.custom_configuration
    import capo_textract.types.date_time
    import capo_textract.types.delete_adapter_request
    import capo_textract.types.delete_adapter_response
    import capo_textract.types.delete_adapter_version_request
    import capo_textract.types.delete_adapter_version_response
    import capo_textract.types.delete_blueprint_request
    import capo_textract.types.delete_blueprint_response
    import capo_textract.types.delete_project_request
    import capo_textract.types.delete_project_response
    import capo_textract.types.detect_document_text_request
    import capo_textract.types.detect_document_text_response
    import capo_textract.types.document
    import capo_textract.types.document_location
    import capo_textract.types.document_pages
    import capo_textract.types.encryption_configuration
    import capo_textract.types.extraction_configuration
    import capo_textract.types.feature_types
    import capo_textract.types.generative_configuration
    import capo_textract.types.get_adapter_request
    import capo_textract.types.get_adapter_response
    import capo_textract.types.get_adapter_version_request
    import capo_textract.types.get_adapter_version_response
    import capo_textract.types.get_blueprint_request
    import capo_textract.types.get_blueprint_response
    import capo_textract.types.get_document_analysis_request
    import capo_textract.types.get_document_analysis_response
    import capo_textract.types.get_document_insights_request
    import capo_textract.types.get_document_insights_response
    import capo_textract.types.get_document_text_detection_request
    import capo_textract.types.get_document_text_detection_response
    import capo_textract.types.get_expense_analysis_request
    import capo_textract.types.get_expense_analysis_response
    import capo_textract.types.get_lending_analysis_request
    import capo_textract.types.get_lending_analysis_response
    import capo_textract.types.get_lending_analysis_summary_request
    import capo_textract.types.get_lending_analysis_summary_response
    import capo_textract.types.get_project_request
    import capo_textract.types.get_project_response
    import capo_textract.types.human_loop_config
    import capo_textract.types.input_configuration
    import capo_textract.types.intelligence_pagination_token
    import capo_textract.types.job_arn
    import capo_textract.types.job_id
    import capo_textract.types.job_tag
    import capo_textract.types.kms_key_id
    import capo_textract.types.list_adapter_versions_request
    import capo_textract.types.list_adapter_versions_response
    import capo_textract.types.list_adapters_request
    import capo_textract.types.list_adapters_response
    import capo_textract.types.list_blueprints_request
    import capo_textract.types.list_blueprints_response
    import capo_textract.types.list_projects_request
    import capo_textract.types.list_projects_response
    import capo_textract.types.list_tags_for_resource_request
    import capo_textract.types.list_tags_for_resource_response
    import capo_textract.types.max_results
    import capo_textract.types.notification_channel
    import capo_textract.types.notification_configuration
    import capo_textract.types.output_config
    import capo_textract.types.output_configuration
    import capo_textract.types.pagination_token
    import capo_textract.types.project_arn
    import capo_textract.types.project_description
    import capo_textract.types.project_filter
    import capo_textract.types.project_name
    import capo_textract.types.project_summary
    import capo_textract.types.queries_config
    import capo_textract.types.resource_owner
    import capo_textract.types.sensitive_data_configuration
    import capo_textract.types.splitter_configuration
    import capo_textract.types.start_document_analysis_request
    import capo_textract.types.start_document_analysis_response
    import capo_textract.types.start_document_insights_request
    import capo_textract.types.start_document_insights_response
    import capo_textract.types.start_document_text_detection_request
    import capo_textract.types.start_document_text_detection_response
    import capo_textract.types.start_expense_analysis_request
    import capo_textract.types.start_expense_analysis_response
    import capo_textract.types.start_lending_analysis_request
    import capo_textract.types.start_lending_analysis_response
    import capo_textract.types.tag_key_list
    import capo_textract.types.tag_map
    import capo_textract.types.tag_resource_request
    import capo_textract.types.tag_resource_response
    import capo_textract.types.untag_resource_request
    import capo_textract.types.untag_resource_response
    import capo_textract.types.update_adapter_request
    import capo_textract.types.update_adapter_response
    import capo_textract.types.update_blueprint_request
    import capo_textract.types.update_blueprint_response
    import capo_textract.types.update_project_request
    import capo_textract.types.update_project_response


class AsyncTextractClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    protocol: Literal["awsJson1_1", "rpcv2Cbor"]
    region: str | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncTextractClient:
    """A client for the ``Textract`` service.

    Args:
        http_handler: HTTP handler for sending requests. If not provided, creates a default handler.
        operation_interceptors: Interceptors that wrap every operation call. If not provided, defaults to an empty list.
        retry_max_attempts: Maximum number of times to retry a failed operation. Defaults to 3.
        retry_mode: ``"standard"`` (the default) or ``"adaptive"``, which also slows the whole client down when the service throttles it.
        protocol: The wire protocol to call the service with. ``"rpcv2Cbor"`` needs the ``cbor`` extra.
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
        protocol: Literal["awsJson1_1", "rpcv2Cbor"] = "awsJson1_1",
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
        self._config = AsyncTextractClientConfig(
            {
                "operation_interceptors": operation_interceptors or [],
                "retry_max_attempts": retry_max_attempts,
                "retry_mode": retry_mode,
                "protocol": protocol,
                "region": region,
                "use_dual_stack": use_dual_stack,
                "use_fips": use_fips,
                "endpoint": endpoint,
                "credentials_provider": resolved_credentials_provider,
                "anonymous": anonymous,
            }
        )

    def _operation_options(
        self,
        config_overrides: Optional[AsyncTextractClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncTextractClientConfig = config_overrides or {}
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
            protocol=overrides.get(
                "protocol", self._config.get("protocol", "awsJson1_1")
            ),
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

    async def analyze_document(
        self,
        *,
        document: "capo_textract.types.document.Document",
        feature_types: "capo_textract.types.feature_types.FeatureTypes",
        config_overrides: Optional[AsyncTextractClientConfig] = None,
        human_loop_config: Optional[
            "capo_textract.types.human_loop_config.HumanLoopConfig"
        ] = None,
        queries_config: Optional[
            "capo_textract.types.queries_config.QueriesConfig"
        ] = None,
        adapters_config: Optional[
            "capo_textract.types.adapters_config.AdaptersConfig"
        ] = None,
    ) -> "capo_textract.types.analyze_document_response.AnalyzeDocumentResponse":
        """<p>Analyzes an input document for relationships between detected items. </p> <p>The types of information returned are as follows: </p> <ul> <li> <p>Form data (key-value pairs). The related information is returned in two <a>Block</a> objects, each of type <code>KEY_VALUE_SET</code>: a KEY <code>Block</code> object and a VALUE <code>Block</code> object. For example, <i>Name: Ana Silva Carolina</i> contains a key and value. <i>Name:</i> is the key. <i>Ana Silva Carolina</i> is the value.</p> </li> <li> <p>Table and table cell data. A TABLE <code>Block</code> object contains information about a detected table. A CELL <code>Block</code> object is returned for each cell in a table.</p> </li> <li> <p>Lines and words of text. A LINE <code>Block</code> object contains one or more WORD <code>Block</code> objects. All lines and words that are detected in the document are returned (including text that doesn't have a relationship with the value of <code>FeatureTypes</code>). </p> </li> <li> <p>Signatures. A SIGNATURE <code>Block</code> object contains the location information of a signature in a document. If used in conjunction with forms or tables, a signature can be given a Key-Value pairing or be detected in the cell of a table.</p> </li> <li> <p>Query. A QUERY Block object contains the query text, alias and link to the associated Query results block object.</p> </li> <li> <p>Query Result. A QUERY_RESULT Block object contains the answer to the query and an ID that connects it to the query asked. This Block also contains a confidence score.</p> </li> </ul> <p>Selection elements such as check boxes and option buttons (radio buttons) can be detected in form data and in tables. A SELECTION_ELEMENT <code>Block</code> object contains information about a selection element, including the selection status.</p> <p>You can choose which type of analysis to perform by specifying the <code>FeatureTypes</code> list. </p> <p>The output is returned in a list of <code>Block</code> objects.</p> <p> <code>AnalyzeDocument</code> is a synchronous operation. To analyze documents asynchronously, use <a>StartDocumentAnalysis</a>.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/textract/latest/dg/how-it-works-analyzing.html">Document Text Analysis</a>.</p>

        Args:
            document (capo_textract.types.document.Document): <p>The input document as base64-encoded bytes or an Amazon S3 object. If you use the AWS CLI to call Amazon Textract operations, you can't pass image bytes. The document must be an image in JPEG, PNG, PDF, or TIFF format.</p> <p>If you're using an AWS SDK to call Amazon Textract, you might not need to base64-encode image bytes that are passed using the <code>Bytes</code> field. </p>
            feature_types (list[capo_textract.types.feature_type.FeatureType]): <p>A list of the types of analysis to perform. Add TABLES to the list to return information about the tables that are detected in the input document. Add FORMS to return detected form data. Add SIGNATURES to return the locations of detected signatures. Add LAYOUT to the list to return information about the layout of the document. All lines and words detected in the document are included in the response (including text that isn't related to the value of <code>FeatureTypes</code>). </p>
            human_loop_config (capo_textract.types.human_loop_config.HumanLoopConfig, optional): <p>Sets the configuration for the human in the loop workflow for analyzing documents.</p> <note> <p>Amazon Textract uses Amazon Augmented AI (A2I) to run the human review workflows that you specify in <code>HumanLoopConfig</code>. A2I entered maintenance mode in July 2026 and no longer accepts new customers. If your account is not an existing A2I customer, requests fail with an <code>InvalidParameterException</code>. For more information, see <a href="https://aws.amazon.com/about-aws/whats-new/2026/06/aws-service-availability/">AWS service availability</a>. If you're an existing A2I customer but receive this error, contact AWS Support and request assistance from the A2I team.</p> </note>
            queries_config (capo_textract.types.queries_config.QueriesConfig, optional): <p>Contains Queries and the alias for those Queries, as determined by the input. </p>
            adapters_config (capo_textract.types.adapters_config.AdaptersConfig, optional): <p>Specifies the adapter to be used when analyzing a document.</p>

        Raises:
            capo_textract.errors.access_denied_exception.AccessDeniedException: <p>You aren't authorized to perform the action. Use the Amazon Resource Name (ARN) of an authorized user or IAM role to perform the operation.</p>
            capo_textract.errors.bad_document_exception.BadDocumentException: <p>Amazon Textract isn't able to read the document. For more information on the document limits in Amazon Textract, see <a href="https://docs.aws.amazon.com/textract/latest/dg/limits.html">Hard limits</a>.</p>
            capo_textract.errors.document_too_large_exception.DocumentTooLargeException: <p>The document can't be processed because it's too large. The maximum document size for synchronous operations 10 MB. The maximum document size for asynchronous operations is 500 MB for PDF files.</p>
            capo_textract.errors.human_loop_quota_exceeded_exception.HumanLoopQuotaExceededException: <p>Indicates you have exceeded the maximum number of active human in the loop workflows available</p>
            capo_textract.errors.internal_server_error.InternalServerError: <p>Amazon Textract experienced a service issue. Try your call again.</p>
            capo_textract.errors.invalid_parameter_exception.InvalidParameterException: <p>An input parameter violated a constraint. For example, in synchronous operations, an <code>InvalidParameterException</code> exception occurs when neither of the <code>S3Object</code> or <code>Bytes</code> values are supplied in the <code>Document</code> request parameter. Validate your parameter before calling the API operation again.</p>
            capo_textract.errors.invalid_s3_object_exception.InvalidS3ObjectException: <p>Amazon Textract is unable to access the S3 object that's specified in the request. for more information, <a href="https://docs.aws.amazon.com/AmazonS3/latest/dev/s3-access-control.html">Configure Access to Amazon S3</a> For troubleshooting information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/dev/troubleshooting.html">Troubleshooting Amazon S3</a> </p>
            capo_textract.errors.provisioned_throughput_exceeded_exception.ProvisionedThroughputExceededException: <p>The number of requests exceeded your throughput limit. If you want to increase this limit, contact Amazon Textract.</p>
            capo_textract.errors.throttling_exception.ThrottlingException: <p>Amazon Textract is temporarily unable to process the request. Try your call again.</p>
            capo_textract.errors.unsupported_document_exception.UnsupportedDocumentException: <p>The format of the input document isn't supported. Documents for operations can be in PNG, JPEG, PDF, or TIFF format.</p>
            capo_textract.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_textract.types.analyze_document_request.AnalyzeDocumentRequest]",
        ) -> AsyncOperationResponse[
            "capo_textract.types.analyze_document_response.AnalyzeDocumentResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_textract._operations.textract.aws_json1_1.analyze_document

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.aws_json1_1.analyze_document.async_analyze_document(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_textract._operations.textract.rpcv2_cbor.analyze_document

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.rpcv2_cbor.analyze_document.async_analyze_document(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AnalyzeDocument")
        )
        input_: capo_textract.types.analyze_document_request.AnalyzeDocumentRequest = {
            "document": document,
            "feature_types": feature_types,
        }
        if human_loop_config is not None:
            input_["human_loop_config"] = human_loop_config
        if queries_config is not None:
            input_["queries_config"] = queries_config
        if adapters_config is not None:
            input_["adapters_config"] = adapters_config

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def analyze_expense(
        self,
        *,
        document: "capo_textract.types.document.Document",
        config_overrides: Optional[AsyncTextractClientConfig] = None,
    ) -> "capo_textract.types.analyze_expense_response.AnalyzeExpenseResponse":
        """<p> <code>AnalyzeExpense</code> synchronously analyzes an input document for financially related relationships between text.</p> <p>Information is returned as <code>ExpenseDocuments</code> and seperated as follows:</p> <ul> <li> <p> <code>LineItemGroups</code>- A data set containing <code>LineItems</code> which store information about the lines of text, such as an item purchased and its price on a receipt.</p> </li> <li> <p> <code>SummaryFields</code>- Contains all other information a receipt, such as header information or the vendors name.</p> </li> </ul>

        Raises:
            capo_textract.errors.access_denied_exception.AccessDeniedException: <p>You aren't authorized to perform the action. Use the Amazon Resource Name (ARN) of an authorized user or IAM role to perform the operation.</p>
            capo_textract.errors.bad_document_exception.BadDocumentException: <p>Amazon Textract isn't able to read the document. For more information on the document limits in Amazon Textract, see <a href="https://docs.aws.amazon.com/textract/latest/dg/limits.html">Hard limits</a>.</p>
            capo_textract.errors.document_too_large_exception.DocumentTooLargeException: <p>The document can't be processed because it's too large. The maximum document size for synchronous operations 10 MB. The maximum document size for asynchronous operations is 500 MB for PDF files.</p>
            capo_textract.errors.internal_server_error.InternalServerError: <p>Amazon Textract experienced a service issue. Try your call again.</p>
            capo_textract.errors.invalid_parameter_exception.InvalidParameterException: <p>An input parameter violated a constraint. For example, in synchronous operations, an <code>InvalidParameterException</code> exception occurs when neither of the <code>S3Object</code> or <code>Bytes</code> values are supplied in the <code>Document</code> request parameter. Validate your parameter before calling the API operation again.</p>
            capo_textract.errors.invalid_s3_object_exception.InvalidS3ObjectException: <p>Amazon Textract is unable to access the S3 object that's specified in the request. for more information, <a href="https://docs.aws.amazon.com/AmazonS3/latest/dev/s3-access-control.html">Configure Access to Amazon S3</a> For troubleshooting information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/dev/troubleshooting.html">Troubleshooting Amazon S3</a> </p>
            capo_textract.errors.provisioned_throughput_exceeded_exception.ProvisionedThroughputExceededException: <p>The number of requests exceeded your throughput limit. If you want to increase this limit, contact Amazon Textract.</p>
            capo_textract.errors.throttling_exception.ThrottlingException: <p>Amazon Textract is temporarily unable to process the request. Try your call again.</p>
            capo_textract.errors.unsupported_document_exception.UnsupportedDocumentException: <p>The format of the input document isn't supported. Documents for operations can be in PNG, JPEG, PDF, or TIFF format.</p>
            capo_textract.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_textract.types.analyze_expense_request.AnalyzeExpenseRequest]",
        ) -> AsyncOperationResponse[
            "capo_textract.types.analyze_expense_response.AnalyzeExpenseResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_textract._operations.textract.aws_json1_1.analyze_expense

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.aws_json1_1.analyze_expense.async_analyze_expense(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_textract._operations.textract.rpcv2_cbor.analyze_expense

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.rpcv2_cbor.analyze_expense.async_analyze_expense(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AnalyzeExpense")
        )
        input_: capo_textract.types.analyze_expense_request.AnalyzeExpenseRequest = {
            "document": document
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def analyze_id(
        self,
        *,
        document_pages: "capo_textract.types.document_pages.DocumentPages",
        config_overrides: Optional[AsyncTextractClientConfig] = None,
    ) -> "capo_textract.types.analyze_id_response.AnalyzeIDResponse":
        """<p>Analyzes identity documents for relevant information. This information is extracted and returned as <code>IdentityDocumentFields</code>, which records both the normalized field and value of the extracted text. Unlike other Amazon Textract operations, <code>AnalyzeID</code> doesn't return any Geometry data.</p>

        Args:
            document_pages (list[capo_textract.types.document.Document]): <p>The document being passed to AnalyzeID.</p>

        Raises:
            capo_textract.errors.access_denied_exception.AccessDeniedException: <p>You aren't authorized to perform the action. Use the Amazon Resource Name (ARN) of an authorized user or IAM role to perform the operation.</p>
            capo_textract.errors.bad_document_exception.BadDocumentException: <p>Amazon Textract isn't able to read the document. For more information on the document limits in Amazon Textract, see <a href="https://docs.aws.amazon.com/textract/latest/dg/limits.html">Hard limits</a>.</p>
            capo_textract.errors.document_too_large_exception.DocumentTooLargeException: <p>The document can't be processed because it's too large. The maximum document size for synchronous operations 10 MB. The maximum document size for asynchronous operations is 500 MB for PDF files.</p>
            capo_textract.errors.internal_server_error.InternalServerError: <p>Amazon Textract experienced a service issue. Try your call again.</p>
            capo_textract.errors.invalid_parameter_exception.InvalidParameterException: <p>An input parameter violated a constraint. For example, in synchronous operations, an <code>InvalidParameterException</code> exception occurs when neither of the <code>S3Object</code> or <code>Bytes</code> values are supplied in the <code>Document</code> request parameter. Validate your parameter before calling the API operation again.</p>
            capo_textract.errors.invalid_s3_object_exception.InvalidS3ObjectException: <p>Amazon Textract is unable to access the S3 object that's specified in the request. for more information, <a href="https://docs.aws.amazon.com/AmazonS3/latest/dev/s3-access-control.html">Configure Access to Amazon S3</a> For troubleshooting information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/dev/troubleshooting.html">Troubleshooting Amazon S3</a> </p>
            capo_textract.errors.provisioned_throughput_exceeded_exception.ProvisionedThroughputExceededException: <p>The number of requests exceeded your throughput limit. If you want to increase this limit, contact Amazon Textract.</p>
            capo_textract.errors.throttling_exception.ThrottlingException: <p>Amazon Textract is temporarily unable to process the request. Try your call again.</p>
            capo_textract.errors.unsupported_document_exception.UnsupportedDocumentException: <p>The format of the input document isn't supported. Documents for operations can be in PNG, JPEG, PDF, or TIFF format.</p>
            capo_textract.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_textract.types.analyze_id_request.AnalyzeIDRequest]",
        ) -> AsyncOperationResponse[
            "capo_textract.types.analyze_id_response.AnalyzeIDResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_textract._operations.textract.aws_json1_1.analyze_id

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.aws_json1_1.analyze_id.async_analyze_id(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_textract._operations.textract.rpcv2_cbor.analyze_id

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.rpcv2_cbor.analyze_id.async_analyze_id(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AnalyzeID")
        )
        input_: capo_textract.types.analyze_id_request.AnalyzeIDRequest = {
            "document_pages": document_pages
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_adapter(
        self,
        *,
        adapter_name: "capo_textract.types.adapter_name.AdapterName",
        feature_types: "capo_textract.types.feature_types.FeatureTypes",
        config_overrides: Optional[AsyncTextractClientConfig] = None,
        client_request_token: Optional[
            "capo_textract.types.client_request_token.ClientRequestToken"
        ] = None,
        description: Optional[
            "capo_textract.types.adapter_description.AdapterDescription"
        ] = None,
        auto_update: Optional["capo_textract.types.auto_update.AutoUpdate"] = None,
        tags: Optional["capo_textract.types.tag_map.TagMap"] = None,
    ) -> "capo_textract.types.create_adapter_response.CreateAdapterResponse":
        """<p>Creates an adapter, which can be fine-tuned for enhanced performance on user provided documents. Takes an AdapterName and FeatureType. Currently the only supported feature type is <code>QUERIES</code>. You can also provide a Description, Tags, and a ClientRequestToken. You can choose whether or not the adapter should be AutoUpdated with the AutoUpdate argument. By default, AutoUpdate is set to DISABLED.</p>

        Args:
            adapter_name (str): <p>The name to be assigned to the adapter being created.</p>
            client_request_token (str, optional): <p>Idempotent token is used to recognize the request. If the same token is used with multiple CreateAdapter requests, the same session is returned. This token is employed to avoid unintentionally creating the same session multiple times.</p>
            description (str, optional): <p>The description to be assigned to the adapter being created.</p>
            feature_types (list[capo_textract.types.feature_type.FeatureType]): <p>The type of feature that the adapter is being trained on. Currrenly, supported feature types are: <code>QUERIES</code> </p>
            auto_update (capo_textract.types.auto_update.AutoUpdate, optional): <p>Controls whether or not the adapter should automatically update.</p>
            tags (dict[str, str], optional): <p>A list of tags to be added to the adapter.</p>

        Raises:
            capo_textract.errors.access_denied_exception.AccessDeniedException: <p>You aren't authorized to perform the action. Use the Amazon Resource Name (ARN) of an authorized user or IAM role to perform the operation.</p>
            capo_textract.errors.conflict_exception.ConflictException: <p>Updating or deleting a resource can cause an inconsistent state.</p>
            capo_textract.errors.idempotent_parameter_mismatch_exception.IdempotentParameterMismatchException: <p>A <code>ClientRequestToken</code> input parameter was reused with an operation, but at least one of the other input parameters is different from the previous call to the operation. </p>
            capo_textract.errors.internal_server_error.InternalServerError: <p>Amazon Textract experienced a service issue. Try your call again.</p>
            capo_textract.errors.invalid_parameter_exception.InvalidParameterException: <p>An input parameter violated a constraint. For example, in synchronous operations, an <code>InvalidParameterException</code> exception occurs when neither of the <code>S3Object</code> or <code>Bytes</code> values are supplied in the <code>Document</code> request parameter. Validate your parameter before calling the API operation again.</p>
            capo_textract.errors.limit_exceeded_exception.LimitExceededException: <p>An Amazon Textract service limit was exceeded. For example, if you start too many asynchronous jobs concurrently, calls to start operations (<code>StartDocumentTextDetection</code>, for example) raise a LimitExceededException exception (HTTP status code: 400) until the number of concurrently running jobs is below the Amazon Textract service limit. </p>
            capo_textract.errors.provisioned_throughput_exceeded_exception.ProvisionedThroughputExceededException: <p>The number of requests exceeded your throughput limit. If you want to increase this limit, contact Amazon Textract.</p>
            capo_textract.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>Returned when a request cannot be completed as it would exceed a maximum service quota.</p>
            capo_textract.errors.throttling_exception.ThrottlingException: <p>Amazon Textract is temporarily unable to process the request. Try your call again.</p>
            capo_textract.errors.validation_exception.ValidationException: <p> Indicates that a request was not valid. Check request for proper formatting. </p>
            capo_textract.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_textract.types.create_adapter_request.CreateAdapterRequest]",
        ) -> AsyncOperationResponse[
            "capo_textract.types.create_adapter_response.CreateAdapterResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_textract._operations.textract.aws_json1_1.create_adapter

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.aws_json1_1.create_adapter.async_create_adapter(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_textract._operations.textract.rpcv2_cbor.create_adapter

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.rpcv2_cbor.create_adapter.async_create_adapter(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateAdapter")
        )
        input_: capo_textract.types.create_adapter_request.CreateAdapterRequest = {
            "adapter_name": adapter_name,
            "feature_types": feature_types,
        }
        if client_request_token is None:
            client_request_token = str(uuid.uuid4())
        input_["client_request_token"] = client_request_token
        if description is not None:
            input_["description"] = description
        if auto_update is not None:
            input_["auto_update"] = auto_update
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_adapter_version(
        self,
        *,
        adapter_id: "capo_textract.types.adapter_id.AdapterId",
        dataset_config: "capo_textract.types.adapter_version_dataset_config.AdapterVersionDatasetConfig",
        output_config: "capo_textract.types.output_config.OutputConfig",
        config_overrides: Optional[AsyncTextractClientConfig] = None,
        client_request_token: Optional[
            "capo_textract.types.client_request_token.ClientRequestToken"
        ] = None,
        kms_key_id: Optional["capo_textract.types.kms_key_id.KMSKeyId"] = None,
        tags: Optional["capo_textract.types.tag_map.TagMap"] = None,
    ) -> "capo_textract.types.create_adapter_version_response.CreateAdapterVersionResponse":
        """<p>Creates a new version of an adapter. Operates on a provided AdapterId and a specified dataset provided via the DatasetConfig argument. Requires that you specify an Amazon S3 bucket with the OutputConfig argument. You can provide an optional KMSKeyId, an optional ClientRequestToken, and optional tags.</p>

        Args:
            adapter_id (str): <p>A string containing a unique ID for the adapter that will receive a new version.</p>
            client_request_token (str, optional): <p>Idempotent token is used to recognize the request. If the same token is used with multiple CreateAdapterVersion requests, the same session is returned. This token is employed to avoid unintentionally creating the same session multiple times.</p>
            dataset_config (capo_textract.types.adapter_version_dataset_config.AdapterVersionDatasetConfig): <p>Specifies a dataset used to train a new adapter version. Takes a ManifestS3Object as the value.</p>
            kms_key_id (str, optional): <p>The identifier for your AWS Key Management Service key (AWS KMS key). Used to encrypt your documents.</p>
            tags (dict[str, str], optional): <p>A set of tags (key-value pairs) that you want to attach to the adapter version. </p>

        Raises:
            capo_textract.errors.access_denied_exception.AccessDeniedException: <p>You aren't authorized to perform the action. Use the Amazon Resource Name (ARN) of an authorized user or IAM role to perform the operation.</p>
            capo_textract.errors.conflict_exception.ConflictException: <p>Updating or deleting a resource can cause an inconsistent state.</p>
            capo_textract.errors.idempotent_parameter_mismatch_exception.IdempotentParameterMismatchException: <p>A <code>ClientRequestToken</code> input parameter was reused with an operation, but at least one of the other input parameters is different from the previous call to the operation. </p>
            capo_textract.errors.internal_server_error.InternalServerError: <p>Amazon Textract experienced a service issue. Try your call again.</p>
            capo_textract.errors.invalid_kms_key_exception.InvalidKMSKeyException: <p> Indicates you do not have decrypt permissions with the KMS key entered, or the KMS key was entered incorrectly. </p>
            capo_textract.errors.invalid_parameter_exception.InvalidParameterException: <p>An input parameter violated a constraint. For example, in synchronous operations, an <code>InvalidParameterException</code> exception occurs when neither of the <code>S3Object</code> or <code>Bytes</code> values are supplied in the <code>Document</code> request parameter. Validate your parameter before calling the API operation again.</p>
            capo_textract.errors.invalid_s3_object_exception.InvalidS3ObjectException: <p>Amazon Textract is unable to access the S3 object that's specified in the request. for more information, <a href="https://docs.aws.amazon.com/AmazonS3/latest/dev/s3-access-control.html">Configure Access to Amazon S3</a> For troubleshooting information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/dev/troubleshooting.html">Troubleshooting Amazon S3</a> </p>
            capo_textract.errors.limit_exceeded_exception.LimitExceededException: <p>An Amazon Textract service limit was exceeded. For example, if you start too many asynchronous jobs concurrently, calls to start operations (<code>StartDocumentTextDetection</code>, for example) raise a LimitExceededException exception (HTTP status code: 400) until the number of concurrently running jobs is below the Amazon Textract service limit. </p>
            capo_textract.errors.provisioned_throughput_exceeded_exception.ProvisionedThroughputExceededException: <p>The number of requests exceeded your throughput limit. If you want to increase this limit, contact Amazon Textract.</p>
            capo_textract.errors.resource_not_found_exception.ResourceNotFoundException: <p> Returned when an operation tried to access a nonexistent resource. </p>
            capo_textract.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>Returned when a request cannot be completed as it would exceed a maximum service quota.</p>
            capo_textract.errors.throttling_exception.ThrottlingException: <p>Amazon Textract is temporarily unable to process the request. Try your call again.</p>
            capo_textract.errors.validation_exception.ValidationException: <p> Indicates that a request was not valid. Check request for proper formatting. </p>
            capo_textract.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_textract.types.create_adapter_version_request.CreateAdapterVersionRequest]",
        ) -> AsyncOperationResponse[
            "capo_textract.types.create_adapter_version_response.CreateAdapterVersionResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_textract._operations.textract.aws_json1_1.create_adapter_version

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.aws_json1_1.create_adapter_version.async_create_adapter_version(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_textract._operations.textract.rpcv2_cbor.create_adapter_version

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.rpcv2_cbor.create_adapter_version.async_create_adapter_version(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateAdapterVersion")
        )
        input_: capo_textract.types.create_adapter_version_request.CreateAdapterVersionRequest = {
            "adapter_id": adapter_id,
            "dataset_config": dataset_config,
            "output_config": output_config,
        }
        if client_request_token is None:
            client_request_token = str(uuid.uuid4())
        input_["client_request_token"] = client_request_token
        if kms_key_id is not None:
            input_["kms_key_id"] = kms_key_id
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_blueprint(
        self,
        *,
        blueprint_name: "capo_textract.types.blueprint_name.BlueprintName",
        schema: "capo_textract.types.blueprint_schema.BlueprintSchema",
        config_overrides: Optional[AsyncTextractClientConfig] = None,
        client_request_token: Optional[
            "capo_textract.types.client_request_token.ClientRequestToken"
        ] = None,
        encryption_configuration: Optional[
            "capo_textract.types.encryption_configuration.EncryptionConfiguration"
        ] = None,
        tags: Optional["capo_textract.types.tag_map.TagMap"] = None,
    ) -> "capo_textract.types.create_blueprint_response.CreateBlueprintResponse":
        """<p>Creates a blueprint that defines the schema Amazon Textract uses to extract structured data from a document during a document insights job. A blueprint describes the fields to extract and how to normalize them.</p>

        Args:
            client_request_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you use the same token for a request that matches a previous request, the service ignores the request, but does not return an error.</p>
            blueprint_name (str): <p>A unique name for the blueprint.</p>
            schema (str): <p>The schema of the blueprint, which defines the fields to extract and their expected structure.</p>
            encryption_configuration (capo_textract.types.encryption_configuration.EncryptionConfiguration, optional): <p>The AWS KMS encryption configuration used to encrypt the blueprint at rest.</p>
            tags (dict[str, str], optional): <p>A set of tags (key-value pairs) to assign to the blueprint.</p>

        Raises:
            capo_textract.errors.access_denied_exception.AccessDeniedException: <p>You aren't authorized to perform the action. Use the Amazon Resource Name (ARN) of an authorized user or IAM role to perform the operation.</p>
            capo_textract.errors.conflict_exception.ConflictException: <p>Updating or deleting a resource can cause an inconsistent state.</p>
            capo_textract.errors.internal_server_error.InternalServerError: <p>Amazon Textract experienced a service issue. Try your call again.</p>
            capo_textract.errors.invalid_parameter_exception.InvalidParameterException: <p>An input parameter violated a constraint. For example, in synchronous operations, an <code>InvalidParameterException</code> exception occurs when neither of the <code>S3Object</code> or <code>Bytes</code> values are supplied in the <code>Document</code> request parameter. Validate your parameter before calling the API operation again.</p>
            capo_textract.errors.limit_exceeded_exception.LimitExceededException: <p>An Amazon Textract service limit was exceeded. For example, if you start too many asynchronous jobs concurrently, calls to start operations (<code>StartDocumentTextDetection</code>, for example) raise a LimitExceededException exception (HTTP status code: 400) until the number of concurrently running jobs is below the Amazon Textract service limit. </p>
            capo_textract.errors.provisioned_throughput_exceeded_exception.ProvisionedThroughputExceededException: <p>The number of requests exceeded your throughput limit. If you want to increase this limit, contact Amazon Textract.</p>
            capo_textract.errors.validation_exception.ValidationException: <p> Indicates that a request was not valid. Check request for proper formatting. </p>
            capo_textract.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_textract.types.create_blueprint_request.CreateBlueprintRequest]",
        ) -> AsyncOperationResponse[
            "capo_textract.types.create_blueprint_response.CreateBlueprintResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_textract._operations.textract.aws_json1_1.create_blueprint

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.aws_json1_1.create_blueprint.async_create_blueprint(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_textract._operations.textract.rpcv2_cbor.create_blueprint

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.rpcv2_cbor.create_blueprint.async_create_blueprint(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateBlueprint")
        )
        input_: capo_textract.types.create_blueprint_request.CreateBlueprintRequest = {
            "blueprint_name": blueprint_name,
            "schema": schema,
        }
        if client_request_token is None:
            client_request_token = str(uuid.uuid4())
        input_["client_request_token"] = client_request_token
        if encryption_configuration is not None:
            input_["encryption_configuration"] = encryption_configuration
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_blueprint_version(
        self,
        *,
        blueprint_arn: "capo_textract.types.blueprint_arn.BlueprintArn",
        config_overrides: Optional[AsyncTextractClientConfig] = None,
        client_request_token: Optional[
            "capo_textract.types.client_request_token.ClientRequestToken"
        ] = None,
    ) -> "capo_textract.types.create_blueprint_version_response.CreateBlueprintVersionResponse":
        """<p>Creates a new, immutable version of an existing blueprint so that projects can pin to a specific version.</p>

        Args:
            blueprint_arn (str): <p>The Amazon Resource Name (ARN) of the blueprint to create a new version of.</p>
            client_request_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you use the same token for a request that matches a previous request, the service ignores the request, but does not return an error.</p>

        Raises:
            capo_textract.errors.access_denied_exception.AccessDeniedException: <p>You aren't authorized to perform the action. Use the Amazon Resource Name (ARN) of an authorized user or IAM role to perform the operation.</p>
            capo_textract.errors.conflict_exception.ConflictException: <p>Updating or deleting a resource can cause an inconsistent state.</p>
            capo_textract.errors.internal_server_error.InternalServerError: <p>Amazon Textract experienced a service issue. Try your call again.</p>
            capo_textract.errors.invalid_parameter_exception.InvalidParameterException: <p>An input parameter violated a constraint. For example, in synchronous operations, an <code>InvalidParameterException</code> exception occurs when neither of the <code>S3Object</code> or <code>Bytes</code> values are supplied in the <code>Document</code> request parameter. Validate your parameter before calling the API operation again.</p>
            capo_textract.errors.limit_exceeded_exception.LimitExceededException: <p>An Amazon Textract service limit was exceeded. For example, if you start too many asynchronous jobs concurrently, calls to start operations (<code>StartDocumentTextDetection</code>, for example) raise a LimitExceededException exception (HTTP status code: 400) until the number of concurrently running jobs is below the Amazon Textract service limit. </p>
            capo_textract.errors.provisioned_throughput_exceeded_exception.ProvisionedThroughputExceededException: <p>The number of requests exceeded your throughput limit. If you want to increase this limit, contact Amazon Textract.</p>
            capo_textract.errors.resource_not_found_exception.ResourceNotFoundException: <p> Returned when an operation tried to access a nonexistent resource. </p>
            capo_textract.errors.validation_exception.ValidationException: <p> Indicates that a request was not valid. Check request for proper formatting. </p>
            capo_textract.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_textract.types.create_blueprint_version_request.CreateBlueprintVersionRequest]",
        ) -> AsyncOperationResponse[
            "capo_textract.types.create_blueprint_version_response.CreateBlueprintVersionResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_textract._operations.textract.aws_json1_1.create_blueprint_version

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.aws_json1_1.create_blueprint_version.async_create_blueprint_version(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_textract._operations.textract.rpcv2_cbor.create_blueprint_version

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.rpcv2_cbor.create_blueprint_version.async_create_blueprint_version(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateBlueprintVersion")
        )
        input_: capo_textract.types.create_blueprint_version_request.CreateBlueprintVersionRequest = {
            "blueprint_arn": blueprint_arn
        }
        if client_request_token is None:
            client_request_token = str(uuid.uuid4())
        input_["client_request_token"] = client_request_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_project(
        self,
        *,
        project_name: "capo_textract.types.project_name.ProjectName",
        extraction_configuration: "capo_textract.types.extraction_configuration.ExtractionConfiguration",
        config_overrides: Optional[AsyncTextractClientConfig] = None,
        client_request_token: Optional[
            "capo_textract.types.client_request_token.ClientRequestToken"
        ] = None,
        project_description: Optional[
            "capo_textract.types.project_description.ProjectDescription"
        ] = None,
        generative_configuration: Optional[
            "capo_textract.types.generative_configuration.GenerativeConfiguration"
        ] = None,
        custom_configuration: Optional[
            "capo_textract.types.custom_configuration.CustomConfiguration"
        ] = None,
        splitter_configuration: Optional[
            "capo_textract.types.splitter_configuration.SplitterConfiguration"
        ] = None,
        sensitive_data_configuration: Optional[
            "capo_textract.types.sensitive_data_configuration.SensitiveDataConfiguration"
        ] = None,
        encryption_configuration: Optional[
            "capo_textract.types.encryption_configuration.EncryptionConfiguration"
        ] = None,
        tags: Optional["capo_textract.types.tag_map.TagMap"] = None,
    ) -> "capo_textract.types.create_project_response.CreateProjectResponse":
        """<p>Creates a project that groups the configuration used to run document insights jobs.</p>

        Args:
            client_request_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you use the same token for a request that matches a previous request, the service ignores the request, but does not return an error.</p>
            project_name (str): <p>A unique name for the project.</p>
            project_description (str, optional): <p>A description of the project.</p>
            extraction_configuration (capo_textract.types.extraction_configuration.ExtractionConfiguration): <p>The configuration that controls how Amazon Textract extracts content from the document, including bounding boxes, granularity, and output format.</p>
            generative_configuration (capo_textract.types.generative_configuration.GenerativeConfiguration, optional): <p>The configuration that controls generative capabilities such as summarization and figure captioning.</p>
            custom_configuration (capo_textract.types.custom_configuration.CustomConfiguration, optional): <p>The configuration that associates blueprints with the project for custom output extraction.</p>
            splitter_configuration (capo_textract.types.splitter_configuration.SplitterConfiguration, optional): <p>The configuration that controls whether multi-document packets are split into individual documents.</p>
            sensitive_data_configuration (capo_textract.types.sensitive_data_configuration.SensitiveDataConfiguration, optional): <p>The configuration that controls detection and redaction of sensitive data, such as personally identifiable information (PII).</p>
            encryption_configuration (capo_textract.types.encryption_configuration.EncryptionConfiguration, optional): <p>The AWS KMS encryption configuration used to encrypt the project at rest. If you don't specify a value, Amazon Textract encrypts the project using an AWS owned key.</p>
            tags (dict[str, str], optional): <p>A set of tags (key-value pairs) to assign to the project.</p>

        Raises:
            capo_textract.errors.access_denied_exception.AccessDeniedException: <p>You aren't authorized to perform the action. Use the Amazon Resource Name (ARN) of an authorized user or IAM role to perform the operation.</p>
            capo_textract.errors.conflict_exception.ConflictException: <p>Updating or deleting a resource can cause an inconsistent state.</p>
            capo_textract.errors.internal_server_error.InternalServerError: <p>Amazon Textract experienced a service issue. Try your call again.</p>
            capo_textract.errors.invalid_parameter_exception.InvalidParameterException: <p>An input parameter violated a constraint. For example, in synchronous operations, an <code>InvalidParameterException</code> exception occurs when neither of the <code>S3Object</code> or <code>Bytes</code> values are supplied in the <code>Document</code> request parameter. Validate your parameter before calling the API operation again.</p>
            capo_textract.errors.limit_exceeded_exception.LimitExceededException: <p>An Amazon Textract service limit was exceeded. For example, if you start too many asynchronous jobs concurrently, calls to start operations (<code>StartDocumentTextDetection</code>, for example) raise a LimitExceededException exception (HTTP status code: 400) until the number of concurrently running jobs is below the Amazon Textract service limit. </p>
            capo_textract.errors.provisioned_throughput_exceeded_exception.ProvisionedThroughputExceededException: <p>The number of requests exceeded your throughput limit. If you want to increase this limit, contact Amazon Textract.</p>
            capo_textract.errors.resource_not_found_exception.ResourceNotFoundException: <p> Returned when an operation tried to access a nonexistent resource. </p>
            capo_textract.errors.validation_exception.ValidationException: <p> Indicates that a request was not valid. Check request for proper formatting. </p>
            capo_textract.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_textract.types.create_project_request.CreateProjectRequest]",
        ) -> AsyncOperationResponse[
            "capo_textract.types.create_project_response.CreateProjectResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_textract._operations.textract.aws_json1_1.create_project

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.aws_json1_1.create_project.async_create_project(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_textract._operations.textract.rpcv2_cbor.create_project

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.rpcv2_cbor.create_project.async_create_project(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateProject")
        )
        input_: capo_textract.types.create_project_request.CreateProjectRequest = {
            "project_name": project_name,
            "extraction_configuration": extraction_configuration,
        }
        if client_request_token is None:
            client_request_token = str(uuid.uuid4())
        input_["client_request_token"] = client_request_token
        if project_description is not None:
            input_["project_description"] = project_description
        if generative_configuration is not None:
            input_["generative_configuration"] = generative_configuration
        if custom_configuration is not None:
            input_["custom_configuration"] = custom_configuration
        if splitter_configuration is not None:
            input_["splitter_configuration"] = splitter_configuration
        if sensitive_data_configuration is not None:
            input_["sensitive_data_configuration"] = sensitive_data_configuration
        if encryption_configuration is not None:
            input_["encryption_configuration"] = encryption_configuration
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_adapter(
        self,
        *,
        adapter_id: "capo_textract.types.adapter_id.AdapterId",
        config_overrides: Optional[AsyncTextractClientConfig] = None,
    ) -> "capo_textract.types.delete_adapter_response.DeleteAdapterResponse":
        """<p>Deletes an Amazon Textract adapter. Takes an AdapterId and deletes the adapter specified by the ID.</p>

        Args:
            adapter_id (str): <p>A string containing a unique ID for the adapter to be deleted.</p>

        Raises:
            capo_textract.errors.access_denied_exception.AccessDeniedException: <p>You aren't authorized to perform the action. Use the Amazon Resource Name (ARN) of an authorized user or IAM role to perform the operation.</p>
            capo_textract.errors.conflict_exception.ConflictException: <p>Updating or deleting a resource can cause an inconsistent state.</p>
            capo_textract.errors.internal_server_error.InternalServerError: <p>Amazon Textract experienced a service issue. Try your call again.</p>
            capo_textract.errors.invalid_parameter_exception.InvalidParameterException: <p>An input parameter violated a constraint. For example, in synchronous operations, an <code>InvalidParameterException</code> exception occurs when neither of the <code>S3Object</code> or <code>Bytes</code> values are supplied in the <code>Document</code> request parameter. Validate your parameter before calling the API operation again.</p>
            capo_textract.errors.provisioned_throughput_exceeded_exception.ProvisionedThroughputExceededException: <p>The number of requests exceeded your throughput limit. If you want to increase this limit, contact Amazon Textract.</p>
            capo_textract.errors.resource_not_found_exception.ResourceNotFoundException: <p> Returned when an operation tried to access a nonexistent resource. </p>
            capo_textract.errors.throttling_exception.ThrottlingException: <p>Amazon Textract is temporarily unable to process the request. Try your call again.</p>
            capo_textract.errors.validation_exception.ValidationException: <p> Indicates that a request was not valid. Check request for proper formatting. </p>
            capo_textract.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_textract.types.delete_adapter_request.DeleteAdapterRequest]",
        ) -> AsyncOperationResponse[
            "capo_textract.types.delete_adapter_response.DeleteAdapterResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_textract._operations.textract.aws_json1_1.delete_adapter

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.aws_json1_1.delete_adapter.async_delete_adapter(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_textract._operations.textract.rpcv2_cbor.delete_adapter

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.rpcv2_cbor.delete_adapter.async_delete_adapter(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteAdapter")
        )
        input_: capo_textract.types.delete_adapter_request.DeleteAdapterRequest = {
            "adapter_id": adapter_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_adapter_version(
        self,
        *,
        adapter_id: "capo_textract.types.adapter_id.AdapterId",
        adapter_version: "capo_textract.types.adapter_version.AdapterVersion",
        config_overrides: Optional[AsyncTextractClientConfig] = None,
    ) -> "capo_textract.types.delete_adapter_version_response.DeleteAdapterVersionResponse":
        """<p>Deletes an Amazon Textract adapter version. Requires that you specify both an AdapterId and a AdapterVersion. Deletes the adapter version specified by the AdapterId and the AdapterVersion.</p>

        Args:
            adapter_id (str): <p>A string containing a unique ID for the adapter version that will be deleted.</p>
            adapter_version (str): <p>Specifies the adapter version to be deleted.</p>

        Raises:
            capo_textract.errors.access_denied_exception.AccessDeniedException: <p>You aren't authorized to perform the action. Use the Amazon Resource Name (ARN) of an authorized user or IAM role to perform the operation.</p>
            capo_textract.errors.conflict_exception.ConflictException: <p>Updating or deleting a resource can cause an inconsistent state.</p>
            capo_textract.errors.internal_server_error.InternalServerError: <p>Amazon Textract experienced a service issue. Try your call again.</p>
            capo_textract.errors.invalid_parameter_exception.InvalidParameterException: <p>An input parameter violated a constraint. For example, in synchronous operations, an <code>InvalidParameterException</code> exception occurs when neither of the <code>S3Object</code> or <code>Bytes</code> values are supplied in the <code>Document</code> request parameter. Validate your parameter before calling the API operation again.</p>
            capo_textract.errors.provisioned_throughput_exceeded_exception.ProvisionedThroughputExceededException: <p>The number of requests exceeded your throughput limit. If you want to increase this limit, contact Amazon Textract.</p>
            capo_textract.errors.resource_not_found_exception.ResourceNotFoundException: <p> Returned when an operation tried to access a nonexistent resource. </p>
            capo_textract.errors.throttling_exception.ThrottlingException: <p>Amazon Textract is temporarily unable to process the request. Try your call again.</p>
            capo_textract.errors.validation_exception.ValidationException: <p> Indicates that a request was not valid. Check request for proper formatting. </p>
            capo_textract.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_textract.types.delete_adapter_version_request.DeleteAdapterVersionRequest]",
        ) -> AsyncOperationResponse[
            "capo_textract.types.delete_adapter_version_response.DeleteAdapterVersionResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_textract._operations.textract.aws_json1_1.delete_adapter_version

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.aws_json1_1.delete_adapter_version.async_delete_adapter_version(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_textract._operations.textract.rpcv2_cbor.delete_adapter_version

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.rpcv2_cbor.delete_adapter_version.async_delete_adapter_version(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteAdapterVersion")
        )
        input_: capo_textract.types.delete_adapter_version_request.DeleteAdapterVersionRequest = {
            "adapter_id": adapter_id,
            "adapter_version": adapter_version,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_blueprint(
        self,
        *,
        blueprint_arn: "capo_textract.types.blueprint_arn.BlueprintArn",
        config_overrides: Optional[AsyncTextractClientConfig] = None,
        blueprint_version: Optional[
            "capo_textract.types.blueprint_version.BlueprintVersion"
        ] = None,
    ) -> "capo_textract.types.delete_blueprint_response.DeleteBlueprintResponse":
        """<p>Deletes a blueprint, or a specific version of a blueprint.</p>

        Args:
            blueprint_arn (str): <p>The Amazon Resource Name (ARN) of the blueprint to delete.</p>
            blueprint_version (str, optional): <p>The version of the blueprint to delete. If omitted, the entire blueprint and all of its versions are deleted.</p>

        Raises:
            capo_textract.errors.access_denied_exception.AccessDeniedException: <p>You aren't authorized to perform the action. Use the Amazon Resource Name (ARN) of an authorized user or IAM role to perform the operation.</p>
            capo_textract.errors.conflict_exception.ConflictException: <p>Updating or deleting a resource can cause an inconsistent state.</p>
            capo_textract.errors.internal_server_error.InternalServerError: <p>Amazon Textract experienced a service issue. Try your call again.</p>
            capo_textract.errors.invalid_parameter_exception.InvalidParameterException: <p>An input parameter violated a constraint. For example, in synchronous operations, an <code>InvalidParameterException</code> exception occurs when neither of the <code>S3Object</code> or <code>Bytes</code> values are supplied in the <code>Document</code> request parameter. Validate your parameter before calling the API operation again.</p>
            capo_textract.errors.provisioned_throughput_exceeded_exception.ProvisionedThroughputExceededException: <p>The number of requests exceeded your throughput limit. If you want to increase this limit, contact Amazon Textract.</p>
            capo_textract.errors.resource_not_found_exception.ResourceNotFoundException: <p> Returned when an operation tried to access a nonexistent resource. </p>
            capo_textract.errors.validation_exception.ValidationException: <p> Indicates that a request was not valid. Check request for proper formatting. </p>
            capo_textract.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_textract.types.delete_blueprint_request.DeleteBlueprintRequest]",
        ) -> AsyncOperationResponse[
            "capo_textract.types.delete_blueprint_response.DeleteBlueprintResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_textract._operations.textract.aws_json1_1.delete_blueprint

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.aws_json1_1.delete_blueprint.async_delete_blueprint(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_textract._operations.textract.rpcv2_cbor.delete_blueprint

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.rpcv2_cbor.delete_blueprint.async_delete_blueprint(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteBlueprint")
        )
        input_: capo_textract.types.delete_blueprint_request.DeleteBlueprintRequest = {
            "blueprint_arn": blueprint_arn
        }
        if blueprint_version is not None:
            input_["blueprint_version"] = blueprint_version

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_project(
        self,
        *,
        project_arn: "capo_textract.types.project_arn.ProjectArn",
        config_overrides: Optional[AsyncTextractClientConfig] = None,
    ) -> "capo_textract.types.delete_project_response.DeleteProjectResponse":
        """<p>Deletes a project.</p>

        Args:
            project_arn (str): <p>The Amazon Resource Name (ARN) of the project to delete.</p>

        Raises:
            capo_textract.errors.access_denied_exception.AccessDeniedException: <p>You aren't authorized to perform the action. Use the Amazon Resource Name (ARN) of an authorized user or IAM role to perform the operation.</p>
            capo_textract.errors.internal_server_error.InternalServerError: <p>Amazon Textract experienced a service issue. Try your call again.</p>
            capo_textract.errors.invalid_parameter_exception.InvalidParameterException: <p>An input parameter violated a constraint. For example, in synchronous operations, an <code>InvalidParameterException</code> exception occurs when neither of the <code>S3Object</code> or <code>Bytes</code> values are supplied in the <code>Document</code> request parameter. Validate your parameter before calling the API operation again.</p>
            capo_textract.errors.provisioned_throughput_exceeded_exception.ProvisionedThroughputExceededException: <p>The number of requests exceeded your throughput limit. If you want to increase this limit, contact Amazon Textract.</p>
            capo_textract.errors.resource_not_found_exception.ResourceNotFoundException: <p> Returned when an operation tried to access a nonexistent resource. </p>
            capo_textract.errors.validation_exception.ValidationException: <p> Indicates that a request was not valid. Check request for proper formatting. </p>
            capo_textract.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_textract.types.delete_project_request.DeleteProjectRequest]",
        ) -> AsyncOperationResponse[
            "capo_textract.types.delete_project_response.DeleteProjectResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_textract._operations.textract.aws_json1_1.delete_project

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.aws_json1_1.delete_project.async_delete_project(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_textract._operations.textract.rpcv2_cbor.delete_project

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.rpcv2_cbor.delete_project.async_delete_project(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteProject")
        )
        input_: capo_textract.types.delete_project_request.DeleteProjectRequest = {
            "project_arn": project_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def detect_document_text(
        self,
        *,
        document: "capo_textract.types.document.Document",
        config_overrides: Optional[AsyncTextractClientConfig] = None,
    ) -> "capo_textract.types.detect_document_text_response.DetectDocumentTextResponse":
        """<p>Detects text in the input document. Amazon Textract can detect lines of text and the words that make up a line of text. The input document must be in one of the following image formats: JPEG, PNG, PDF, or TIFF. <code>DetectDocumentText</code> returns the detected text in an array of <a>Block</a> objects. </p> <p>Each document page has as an associated <code>Block</code> of type PAGE. Each PAGE <code>Block</code> object is the parent of LINE <code>Block</code> objects that represent the lines of detected text on a page. A LINE <code>Block</code> object is a parent for each word that makes up the line. Words are represented by <code>Block</code> objects of type WORD.</p> <p> <code>DetectDocumentText</code> is a synchronous operation. To analyze documents asynchronously, use <a>StartDocumentTextDetection</a>.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/textract/latest/dg/how-it-works-detecting.html">Document Text Detection</a>.</p>

        Args:
            document (capo_textract.types.document.Document): <p>The input document as base64-encoded bytes or an Amazon S3 object. If you use the AWS CLI to call Amazon Textract operations, you can't pass image bytes. The document must be an image in JPEG or PNG format.</p> <p>If you're using an AWS SDK to call Amazon Textract, you might not need to base64-encode image bytes that are passed using the <code>Bytes</code> field. </p>

        Raises:
            capo_textract.errors.access_denied_exception.AccessDeniedException: <p>You aren't authorized to perform the action. Use the Amazon Resource Name (ARN) of an authorized user or IAM role to perform the operation.</p>
            capo_textract.errors.bad_document_exception.BadDocumentException: <p>Amazon Textract isn't able to read the document. For more information on the document limits in Amazon Textract, see <a href="https://docs.aws.amazon.com/textract/latest/dg/limits.html">Hard limits</a>.</p>
            capo_textract.errors.document_too_large_exception.DocumentTooLargeException: <p>The document can't be processed because it's too large. The maximum document size for synchronous operations 10 MB. The maximum document size for asynchronous operations is 500 MB for PDF files.</p>
            capo_textract.errors.internal_server_error.InternalServerError: <p>Amazon Textract experienced a service issue. Try your call again.</p>
            capo_textract.errors.invalid_parameter_exception.InvalidParameterException: <p>An input parameter violated a constraint. For example, in synchronous operations, an <code>InvalidParameterException</code> exception occurs when neither of the <code>S3Object</code> or <code>Bytes</code> values are supplied in the <code>Document</code> request parameter. Validate your parameter before calling the API operation again.</p>
            capo_textract.errors.invalid_s3_object_exception.InvalidS3ObjectException: <p>Amazon Textract is unable to access the S3 object that's specified in the request. for more information, <a href="https://docs.aws.amazon.com/AmazonS3/latest/dev/s3-access-control.html">Configure Access to Amazon S3</a> For troubleshooting information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/dev/troubleshooting.html">Troubleshooting Amazon S3</a> </p>
            capo_textract.errors.provisioned_throughput_exceeded_exception.ProvisionedThroughputExceededException: <p>The number of requests exceeded your throughput limit. If you want to increase this limit, contact Amazon Textract.</p>
            capo_textract.errors.throttling_exception.ThrottlingException: <p>Amazon Textract is temporarily unable to process the request. Try your call again.</p>
            capo_textract.errors.unsupported_document_exception.UnsupportedDocumentException: <p>The format of the input document isn't supported. Documents for operations can be in PNG, JPEG, PDF, or TIFF format.</p>
            capo_textract.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_textract.types.detect_document_text_request.DetectDocumentTextRequest]",
        ) -> AsyncOperationResponse[
            "capo_textract.types.detect_document_text_response.DetectDocumentTextResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_textract._operations.textract.aws_json1_1.detect_document_text

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.aws_json1_1.detect_document_text.async_detect_document_text(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_textract._operations.textract.rpcv2_cbor.detect_document_text

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.rpcv2_cbor.detect_document_text.async_detect_document_text(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DetectDocumentText")
        )
        input_: capo_textract.types.detect_document_text_request.DetectDocumentTextRequest = {
            "document": document
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_adapter(
        self,
        *,
        adapter_id: "capo_textract.types.adapter_id.AdapterId",
        config_overrides: Optional[AsyncTextractClientConfig] = None,
    ) -> "capo_textract.types.get_adapter_response.GetAdapterResponse":
        """<p>Gets configuration information for an adapter specified by an AdapterId, returning information on AdapterName, Description, CreationTime, AutoUpdate status, and FeatureTypes.</p>

        Args:
            adapter_id (str): <p>A string containing a unique ID for the adapter.</p>

        Raises:
            capo_textract.errors.access_denied_exception.AccessDeniedException: <p>You aren't authorized to perform the action. Use the Amazon Resource Name (ARN) of an authorized user or IAM role to perform the operation.</p>
            capo_textract.errors.internal_server_error.InternalServerError: <p>Amazon Textract experienced a service issue. Try your call again.</p>
            capo_textract.errors.invalid_parameter_exception.InvalidParameterException: <p>An input parameter violated a constraint. For example, in synchronous operations, an <code>InvalidParameterException</code> exception occurs when neither of the <code>S3Object</code> or <code>Bytes</code> values are supplied in the <code>Document</code> request parameter. Validate your parameter before calling the API operation again.</p>
            capo_textract.errors.provisioned_throughput_exceeded_exception.ProvisionedThroughputExceededException: <p>The number of requests exceeded your throughput limit. If you want to increase this limit, contact Amazon Textract.</p>
            capo_textract.errors.resource_not_found_exception.ResourceNotFoundException: <p> Returned when an operation tried to access a nonexistent resource. </p>
            capo_textract.errors.throttling_exception.ThrottlingException: <p>Amazon Textract is temporarily unable to process the request. Try your call again.</p>
            capo_textract.errors.validation_exception.ValidationException: <p> Indicates that a request was not valid. Check request for proper formatting. </p>
            capo_textract.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_textract.types.get_adapter_request.GetAdapterRequest]",
        ) -> AsyncOperationResponse[
            "capo_textract.types.get_adapter_response.GetAdapterResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_textract._operations.textract.aws_json1_1.get_adapter

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.aws_json1_1.get_adapter.async_get_adapter(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_textract._operations.textract.rpcv2_cbor.get_adapter

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.rpcv2_cbor.get_adapter.async_get_adapter(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAdapter")
        )
        input_: capo_textract.types.get_adapter_request.GetAdapterRequest = {
            "adapter_id": adapter_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_adapter_version(
        self,
        *,
        adapter_id: "capo_textract.types.adapter_id.AdapterId",
        adapter_version: "capo_textract.types.adapter_version.AdapterVersion",
        config_overrides: Optional[AsyncTextractClientConfig] = None,
    ) -> "capo_textract.types.get_adapter_version_response.GetAdapterVersionResponse":
        """<p>Gets configuration information for the specified adapter version, including: AdapterId, AdapterVersion, FeatureTypes, Status, StatusMessage, DatasetConfig, KMSKeyId, OutputConfig, Tags and EvaluationMetrics.</p>

        Args:
            adapter_id (str): <p>A string specifying a unique ID for the adapter version you want to retrieve information for.</p>
            adapter_version (str): <p>A string specifying the adapter version you want to retrieve information for.</p>

        Raises:
            capo_textract.errors.access_denied_exception.AccessDeniedException: <p>You aren't authorized to perform the action. Use the Amazon Resource Name (ARN) of an authorized user or IAM role to perform the operation.</p>
            capo_textract.errors.internal_server_error.InternalServerError: <p>Amazon Textract experienced a service issue. Try your call again.</p>
            capo_textract.errors.invalid_parameter_exception.InvalidParameterException: <p>An input parameter violated a constraint. For example, in synchronous operations, an <code>InvalidParameterException</code> exception occurs when neither of the <code>S3Object</code> or <code>Bytes</code> values are supplied in the <code>Document</code> request parameter. Validate your parameter before calling the API operation again.</p>
            capo_textract.errors.provisioned_throughput_exceeded_exception.ProvisionedThroughputExceededException: <p>The number of requests exceeded your throughput limit. If you want to increase this limit, contact Amazon Textract.</p>
            capo_textract.errors.resource_not_found_exception.ResourceNotFoundException: <p> Returned when an operation tried to access a nonexistent resource. </p>
            capo_textract.errors.throttling_exception.ThrottlingException: <p>Amazon Textract is temporarily unable to process the request. Try your call again.</p>
            capo_textract.errors.validation_exception.ValidationException: <p> Indicates that a request was not valid. Check request for proper formatting. </p>
            capo_textract.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_textract.types.get_adapter_version_request.GetAdapterVersionRequest]",
        ) -> AsyncOperationResponse[
            "capo_textract.types.get_adapter_version_response.GetAdapterVersionResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_textract._operations.textract.aws_json1_1.get_adapter_version

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.aws_json1_1.get_adapter_version.async_get_adapter_version(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_textract._operations.textract.rpcv2_cbor.get_adapter_version

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.rpcv2_cbor.get_adapter_version.async_get_adapter_version(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAdapterVersion")
        )
        input_: capo_textract.types.get_adapter_version_request.GetAdapterVersionRequest = {
            "adapter_id": adapter_id,
            "adapter_version": adapter_version,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_blueprint(
        self,
        *,
        blueprint_arn: "capo_textract.types.blueprint_arn.BlueprintArn",
        config_overrides: Optional[AsyncTextractClientConfig] = None,
        blueprint_version: Optional[
            "capo_textract.types.blueprint_version.BlueprintVersion"
        ] = None,
    ) -> "capo_textract.types.get_blueprint_response.GetBlueprintResponse":
        """<p>Gets the details of a blueprint, including its schema, encryption settings, and timestamps.</p>

        Args:
            blueprint_arn (str): <p>The Amazon Resource Name (ARN) of the blueprint to retrieve.</p>
            blueprint_version (str, optional): <p>The version of the blueprint to retrieve. If omitted, the latest version is returned.</p>

        Raises:
            capo_textract.errors.access_denied_exception.AccessDeniedException: <p>You aren't authorized to perform the action. Use the Amazon Resource Name (ARN) of an authorized user or IAM role to perform the operation.</p>
            capo_textract.errors.internal_server_error.InternalServerError: <p>Amazon Textract experienced a service issue. Try your call again.</p>
            capo_textract.errors.invalid_parameter_exception.InvalidParameterException: <p>An input parameter violated a constraint. For example, in synchronous operations, an <code>InvalidParameterException</code> exception occurs when neither of the <code>S3Object</code> or <code>Bytes</code> values are supplied in the <code>Document</code> request parameter. Validate your parameter before calling the API operation again.</p>
            capo_textract.errors.provisioned_throughput_exceeded_exception.ProvisionedThroughputExceededException: <p>The number of requests exceeded your throughput limit. If you want to increase this limit, contact Amazon Textract.</p>
            capo_textract.errors.resource_not_found_exception.ResourceNotFoundException: <p> Returned when an operation tried to access a nonexistent resource. </p>
            capo_textract.errors.validation_exception.ValidationException: <p> Indicates that a request was not valid. Check request for proper formatting. </p>
            capo_textract.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_textract.types.get_blueprint_request.GetBlueprintRequest]",
        ) -> AsyncOperationResponse[
            "capo_textract.types.get_blueprint_response.GetBlueprintResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_textract._operations.textract.aws_json1_1.get_blueprint

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.aws_json1_1.get_blueprint.async_get_blueprint(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_textract._operations.textract.rpcv2_cbor.get_blueprint

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.rpcv2_cbor.get_blueprint.async_get_blueprint(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetBlueprint")
        )
        input_: capo_textract.types.get_blueprint_request.GetBlueprintRequest = {
            "blueprint_arn": blueprint_arn
        }
        if blueprint_version is not None:
            input_["blueprint_version"] = blueprint_version

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_document_analysis(
        self,
        *,
        job_id: "capo_textract.types.job_id.JobId",
        config_overrides: Optional[AsyncTextractClientConfig] = None,
        max_results: Optional["capo_textract.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_textract.types.pagination_token.PaginationToken"
        ] = None,
    ) -> (
        "capo_textract.types.get_document_analysis_response.GetDocumentAnalysisResponse"
    ):
        """<p>Gets the results for an Amazon Textract asynchronous operation that analyzes text in a document.</p> <p>You start asynchronous text analysis by calling <a>StartDocumentAnalysis</a>, which returns a job identifier (<code>JobId</code>). When the text analysis operation finishes, Amazon Textract publishes a completion status to the Amazon Simple Notification Service (Amazon SNS) topic that's registered in the initial call to <code>StartDocumentAnalysis</code>. To get the results of the text-detection operation, first check that the status value published to the Amazon SNS topic is <code>SUCCEEDED</code>. If so, call <code>GetDocumentAnalysis</code>, and pass the job identifier (<code>JobId</code>) from the initial call to <code>StartDocumentAnalysis</code>.</p> <p> <code>GetDocumentAnalysis</code> returns an array of <a>Block</a> objects. The following types of information are returned: </p> <ul> <li> <p>Form data (key-value pairs). The related information is returned in two <a>Block</a> objects, each of type <code>KEY_VALUE_SET</code>: a KEY <code>Block</code> object and a VALUE <code>Block</code> object. For example, <i>Name: Ana Silva Carolina</i> contains a key and value. <i>Name:</i> is the key. <i>Ana Silva Carolina</i> is the value.</p> </li> <li> <p>Table and table cell data. A TABLE <code>Block</code> object contains information about a detected table. A CELL <code>Block</code> object is returned for each cell in a table.</p> </li> <li> <p>Lines and words of text. A LINE <code>Block</code> object contains one or more WORD <code>Block</code> objects. All lines and words that are detected in the document are returned (including text that doesn't have a relationship with the value of the <code>StartDocumentAnalysis</code> <code>FeatureTypes</code> input parameter). </p> </li> <li> <p>Query. A QUERY Block object contains the query text, alias and link to the associated Query results block object.</p> </li> <li> <p>Query Results. A QUERY_RESULT Block object contains the answer to the query and an ID that connects it to the query asked. This Block also contains a confidence score.</p> </li> </ul> <note> <p>While processing a document with queries, look out for <code>INVALID_REQUEST_PARAMETERS</code> output. This indicates that either the per page query limit has been exceeded or that the operation is trying to query a page in the document which doesn’t exist. </p> </note> <p>Selection elements such as check boxes and option buttons (radio buttons) can be detected in form data and in tables. A SELECTION_ELEMENT <code>Block</code> object contains information about a selection element, including the selection status.</p> <p>Use the <code>MaxResults</code> parameter to limit the number of blocks that are returned. If there are more results than specified in <code>MaxResults</code>, the value of <code>NextToken</code> in the operation response contains a pagination token for getting the next set of results. To get the next page of results, call <code>GetDocumentAnalysis</code>, and populate the <code>NextToken</code> request parameter with the token value that's returned from the previous call to <code>GetDocumentAnalysis</code>.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/textract/latest/dg/how-it-works-analyzing.html">Document Text Analysis</a>.</p>

        Args:
            job_id (str): <p>A unique identifier for the text-detection job. The <code>JobId</code> is returned from <code>StartDocumentAnalysis</code>. A <code>JobId</code> value is only valid for 7 days.</p>
            max_results (int, optional): <p>The maximum number of results to return per paginated call. The largest value that you can specify is 1,000. If you specify a value greater than 1,000, a maximum of 1,000 results is returned. The default value is 1,000.</p>
            next_token (str, optional): <p>If the previous response was incomplete (because there are more blocks to retrieve), Amazon Textract returns a pagination token in the response. You can use this pagination token to retrieve the next set of blocks.</p>

        Raises:
            capo_textract.errors.access_denied_exception.AccessDeniedException: <p>You aren't authorized to perform the action. Use the Amazon Resource Name (ARN) of an authorized user or IAM role to perform the operation.</p>
            capo_textract.errors.internal_server_error.InternalServerError: <p>Amazon Textract experienced a service issue. Try your call again.</p>
            capo_textract.errors.invalid_job_id_exception.InvalidJobIdException: <p>An invalid job identifier was passed to an asynchronous analysis operation.</p>
            capo_textract.errors.invalid_kms_key_exception.InvalidKMSKeyException: <p> Indicates you do not have decrypt permissions with the KMS key entered, or the KMS key was entered incorrectly. </p>
            capo_textract.errors.invalid_parameter_exception.InvalidParameterException: <p>An input parameter violated a constraint. For example, in synchronous operations, an <code>InvalidParameterException</code> exception occurs when neither of the <code>S3Object</code> or <code>Bytes</code> values are supplied in the <code>Document</code> request parameter. Validate your parameter before calling the API operation again.</p>
            capo_textract.errors.invalid_s3_object_exception.InvalidS3ObjectException: <p>Amazon Textract is unable to access the S3 object that's specified in the request. for more information, <a href="https://docs.aws.amazon.com/AmazonS3/latest/dev/s3-access-control.html">Configure Access to Amazon S3</a> For troubleshooting information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/dev/troubleshooting.html">Troubleshooting Amazon S3</a> </p>
            capo_textract.errors.provisioned_throughput_exceeded_exception.ProvisionedThroughputExceededException: <p>The number of requests exceeded your throughput limit. If you want to increase this limit, contact Amazon Textract.</p>
            capo_textract.errors.throttling_exception.ThrottlingException: <p>Amazon Textract is temporarily unable to process the request. Try your call again.</p>
            capo_textract.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_textract.types.get_document_analysis_request.GetDocumentAnalysisRequest]",
        ) -> AsyncOperationResponse[
            "capo_textract.types.get_document_analysis_response.GetDocumentAnalysisResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_textract._operations.textract.aws_json1_1.get_document_analysis

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.aws_json1_1.get_document_analysis.async_get_document_analysis(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_textract._operations.textract.rpcv2_cbor.get_document_analysis

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.rpcv2_cbor.get_document_analysis.async_get_document_analysis(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetDocumentAnalysis")
        )
        input_: capo_textract.types.get_document_analysis_request.GetDocumentAnalysisRequest = {
            "job_id": job_id
        }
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

    async def get_document_insights(
        self,
        *,
        job_arn: "capo_textract.types.job_arn.JobArn",
        config_overrides: Optional[AsyncTextractClientConfig] = None,
    ) -> (
        "capo_textract.types.get_document_insights_response.GetDocumentInsightsResponse"
    ):
        """<p>Gets the status and results of a document insights job that was started by <a>StartDocumentInsights</a>.</p>

        Args:
            job_arn (str): <p>The Amazon Resource Name (ARN) of the document insights job to retrieve.</p>

        Raises:
            capo_textract.errors.access_denied_exception.AccessDeniedException: <p>You aren't authorized to perform the action. Use the Amazon Resource Name (ARN) of an authorized user or IAM role to perform the operation.</p>
            capo_textract.errors.internal_server_error.InternalServerError: <p>Amazon Textract experienced a service issue. Try your call again.</p>
            capo_textract.errors.invalid_job_id_exception.InvalidJobIdException: <p>An invalid job identifier was passed to an asynchronous analysis operation.</p>
            capo_textract.errors.invalid_parameter_exception.InvalidParameterException: <p>An input parameter violated a constraint. For example, in synchronous operations, an <code>InvalidParameterException</code> exception occurs when neither of the <code>S3Object</code> or <code>Bytes</code> values are supplied in the <code>Document</code> request parameter. Validate your parameter before calling the API operation again.</p>
            capo_textract.errors.provisioned_throughput_exceeded_exception.ProvisionedThroughputExceededException: <p>The number of requests exceeded your throughput limit. If you want to increase this limit, contact Amazon Textract.</p>
            capo_textract.errors.validation_exception.ValidationException: <p> Indicates that a request was not valid. Check request for proper formatting. </p>
            capo_textract.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_textract.types.get_document_insights_request.GetDocumentInsightsRequest]",
        ) -> AsyncOperationResponse[
            "capo_textract.types.get_document_insights_response.GetDocumentInsightsResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_textract._operations.textract.aws_json1_1.get_document_insights

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.aws_json1_1.get_document_insights.async_get_document_insights(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_textract._operations.textract.rpcv2_cbor.get_document_insights

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.rpcv2_cbor.get_document_insights.async_get_document_insights(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetDocumentInsights")
        )
        input_: capo_textract.types.get_document_insights_request.GetDocumentInsightsRequest = {
            "job_arn": job_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_document_text_detection(
        self,
        *,
        job_id: "capo_textract.types.job_id.JobId",
        config_overrides: Optional[AsyncTextractClientConfig] = None,
        max_results: Optional["capo_textract.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_textract.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_textract.types.get_document_text_detection_response.GetDocumentTextDetectionResponse":
        """<p>Gets the results for an Amazon Textract asynchronous operation that detects text in a document. Amazon Textract can detect lines of text and the words that make up a line of text.</p> <p>You start asynchronous text detection by calling <a>StartDocumentTextDetection</a>, which returns a job identifier (<code>JobId</code>). When the text detection operation finishes, Amazon Textract publishes a completion status to the Amazon Simple Notification Service (Amazon SNS) topic that's registered in the initial call to <code>StartDocumentTextDetection</code>. To get the results of the text-detection operation, first check that the status value published to the Amazon SNS topic is <code>SUCCEEDED</code>. If so, call <code>GetDocumentTextDetection</code>, and pass the job identifier (<code>JobId</code>) from the initial call to <code>StartDocumentTextDetection</code>.</p> <p> <code>GetDocumentTextDetection</code> returns an array of <a>Block</a> objects. </p> <p>Each document page has as an associated <code>Block</code> of type PAGE. Each PAGE <code>Block</code> object is the parent of LINE <code>Block</code> objects that represent the lines of detected text on a page. A LINE <code>Block</code> object is a parent for each word that makes up the line. Words are represented by <code>Block</code> objects of type WORD.</p> <p>Use the MaxResults parameter to limit the number of blocks that are returned. If there are more results than specified in <code>MaxResults</code>, the value of <code>NextToken</code> in the operation response contains a pagination token for getting the next set of results. To get the next page of results, call <code>GetDocumentTextDetection</code>, and populate the <code>NextToken</code> request parameter with the token value that's returned from the previous call to <code>GetDocumentTextDetection</code>.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/textract/latest/dg/how-it-works-detecting.html">Document Text Detection</a>.</p>

        Args:
            job_id (str): <p>A unique identifier for the text detection job. The <code>JobId</code> is returned from <code>StartDocumentTextDetection</code>. A <code>JobId</code> value is only valid for 7 days.</p>
            max_results (int, optional): <p>The maximum number of results to return per paginated call. The largest value you can specify is 1,000. If you specify a value greater than 1,000, a maximum of 1,000 results is returned. The default value is 1,000.</p>
            next_token (str, optional): <p>If the previous response was incomplete (because there are more blocks to retrieve), Amazon Textract returns a pagination token in the response. You can use this pagination token to retrieve the next set of blocks.</p>

        Raises:
            capo_textract.errors.access_denied_exception.AccessDeniedException: <p>You aren't authorized to perform the action. Use the Amazon Resource Name (ARN) of an authorized user or IAM role to perform the operation.</p>
            capo_textract.errors.internal_server_error.InternalServerError: <p>Amazon Textract experienced a service issue. Try your call again.</p>
            capo_textract.errors.invalid_job_id_exception.InvalidJobIdException: <p>An invalid job identifier was passed to an asynchronous analysis operation.</p>
            capo_textract.errors.invalid_kms_key_exception.InvalidKMSKeyException: <p> Indicates you do not have decrypt permissions with the KMS key entered, or the KMS key was entered incorrectly. </p>
            capo_textract.errors.invalid_parameter_exception.InvalidParameterException: <p>An input parameter violated a constraint. For example, in synchronous operations, an <code>InvalidParameterException</code> exception occurs when neither of the <code>S3Object</code> or <code>Bytes</code> values are supplied in the <code>Document</code> request parameter. Validate your parameter before calling the API operation again.</p>
            capo_textract.errors.invalid_s3_object_exception.InvalidS3ObjectException: <p>Amazon Textract is unable to access the S3 object that's specified in the request. for more information, <a href="https://docs.aws.amazon.com/AmazonS3/latest/dev/s3-access-control.html">Configure Access to Amazon S3</a> For troubleshooting information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/dev/troubleshooting.html">Troubleshooting Amazon S3</a> </p>
            capo_textract.errors.provisioned_throughput_exceeded_exception.ProvisionedThroughputExceededException: <p>The number of requests exceeded your throughput limit. If you want to increase this limit, contact Amazon Textract.</p>
            capo_textract.errors.throttling_exception.ThrottlingException: <p>Amazon Textract is temporarily unable to process the request. Try your call again.</p>
            capo_textract.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_textract.types.get_document_text_detection_request.GetDocumentTextDetectionRequest]",
        ) -> AsyncOperationResponse[
            "capo_textract.types.get_document_text_detection_response.GetDocumentTextDetectionResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_textract._operations.textract.aws_json1_1.get_document_text_detection

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.aws_json1_1.get_document_text_detection.async_get_document_text_detection(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_textract._operations.textract.rpcv2_cbor.get_document_text_detection

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.rpcv2_cbor.get_document_text_detection.async_get_document_text_detection(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetDocumentTextDetection")
        )
        input_: capo_textract.types.get_document_text_detection_request.GetDocumentTextDetectionRequest = {
            "job_id": job_id
        }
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

    async def get_expense_analysis(
        self,
        *,
        job_id: "capo_textract.types.job_id.JobId",
        config_overrides: Optional[AsyncTextractClientConfig] = None,
        max_results: Optional["capo_textract.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_textract.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_textract.types.get_expense_analysis_response.GetExpenseAnalysisResponse":
        """<p>Gets the results for an Amazon Textract asynchronous operation that analyzes invoices and receipts. Amazon Textract finds contact information, items purchased, and vendor name, from input invoices and receipts.</p> <p>You start asynchronous invoice/receipt analysis by calling <a>StartExpenseAnalysis</a>, which returns a job identifier (<code>JobId</code>). Upon completion of the invoice/receipt analysis, Amazon Textract publishes the completion status to the Amazon Simple Notification Service (Amazon SNS) topic. This topic must be registered in the initial call to <code>StartExpenseAnalysis</code>. To get the results of the invoice/receipt analysis operation, first ensure that the status value published to the Amazon SNS topic is <code>SUCCEEDED</code>. If so, call <code>GetExpenseAnalysis</code>, and pass the job identifier (<code>JobId</code>) from the initial call to <code>StartExpenseAnalysis</code>.</p> <p>Use the MaxResults parameter to limit the number of blocks that are returned. If there are more results than specified in <code>MaxResults</code>, the value of <code>NextToken</code> in the operation response contains a pagination token for getting the next set of results. To get the next page of results, call <code>GetExpenseAnalysis</code>, and populate the <code>NextToken</code> request parameter with the token value that's returned from the previous call to <code>GetExpenseAnalysis</code>.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/textract/latest/dg/invoices-receipts.html">Analyzing Invoices and Receipts</a>.</p>

        Args:
            job_id (str): <p>A unique identifier for the text detection job. The <code>JobId</code> is returned from <code>StartExpenseAnalysis</code>. A <code>JobId</code> value is only valid for 7 days.</p>
            max_results (int, optional): <p>The maximum number of results to return per paginated call. The largest value you can specify is 20. If you specify a value greater than 20, a maximum of 20 results is returned. The default value is 20.</p>
            next_token (str, optional): <p>If the previous response was incomplete (because there are more blocks to retrieve), Amazon Textract returns a pagination token in the response. You can use this pagination token to retrieve the next set of blocks.</p>

        Raises:
            capo_textract.errors.access_denied_exception.AccessDeniedException: <p>You aren't authorized to perform the action. Use the Amazon Resource Name (ARN) of an authorized user or IAM role to perform the operation.</p>
            capo_textract.errors.internal_server_error.InternalServerError: <p>Amazon Textract experienced a service issue. Try your call again.</p>
            capo_textract.errors.invalid_job_id_exception.InvalidJobIdException: <p>An invalid job identifier was passed to an asynchronous analysis operation.</p>
            capo_textract.errors.invalid_kms_key_exception.InvalidKMSKeyException: <p> Indicates you do not have decrypt permissions with the KMS key entered, or the KMS key was entered incorrectly. </p>
            capo_textract.errors.invalid_parameter_exception.InvalidParameterException: <p>An input parameter violated a constraint. For example, in synchronous operations, an <code>InvalidParameterException</code> exception occurs when neither of the <code>S3Object</code> or <code>Bytes</code> values are supplied in the <code>Document</code> request parameter. Validate your parameter before calling the API operation again.</p>
            capo_textract.errors.invalid_s3_object_exception.InvalidS3ObjectException: <p>Amazon Textract is unable to access the S3 object that's specified in the request. for more information, <a href="https://docs.aws.amazon.com/AmazonS3/latest/dev/s3-access-control.html">Configure Access to Amazon S3</a> For troubleshooting information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/dev/troubleshooting.html">Troubleshooting Amazon S3</a> </p>
            capo_textract.errors.provisioned_throughput_exceeded_exception.ProvisionedThroughputExceededException: <p>The number of requests exceeded your throughput limit. If you want to increase this limit, contact Amazon Textract.</p>
            capo_textract.errors.throttling_exception.ThrottlingException: <p>Amazon Textract is temporarily unable to process the request. Try your call again.</p>
            capo_textract.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_textract.types.get_expense_analysis_request.GetExpenseAnalysisRequest]",
        ) -> AsyncOperationResponse[
            "capo_textract.types.get_expense_analysis_response.GetExpenseAnalysisResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_textract._operations.textract.aws_json1_1.get_expense_analysis

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.aws_json1_1.get_expense_analysis.async_get_expense_analysis(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_textract._operations.textract.rpcv2_cbor.get_expense_analysis

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.rpcv2_cbor.get_expense_analysis.async_get_expense_analysis(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetExpenseAnalysis")
        )
        input_: capo_textract.types.get_expense_analysis_request.GetExpenseAnalysisRequest = {
            "job_id": job_id
        }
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

    async def get_lending_analysis(
        self,
        *,
        job_id: "capo_textract.types.job_id.JobId",
        config_overrides: Optional[AsyncTextractClientConfig] = None,
        max_results: Optional["capo_textract.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_textract.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_textract.types.get_lending_analysis_response.GetLendingAnalysisResponse":
        """<p>Gets the results for an Amazon Textract asynchronous operation that analyzes text in a lending document. </p> <p>You start asynchronous text analysis by calling <code>StartLendingAnalysis</code>, which returns a job identifier (<code>JobId</code>). When the text analysis operation finishes, Amazon Textract publishes a completion status to the Amazon Simple Notification Service (Amazon SNS) topic that's registered in the initial call to <code>StartLendingAnalysis</code>. </p> <p>To get the results of the text analysis operation, first check that the status value published to the Amazon SNS topic is SUCCEEDED. If so, call GetLendingAnalysis, and pass the job identifier (<code>JobId</code>) from the initial call to <code>StartLendingAnalysis</code>.</p>

        Args:
            job_id (str): <p>A unique identifier for the lending or text-detection job. The <code>JobId</code> is returned from <code>StartLendingAnalysis</code>. A <code>JobId</code> value is only valid for 7 days.</p>
            max_results (int, optional): <p>The maximum number of results to return per paginated call. The largest value that you can specify is 30. If you specify a value greater than 30, a maximum of 30 results is returned. The default value is 30.</p>
            next_token (str, optional): <p>If the previous response was incomplete, Amazon Textract returns a pagination token in the response. You can use this pagination token to retrieve the next set of lending results.</p>

        Raises:
            capo_textract.errors.access_denied_exception.AccessDeniedException: <p>You aren't authorized to perform the action. Use the Amazon Resource Name (ARN) of an authorized user or IAM role to perform the operation.</p>
            capo_textract.errors.internal_server_error.InternalServerError: <p>Amazon Textract experienced a service issue. Try your call again.</p>
            capo_textract.errors.invalid_job_id_exception.InvalidJobIdException: <p>An invalid job identifier was passed to an asynchronous analysis operation.</p>
            capo_textract.errors.invalid_kms_key_exception.InvalidKMSKeyException: <p> Indicates you do not have decrypt permissions with the KMS key entered, or the KMS key was entered incorrectly. </p>
            capo_textract.errors.invalid_parameter_exception.InvalidParameterException: <p>An input parameter violated a constraint. For example, in synchronous operations, an <code>InvalidParameterException</code> exception occurs when neither of the <code>S3Object</code> or <code>Bytes</code> values are supplied in the <code>Document</code> request parameter. Validate your parameter before calling the API operation again.</p>
            capo_textract.errors.invalid_s3_object_exception.InvalidS3ObjectException: <p>Amazon Textract is unable to access the S3 object that's specified in the request. for more information, <a href="https://docs.aws.amazon.com/AmazonS3/latest/dev/s3-access-control.html">Configure Access to Amazon S3</a> For troubleshooting information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/dev/troubleshooting.html">Troubleshooting Amazon S3</a> </p>
            capo_textract.errors.provisioned_throughput_exceeded_exception.ProvisionedThroughputExceededException: <p>The number of requests exceeded your throughput limit. If you want to increase this limit, contact Amazon Textract.</p>
            capo_textract.errors.throttling_exception.ThrottlingException: <p>Amazon Textract is temporarily unable to process the request. Try your call again.</p>
            capo_textract.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_textract.types.get_lending_analysis_request.GetLendingAnalysisRequest]",
        ) -> AsyncOperationResponse[
            "capo_textract.types.get_lending_analysis_response.GetLendingAnalysisResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_textract._operations.textract.aws_json1_1.get_lending_analysis

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.aws_json1_1.get_lending_analysis.async_get_lending_analysis(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_textract._operations.textract.rpcv2_cbor.get_lending_analysis

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.rpcv2_cbor.get_lending_analysis.async_get_lending_analysis(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetLendingAnalysis")
        )
        input_: capo_textract.types.get_lending_analysis_request.GetLendingAnalysisRequest = {
            "job_id": job_id
        }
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

    async def get_lending_analysis_summary(
        self,
        *,
        job_id: "capo_textract.types.job_id.JobId",
        config_overrides: Optional[AsyncTextractClientConfig] = None,
    ) -> "capo_textract.types.get_lending_analysis_summary_response.GetLendingAnalysisSummaryResponse":
        """<p>Gets summarized results for the <code>StartLendingAnalysis</code> operation, which analyzes text in a lending document. The returned summary consists of information about documents grouped together by a common document type. Information like detected signatures, page numbers, and split documents is returned with respect to the type of grouped document. </p> <p>You start asynchronous text analysis by calling <code>StartLendingAnalysis</code>, which returns a job identifier (<code>JobId</code>). When the text analysis operation finishes, Amazon Textract publishes a completion status to the Amazon Simple Notification Service (Amazon SNS) topic that's registered in the initial call to <code>StartLendingAnalysis</code>. </p> <p>To get the results of the text analysis operation, first check that the status value published to the Amazon SNS topic is SUCCEEDED. If so, call <code>GetLendingAnalysisSummary</code>, and pass the job identifier (<code>JobId</code>) from the initial call to <code>StartLendingAnalysis</code>.</p>

        Args:
            job_id (str): <p> A unique identifier for the lending or text-detection job. The <code>JobId</code> is returned from StartLendingAnalysis. A <code>JobId</code> value is only valid for 7 days.</p>

        Raises:
            capo_textract.errors.access_denied_exception.AccessDeniedException: <p>You aren't authorized to perform the action. Use the Amazon Resource Name (ARN) of an authorized user or IAM role to perform the operation.</p>
            capo_textract.errors.internal_server_error.InternalServerError: <p>Amazon Textract experienced a service issue. Try your call again.</p>
            capo_textract.errors.invalid_job_id_exception.InvalidJobIdException: <p>An invalid job identifier was passed to an asynchronous analysis operation.</p>
            capo_textract.errors.invalid_kms_key_exception.InvalidKMSKeyException: <p> Indicates you do not have decrypt permissions with the KMS key entered, or the KMS key was entered incorrectly. </p>
            capo_textract.errors.invalid_parameter_exception.InvalidParameterException: <p>An input parameter violated a constraint. For example, in synchronous operations, an <code>InvalidParameterException</code> exception occurs when neither of the <code>S3Object</code> or <code>Bytes</code> values are supplied in the <code>Document</code> request parameter. Validate your parameter before calling the API operation again.</p>
            capo_textract.errors.invalid_s3_object_exception.InvalidS3ObjectException: <p>Amazon Textract is unable to access the S3 object that's specified in the request. for more information, <a href="https://docs.aws.amazon.com/AmazonS3/latest/dev/s3-access-control.html">Configure Access to Amazon S3</a> For troubleshooting information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/dev/troubleshooting.html">Troubleshooting Amazon S3</a> </p>
            capo_textract.errors.provisioned_throughput_exceeded_exception.ProvisionedThroughputExceededException: <p>The number of requests exceeded your throughput limit. If you want to increase this limit, contact Amazon Textract.</p>
            capo_textract.errors.throttling_exception.ThrottlingException: <p>Amazon Textract is temporarily unable to process the request. Try your call again.</p>
            capo_textract.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_textract.types.get_lending_analysis_summary_request.GetLendingAnalysisSummaryRequest]",
        ) -> AsyncOperationResponse[
            "capo_textract.types.get_lending_analysis_summary_response.GetLendingAnalysisSummaryResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_textract._operations.textract.aws_json1_1.get_lending_analysis_summary

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.aws_json1_1.get_lending_analysis_summary.async_get_lending_analysis_summary(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_textract._operations.textract.rpcv2_cbor.get_lending_analysis_summary

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.rpcv2_cbor.get_lending_analysis_summary.async_get_lending_analysis_summary(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetLendingAnalysisSummary")
        )
        input_: capo_textract.types.get_lending_analysis_summary_request.GetLendingAnalysisSummaryRequest = {
            "job_id": job_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_project(
        self,
        *,
        project_arn: "capo_textract.types.project_arn.ProjectArn",
        config_overrides: Optional[AsyncTextractClientConfig] = None,
    ) -> "capo_textract.types.get_project_response.GetProjectResponse":
        """<p>Gets the details of a project, including its configuration, status, and timestamps.</p>

        Args:
            project_arn (str): <p>The Amazon Resource Name (ARN) of the project to retrieve.</p>

        Raises:
            capo_textract.errors.access_denied_exception.AccessDeniedException: <p>You aren't authorized to perform the action. Use the Amazon Resource Name (ARN) of an authorized user or IAM role to perform the operation.</p>
            capo_textract.errors.internal_server_error.InternalServerError: <p>Amazon Textract experienced a service issue. Try your call again.</p>
            capo_textract.errors.invalid_parameter_exception.InvalidParameterException: <p>An input parameter violated a constraint. For example, in synchronous operations, an <code>InvalidParameterException</code> exception occurs when neither of the <code>S3Object</code> or <code>Bytes</code> values are supplied in the <code>Document</code> request parameter. Validate your parameter before calling the API operation again.</p>
            capo_textract.errors.provisioned_throughput_exceeded_exception.ProvisionedThroughputExceededException: <p>The number of requests exceeded your throughput limit. If you want to increase this limit, contact Amazon Textract.</p>
            capo_textract.errors.resource_not_found_exception.ResourceNotFoundException: <p> Returned when an operation tried to access a nonexistent resource. </p>
            capo_textract.errors.validation_exception.ValidationException: <p> Indicates that a request was not valid. Check request for proper formatting. </p>
            capo_textract.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_textract.types.get_project_request.GetProjectRequest]",
        ) -> AsyncOperationResponse[
            "capo_textract.types.get_project_response.GetProjectResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_textract._operations.textract.aws_json1_1.get_project

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.aws_json1_1.get_project.async_get_project(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_textract._operations.textract.rpcv2_cbor.get_project

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.rpcv2_cbor.get_project.async_get_project(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetProject")
        )
        input_: capo_textract.types.get_project_request.GetProjectRequest = {
            "project_arn": project_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_adapters(
        self,
        *,
        config_overrides: Optional[AsyncTextractClientConfig] = None,
        after_creation_time: Optional["capo_textract.types.date_time.DateTime"] = None,
        before_creation_time: Optional["capo_textract.types.date_time.DateTime"] = None,
        max_results: Optional["capo_textract.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_textract.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_textract.types.list_adapters_response.ListAdaptersResponse":
        """<p>Lists all adapters that match the specified filtration criteria.</p>

        Args:
            after_creation_time (datetime.datetime, optional): <p>Specifies the lower bound for the ListAdapters operation. Ensures ListAdapters returns only adapters created after the specified creation time.</p>
            before_creation_time (datetime.datetime, optional): <p>Specifies the upper bound for the ListAdapters operation. Ensures ListAdapters returns only adapters created before the specified creation time.</p>
            max_results (int, optional): <p>The maximum number of results to return when listing adapters.</p>
            next_token (str, optional): <p>Identifies the next page of results to return when listing adapters.</p>

        Raises:
            capo_textract.errors.access_denied_exception.AccessDeniedException: <p>You aren't authorized to perform the action. Use the Amazon Resource Name (ARN) of an authorized user or IAM role to perform the operation.</p>
            capo_textract.errors.internal_server_error.InternalServerError: <p>Amazon Textract experienced a service issue. Try your call again.</p>
            capo_textract.errors.invalid_parameter_exception.InvalidParameterException: <p>An input parameter violated a constraint. For example, in synchronous operations, an <code>InvalidParameterException</code> exception occurs when neither of the <code>S3Object</code> or <code>Bytes</code> values are supplied in the <code>Document</code> request parameter. Validate your parameter before calling the API operation again.</p>
            capo_textract.errors.provisioned_throughput_exceeded_exception.ProvisionedThroughputExceededException: <p>The number of requests exceeded your throughput limit. If you want to increase this limit, contact Amazon Textract.</p>
            capo_textract.errors.throttling_exception.ThrottlingException: <p>Amazon Textract is temporarily unable to process the request. Try your call again.</p>
            capo_textract.errors.validation_exception.ValidationException: <p> Indicates that a request was not valid. Check request for proper formatting. </p>
            capo_textract.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_textract.types.list_adapters_request.ListAdaptersRequest]",
        ) -> AsyncOperationResponse[
            "capo_textract.types.list_adapters_response.ListAdaptersResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_textract._operations.textract.aws_json1_1.list_adapters

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.aws_json1_1.list_adapters.async_list_adapters(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_textract._operations.textract.rpcv2_cbor.list_adapters

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.rpcv2_cbor.list_adapters.async_list_adapters(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAdapters")
        )
        input_: capo_textract.types.list_adapters_request.ListAdaptersRequest = {}
        if after_creation_time is not None:
            input_["after_creation_time"] = after_creation_time
        if before_creation_time is not None:
            input_["before_creation_time"] = before_creation_time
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

    async def iter_list_adapters(
        self,
        *,
        config_overrides: Optional[AsyncTextractClientConfig] = None,
        after_creation_time: Optional["capo_textract.types.date_time.DateTime"] = None,
        before_creation_time: Optional["capo_textract.types.date_time.DateTime"] = None,
        max_results: Optional["capo_textract.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_textract.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_textract.types.adapter_overview.AdapterOverview]":
        _token = next_token
        while True:
            _response = await self.list_adapters(
                config_overrides=config_overrides,
                after_creation_time=after_creation_time,
                before_creation_time=before_creation_time,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("adapters",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_adapter_versions(
        self,
        *,
        config_overrides: Optional[AsyncTextractClientConfig] = None,
        adapter_id: Optional["capo_textract.types.adapter_id.AdapterId"] = None,
        after_creation_time: Optional["capo_textract.types.date_time.DateTime"] = None,
        before_creation_time: Optional["capo_textract.types.date_time.DateTime"] = None,
        max_results: Optional["capo_textract.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_textract.types.pagination_token.PaginationToken"
        ] = None,
    ) -> (
        "capo_textract.types.list_adapter_versions_response.ListAdapterVersionsResponse"
    ):
        """<p>List all version of an adapter that meet the specified filtration criteria.</p>

        Args:
            adapter_id (str, optional): <p>A string containing a unique ID for the adapter to match for when listing adapter versions.</p>
            after_creation_time (datetime.datetime, optional): <p>Specifies the lower bound for the ListAdapterVersions operation. Ensures ListAdapterVersions returns only adapter versions created after the specified creation time.</p>
            before_creation_time (datetime.datetime, optional): <p>Specifies the upper bound for the ListAdapterVersions operation. Ensures ListAdapterVersions returns only adapter versions created after the specified creation time.</p>
            max_results (int, optional): <p>The maximum number of results to return when listing adapter versions.</p>
            next_token (str, optional): <p>Identifies the next page of results to return when listing adapter versions.</p>

        Raises:
            capo_textract.errors.access_denied_exception.AccessDeniedException: <p>You aren't authorized to perform the action. Use the Amazon Resource Name (ARN) of an authorized user or IAM role to perform the operation.</p>
            capo_textract.errors.internal_server_error.InternalServerError: <p>Amazon Textract experienced a service issue. Try your call again.</p>
            capo_textract.errors.invalid_parameter_exception.InvalidParameterException: <p>An input parameter violated a constraint. For example, in synchronous operations, an <code>InvalidParameterException</code> exception occurs when neither of the <code>S3Object</code> or <code>Bytes</code> values are supplied in the <code>Document</code> request parameter. Validate your parameter before calling the API operation again.</p>
            capo_textract.errors.provisioned_throughput_exceeded_exception.ProvisionedThroughputExceededException: <p>The number of requests exceeded your throughput limit. If you want to increase this limit, contact Amazon Textract.</p>
            capo_textract.errors.resource_not_found_exception.ResourceNotFoundException: <p> Returned when an operation tried to access a nonexistent resource. </p>
            capo_textract.errors.throttling_exception.ThrottlingException: <p>Amazon Textract is temporarily unable to process the request. Try your call again.</p>
            capo_textract.errors.validation_exception.ValidationException: <p> Indicates that a request was not valid. Check request for proper formatting. </p>
            capo_textract.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_textract.types.list_adapter_versions_request.ListAdapterVersionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_textract.types.list_adapter_versions_response.ListAdapterVersionsResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_textract._operations.textract.aws_json1_1.list_adapter_versions

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.aws_json1_1.list_adapter_versions.async_list_adapter_versions(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_textract._operations.textract.rpcv2_cbor.list_adapter_versions

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.rpcv2_cbor.list_adapter_versions.async_list_adapter_versions(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAdapterVersions")
        )
        input_: capo_textract.types.list_adapter_versions_request.ListAdapterVersionsRequest = {}
        if adapter_id is not None:
            input_["adapter_id"] = adapter_id
        if after_creation_time is not None:
            input_["after_creation_time"] = after_creation_time
        if before_creation_time is not None:
            input_["before_creation_time"] = before_creation_time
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

    async def iter_list_adapter_versions(
        self,
        *,
        config_overrides: Optional[AsyncTextractClientConfig] = None,
        adapter_id: Optional["capo_textract.types.adapter_id.AdapterId"] = None,
        after_creation_time: Optional["capo_textract.types.date_time.DateTime"] = None,
        before_creation_time: Optional["capo_textract.types.date_time.DateTime"] = None,
        max_results: Optional["capo_textract.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_textract.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_textract.types.adapter_version_overview.AdapterVersionOverview]":
        _token = next_token
        while True:
            _response = await self.list_adapter_versions(
                config_overrides=config_overrides,
                adapter_id=adapter_id,
                after_creation_time=after_creation_time,
                before_creation_time=before_creation_time,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("adapter_versions",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_blueprints(
        self,
        *,
        config_overrides: Optional[AsyncTextractClientConfig] = None,
        max_results: Optional["capo_textract.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_textract.types.intelligence_pagination_token.IntelligencePaginationToken"
        ] = None,
        blueprint_arn: Optional[
            "capo_textract.types.blueprint_arn.BlueprintArn"
        ] = None,
        project_filter: Optional[
            "capo_textract.types.project_filter.ProjectFilter"
        ] = None,
        resource_owner: Optional[
            "capo_textract.types.resource_owner.ResourceOwner"
        ] = None,
    ) -> "capo_textract.types.list_blueprints_response.ListBlueprintsResponse":
        """<p>Lists the blueprints that are available to the caller, with optional filtering by project and resource owner. The results are paginated. If the response includes a <code>NextToken</code> value, pass it in a subsequent call to retrieve the next page of results.</p>

        Args:
            max_results (int, optional): <p>The maximum number of blueprints to return in each page of results. If you don't specify a value, the service selects a default page size. Use the <code>NextToken</code> value in the response to retrieve any remaining results.</p>
            next_token (str, optional): <p>A pagination token returned from a previous call to <code>ListBlueprints</code>. Use it to retrieve the next page of results.</p>
            blueprint_arn (str, optional): <p>The Amazon Resource Name (ARN) of a blueprint to filter the results by.</p>
            project_filter (capo_textract.types.project_filter.ProjectFilter, optional): <p>A filter that limits the results to blueprints associated with the specified project.</p>
            resource_owner (capo_textract.types.resource_owner.ResourceOwner, optional): <p>A filter that limits the results to blueprints owned by your account or to blueprints provided by Amazon Textract.</p>

        Raises:
            capo_textract.errors.access_denied_exception.AccessDeniedException: <p>You aren't authorized to perform the action. Use the Amazon Resource Name (ARN) of an authorized user or IAM role to perform the operation.</p>
            capo_textract.errors.internal_server_error.InternalServerError: <p>Amazon Textract experienced a service issue. Try your call again.</p>
            capo_textract.errors.invalid_parameter_exception.InvalidParameterException: <p>An input parameter violated a constraint. For example, in synchronous operations, an <code>InvalidParameterException</code> exception occurs when neither of the <code>S3Object</code> or <code>Bytes</code> values are supplied in the <code>Document</code> request parameter. Validate your parameter before calling the API operation again.</p>
            capo_textract.errors.provisioned_throughput_exceeded_exception.ProvisionedThroughputExceededException: <p>The number of requests exceeded your throughput limit. If you want to increase this limit, contact Amazon Textract.</p>
            capo_textract.errors.resource_not_found_exception.ResourceNotFoundException: <p> Returned when an operation tried to access a nonexistent resource. </p>
            capo_textract.errors.validation_exception.ValidationException: <p> Indicates that a request was not valid. Check request for proper formatting. </p>
            capo_textract.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_textract.types.list_blueprints_request.ListBlueprintsRequest]",
        ) -> AsyncOperationResponse[
            "capo_textract.types.list_blueprints_response.ListBlueprintsResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_textract._operations.textract.aws_json1_1.list_blueprints

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.aws_json1_1.list_blueprints.async_list_blueprints(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_textract._operations.textract.rpcv2_cbor.list_blueprints

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.rpcv2_cbor.list_blueprints.async_list_blueprints(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListBlueprints")
        )
        input_: capo_textract.types.list_blueprints_request.ListBlueprintsRequest = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if blueprint_arn is not None:
            input_["blueprint_arn"] = blueprint_arn
        if project_filter is not None:
            input_["project_filter"] = project_filter
        if resource_owner is not None:
            input_["resource_owner"] = resource_owner

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_blueprints(
        self,
        *,
        config_overrides: Optional[AsyncTextractClientConfig] = None,
        max_results: Optional["capo_textract.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_textract.types.intelligence_pagination_token.IntelligencePaginationToken"
        ] = None,
        blueprint_arn: Optional[
            "capo_textract.types.blueprint_arn.BlueprintArn"
        ] = None,
        project_filter: Optional[
            "capo_textract.types.project_filter.ProjectFilter"
        ] = None,
        resource_owner: Optional[
            "capo_textract.types.resource_owner.ResourceOwner"
        ] = None,
    ) -> "AsyncIterator[capo_textract.types.blueprint_summary.BlueprintSummary]":
        _token = next_token
        while True:
            _response = await self.list_blueprints(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
                blueprint_arn=blueprint_arn,
                project_filter=project_filter,
                resource_owner=resource_owner,
            )
            _page = _resolve_path(_response, ("blueprints",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_projects(
        self,
        *,
        config_overrides: Optional[AsyncTextractClientConfig] = None,
        max_results: Optional["capo_textract.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_textract.types.intelligence_pagination_token.IntelligencePaginationToken"
        ] = None,
        blueprint_filter: Optional[
            "capo_textract.types.blueprint_filter.BlueprintFilter"
        ] = None,
    ) -> "capo_textract.types.list_projects_response.ListProjectsResponse":
        """<p>Lists the projects that are available to the caller, with optional filtering by blueprint. The results are paginated. If the response includes a <code>NextToken</code> value, pass it in a subsequent call to retrieve the next page of results.</p>

        Args:
            max_results (int, optional): <p>The maximum number of projects to return in each page of results. If you don't specify a value, the service selects a default page size. Use the <code>NextToken</code> value in the response to retrieve any remaining results.</p>
            next_token (str, optional): <p>A pagination token returned from a previous call to <code>ListProjects</code>. Use it to retrieve the next page of results.</p>
            blueprint_filter (capo_textract.types.blueprint_filter.BlueprintFilter, optional): <p>A filter that limits the results to projects associated with the specified blueprint.</p>

        Raises:
            capo_textract.errors.access_denied_exception.AccessDeniedException: <p>You aren't authorized to perform the action. Use the Amazon Resource Name (ARN) of an authorized user or IAM role to perform the operation.</p>
            capo_textract.errors.internal_server_error.InternalServerError: <p>Amazon Textract experienced a service issue. Try your call again.</p>
            capo_textract.errors.invalid_parameter_exception.InvalidParameterException: <p>An input parameter violated a constraint. For example, in synchronous operations, an <code>InvalidParameterException</code> exception occurs when neither of the <code>S3Object</code> or <code>Bytes</code> values are supplied in the <code>Document</code> request parameter. Validate your parameter before calling the API operation again.</p>
            capo_textract.errors.provisioned_throughput_exceeded_exception.ProvisionedThroughputExceededException: <p>The number of requests exceeded your throughput limit. If you want to increase this limit, contact Amazon Textract.</p>
            capo_textract.errors.resource_not_found_exception.ResourceNotFoundException: <p> Returned when an operation tried to access a nonexistent resource. </p>
            capo_textract.errors.validation_exception.ValidationException: <p> Indicates that a request was not valid. Check request for proper formatting. </p>
            capo_textract.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_textract.types.list_projects_request.ListProjectsRequest]",
        ) -> AsyncOperationResponse[
            "capo_textract.types.list_projects_response.ListProjectsResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_textract._operations.textract.aws_json1_1.list_projects

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.aws_json1_1.list_projects.async_list_projects(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_textract._operations.textract.rpcv2_cbor.list_projects

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.rpcv2_cbor.list_projects.async_list_projects(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListProjects")
        )
        input_: capo_textract.types.list_projects_request.ListProjectsRequest = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if blueprint_filter is not None:
            input_["blueprint_filter"] = blueprint_filter

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_projects(
        self,
        *,
        config_overrides: Optional[AsyncTextractClientConfig] = None,
        max_results: Optional["capo_textract.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_textract.types.intelligence_pagination_token.IntelligencePaginationToken"
        ] = None,
        blueprint_filter: Optional[
            "capo_textract.types.blueprint_filter.BlueprintFilter"
        ] = None,
    ) -> "AsyncIterator[capo_textract.types.project_summary.ProjectSummary]":
        _token = next_token
        while True:
            _response = await self.list_projects(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
                blueprint_filter=blueprint_filter,
            )
            _page = _resolve_path(_response, ("projects",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_tags_for_resource(
        self,
        *,
        resource_arn: "capo_textract.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncTextractClientConfig] = None,
    ) -> "capo_textract.types.list_tags_for_resource_response.ListTagsForResourceResponse":
        """<p>Lists all tags for an Amazon Textract resource.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) that specifies the resource to list tags for.</p>

        Raises:
            capo_textract.errors.access_denied_exception.AccessDeniedException: <p>You aren't authorized to perform the action. Use the Amazon Resource Name (ARN) of an authorized user or IAM role to perform the operation.</p>
            capo_textract.errors.internal_server_error.InternalServerError: <p>Amazon Textract experienced a service issue. Try your call again.</p>
            capo_textract.errors.invalid_parameter_exception.InvalidParameterException: <p>An input parameter violated a constraint. For example, in synchronous operations, an <code>InvalidParameterException</code> exception occurs when neither of the <code>S3Object</code> or <code>Bytes</code> values are supplied in the <code>Document</code> request parameter. Validate your parameter before calling the API operation again.</p>
            capo_textract.errors.provisioned_throughput_exceeded_exception.ProvisionedThroughputExceededException: <p>The number of requests exceeded your throughput limit. If you want to increase this limit, contact Amazon Textract.</p>
            capo_textract.errors.resource_not_found_exception.ResourceNotFoundException: <p> Returned when an operation tried to access a nonexistent resource. </p>
            capo_textract.errors.throttling_exception.ThrottlingException: <p>Amazon Textract is temporarily unable to process the request. Try your call again.</p>
            capo_textract.errors.validation_exception.ValidationException: <p> Indicates that a request was not valid. Check request for proper formatting. </p>
            capo_textract.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_textract.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_textract.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_textract._operations.textract.aws_json1_1.list_tags_for_resource

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.aws_json1_1.list_tags_for_resource.async_list_tags_for_resource(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_textract._operations.textract.rpcv2_cbor.list_tags_for_resource

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.rpcv2_cbor.list_tags_for_resource.async_list_tags_for_resource(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_textract.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
            "resource_arn": resource_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_document_analysis(
        self,
        *,
        document_location: "capo_textract.types.document_location.DocumentLocation",
        feature_types: "capo_textract.types.feature_types.FeatureTypes",
        config_overrides: Optional[AsyncTextractClientConfig] = None,
        client_request_token: Optional[
            "capo_textract.types.client_request_token.ClientRequestToken"
        ] = None,
        job_tag: Optional["capo_textract.types.job_tag.JobTag"] = None,
        notification_channel: Optional[
            "capo_textract.types.notification_channel.NotificationChannel"
        ] = None,
        output_config: Optional[
            "capo_textract.types.output_config.OutputConfig"
        ] = None,
        kms_key_id: Optional["capo_textract.types.kms_key_id.KMSKeyId"] = None,
        queries_config: Optional[
            "capo_textract.types.queries_config.QueriesConfig"
        ] = None,
        adapters_config: Optional[
            "capo_textract.types.adapters_config.AdaptersConfig"
        ] = None,
    ) -> "capo_textract.types.start_document_analysis_response.StartDocumentAnalysisResponse":
        """<p>Starts the asynchronous analysis of an input document for relationships between detected items such as key-value pairs, tables, and selection elements.</p> <p> <code>StartDocumentAnalysis</code> can analyze text in documents that are in JPEG, PNG, TIFF, and PDF format. The documents are stored in an Amazon S3 bucket. Use <a>DocumentLocation</a> to specify the bucket name and file name of the document. </p> <p> <code>StartDocumentAnalysis</code> returns a job identifier (<code>JobId</code>) that you use to get the results of the operation. When text analysis is finished, Amazon Textract publishes a completion status to the Amazon Simple Notification Service (Amazon SNS) topic that you specify in <code>NotificationChannel</code>. To get the results of the text analysis operation, first check that the status value published to the Amazon SNS topic is <code>SUCCEEDED</code>. If so, call <a>GetDocumentAnalysis</a>, and pass the job identifier (<code>JobId</code>) from the initial call to <code>StartDocumentAnalysis</code>.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/textract/latest/dg/how-it-works-analyzing.html">Document Text Analysis</a>.</p>

        Args:
            document_location (capo_textract.types.document_location.DocumentLocation): <p>The location of the document to be processed.</p>
            feature_types (list[capo_textract.types.feature_type.FeatureType]): <p>A list of the types of analysis to perform. Add TABLES to the list to return information about the tables that are detected in the input document. Add FORMS to return detected form data. To perform both types of analysis, add TABLES and FORMS to <code>FeatureTypes</code>. All lines and words detected in the document are included in the response (including text that isn't related to the value of <code>FeatureTypes</code>). </p>
            client_request_token (str, optional): <p>The idempotent token that you use to identify the start request. If you use the same token with multiple <code>StartDocumentAnalysis</code> requests, the same <code>JobId</code> is returned. Use <code>ClientRequestToken</code> to prevent the same job from being accidentally started more than once. For more information, see <a href="https://docs.aws.amazon.com/textract/latest/dg/api-async.html">Calling Amazon Textract Asynchronous Operations</a>.</p>
            job_tag (str, optional): <p>An identifier that you specify that's included in the completion notification published to the Amazon SNS topic. For example, you can use <code>JobTag</code> to identify the type of document that the completion notification corresponds to (such as a tax form or a receipt).</p>
            notification_channel (capo_textract.types.notification_channel.NotificationChannel, optional): <p>The Amazon SNS topic ARN that you want Amazon Textract to publish the completion status of the operation to. </p>
            output_config (capo_textract.types.output_config.OutputConfig, optional): <p>Sets if the output will go to a customer defined bucket. By default, Amazon Textract will save the results internally to be accessed by the GetDocumentAnalysis operation.</p>
            kms_key_id (str, optional): <p>The KMS key used to encrypt the inference results. This can be in either Key ID or Key Alias format. When a KMS key is provided, the KMS key will be used for server-side encryption of the objects in the customer bucket. When this parameter is not enabled, the result will be encrypted server side,using SSE-S3.</p>
            adapters_config (capo_textract.types.adapters_config.AdaptersConfig, optional): <p>Specifies the adapter to be used when analyzing a document.</p>

        Raises:
            capo_textract.errors.access_denied_exception.AccessDeniedException: <p>You aren't authorized to perform the action. Use the Amazon Resource Name (ARN) of an authorized user or IAM role to perform the operation.</p>
            capo_textract.errors.bad_document_exception.BadDocumentException: <p>Amazon Textract isn't able to read the document. For more information on the document limits in Amazon Textract, see <a href="https://docs.aws.amazon.com/textract/latest/dg/limits.html">Hard limits</a>.</p>
            capo_textract.errors.document_too_large_exception.DocumentTooLargeException: <p>The document can't be processed because it's too large. The maximum document size for synchronous operations 10 MB. The maximum document size for asynchronous operations is 500 MB for PDF files.</p>
            capo_textract.errors.idempotent_parameter_mismatch_exception.IdempotentParameterMismatchException: <p>A <code>ClientRequestToken</code> input parameter was reused with an operation, but at least one of the other input parameters is different from the previous call to the operation. </p>
            capo_textract.errors.internal_server_error.InternalServerError: <p>Amazon Textract experienced a service issue. Try your call again.</p>
            capo_textract.errors.invalid_kms_key_exception.InvalidKMSKeyException: <p> Indicates you do not have decrypt permissions with the KMS key entered, or the KMS key was entered incorrectly. </p>
            capo_textract.errors.invalid_parameter_exception.InvalidParameterException: <p>An input parameter violated a constraint. For example, in synchronous operations, an <code>InvalidParameterException</code> exception occurs when neither of the <code>S3Object</code> or <code>Bytes</code> values are supplied in the <code>Document</code> request parameter. Validate your parameter before calling the API operation again.</p>
            capo_textract.errors.invalid_s3_object_exception.InvalidS3ObjectException: <p>Amazon Textract is unable to access the S3 object that's specified in the request. for more information, <a href="https://docs.aws.amazon.com/AmazonS3/latest/dev/s3-access-control.html">Configure Access to Amazon S3</a> For troubleshooting information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/dev/troubleshooting.html">Troubleshooting Amazon S3</a> </p>
            capo_textract.errors.limit_exceeded_exception.LimitExceededException: <p>An Amazon Textract service limit was exceeded. For example, if you start too many asynchronous jobs concurrently, calls to start operations (<code>StartDocumentTextDetection</code>, for example) raise a LimitExceededException exception (HTTP status code: 400) until the number of concurrently running jobs is below the Amazon Textract service limit. </p>
            capo_textract.errors.provisioned_throughput_exceeded_exception.ProvisionedThroughputExceededException: <p>The number of requests exceeded your throughput limit. If you want to increase this limit, contact Amazon Textract.</p>
            capo_textract.errors.throttling_exception.ThrottlingException: <p>Amazon Textract is temporarily unable to process the request. Try your call again.</p>
            capo_textract.errors.unsupported_document_exception.UnsupportedDocumentException: <p>The format of the input document isn't supported. Documents for operations can be in PNG, JPEG, PDF, or TIFF format.</p>
            capo_textract.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_textract.types.start_document_analysis_request.StartDocumentAnalysisRequest]",
        ) -> AsyncOperationResponse[
            "capo_textract.types.start_document_analysis_response.StartDocumentAnalysisResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_textract._operations.textract.aws_json1_1.start_document_analysis

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.aws_json1_1.start_document_analysis.async_start_document_analysis(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_textract._operations.textract.rpcv2_cbor.start_document_analysis

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.rpcv2_cbor.start_document_analysis.async_start_document_analysis(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartDocumentAnalysis")
        )
        input_: capo_textract.types.start_document_analysis_request.StartDocumentAnalysisRequest = {
            "document_location": document_location,
            "feature_types": feature_types,
        }
        if client_request_token is not None:
            input_["client_request_token"] = client_request_token
        if job_tag is not None:
            input_["job_tag"] = job_tag
        if notification_channel is not None:
            input_["notification_channel"] = notification_channel
        if output_config is not None:
            input_["output_config"] = output_config
        if kms_key_id is not None:
            input_["kms_key_id"] = kms_key_id
        if queries_config is not None:
            input_["queries_config"] = queries_config
        if adapters_config is not None:
            input_["adapters_config"] = adapters_config

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_document_insights(
        self,
        *,
        input_configuration: "capo_textract.types.input_configuration.InputConfiguration",
        output_configuration: "capo_textract.types.output_configuration.OutputConfiguration",
        config_overrides: Optional[AsyncTextractClientConfig] = None,
        project_arn: Optional["capo_textract.types.project_arn.ProjectArn"] = None,
        blueprints: Optional[
            "capo_textract.types.blueprint_items.BlueprintItems"
        ] = None,
        encryption_configuration: Optional[
            "capo_textract.types.encryption_configuration.EncryptionConfiguration"
        ] = None,
        notification_configuration: Optional[
            "capo_textract.types.notification_configuration.NotificationConfiguration"
        ] = None,
        tags: Optional["capo_textract.types.tag_map.TagMap"] = None,
    ) -> "capo_textract.types.start_document_insights_response.StartDocumentInsightsResponse":
        """<p>Starts an asynchronous job that analyzes a document using the configuration defined by a project or a set of blueprints. Use <a>GetDocumentInsights</a> to retrieve the results of the job.</p>

        Args:
            input_configuration (capo_textract.types.input_configuration.InputConfiguration): <p>The Amazon S3 location of the input document to analyze.</p>
            output_configuration (capo_textract.types.output_configuration.OutputConfiguration): <p>The Amazon S3 location where the analysis results are written.</p>
            project_arn (str, optional): <p>The Amazon Resource Name (ARN) of the project whose configuration is used to analyze the document.</p>
            blueprints (list[capo_textract.types.blueprint_item.BlueprintItem], optional): <p>The blueprints used to extract custom structured output from the document.</p>
            encryption_configuration (capo_textract.types.encryption_configuration.EncryptionConfiguration, optional): <p>The AWS KMS encryption configuration used to encrypt the analysis output. If you don't specify a value, Amazon Textract encrypts the output using an AWS owned key.</p>
            notification_configuration (capo_textract.types.notification_configuration.NotificationConfiguration, optional): <p>Notification settings for the job.</p>
            tags (dict[str, str], optional): <p>A set of tags (key-value pairs) to assign to the document insights job.</p>

        Raises:
            capo_textract.errors.access_denied_exception.AccessDeniedException: <p>You aren't authorized to perform the action. Use the Amazon Resource Name (ARN) of an authorized user or IAM role to perform the operation.</p>
            capo_textract.errors.internal_server_error.InternalServerError: <p>Amazon Textract experienced a service issue. Try your call again.</p>
            capo_textract.errors.invalid_parameter_exception.InvalidParameterException: <p>An input parameter violated a constraint. For example, in synchronous operations, an <code>InvalidParameterException</code> exception occurs when neither of the <code>S3Object</code> or <code>Bytes</code> values are supplied in the <code>Document</code> request parameter. Validate your parameter before calling the API operation again.</p>
            capo_textract.errors.limit_exceeded_exception.LimitExceededException: <p>An Amazon Textract service limit was exceeded. For example, if you start too many asynchronous jobs concurrently, calls to start operations (<code>StartDocumentTextDetection</code>, for example) raise a LimitExceededException exception (HTTP status code: 400) until the number of concurrently running jobs is below the Amazon Textract service limit. </p>
            capo_textract.errors.provisioned_throughput_exceeded_exception.ProvisionedThroughputExceededException: <p>The number of requests exceeded your throughput limit. If you want to increase this limit, contact Amazon Textract.</p>
            capo_textract.errors.resource_not_found_exception.ResourceNotFoundException: <p> Returned when an operation tried to access a nonexistent resource. </p>
            capo_textract.errors.validation_exception.ValidationException: <p> Indicates that a request was not valid. Check request for proper formatting. </p>
            capo_textract.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_textract.types.start_document_insights_request.StartDocumentInsightsRequest]",
        ) -> AsyncOperationResponse[
            "capo_textract.types.start_document_insights_response.StartDocumentInsightsResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_textract._operations.textract.aws_json1_1.start_document_insights

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.aws_json1_1.start_document_insights.async_start_document_insights(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_textract._operations.textract.rpcv2_cbor.start_document_insights

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.rpcv2_cbor.start_document_insights.async_start_document_insights(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartDocumentInsights")
        )
        input_: capo_textract.types.start_document_insights_request.StartDocumentInsightsRequest = {
            "input_configuration": input_configuration,
            "output_configuration": output_configuration,
        }
        if project_arn is not None:
            input_["project_arn"] = project_arn
        if blueprints is not None:
            input_["blueprints"] = blueprints
        if encryption_configuration is not None:
            input_["encryption_configuration"] = encryption_configuration
        if notification_configuration is not None:
            input_["notification_configuration"] = notification_configuration
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_document_text_detection(
        self,
        *,
        document_location: "capo_textract.types.document_location.DocumentLocation",
        config_overrides: Optional[AsyncTextractClientConfig] = None,
        client_request_token: Optional[
            "capo_textract.types.client_request_token.ClientRequestToken"
        ] = None,
        job_tag: Optional["capo_textract.types.job_tag.JobTag"] = None,
        notification_channel: Optional[
            "capo_textract.types.notification_channel.NotificationChannel"
        ] = None,
        output_config: Optional[
            "capo_textract.types.output_config.OutputConfig"
        ] = None,
        kms_key_id: Optional["capo_textract.types.kms_key_id.KMSKeyId"] = None,
    ) -> "capo_textract.types.start_document_text_detection_response.StartDocumentTextDetectionResponse":
        """<p>Starts the asynchronous detection of text in a document. Amazon Textract can detect lines of text and the words that make up a line of text.</p> <p> <code>StartDocumentTextDetection</code> can analyze text in documents that are in JPEG, PNG, TIFF, and PDF format. The documents are stored in an Amazon S3 bucket. Use <a>DocumentLocation</a> to specify the bucket name and file name of the document. </p> <p> <code>StartDocumentTextDetection</code> returns a job identifier (<code>JobId</code>) that you use to get the results of the operation. When text detection is finished, Amazon Textract publishes a completion status to the Amazon Simple Notification Service (Amazon SNS) topic that you specify in <code>NotificationChannel</code>. To get the results of the text detection operation, first check that the status value published to the Amazon SNS topic is <code>SUCCEEDED</code>. If so, call <a>GetDocumentTextDetection</a>, and pass the job identifier (<code>JobId</code>) from the initial call to <code>StartDocumentTextDetection</code>.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/textract/latest/dg/how-it-works-detecting.html">Document Text Detection</a>.</p>

        Args:
            document_location (capo_textract.types.document_location.DocumentLocation): <p>The location of the document to be processed.</p>
            client_request_token (str, optional): <p>The idempotent token that's used to identify the start request. If you use the same token with multiple <code>StartDocumentTextDetection</code> requests, the same <code>JobId</code> is returned. Use <code>ClientRequestToken</code> to prevent the same job from being accidentally started more than once. For more information, see <a href="https://docs.aws.amazon.com/textract/latest/dg/api-async.html">Calling Amazon Textract Asynchronous Operations</a>.</p>
            job_tag (str, optional): <p>An identifier that you specify that's included in the completion notification published to the Amazon SNS topic. For example, you can use <code>JobTag</code> to identify the type of document that the completion notification corresponds to (such as a tax form or a receipt).</p>
            notification_channel (capo_textract.types.notification_channel.NotificationChannel, optional): <p>The Amazon SNS topic ARN that you want Amazon Textract to publish the completion status of the operation to. </p>
            output_config (capo_textract.types.output_config.OutputConfig, optional): <p>Sets if the output will go to a customer defined bucket. By default Amazon Textract will save the results internally to be accessed with the GetDocumentTextDetection operation.</p>
            kms_key_id (str, optional): <p>The KMS key used to encrypt the inference results. This can be in either Key ID or Key Alias format. When a KMS key is provided, the KMS key will be used for server-side encryption of the objects in the customer bucket. When this parameter is not enabled, the result will be encrypted server side,using SSE-S3.</p>

        Raises:
            capo_textract.errors.access_denied_exception.AccessDeniedException: <p>You aren't authorized to perform the action. Use the Amazon Resource Name (ARN) of an authorized user or IAM role to perform the operation.</p>
            capo_textract.errors.bad_document_exception.BadDocumentException: <p>Amazon Textract isn't able to read the document. For more information on the document limits in Amazon Textract, see <a href="https://docs.aws.amazon.com/textract/latest/dg/limits.html">Hard limits</a>.</p>
            capo_textract.errors.document_too_large_exception.DocumentTooLargeException: <p>The document can't be processed because it's too large. The maximum document size for synchronous operations 10 MB. The maximum document size for asynchronous operations is 500 MB for PDF files.</p>
            capo_textract.errors.idempotent_parameter_mismatch_exception.IdempotentParameterMismatchException: <p>A <code>ClientRequestToken</code> input parameter was reused with an operation, but at least one of the other input parameters is different from the previous call to the operation. </p>
            capo_textract.errors.internal_server_error.InternalServerError: <p>Amazon Textract experienced a service issue. Try your call again.</p>
            capo_textract.errors.invalid_kms_key_exception.InvalidKMSKeyException: <p> Indicates you do not have decrypt permissions with the KMS key entered, or the KMS key was entered incorrectly. </p>
            capo_textract.errors.invalid_parameter_exception.InvalidParameterException: <p>An input parameter violated a constraint. For example, in synchronous operations, an <code>InvalidParameterException</code> exception occurs when neither of the <code>S3Object</code> or <code>Bytes</code> values are supplied in the <code>Document</code> request parameter. Validate your parameter before calling the API operation again.</p>
            capo_textract.errors.invalid_s3_object_exception.InvalidS3ObjectException: <p>Amazon Textract is unable to access the S3 object that's specified in the request. for more information, <a href="https://docs.aws.amazon.com/AmazonS3/latest/dev/s3-access-control.html">Configure Access to Amazon S3</a> For troubleshooting information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/dev/troubleshooting.html">Troubleshooting Amazon S3</a> </p>
            capo_textract.errors.limit_exceeded_exception.LimitExceededException: <p>An Amazon Textract service limit was exceeded. For example, if you start too many asynchronous jobs concurrently, calls to start operations (<code>StartDocumentTextDetection</code>, for example) raise a LimitExceededException exception (HTTP status code: 400) until the number of concurrently running jobs is below the Amazon Textract service limit. </p>
            capo_textract.errors.provisioned_throughput_exceeded_exception.ProvisionedThroughputExceededException: <p>The number of requests exceeded your throughput limit. If you want to increase this limit, contact Amazon Textract.</p>
            capo_textract.errors.throttling_exception.ThrottlingException: <p>Amazon Textract is temporarily unable to process the request. Try your call again.</p>
            capo_textract.errors.unsupported_document_exception.UnsupportedDocumentException: <p>The format of the input document isn't supported. Documents for operations can be in PNG, JPEG, PDF, or TIFF format.</p>
            capo_textract.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_textract.types.start_document_text_detection_request.StartDocumentTextDetectionRequest]",
        ) -> AsyncOperationResponse[
            "capo_textract.types.start_document_text_detection_response.StartDocumentTextDetectionResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_textract._operations.textract.aws_json1_1.start_document_text_detection

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.aws_json1_1.start_document_text_detection.async_start_document_text_detection(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_textract._operations.textract.rpcv2_cbor.start_document_text_detection

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.rpcv2_cbor.start_document_text_detection.async_start_document_text_detection(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartDocumentTextDetection")
        )
        input_: capo_textract.types.start_document_text_detection_request.StartDocumentTextDetectionRequest = {
            "document_location": document_location
        }
        if client_request_token is not None:
            input_["client_request_token"] = client_request_token
        if job_tag is not None:
            input_["job_tag"] = job_tag
        if notification_channel is not None:
            input_["notification_channel"] = notification_channel
        if output_config is not None:
            input_["output_config"] = output_config
        if kms_key_id is not None:
            input_["kms_key_id"] = kms_key_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_expense_analysis(
        self,
        *,
        document_location: "capo_textract.types.document_location.DocumentLocation",
        config_overrides: Optional[AsyncTextractClientConfig] = None,
        client_request_token: Optional[
            "capo_textract.types.client_request_token.ClientRequestToken"
        ] = None,
        job_tag: Optional["capo_textract.types.job_tag.JobTag"] = None,
        notification_channel: Optional[
            "capo_textract.types.notification_channel.NotificationChannel"
        ] = None,
        output_config: Optional[
            "capo_textract.types.output_config.OutputConfig"
        ] = None,
        kms_key_id: Optional["capo_textract.types.kms_key_id.KMSKeyId"] = None,
    ) -> "capo_textract.types.start_expense_analysis_response.StartExpenseAnalysisResponse":
        """<p>Starts the asynchronous analysis of invoices or receipts for data like contact information, items purchased, and vendor names.</p> <p> <code>StartExpenseAnalysis</code> can analyze text in documents that are in JPEG, PNG, and PDF format. The documents must be stored in an Amazon S3 bucket. Use the <a>DocumentLocation</a> parameter to specify the name of your S3 bucket and the name of the document in that bucket. </p> <p> <code>StartExpenseAnalysis</code> returns a job identifier (<code>JobId</code>) that you will provide to <code>GetExpenseAnalysis</code> to retrieve the results of the operation. When the analysis of the input invoices/receipts is finished, Amazon Textract publishes a completion status to the Amazon Simple Notification Service (Amazon SNS) topic that you provide to the <code>NotificationChannel</code>. To obtain the results of the invoice and receipt analysis operation, ensure that the status value published to the Amazon SNS topic is <code>SUCCEEDED</code>. If so, call <a>GetExpenseAnalysis</a>, and pass the job identifier (<code>JobId</code>) that was returned by your call to <code>StartExpenseAnalysis</code>.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/textract/latest/dg/invoice-receipts.html">Analyzing Invoices and Receipts</a>.</p>

        Args:
            document_location (capo_textract.types.document_location.DocumentLocation): <p>The location of the document to be processed.</p>
            client_request_token (str, optional): <p>The idempotent token that's used to identify the start request. If you use the same token with multiple <code>StartDocumentTextDetection</code> requests, the same <code>JobId</code> is returned. Use <code>ClientRequestToken</code> to prevent the same job from being accidentally started more than once. For more information, see <a href="https://docs.aws.amazon.com/textract/latest/dg/api-async.html">Calling Amazon Textract Asynchronous Operations</a> </p>
            job_tag (str, optional): <p>An identifier you specify that's included in the completion notification published to the Amazon SNS topic. For example, you can use <code>JobTag</code> to identify the type of document that the completion notification corresponds to (such as a tax form or a receipt).</p>
            notification_channel (capo_textract.types.notification_channel.NotificationChannel, optional): <p>The Amazon SNS topic ARN that you want Amazon Textract to publish the completion status of the operation to. </p>
            output_config (capo_textract.types.output_config.OutputConfig, optional): <p>Sets if the output will go to a customer defined bucket. By default, Amazon Textract will save the results internally to be accessed by the <code>GetExpenseAnalysis</code> operation.</p>
            kms_key_id (str, optional): <p>The KMS key used to encrypt the inference results. This can be in either Key ID or Key Alias format. When a KMS key is provided, the KMS key will be used for server-side encryption of the objects in the customer bucket. When this parameter is not enabled, the result will be encrypted server side,using SSE-S3.</p>

        Raises:
            capo_textract.errors.access_denied_exception.AccessDeniedException: <p>You aren't authorized to perform the action. Use the Amazon Resource Name (ARN) of an authorized user or IAM role to perform the operation.</p>
            capo_textract.errors.bad_document_exception.BadDocumentException: <p>Amazon Textract isn't able to read the document. For more information on the document limits in Amazon Textract, see <a href="https://docs.aws.amazon.com/textract/latest/dg/limits.html">Hard limits</a>.</p>
            capo_textract.errors.document_too_large_exception.DocumentTooLargeException: <p>The document can't be processed because it's too large. The maximum document size for synchronous operations 10 MB. The maximum document size for asynchronous operations is 500 MB for PDF files.</p>
            capo_textract.errors.idempotent_parameter_mismatch_exception.IdempotentParameterMismatchException: <p>A <code>ClientRequestToken</code> input parameter was reused with an operation, but at least one of the other input parameters is different from the previous call to the operation. </p>
            capo_textract.errors.internal_server_error.InternalServerError: <p>Amazon Textract experienced a service issue. Try your call again.</p>
            capo_textract.errors.invalid_kms_key_exception.InvalidKMSKeyException: <p> Indicates you do not have decrypt permissions with the KMS key entered, or the KMS key was entered incorrectly. </p>
            capo_textract.errors.invalid_parameter_exception.InvalidParameterException: <p>An input parameter violated a constraint. For example, in synchronous operations, an <code>InvalidParameterException</code> exception occurs when neither of the <code>S3Object</code> or <code>Bytes</code> values are supplied in the <code>Document</code> request parameter. Validate your parameter before calling the API operation again.</p>
            capo_textract.errors.invalid_s3_object_exception.InvalidS3ObjectException: <p>Amazon Textract is unable to access the S3 object that's specified in the request. for more information, <a href="https://docs.aws.amazon.com/AmazonS3/latest/dev/s3-access-control.html">Configure Access to Amazon S3</a> For troubleshooting information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/dev/troubleshooting.html">Troubleshooting Amazon S3</a> </p>
            capo_textract.errors.limit_exceeded_exception.LimitExceededException: <p>An Amazon Textract service limit was exceeded. For example, if you start too many asynchronous jobs concurrently, calls to start operations (<code>StartDocumentTextDetection</code>, for example) raise a LimitExceededException exception (HTTP status code: 400) until the number of concurrently running jobs is below the Amazon Textract service limit. </p>
            capo_textract.errors.provisioned_throughput_exceeded_exception.ProvisionedThroughputExceededException: <p>The number of requests exceeded your throughput limit. If you want to increase this limit, contact Amazon Textract.</p>
            capo_textract.errors.throttling_exception.ThrottlingException: <p>Amazon Textract is temporarily unable to process the request. Try your call again.</p>
            capo_textract.errors.unsupported_document_exception.UnsupportedDocumentException: <p>The format of the input document isn't supported. Documents for operations can be in PNG, JPEG, PDF, or TIFF format.</p>
            capo_textract.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_textract.types.start_expense_analysis_request.StartExpenseAnalysisRequest]",
        ) -> AsyncOperationResponse[
            "capo_textract.types.start_expense_analysis_response.StartExpenseAnalysisResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_textract._operations.textract.aws_json1_1.start_expense_analysis

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.aws_json1_1.start_expense_analysis.async_start_expense_analysis(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_textract._operations.textract.rpcv2_cbor.start_expense_analysis

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.rpcv2_cbor.start_expense_analysis.async_start_expense_analysis(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartExpenseAnalysis")
        )
        input_: capo_textract.types.start_expense_analysis_request.StartExpenseAnalysisRequest = {
            "document_location": document_location
        }
        if client_request_token is not None:
            input_["client_request_token"] = client_request_token
        if job_tag is not None:
            input_["job_tag"] = job_tag
        if notification_channel is not None:
            input_["notification_channel"] = notification_channel
        if output_config is not None:
            input_["output_config"] = output_config
        if kms_key_id is not None:
            input_["kms_key_id"] = kms_key_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_lending_analysis(
        self,
        *,
        document_location: "capo_textract.types.document_location.DocumentLocation",
        config_overrides: Optional[AsyncTextractClientConfig] = None,
        client_request_token: Optional[
            "capo_textract.types.client_request_token.ClientRequestToken"
        ] = None,
        job_tag: Optional["capo_textract.types.job_tag.JobTag"] = None,
        notification_channel: Optional[
            "capo_textract.types.notification_channel.NotificationChannel"
        ] = None,
        output_config: Optional[
            "capo_textract.types.output_config.OutputConfig"
        ] = None,
        kms_key_id: Optional["capo_textract.types.kms_key_id.KMSKeyId"] = None,
    ) -> "capo_textract.types.start_lending_analysis_response.StartLendingAnalysisResponse":
        """<p>Starts the classification and analysis of an input document. <code>StartLendingAnalysis</code> initiates the classification and analysis of a packet of lending documents. <code>StartLendingAnalysis</code> operates on a document file located in an Amazon S3 bucket.</p> <p> <code>StartLendingAnalysis</code> can analyze text in documents that are in one of the following formats: JPEG, PNG, TIFF, PDF. Use <code>DocumentLocation</code> to specify the bucket name and the file name of the document. </p> <p> <code>StartLendingAnalysis</code> returns a job identifier (<code>JobId</code>) that you use to get the results of the operation. When the text analysis is finished, Amazon Textract publishes a completion status to the Amazon Simple Notification Service (Amazon SNS) topic that you specify in <code>NotificationChannel</code>. To get the results of the text analysis operation, first check that the status value published to the Amazon SNS topic is SUCCEEDED. If the status is SUCCEEDED you can call either <code>GetLendingAnalysis</code> or <code>GetLendingAnalysisSummary</code> and provide the <code>JobId</code> to obtain the results of the analysis.</p> <p>If using <code>OutputConfig</code> to specify an Amazon S3 bucket, the output will be contained within the specified prefix in a directory labeled with the job-id. In the directory there are 3 sub-directories: </p> <ul> <li> <p>detailedResponse (contains the GetLendingAnalysis response)</p> </li> <li> <p>summaryResponse (for the GetLendingAnalysisSummary response)</p> </li> <li> <p>splitDocuments (documents split across logical boundaries)</p> </li> </ul>

        Args:
            client_request_token (str, optional): <p>The idempotent token that you use to identify the start request. If you use the same token with multiple <code>StartLendingAnalysis</code> requests, the same <code>JobId</code> is returned. Use <code>ClientRequestToken</code> to prevent the same job from being accidentally started more than once. For more information, see <a href="https://docs.aws.amazon.com/textract/latest/dg/api-sync.html">Calling Amazon Textract Asynchronous Operations</a>.</p>
            job_tag (str, optional): <p>An identifier that you specify to be included in the completion notification published to the Amazon SNS topic. For example, you can use <code>JobTag</code> to identify the type of document that the completion notification corresponds to (such as a tax form or a receipt).</p>
            kms_key_id (str, optional): <p>The KMS key used to encrypt the inference results. This can be in either Key ID or Key Alias format. When a KMS key is provided, the KMS key will be used for server-side encryption of the objects in the customer bucket. When this parameter is not enabled, the result will be encrypted server side, using SSE-S3. </p>

        Raises:
            capo_textract.errors.access_denied_exception.AccessDeniedException: <p>You aren't authorized to perform the action. Use the Amazon Resource Name (ARN) of an authorized user or IAM role to perform the operation.</p>
            capo_textract.errors.bad_document_exception.BadDocumentException: <p>Amazon Textract isn't able to read the document. For more information on the document limits in Amazon Textract, see <a href="https://docs.aws.amazon.com/textract/latest/dg/limits.html">Hard limits</a>.</p>
            capo_textract.errors.document_too_large_exception.DocumentTooLargeException: <p>The document can't be processed because it's too large. The maximum document size for synchronous operations 10 MB. The maximum document size for asynchronous operations is 500 MB for PDF files.</p>
            capo_textract.errors.idempotent_parameter_mismatch_exception.IdempotentParameterMismatchException: <p>A <code>ClientRequestToken</code> input parameter was reused with an operation, but at least one of the other input parameters is different from the previous call to the operation. </p>
            capo_textract.errors.internal_server_error.InternalServerError: <p>Amazon Textract experienced a service issue. Try your call again.</p>
            capo_textract.errors.invalid_kms_key_exception.InvalidKMSKeyException: <p> Indicates you do not have decrypt permissions with the KMS key entered, or the KMS key was entered incorrectly. </p>
            capo_textract.errors.invalid_parameter_exception.InvalidParameterException: <p>An input parameter violated a constraint. For example, in synchronous operations, an <code>InvalidParameterException</code> exception occurs when neither of the <code>S3Object</code> or <code>Bytes</code> values are supplied in the <code>Document</code> request parameter. Validate your parameter before calling the API operation again.</p>
            capo_textract.errors.invalid_s3_object_exception.InvalidS3ObjectException: <p>Amazon Textract is unable to access the S3 object that's specified in the request. for more information, <a href="https://docs.aws.amazon.com/AmazonS3/latest/dev/s3-access-control.html">Configure Access to Amazon S3</a> For troubleshooting information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/dev/troubleshooting.html">Troubleshooting Amazon S3</a> </p>
            capo_textract.errors.limit_exceeded_exception.LimitExceededException: <p>An Amazon Textract service limit was exceeded. For example, if you start too many asynchronous jobs concurrently, calls to start operations (<code>StartDocumentTextDetection</code>, for example) raise a LimitExceededException exception (HTTP status code: 400) until the number of concurrently running jobs is below the Amazon Textract service limit. </p>
            capo_textract.errors.provisioned_throughput_exceeded_exception.ProvisionedThroughputExceededException: <p>The number of requests exceeded your throughput limit. If you want to increase this limit, contact Amazon Textract.</p>
            capo_textract.errors.throttling_exception.ThrottlingException: <p>Amazon Textract is temporarily unable to process the request. Try your call again.</p>
            capo_textract.errors.unsupported_document_exception.UnsupportedDocumentException: <p>The format of the input document isn't supported. Documents for operations can be in PNG, JPEG, PDF, or TIFF format.</p>
            capo_textract.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_textract.types.start_lending_analysis_request.StartLendingAnalysisRequest]",
        ) -> AsyncOperationResponse[
            "capo_textract.types.start_lending_analysis_response.StartLendingAnalysisResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_textract._operations.textract.aws_json1_1.start_lending_analysis

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.aws_json1_1.start_lending_analysis.async_start_lending_analysis(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_textract._operations.textract.rpcv2_cbor.start_lending_analysis

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.rpcv2_cbor.start_lending_analysis.async_start_lending_analysis(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartLendingAnalysis")
        )
        input_: capo_textract.types.start_lending_analysis_request.StartLendingAnalysisRequest = {
            "document_location": document_location
        }
        if client_request_token is not None:
            input_["client_request_token"] = client_request_token
        if job_tag is not None:
            input_["job_tag"] = job_tag
        if notification_channel is not None:
            input_["notification_channel"] = notification_channel
        if output_config is not None:
            input_["output_config"] = output_config
        if kms_key_id is not None:
            input_["kms_key_id"] = kms_key_id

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
        resource_arn: "capo_textract.types.amazon_resource_name.AmazonResourceName",
        tags: "capo_textract.types.tag_map.TagMap",
        config_overrides: Optional[AsyncTextractClientConfig] = None,
    ) -> "capo_textract.types.tag_resource_response.TagResourceResponse":
        """<p>Adds one or more tags to the specified resource.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) that specifies the resource to be tagged.</p>
            tags (dict[str, str]): <p>A set of tags (key-value pairs) that you want to assign to the resource.</p>

        Raises:
            capo_textract.errors.access_denied_exception.AccessDeniedException: <p>You aren't authorized to perform the action. Use the Amazon Resource Name (ARN) of an authorized user or IAM role to perform the operation.</p>
            capo_textract.errors.internal_server_error.InternalServerError: <p>Amazon Textract experienced a service issue. Try your call again.</p>
            capo_textract.errors.invalid_parameter_exception.InvalidParameterException: <p>An input parameter violated a constraint. For example, in synchronous operations, an <code>InvalidParameterException</code> exception occurs when neither of the <code>S3Object</code> or <code>Bytes</code> values are supplied in the <code>Document</code> request parameter. Validate your parameter before calling the API operation again.</p>
            capo_textract.errors.provisioned_throughput_exceeded_exception.ProvisionedThroughputExceededException: <p>The number of requests exceeded your throughput limit. If you want to increase this limit, contact Amazon Textract.</p>
            capo_textract.errors.resource_not_found_exception.ResourceNotFoundException: <p> Returned when an operation tried to access a nonexistent resource. </p>
            capo_textract.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>Returned when a request cannot be completed as it would exceed a maximum service quota.</p>
            capo_textract.errors.throttling_exception.ThrottlingException: <p>Amazon Textract is temporarily unable to process the request. Try your call again.</p>
            capo_textract.errors.validation_exception.ValidationException: <p> Indicates that a request was not valid. Check request for proper formatting. </p>
            capo_textract.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_textract.types.tag_resource_request.TagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_textract.types.tag_resource_response.TagResourceResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_textract._operations.textract.aws_json1_1.tag_resource

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.aws_json1_1.tag_resource.async_tag_resource(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_textract._operations.textract.rpcv2_cbor.tag_resource

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.rpcv2_cbor.tag_resource.async_tag_resource(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_textract.types.tag_resource_request.TagResourceRequest = {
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
        resource_arn: "capo_textract.types.amazon_resource_name.AmazonResourceName",
        tag_keys: "capo_textract.types.tag_key_list.TagKeyList",
        config_overrides: Optional[AsyncTextractClientConfig] = None,
    ) -> "capo_textract.types.untag_resource_response.UntagResourceResponse":
        """<p>Removes any tags with the specified keys from the specified resource.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) that specifies the resource to be untagged.</p>
            tag_keys (list[str]): <p>Specifies the tags to be removed from the resource specified by the ResourceARN.</p>

        Raises:
            capo_textract.errors.access_denied_exception.AccessDeniedException: <p>You aren't authorized to perform the action. Use the Amazon Resource Name (ARN) of an authorized user or IAM role to perform the operation.</p>
            capo_textract.errors.internal_server_error.InternalServerError: <p>Amazon Textract experienced a service issue. Try your call again.</p>
            capo_textract.errors.invalid_parameter_exception.InvalidParameterException: <p>An input parameter violated a constraint. For example, in synchronous operations, an <code>InvalidParameterException</code> exception occurs when neither of the <code>S3Object</code> or <code>Bytes</code> values are supplied in the <code>Document</code> request parameter. Validate your parameter before calling the API operation again.</p>
            capo_textract.errors.provisioned_throughput_exceeded_exception.ProvisionedThroughputExceededException: <p>The number of requests exceeded your throughput limit. If you want to increase this limit, contact Amazon Textract.</p>
            capo_textract.errors.resource_not_found_exception.ResourceNotFoundException: <p> Returned when an operation tried to access a nonexistent resource. </p>
            capo_textract.errors.throttling_exception.ThrottlingException: <p>Amazon Textract is temporarily unable to process the request. Try your call again.</p>
            capo_textract.errors.validation_exception.ValidationException: <p> Indicates that a request was not valid. Check request for proper formatting. </p>
            capo_textract.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_textract.types.untag_resource_request.UntagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_textract.types.untag_resource_response.UntagResourceResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_textract._operations.textract.aws_json1_1.untag_resource

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.aws_json1_1.untag_resource.async_untag_resource(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_textract._operations.textract.rpcv2_cbor.untag_resource

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.rpcv2_cbor.untag_resource.async_untag_resource(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_textract.types.untag_resource_request.UntagResourceRequest = {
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

    async def update_adapter(
        self,
        *,
        adapter_id: "capo_textract.types.adapter_id.AdapterId",
        config_overrides: Optional[AsyncTextractClientConfig] = None,
        description: Optional[
            "capo_textract.types.adapter_description.AdapterDescription"
        ] = None,
        adapter_name: Optional["capo_textract.types.adapter_name.AdapterName"] = None,
        auto_update: Optional["capo_textract.types.auto_update.AutoUpdate"] = None,
    ) -> "capo_textract.types.update_adapter_response.UpdateAdapterResponse":
        """<p>Update the configuration for an adapter. FeatureTypes configurations cannot be updated. At least one new parameter must be specified as an argument.</p>

        Args:
            adapter_id (str): <p>A string containing a unique ID for the adapter that will be updated.</p>
            description (str, optional): <p>The new description to be applied to the adapter.</p>
            adapter_name (str, optional): <p>The new name to be applied to the adapter.</p>
            auto_update (capo_textract.types.auto_update.AutoUpdate, optional): <p>The new auto-update status to be applied to the adapter.</p>

        Raises:
            capo_textract.errors.access_denied_exception.AccessDeniedException: <p>You aren't authorized to perform the action. Use the Amazon Resource Name (ARN) of an authorized user or IAM role to perform the operation.</p>
            capo_textract.errors.conflict_exception.ConflictException: <p>Updating or deleting a resource can cause an inconsistent state.</p>
            capo_textract.errors.internal_server_error.InternalServerError: <p>Amazon Textract experienced a service issue. Try your call again.</p>
            capo_textract.errors.invalid_parameter_exception.InvalidParameterException: <p>An input parameter violated a constraint. For example, in synchronous operations, an <code>InvalidParameterException</code> exception occurs when neither of the <code>S3Object</code> or <code>Bytes</code> values are supplied in the <code>Document</code> request parameter. Validate your parameter before calling the API operation again.</p>
            capo_textract.errors.provisioned_throughput_exceeded_exception.ProvisionedThroughputExceededException: <p>The number of requests exceeded your throughput limit. If you want to increase this limit, contact Amazon Textract.</p>
            capo_textract.errors.resource_not_found_exception.ResourceNotFoundException: <p> Returned when an operation tried to access a nonexistent resource. </p>
            capo_textract.errors.throttling_exception.ThrottlingException: <p>Amazon Textract is temporarily unable to process the request. Try your call again.</p>
            capo_textract.errors.validation_exception.ValidationException: <p> Indicates that a request was not valid. Check request for proper formatting. </p>
            capo_textract.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_textract.types.update_adapter_request.UpdateAdapterRequest]",
        ) -> AsyncOperationResponse[
            "capo_textract.types.update_adapter_response.UpdateAdapterResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_textract._operations.textract.aws_json1_1.update_adapter

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.aws_json1_1.update_adapter.async_update_adapter(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_textract._operations.textract.rpcv2_cbor.update_adapter

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.rpcv2_cbor.update_adapter.async_update_adapter(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateAdapter")
        )
        input_: capo_textract.types.update_adapter_request.UpdateAdapterRequest = {
            "adapter_id": adapter_id
        }
        if description is not None:
            input_["description"] = description
        if adapter_name is not None:
            input_["adapter_name"] = adapter_name
        if auto_update is not None:
            input_["auto_update"] = auto_update

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_blueprint(
        self,
        *,
        blueprint_arn: "capo_textract.types.blueprint_arn.BlueprintArn",
        config_overrides: Optional[AsyncTextractClientConfig] = None,
        schema: Optional["capo_textract.types.blueprint_schema.BlueprintSchema"] = None,
        encryption_configuration: Optional[
            "capo_textract.types.encryption_configuration.EncryptionConfiguration"
        ] = None,
    ) -> "capo_textract.types.update_blueprint_response.UpdateBlueprintResponse":
        """<p>Updates an existing blueprint, replacing its schema and, optionally, its encryption configuration.</p>

        Args:
            blueprint_arn (str): <p>The Amazon Resource Name (ARN) of the blueprint to update.</p>
            schema (str, optional): <p>The updated schema of the blueprint, which defines the fields to extract and their expected structure.</p>
            encryption_configuration (capo_textract.types.encryption_configuration.EncryptionConfiguration, optional): <p>The AWS KMS encryption configuration used to encrypt the blueprint at rest.</p>

        Raises:
            capo_textract.errors.access_denied_exception.AccessDeniedException: <p>You aren't authorized to perform the action. Use the Amazon Resource Name (ARN) of an authorized user or IAM role to perform the operation.</p>
            capo_textract.errors.conflict_exception.ConflictException: <p>Updating or deleting a resource can cause an inconsistent state.</p>
            capo_textract.errors.internal_server_error.InternalServerError: <p>Amazon Textract experienced a service issue. Try your call again.</p>
            capo_textract.errors.invalid_parameter_exception.InvalidParameterException: <p>An input parameter violated a constraint. For example, in synchronous operations, an <code>InvalidParameterException</code> exception occurs when neither of the <code>S3Object</code> or <code>Bytes</code> values are supplied in the <code>Document</code> request parameter. Validate your parameter before calling the API operation again.</p>
            capo_textract.errors.provisioned_throughput_exceeded_exception.ProvisionedThroughputExceededException: <p>The number of requests exceeded your throughput limit. If you want to increase this limit, contact Amazon Textract.</p>
            capo_textract.errors.resource_not_found_exception.ResourceNotFoundException: <p> Returned when an operation tried to access a nonexistent resource. </p>
            capo_textract.errors.validation_exception.ValidationException: <p> Indicates that a request was not valid. Check request for proper formatting. </p>
            capo_textract.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_textract.types.update_blueprint_request.UpdateBlueprintRequest]",
        ) -> AsyncOperationResponse[
            "capo_textract.types.update_blueprint_response.UpdateBlueprintResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_textract._operations.textract.aws_json1_1.update_blueprint

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.aws_json1_1.update_blueprint.async_update_blueprint(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_textract._operations.textract.rpcv2_cbor.update_blueprint

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.rpcv2_cbor.update_blueprint.async_update_blueprint(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateBlueprint")
        )
        input_: capo_textract.types.update_blueprint_request.UpdateBlueprintRequest = {
            "blueprint_arn": blueprint_arn
        }
        if schema is not None:
            input_["schema"] = schema
        if encryption_configuration is not None:
            input_["encryption_configuration"] = encryption_configuration

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_project(
        self,
        *,
        project_arn: "capo_textract.types.project_arn.ProjectArn",
        config_overrides: Optional[AsyncTextractClientConfig] = None,
        project_description: Optional[
            "capo_textract.types.project_description.ProjectDescription"
        ] = None,
        extraction_configuration: Optional[
            "capo_textract.types.extraction_configuration.ExtractionConfiguration"
        ] = None,
        generative_configuration: Optional[
            "capo_textract.types.generative_configuration.GenerativeConfiguration"
        ] = None,
        custom_configuration: Optional[
            "capo_textract.types.custom_configuration.CustomConfiguration"
        ] = None,
        splitter_configuration: Optional[
            "capo_textract.types.splitter_configuration.SplitterConfiguration"
        ] = None,
        sensitive_data_configuration: Optional[
            "capo_textract.types.sensitive_data_configuration.SensitiveDataConfiguration"
        ] = None,
        encryption_configuration: Optional[
            "capo_textract.types.encryption_configuration.EncryptionConfiguration"
        ] = None,
    ) -> "capo_textract.types.update_project_response.UpdateProjectResponse":
        """<p>Updates the configuration of an existing project. If you omit a configuration, UpdateProject leaves it unchanged. A configuration that you supply replaces the stored one, so include every setting that you want to keep.</p>

        Args:
            project_arn (str): <p>The Amazon Resource Name (ARN) of the project to update.</p>
            project_description (str, optional): <p>The updated description of the project.</p>
            extraction_configuration (capo_textract.types.extraction_configuration.ExtractionConfiguration, optional): <p>The configuration that controls how Amazon Textract extracts content from the document, including bounding boxes, granularity, and output format. Replaces the stored extraction configuration.</p>
            generative_configuration (capo_textract.types.generative_configuration.GenerativeConfiguration, optional): <p>The configuration that controls generative capabilities such as summarization and figure captioning. Replaces the stored generative configuration, so a capability that you omit is turned off.</p>
            custom_configuration (capo_textract.types.custom_configuration.CustomConfiguration, optional): <p>The configuration that associates blueprints with the project for custom output extraction. Replaces the stored custom configuration. To disable custom configuration, specify an empty <code>Blueprints</code> list.</p>
            splitter_configuration (capo_textract.types.splitter_configuration.SplitterConfiguration, optional): <p>The configuration that controls whether multi-document packets are split into individual documents. Replaces the stored splitter configuration.</p>
            sensitive_data_configuration (capo_textract.types.sensitive_data_configuration.SensitiveDataConfiguration, optional): <p>The configuration that controls detection and redaction of sensitive data, such as personally identifiable information (PII). Replaces the stored sensitive data configuration. To turn off detection, set <code>DetectionMode</code> to <code>DISABLED</code>.</p>
            encryption_configuration (capo_textract.types.encryption_configuration.EncryptionConfiguration, optional): <p>The AWS KMS encryption configuration used to encrypt the project at rest.</p>

        Raises:
            capo_textract.errors.access_denied_exception.AccessDeniedException: <p>You aren't authorized to perform the action. Use the Amazon Resource Name (ARN) of an authorized user or IAM role to perform the operation.</p>
            capo_textract.errors.conflict_exception.ConflictException: <p>Updating or deleting a resource can cause an inconsistent state.</p>
            capo_textract.errors.internal_server_error.InternalServerError: <p>Amazon Textract experienced a service issue. Try your call again.</p>
            capo_textract.errors.invalid_parameter_exception.InvalidParameterException: <p>An input parameter violated a constraint. For example, in synchronous operations, an <code>InvalidParameterException</code> exception occurs when neither of the <code>S3Object</code> or <code>Bytes</code> values are supplied in the <code>Document</code> request parameter. Validate your parameter before calling the API operation again.</p>
            capo_textract.errors.limit_exceeded_exception.LimitExceededException: <p>An Amazon Textract service limit was exceeded. For example, if you start too many asynchronous jobs concurrently, calls to start operations (<code>StartDocumentTextDetection</code>, for example) raise a LimitExceededException exception (HTTP status code: 400) until the number of concurrently running jobs is below the Amazon Textract service limit. </p>
            capo_textract.errors.provisioned_throughput_exceeded_exception.ProvisionedThroughputExceededException: <p>The number of requests exceeded your throughput limit. If you want to increase this limit, contact Amazon Textract.</p>
            capo_textract.errors.resource_not_found_exception.ResourceNotFoundException: <p> Returned when an operation tried to access a nonexistent resource. </p>
            capo_textract.errors.validation_exception.ValidationException: <p> Indicates that a request was not valid. Check request for proper formatting. </p>
            capo_textract.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_textract.types.update_project_request.UpdateProjectRequest]",
        ) -> AsyncOperationResponse[
            "capo_textract.types.update_project_response.UpdateProjectResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_textract._operations.textract.aws_json1_1.update_project

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.aws_json1_1.update_project.async_update_project(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_textract._operations.textract.rpcv2_cbor.update_project

                (
                    output,
                    http_response,
                ) = await capo_textract._operations.textract.rpcv2_cbor.update_project.async_update_project(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateProject")
        )
        input_: capo_textract.types.update_project_request.UpdateProjectRequest = {
            "project_arn": project_arn
        }
        if project_description is not None:
            input_["project_description"] = project_description
        if extraction_configuration is not None:
            input_["extraction_configuration"] = extraction_configuration
        if generative_configuration is not None:
            input_["generative_configuration"] = generative_configuration
        if custom_configuration is not None:
            input_["custom_configuration"] = custom_configuration
        if splitter_configuration is not None:
            input_["splitter_configuration"] = splitter_configuration
        if sensitive_data_configuration is not None:
            input_["sensitive_data_configuration"] = sensitive_data_configuration
        if encryption_configuration is not None:
            input_["encryption_configuration"] = encryption_configuration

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
