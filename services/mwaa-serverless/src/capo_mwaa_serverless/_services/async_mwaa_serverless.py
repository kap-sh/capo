"""Generated from Smithy shape ``com.amazonaws.mwaaserverless#AmazonMWAAServerless``."""

import uuid
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_mwaa_serverless._auth._signers
import capo_mwaa_serverless._auth._sigv4
from capo_mwaa_serverless._auth._identity import Credentials
from capo_mwaa_serverless._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_mwaa_serverless._auth._zapros_handler import AuthMiddleware
from capo_mwaa_serverless._pagination import resolve_path as _resolve_path
from capo_mwaa_serverless._resources.amazon_mwaa_serverless.task_instance_resource import (
    AsyncTaskInstanceResource,
)
from capo_mwaa_serverless._resources.amazon_mwaa_serverless.workflow_resource import (
    AsyncWorkflowResource,
)
from capo_mwaa_serverless._resources.amazon_mwaa_serverless.workflow_run_resource import (
    AsyncWorkflowRunResource,
)
from capo_mwaa_serverless._resources.amazon_mwaa_serverless.workflow_version_resource import (
    AsyncWorkflowVersionResource,
)
from capo_mwaa_serverless._services._aws_config import aaws_config
from capo_mwaa_serverless._services._pipeline import (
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
    import capo_mwaa_serverless.types.code
    import capo_mwaa_serverless.types.create_airflow_ui_url_request
    import capo_mwaa_serverless.types.create_airflow_ui_url_response
    import capo_mwaa_serverless.types.create_workflow_request
    import capo_mwaa_serverless.types.create_workflow_response
    import capo_mwaa_serverless.types.definition_s3_location
    import capo_mwaa_serverless.types.delete_workflow_request
    import capo_mwaa_serverless.types.delete_workflow_response
    import capo_mwaa_serverless.types.description_string
    import capo_mwaa_serverless.types.encryption_configuration
    import capo_mwaa_serverless.types.engine_version
    import capo_mwaa_serverless.types.environment
    import capo_mwaa_serverless.types.expires_in_seconds_integer
    import capo_mwaa_serverless.types.generic_string
    import capo_mwaa_serverless.types.get_task_instance_request
    import capo_mwaa_serverless.types.get_task_instance_response
    import capo_mwaa_serverless.types.get_workflow_request
    import capo_mwaa_serverless.types.get_workflow_response
    import capo_mwaa_serverless.types.get_workflow_run_request
    import capo_mwaa_serverless.types.get_workflow_run_response
    import capo_mwaa_serverless.types.id_string
    import capo_mwaa_serverless.types.idempotency_token_string
    import capo_mwaa_serverless.types.list_tags_for_resource_request
    import capo_mwaa_serverless.types.list_tags_for_resource_response
    import capo_mwaa_serverless.types.list_task_instances_request
    import capo_mwaa_serverless.types.list_task_instances_response
    import capo_mwaa_serverless.types.list_workflow_runs_request
    import capo_mwaa_serverless.types.list_workflow_runs_response
    import capo_mwaa_serverless.types.list_workflow_versions_request
    import capo_mwaa_serverless.types.list_workflow_versions_response
    import capo_mwaa_serverless.types.list_workflows_request
    import capo_mwaa_serverless.types.list_workflows_response
    import capo_mwaa_serverless.types.logging_configuration
    import capo_mwaa_serverless.types.name_string
    import capo_mwaa_serverless.types.network_configuration
    import capo_mwaa_serverless.types.object_map
    import capo_mwaa_serverless.types.on_behalf_of_identity
    import capo_mwaa_serverless.types.role_arn
    import capo_mwaa_serverless.types.session_duration_in_seconds_integer
    import capo_mwaa_serverless.types.start_workflow_run_request
    import capo_mwaa_serverless.types.start_workflow_run_response
    import capo_mwaa_serverless.types.stop_workflow_run_request
    import capo_mwaa_serverless.types.stop_workflow_run_response
    import capo_mwaa_serverless.types.tag_keys
    import capo_mwaa_serverless.types.tag_resource_request
    import capo_mwaa_serverless.types.tag_resource_response
    import capo_mwaa_serverless.types.taggable_resource_arn
    import capo_mwaa_serverless.types.tags
    import capo_mwaa_serverless.types.task_instance_summary
    import capo_mwaa_serverless.types.untag_resource_request
    import capo_mwaa_serverless.types.untag_resource_response
    import capo_mwaa_serverless.types.update_workflow_request
    import capo_mwaa_serverless.types.update_workflow_response
    import capo_mwaa_serverless.types.version_id
    import capo_mwaa_serverless.types.workflow_arn
    import capo_mwaa_serverless.types.workflow_run_summary
    import capo_mwaa_serverless.types.workflow_summary
    import capo_mwaa_serverless.types.workflow_version
    import capo_mwaa_serverless.types.workflow_version_summary


class AsyncMWAAServerlessClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    use_fips: bool | None
    endpoint: str | None
    region: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncMWAAServerlessClient:
    """A client for the ``MWAAServerless`` service.

    Args:
        http_handler: HTTP handler for sending requests. If not provided, creates a default handler.
        operation_interceptors: Interceptors that wrap every operation call. If not provided, defaults to an empty list.
        retry_max_attempts: Maximum number of times to retry a failed operation. Defaults to 3.
        retry_mode: ``"standard"`` (the default) or ``"adaptive"``, which also slows the whole client down when the service throttles it.
        use_fips: The value of the ``AWS::UseFIPS`` endpoint parameter.
        endpoint: The value of the ``SDK::Endpoint`` endpoint parameter.
        region: The value of the ``AWS::Region`` endpoint parameter.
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
        use_fips: bool | None = None,
        endpoint: str | None = None,
        region: str | None = None,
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
        self._config = AsyncMWAAServerlessClientConfig(
            {
                "operation_interceptors": operation_interceptors or [],
                "retry_max_attempts": retry_max_attempts,
                "retry_mode": retry_mode,
                "use_fips": use_fips,
                "endpoint": endpoint,
                "region": region,
                "credentials_provider": resolved_credentials_provider,
                "anonymous": anonymous,
            }
        )

        # resources
        self.task_instance_resource = AsyncTaskInstanceResource(self)
        self.workflow_resource = AsyncWorkflowResource(self)
        self.workflow_run_resource = AsyncWorkflowRunResource(self)
        self.workflow_version_resource = AsyncWorkflowVersionResource(self)

    def _operation_options(
        self,
        config_overrides: Optional[AsyncMWAAServerlessClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncMWAAServerlessClientConfig = config_overrides or {}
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
            use_fips=overrides.get("use_fips", self._config.get("use_fips")),
            endpoint=overrides.get("endpoint", self._config.get("endpoint")),
            region=overrides.get("region", self._config.get("region")),
            credentials_provider=overrides.get(
                "credentials_provider", self._config.get("credentials_provider")
            ),
            anonymous=overrides.get("anonymous", self._config.get("anonymous")),
        )
        return interceptors_, options_

    async def create_airflow_ui_url(
        self,
        *,
        config_overrides: Optional[AsyncMWAAServerlessClientConfig] = None,
        expires_in_seconds: Optional[
            "capo_mwaa_serverless.types.expires_in_seconds_integer.ExpiresInSecondsInteger"
        ] = None,
        session_duration_in_seconds: Optional[
            "capo_mwaa_serverless.types.session_duration_in_seconds_integer.SessionDurationInSecondsInteger"
        ] = None,
    ) -> "capo_mwaa_serverless.types.create_airflow_ui_url_response.CreateAirflowUiUrlResponse":
        """<p>Creates a launch URL that opens the Apache Airflow UI for your workflows in Amazon Managed Workflows for Apache Airflow Serverless. The UI shows the workflows in your account in the current AWS Region. To start a UI session, open the URL in a browser before it expires.</p> <p>The UI runs with the permissions of the IAM identity that you use to call this operation. You see only the workflows, workflow runs, and logs that the identity can read, and you can start a workflow run only if the identity has permission to start one.</p> <p>The UI session uses the caller's permissions. The session works only from the network address that opened the URL. It ends at <code>SessionExpiresAt</code> or when you sign out from the UI.</p>

        Args:
            expires_in_seconds (int, optional): <p>Specifies the number of seconds that the launch URL stays valid. This value limits only the time to open the URL, not the length of the UI session. The default is 300.</p>
            session_duration_in_seconds (int, optional): <p>Specifies the number of seconds that the UI session lasts, starting from when you call this operation. The default is 43200 (12 hours).</p>

        Raises:
            capo_mwaa_serverless.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permission to perform this action.</p>
            capo_mwaa_serverless.errors.conflict_exception.ConflictException: <p>You cannot create a resource that already exists, or the resource is in a state that prevents the requested operation.</p>
            capo_mwaa_serverless.errors.internal_server_exception.InternalServerException: <p>An unexpected server-side error occurred during request processing.</p>
            capo_mwaa_serverless.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_mwaa_serverless.errors.throttling_exception.ThrottlingException: <p>The request was denied because too many requests were made in a short period, exceeding the service rate limits. Amazon Managed Workflows for Apache Airflow Serverless implements throttling controls to ensure fair resource allocation across all customers in the multi-tenant environment. This helps maintain service stability and performance. If you encounter throttling, implement exponential backoff and retry logic in your applications, or consider distributing your API calls over a longer time period.</p>
            capo_mwaa_serverless.errors.validation_exception.ValidationException: <p>The specified request parameters are invalid, missing, or inconsistent with Amazon Managed Workflows for Apache Airflow Serverless service requirements. This can occur when workflow definitions contain unsupported operators, when required IAM permissions are missing, when S3 locations are inaccessible, or when network configurations are invalid. The service validates workflow definitions, execution roles, and resource configurations to ensure compatibility with the managed Airflow environment and security requirements.</p>
            capo_mwaa_serverless.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mwaa_serverless.types.create_airflow_ui_url_request.CreateAirflowUiUrlRequest]",
        ) -> AsyncOperationResponse[
            "capo_mwaa_serverless.types.create_airflow_ui_url_response.CreateAirflowUiUrlResponse"
        ]:
            import capo_mwaa_serverless._operations.amazon_mwaa_serverless.create_airflow_ui_url

            (
                output,
                http_response,
            ) = await capo_mwaa_serverless._operations.amazon_mwaa_serverless.create_airflow_ui_url.async_create_airflow_ui_url(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_mwaa_serverless.types.create_airflow_ui_url_response.CreateAirflowUiUrlResponse",
        ) -> dict[str, Any]:
            import capo_mwaa_serverless.types.create_airflow_ui_url_response

            return capo_mwaa_serverless.types.create_airflow_ui_url_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateAirflowUiUrl", redact_output=_redact_output),
        )
        input_: capo_mwaa_serverless.types.create_airflow_ui_url_request.CreateAirflowUiUrlRequest = {}
        if expires_in_seconds is not None:
            input_["expires_in_seconds"] = expires_in_seconds
        if session_duration_in_seconds is not None:
            input_["session_duration_in_seconds"] = session_duration_in_seconds

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_tags_for_resource(
        self,
        *,
        resource_arn: "capo_mwaa_serverless.types.taggable_resource_arn.TaggableResourceArn",
        config_overrides: Optional[AsyncMWAAServerlessClientConfig] = None,
    ) -> "capo_mwaa_serverless.types.list_tags_for_resource_response.ListTagsForResourceResponse":
        """<p>Lists all tags that are associated with a specified Amazon Managed Workflows for Apache Airflow Serverless resource.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource for which to list tags.</p>

        Raises:
            capo_mwaa_serverless.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permission to perform this action.</p>
            capo_mwaa_serverless.errors.internal_server_exception.InternalServerException: <p>An unexpected server-side error occurred during request processing.</p>
            capo_mwaa_serverless.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_mwaa_serverless.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. You can only access or modify a resource that already exists.</p>
            capo_mwaa_serverless.errors.throttling_exception.ThrottlingException: <p>The request was denied because too many requests were made in a short period, exceeding the service rate limits. Amazon Managed Workflows for Apache Airflow Serverless implements throttling controls to ensure fair resource allocation across all customers in the multi-tenant environment. This helps maintain service stability and performance. If you encounter throttling, implement exponential backoff and retry logic in your applications, or consider distributing your API calls over a longer time period.</p>
            capo_mwaa_serverless.errors.validation_exception.ValidationException: <p>The specified request parameters are invalid, missing, or inconsistent with Amazon Managed Workflows for Apache Airflow Serverless service requirements. This can occur when workflow definitions contain unsupported operators, when required IAM permissions are missing, when S3 locations are inaccessible, or when network configurations are invalid. The service validates workflow definitions, execution roles, and resource configurations to ensure compatibility with the managed Airflow environment and security requirements.</p>
            capo_mwaa_serverless.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mwaa_serverless.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_mwaa_serverless.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            import capo_mwaa_serverless._operations.amazon_mwaa_serverless.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_mwaa_serverless._operations.amazon_mwaa_serverless.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_mwaa_serverless.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
            "resource_arn": resource_arn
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
        resource_arn: "capo_mwaa_serverless.types.taggable_resource_arn.TaggableResourceArn",
        tags: "capo_mwaa_serverless.types.tags.Tags",
        config_overrides: Optional[AsyncMWAAServerlessClientConfig] = None,
    ) -> "capo_mwaa_serverless.types.tag_resource_response.TagResourceResponse":
        """<p>Adds tags to an Amazon Managed Workflows for Apache Airflow Serverless resource. Tags are key-value pairs that help you organize and categorize your resources.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource to which to add tags.</p>
            tags (dict[str, str]): <p>A map of tags to add to the resource. Each tag consists of a key-value pair.</p>

        Raises:
            capo_mwaa_serverless.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permission to perform this action.</p>
            capo_mwaa_serverless.errors.internal_server_exception.InternalServerException: <p>An unexpected server-side error occurred during request processing.</p>
            capo_mwaa_serverless.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_mwaa_serverless.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. You can only access or modify a resource that already exists.</p>
            capo_mwaa_serverless.errors.throttling_exception.ThrottlingException: <p>The request was denied because too many requests were made in a short period, exceeding the service rate limits. Amazon Managed Workflows for Apache Airflow Serverless implements throttling controls to ensure fair resource allocation across all customers in the multi-tenant environment. This helps maintain service stability and performance. If you encounter throttling, implement exponential backoff and retry logic in your applications, or consider distributing your API calls over a longer time period.</p>
            capo_mwaa_serverless.errors.validation_exception.ValidationException: <p>The specified request parameters are invalid, missing, or inconsistent with Amazon Managed Workflows for Apache Airflow Serverless service requirements. This can occur when workflow definitions contain unsupported operators, when required IAM permissions are missing, when S3 locations are inaccessible, or when network configurations are invalid. The service validates workflow definitions, execution roles, and resource configurations to ensure compatibility with the managed Airflow environment and security requirements.</p>
            capo_mwaa_serverless.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mwaa_serverless.types.tag_resource_request.TagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_mwaa_serverless.types.tag_resource_response.TagResourceResponse"
        ]:
            import capo_mwaa_serverless._operations.amazon_mwaa_serverless.tag_resource

            (
                output,
                http_response,
            ) = await capo_mwaa_serverless._operations.amazon_mwaa_serverless.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_mwaa_serverless.types.tag_resource_request.TagResourceRequest = {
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
        resource_arn: "capo_mwaa_serverless.types.taggable_resource_arn.TaggableResourceArn",
        tag_keys: "capo_mwaa_serverless.types.tag_keys.TagKeys",
        config_overrides: Optional[AsyncMWAAServerlessClientConfig] = None,
    ) -> "capo_mwaa_serverless.types.untag_resource_response.UntagResourceResponse":
        """<p>Removes tags from an Amazon Managed Workflows for Apache Airflow Serverless resource. This operation removes the specified tags from the resource.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource from which to remove tags.</p>
            tag_keys (list[str]): <p>A list of tag keys to remove from the resource. Only the keys are required; the values are ignored.</p>

        Raises:
            capo_mwaa_serverless.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permission to perform this action.</p>
            capo_mwaa_serverless.errors.internal_server_exception.InternalServerException: <p>An unexpected server-side error occurred during request processing.</p>
            capo_mwaa_serverless.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_mwaa_serverless.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. You can only access or modify a resource that already exists.</p>
            capo_mwaa_serverless.errors.throttling_exception.ThrottlingException: <p>The request was denied because too many requests were made in a short period, exceeding the service rate limits. Amazon Managed Workflows for Apache Airflow Serverless implements throttling controls to ensure fair resource allocation across all customers in the multi-tenant environment. This helps maintain service stability and performance. If you encounter throttling, implement exponential backoff and retry logic in your applications, or consider distributing your API calls over a longer time period.</p>
            capo_mwaa_serverless.errors.validation_exception.ValidationException: <p>The specified request parameters are invalid, missing, or inconsistent with Amazon Managed Workflows for Apache Airflow Serverless service requirements. This can occur when workflow definitions contain unsupported operators, when required IAM permissions are missing, when S3 locations are inaccessible, or when network configurations are invalid. The service validates workflow definitions, execution roles, and resource configurations to ensure compatibility with the managed Airflow environment and security requirements.</p>
            capo_mwaa_serverless.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mwaa_serverless.types.untag_resource_request.UntagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_mwaa_serverless.types.untag_resource_response.UntagResourceResponse"
        ]:
            import capo_mwaa_serverless._operations.amazon_mwaa_serverless.untag_resource

            (
                output,
                http_response,
            ) = await capo_mwaa_serverless._operations.amazon_mwaa_serverless.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_mwaa_serverless.types.untag_resource_request.UntagResourceRequest = {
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

    async def get_task_instance(
        self,
        *,
        workflow_arn: "capo_mwaa_serverless.types.workflow_arn.WorkflowArn",
        task_instance_id: "capo_mwaa_serverless.types.id_string.IdString",
        run_id: "capo_mwaa_serverless.types.id_string.IdString",
        config_overrides: Optional[AsyncMWAAServerlessClientConfig] = None,
    ) -> (
        "capo_mwaa_serverless.types.get_task_instance_response.GetTaskInstanceResponse"
    ):
        """<p>Retrieves detailed information about a specific task instance within a workflow run. Task instances represent individual tasks that are executed as part of a workflow in the Amazon Managed Workflows for Apache Airflow Serverless environment. Each task instance runs in an isolated ECS container with dedicated resources and security boundaries. The service tracks task execution state, retry attempts, and provides detailed timing and error information for troubleshooting and monitoring purposes.</p>

        Args:
            workflow_arn (str): <p>The Amazon Resource Name (ARN) of the workflow that contains the task instance.</p>
            task_instance_id (str): <p>The unique identifier of the task instance to retrieve.</p>
            run_id (str): <p>The unique identifier of the workflow run that contains the task instance.</p>

        Raises:
            capo_mwaa_serverless.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permission to perform this action.</p>
            capo_mwaa_serverless.errors.internal_server_exception.InternalServerException: <p>An unexpected server-side error occurred during request processing.</p>
            capo_mwaa_serverless.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_mwaa_serverless.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. You can only access or modify a resource that already exists.</p>
            capo_mwaa_serverless.errors.throttling_exception.ThrottlingException: <p>The request was denied because too many requests were made in a short period, exceeding the service rate limits. Amazon Managed Workflows for Apache Airflow Serverless implements throttling controls to ensure fair resource allocation across all customers in the multi-tenant environment. This helps maintain service stability and performance. If you encounter throttling, implement exponential backoff and retry logic in your applications, or consider distributing your API calls over a longer time period.</p>
            capo_mwaa_serverless.errors.validation_exception.ValidationException: <p>The specified request parameters are invalid, missing, or inconsistent with Amazon Managed Workflows for Apache Airflow Serverless service requirements. This can occur when workflow definitions contain unsupported operators, when required IAM permissions are missing, when S3 locations are inaccessible, or when network configurations are invalid. The service validates workflow definitions, execution roles, and resource configurations to ensure compatibility with the managed Airflow environment and security requirements.</p>
            capo_mwaa_serverless.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mwaa_serverless.types.get_task_instance_request.GetTaskInstanceRequest]",
        ) -> AsyncOperationResponse[
            "capo_mwaa_serverless.types.get_task_instance_response.GetTaskInstanceResponse"
        ]:
            import capo_mwaa_serverless._operations.amazon_mwaa_serverless.get_task_instance

            (
                output,
                http_response,
            ) = await capo_mwaa_serverless._operations.amazon_mwaa_serverless.get_task_instance.async_get_task_instance(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTaskInstance")
        )
        input_: capo_mwaa_serverless.types.get_task_instance_request.GetTaskInstanceRequest = {
            "workflow_arn": workflow_arn,
            "task_instance_id": task_instance_id,
            "run_id": run_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_task_instances(
        self,
        *,
        workflow_arn: "capo_mwaa_serverless.types.workflow_arn.WorkflowArn",
        run_id: "capo_mwaa_serverless.types.id_string.IdString",
        config_overrides: Optional[AsyncMWAAServerlessClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[str] = None,
    ) -> "capo_mwaa_serverless.types.list_task_instances_response.ListTaskInstancesResponse":
        """<p>Lists all task instances for a specific workflow run, with optional pagination support.</p>

        Args:
            workflow_arn (str): <p>The Amazon Resource Name (ARN) of the workflow that contains the run.</p>
            run_id (str): <p>The unique identifier of the workflow run for which you want a list of task instances.</p>
            max_results (int, optional): <p>The maximum number of task instances to return in a single response.</p>
            next_token (str, optional): <p>The pagination token you need to use to retrieve the next set of results. This value is returned from a previous call to <code>ListTaskInstances</code>.</p>

        Raises:
            capo_mwaa_serverless.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permission to perform this action.</p>
            capo_mwaa_serverless.errors.internal_server_exception.InternalServerException: <p>An unexpected server-side error occurred during request processing.</p>
            capo_mwaa_serverless.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_mwaa_serverless.errors.throttling_exception.ThrottlingException: <p>The request was denied because too many requests were made in a short period, exceeding the service rate limits. Amazon Managed Workflows for Apache Airflow Serverless implements throttling controls to ensure fair resource allocation across all customers in the multi-tenant environment. This helps maintain service stability and performance. If you encounter throttling, implement exponential backoff and retry logic in your applications, or consider distributing your API calls over a longer time period.</p>
            capo_mwaa_serverless.errors.validation_exception.ValidationException: <p>The specified request parameters are invalid, missing, or inconsistent with Amazon Managed Workflows for Apache Airflow Serverless service requirements. This can occur when workflow definitions contain unsupported operators, when required IAM permissions are missing, when S3 locations are inaccessible, or when network configurations are invalid. The service validates workflow definitions, execution roles, and resource configurations to ensure compatibility with the managed Airflow environment and security requirements.</p>
            capo_mwaa_serverless.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mwaa_serverless.types.list_task_instances_request.ListTaskInstancesRequest]",
        ) -> AsyncOperationResponse[
            "capo_mwaa_serverless.types.list_task_instances_response.ListTaskInstancesResponse"
        ]:
            import capo_mwaa_serverless._operations.amazon_mwaa_serverless.list_task_instances

            (
                output,
                http_response,
            ) = await capo_mwaa_serverless._operations.amazon_mwaa_serverless.list_task_instances.async_list_task_instances(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTaskInstances")
        )
        input_: capo_mwaa_serverless.types.list_task_instances_request.ListTaskInstancesRequest = {
            "workflow_arn": workflow_arn,
            "run_id": run_id,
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

    async def iter_list_task_instances(
        self,
        *,
        workflow_arn: "capo_mwaa_serverless.types.workflow_arn.WorkflowArn",
        run_id: "capo_mwaa_serverless.types.id_string.IdString",
        config_overrides: Optional[AsyncMWAAServerlessClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[str] = None,
    ) -> "AsyncIterator[capo_mwaa_serverless.types.task_instance_summary.TaskInstanceSummary]":
        _token = next_token
        while True:
            _response = await self.list_task_instances(
                config_overrides=config_overrides,
                workflow_arn=workflow_arn,
                run_id=run_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("task_instances",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def create_workflow(
        self,
        *,
        name: "capo_mwaa_serverless.types.name_string.NameString",
        definition_s3_location: "capo_mwaa_serverless.types.definition_s3_location.DefinitionS3Location",
        role_arn: "capo_mwaa_serverless.types.role_arn.RoleARN",
        config_overrides: Optional[AsyncMWAAServerlessClientConfig] = None,
        client_token: Optional[
            "capo_mwaa_serverless.types.idempotency_token_string.IdempotencyTokenString"
        ] = None,
        code: Optional["capo_mwaa_serverless.types.code.Code"] = None,
        description: Optional[
            "capo_mwaa_serverless.types.description_string.DescriptionString"
        ] = None,
        encryption_configuration: Optional[
            "capo_mwaa_serverless.types.encryption_configuration.EncryptionConfiguration"
        ] = None,
        logging_configuration: Optional[
            "capo_mwaa_serverless.types.logging_configuration.LoggingConfiguration"
        ] = None,
        engine_version: Optional[
            "capo_mwaa_serverless.types.engine_version.EngineVersion"
        ] = None,
        network_configuration: Optional[
            "capo_mwaa_serverless.types.network_configuration.NetworkConfiguration"
        ] = None,
        environment: Optional[
            "capo_mwaa_serverless.types.environment.Environment"
        ] = None,
        tags: Optional["capo_mwaa_serverless.types.tags.Tags"] = None,
        trigger_mode: Optional[
            "capo_mwaa_serverless.types.generic_string.GenericString"
        ] = None,
        on_behalf_of: Optional[
            "capo_mwaa_serverless.types.on_behalf_of_identity.OnBehalfOfIdentity"
        ] = None,
    ) -> "capo_mwaa_serverless.types.create_workflow_response.CreateWorkflowResponse":
        """<p>Creates a new workflow in Amazon Managed Workflows for Apache Airflow Serverless. This operation initializes a workflow with the specified configuration including the workflow definition, execution role, and optional settings for encryption, logging, and networking. You must provide the workflow definition as a YAML file stored in Amazon S3 that defines the DAG structure using supported Amazon Web Services operators. Amazon Managed Workflows for Apache Airflow Serverless automatically creates the first version of the workflow and sets up the necessary execution environment with multi-tenant isolation and security controls.</p>

        Args:
            name (str): <p>The name of the workflow. You must use unique workflow names within your Amazon Web Services account. The service generates a unique identifier that is appended to ensure temporal uniqueness across the account lifecycle.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. This token prevents duplicate workflow creation requests.</p>
            definition_s3_location (capo_mwaa_serverless.types.definition_s3_location.DefinitionS3Location): <p>The Amazon S3 location where the workflow definition file is stored. This must point to a valid YAML file that defines the workflow structure using supported Amazon Web Services operators and tasks. Amazon Managed Workflows for Apache Airflow Serverless takes a snapshot of the definition at creation time, so subsequent changes to the Amazon S3 object will not affect the workflow unless you create a new version. In your YAML definition, include task dependencies, scheduling information, and operator configurations that are compatible with the Amazon Managed Workflows for Apache Airflow Serverless execution environment.</p>
            code (capo_mwaa_serverless.types.code.Code, optional): <p>The location of code artifacts in Amazon S3 for the workflow. The service copies the code from this location at the time of the request.</p>
            role_arn (str): <p>The Amazon Resource Name (ARN) of the IAM role that Amazon Managed Workflows for Apache Airflow Serverless assumes when executing the workflow. This role must have the necessary permissions to access the required Amazon Web Services services and resources that your workflow tasks will interact with. The role is used for task execution in the isolated, multi-tenant environment and should follow the principle of least privilege. Amazon Managed Workflows for Apache Airflow Serverless validates role access during workflow creation but runtime permission checks are performed by the target services.</p>
            description (str, optional): <p>An optional description of the workflow that you can use to provide additional context about the workflow's purpose and functionality.</p>
            encryption_configuration (capo_mwaa_serverless.types.encryption_configuration.EncryptionConfiguration, optional): <p>The configuration for encrypting workflow data at rest and in transit. Specifies the encryption type and optional KMS key for customer-managed encryption.</p>
            logging_configuration (capo_mwaa_serverless.types.logging_configuration.LoggingConfiguration, optional): <p>The configuration for workflow logging. Specifies the CloudWatch log group where workflow execution logs are stored. Amazon Managed Workflows for Apache Airflow Serverless automatically exports worker logs and task-level information to the specified log group in your account using remote logging functionality. This provides comprehensive observability for debugging and monitoring workflow execution across the distributed, serverless environment.</p>
            engine_version (capo_mwaa_serverless.types.engine_version.EngineVersion, optional): <p>The version of the Amazon Managed Workflows for Apache Airflow Serverless engine that you want to use for this workflow. This determines the feature set, supported operators, and execution environment capabilities available to your workflow. Amazon Managed Workflows for Apache Airflow Serverless maintains backward compatibility across versions while introducing new features and improvements. Currently supports version 1 with plans for additional versions as the service evolves.</p>
            network_configuration (capo_mwaa_serverless.types.network_configuration.NetworkConfiguration, optional): <p>Network configuration for the workflow execution environment, including VPC security groups and subnets for secure network access. When specified, Amazon Managed Workflows for Apache Airflow Serverless deploys ECS worker tasks in your customer VPC to provide secure connectivity to your resources. If not specified, tasks run in the service's default worker VPC with network isolation from other customers. This configuration enables secure access to VPC-only resources like RDS databases or private endpoints.</p>
            environment (capo_mwaa_serverless.types.environment.Environment, optional): <p>The environment variables to set for tasks in the workflow. If you don't specify this parameter, the workflow has no environment variables.</p>
            tags (dict[str, str], optional): <p>A map of tags to assign to the workflow resource. Tags are key-value pairs that are used for resource organization and cost allocation.</p>
            trigger_mode (str, optional): <p>The trigger mode for the workflow execution.</p>
            on_behalf_of (capo_mwaa_serverless.types.on_behalf_of_identity.OnBehalfOfIdentity, optional): <p>Specifies whether scheduled runs of the workflow carry your identity context in addition to the execution role. Identity context is information about your user identity that Amazon Web Services propagates with your credentials, for example when you sign in through IAM Identity Center. Specify one of the following values:</p> <ul> <li> <p> <code>EXECUTION_ROLE</code> – If you specify this value, scheduled runs use only the execution role that you specify in <code>RoleArn</code>. This is the default value.</p> </li> <li> <p> <code>ORIGIN_IDENTITY</code> – If you specify this value, scheduled runs use the execution role that you specify in <code>RoleArn</code>, with your identity context attached. To use this value, the workflow definition must include a schedule. The credentials that you sign the request with must also include identity context.</p> </li> </ul> <p>If you don't specify this parameter, scheduled runs use <code>EXECUTION_ROLE</code>.</p>

        Raises:
            capo_mwaa_serverless.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permission to perform this action.</p>
            capo_mwaa_serverless.errors.conflict_exception.ConflictException: <p>You cannot create a resource that already exists, or the resource is in a state that prevents the requested operation.</p>
            capo_mwaa_serverless.errors.internal_server_exception.InternalServerException: <p>An unexpected server-side error occurred during request processing.</p>
            capo_mwaa_serverless.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_mwaa_serverless.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request exceeds the service quota for Amazon Managed Workflows for Apache Airflow Serverless resources. This can occur when you attempt to create more workflows than allowed, exceed concurrent workflow run limits, or surpass task execution limits. Amazon Managed Workflows for Apache Airflow Serverless implements admission control using DynamoDB-based counters to manage resource utilization across the multi-tenant environment. Contact Amazon Web Services Support to request quota increases if you need higher limits for your use case.</p>
            capo_mwaa_serverless.errors.throttling_exception.ThrottlingException: <p>The request was denied because too many requests were made in a short period, exceeding the service rate limits. Amazon Managed Workflows for Apache Airflow Serverless implements throttling controls to ensure fair resource allocation across all customers in the multi-tenant environment. This helps maintain service stability and performance. If you encounter throttling, implement exponential backoff and retry logic in your applications, or consider distributing your API calls over a longer time period.</p>
            capo_mwaa_serverless.errors.validation_exception.ValidationException: <p>The specified request parameters are invalid, missing, or inconsistent with Amazon Managed Workflows for Apache Airflow Serverless service requirements. This can occur when workflow definitions contain unsupported operators, when required IAM permissions are missing, when S3 locations are inaccessible, or when network configurations are invalid. The service validates workflow definitions, execution roles, and resource configurations to ensure compatibility with the managed Airflow environment and security requirements.</p>
            capo_mwaa_serverless.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mwaa_serverless.types.create_workflow_request.CreateWorkflowRequest]",
        ) -> AsyncOperationResponse[
            "capo_mwaa_serverless.types.create_workflow_response.CreateWorkflowResponse"
        ]:
            import capo_mwaa_serverless._operations.amazon_mwaa_serverless.create_workflow

            (
                output,
                http_response,
            ) = await capo_mwaa_serverless._operations.amazon_mwaa_serverless.create_workflow.async_create_workflow(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_mwaa_serverless.types.create_workflow_request.CreateWorkflowRequest",
        ) -> dict[str, Any]:
            import capo_mwaa_serverless.types.create_workflow_request

            return capo_mwaa_serverless.types.create_workflow_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateWorkflow", redact_input=_redact_input),
        )
        input_: capo_mwaa_serverless.types.create_workflow_request.CreateWorkflowRequest = {
            "name": name,
            "definition_s3_location": definition_s3_location,
            "role_arn": role_arn,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if code is not None:
            input_["code"] = code
        if description is not None:
            input_["description"] = description
        if encryption_configuration is not None:
            input_["encryption_configuration"] = encryption_configuration
        if logging_configuration is not None:
            input_["logging_configuration"] = logging_configuration
        if engine_version is not None:
            input_["engine_version"] = engine_version
        if network_configuration is not None:
            input_["network_configuration"] = network_configuration
        if environment is not None:
            input_["environment"] = environment
        if tags is not None:
            input_["tags"] = tags
        if trigger_mode is not None:
            input_["trigger_mode"] = trigger_mode
        if on_behalf_of is not None:
            input_["on_behalf_of"] = on_behalf_of

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_workflow(
        self,
        *,
        workflow_arn: "capo_mwaa_serverless.types.workflow_arn.WorkflowArn",
        config_overrides: Optional[AsyncMWAAServerlessClientConfig] = None,
        workflow_version: Optional[
            "capo_mwaa_serverless.types.workflow_version.WorkflowVersion"
        ] = None,
    ) -> "capo_mwaa_serverless.types.get_workflow_response.GetWorkflowResponse":
        """<p>Retrieves detailed information about a workflow, including its configuration, status, and metadata.</p>

        Args:
            workflow_arn (str): <p>The Amazon Resource Name (ARN) of the workflow you want to retrieve.</p>
            workflow_version (str, optional): <p>Optional. The specific version of the workflow to retrieve. If not specified, the latest version is returned.</p>

        Raises:
            capo_mwaa_serverless.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permission to perform this action.</p>
            capo_mwaa_serverless.errors.internal_server_exception.InternalServerException: <p>An unexpected server-side error occurred during request processing.</p>
            capo_mwaa_serverless.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_mwaa_serverless.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. You can only access or modify a resource that already exists.</p>
            capo_mwaa_serverless.errors.throttling_exception.ThrottlingException: <p>The request was denied because too many requests were made in a short period, exceeding the service rate limits. Amazon Managed Workflows for Apache Airflow Serverless implements throttling controls to ensure fair resource allocation across all customers in the multi-tenant environment. This helps maintain service stability and performance. If you encounter throttling, implement exponential backoff and retry logic in your applications, or consider distributing your API calls over a longer time period.</p>
            capo_mwaa_serverless.errors.validation_exception.ValidationException: <p>The specified request parameters are invalid, missing, or inconsistent with Amazon Managed Workflows for Apache Airflow Serverless service requirements. This can occur when workflow definitions contain unsupported operators, when required IAM permissions are missing, when S3 locations are inaccessible, or when network configurations are invalid. The service validates workflow definitions, execution roles, and resource configurations to ensure compatibility with the managed Airflow environment and security requirements.</p>
            capo_mwaa_serverless.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mwaa_serverless.types.get_workflow_request.GetWorkflowRequest]",
        ) -> AsyncOperationResponse[
            "capo_mwaa_serverless.types.get_workflow_response.GetWorkflowResponse"
        ]:
            import capo_mwaa_serverless._operations.amazon_mwaa_serverless.get_workflow

            (
                output,
                http_response,
            ) = await capo_mwaa_serverless._operations.amazon_mwaa_serverless.get_workflow.async_get_workflow(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_mwaa_serverless.types.get_workflow_response.GetWorkflowResponse",
        ) -> dict[str, Any]:
            import capo_mwaa_serverless.types.get_workflow_response

            return capo_mwaa_serverless.types.get_workflow_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetWorkflow", redact_output=_redact_output),
        )
        input_: capo_mwaa_serverless.types.get_workflow_request.GetWorkflowRequest = {
            "workflow_arn": workflow_arn
        }
        if workflow_version is not None:
            input_["workflow_version"] = workflow_version

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_workflow(
        self,
        *,
        workflow_arn: "capo_mwaa_serverless.types.workflow_arn.WorkflowArn",
        definition_s3_location: "capo_mwaa_serverless.types.definition_s3_location.DefinitionS3Location",
        role_arn: "capo_mwaa_serverless.types.role_arn.RoleARN",
        config_overrides: Optional[AsyncMWAAServerlessClientConfig] = None,
        code: Optional["capo_mwaa_serverless.types.code.Code"] = None,
        description: Optional[
            "capo_mwaa_serverless.types.description_string.DescriptionString"
        ] = None,
        logging_configuration: Optional[
            "capo_mwaa_serverless.types.logging_configuration.LoggingConfiguration"
        ] = None,
        engine_version: Optional[
            "capo_mwaa_serverless.types.engine_version.EngineVersion"
        ] = None,
        network_configuration: Optional[
            "capo_mwaa_serverless.types.network_configuration.NetworkConfiguration"
        ] = None,
        environment: Optional[
            "capo_mwaa_serverless.types.environment.Environment"
        ] = None,
        trigger_mode: Optional[
            "capo_mwaa_serverless.types.generic_string.GenericString"
        ] = None,
        on_behalf_of: Optional[
            "capo_mwaa_serverless.types.on_behalf_of_identity.OnBehalfOfIdentity"
        ] = None,
    ) -> "capo_mwaa_serverless.types.update_workflow_response.UpdateWorkflowResponse":
        """<p>Updates an existing workflow with new configuration settings. This operation allows you to modify the workflow definition, role, and other settings. When you update a workflow, Amazon Managed Workflows for Apache Airflow Serverless automatically creates a new version with the updated configuration and disables scheduling on all previous versions to ensure only one version is actively scheduled at a time. The update operation maintains workflow history while providing a clean transition to the new configuration.</p>

        Args:
            workflow_arn (str): <p>The Amazon Resource Name (ARN) of the workflow you want to update.</p>
            definition_s3_location (capo_mwaa_serverless.types.definition_s3_location.DefinitionS3Location): <p>The Amazon S3 location where the updated workflow definition file is stored.</p>
            code (capo_mwaa_serverless.types.code.Code, optional): <p>The location of code artifacts in Amazon S3 for the updated workflow. The service copies the code from this location at the time of the request.</p>
            role_arn (str): <p>The Amazon Resource Name (ARN) of the IAM role that Amazon Managed Workflows for Apache Airflow Serverless assumes when it executes the updated workflow.</p>
            description (str, optional): <p>An updated description for the workflow.</p>
            logging_configuration (capo_mwaa_serverless.types.logging_configuration.LoggingConfiguration, optional): <p>Updated logging configuration for the workflow.</p>
            engine_version (capo_mwaa_serverless.types.engine_version.EngineVersion, optional): <p>The version of the Amazon Managed Workflows for Apache Airflow Serverless engine that you want to use for the updated workflow.</p>
            network_configuration (capo_mwaa_serverless.types.network_configuration.NetworkConfiguration, optional): <p>Updated network configuration for the workflow execution environment.</p>
            environment (capo_mwaa_serverless.types.environment.Environment, optional): <p>The environment variables to set for tasks in the workflow.</p> <important> <p>The variables that you specify replace all existing environment variables for the workflow. If you don't specify this parameter, the workflow has no environment variables. To keep existing environment variables, include them in the request.</p> </important>
            trigger_mode (str, optional): <p>The trigger mode for the workflow execution.</p>
            on_behalf_of (capo_mwaa_serverless.types.on_behalf_of_identity.OnBehalfOfIdentity, optional): <p>Specifies whether scheduled runs of the new workflow version carry your identity context in addition to the execution role. Identity context is information about your user identity that Amazon Web Services propagates with your credentials, for example when you sign in through IAM Identity Center. Specify one of the following values:</p> <ul> <li> <p> <code>EXECUTION_ROLE</code> – If you specify this value, scheduled runs use only the execution role that you specify in <code>RoleArn</code>.</p> </li> <li> <p> <code>ORIGIN_IDENTITY</code> – If you specify this value, scheduled runs use the execution role that you specify in <code>RoleArn</code>, with your identity context attached. To use this value, the workflow definition must include a schedule. The credentials that you sign the request with must also include identity context.</p> </li> </ul> <important> <p>If you don't specify this parameter, the new workflow version uses <code>EXECUTION_ROLE</code>, and its scheduled runs no longer carry your identity context. To keep your identity context attached to scheduled runs, specify <code>ORIGIN_IDENTITY</code> again. Scheduled runs of the new version then carry the identity context from your update request.</p> </important>

        Raises:
            capo_mwaa_serverless.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permission to perform this action.</p>
            capo_mwaa_serverless.errors.conflict_exception.ConflictException: <p>You cannot create a resource that already exists, or the resource is in a state that prevents the requested operation.</p>
            capo_mwaa_serverless.errors.internal_server_exception.InternalServerException: <p>An unexpected server-side error occurred during request processing.</p>
            capo_mwaa_serverless.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_mwaa_serverless.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. You can only access or modify a resource that already exists.</p>
            capo_mwaa_serverless.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request exceeds the service quota for Amazon Managed Workflows for Apache Airflow Serverless resources. This can occur when you attempt to create more workflows than allowed, exceed concurrent workflow run limits, or surpass task execution limits. Amazon Managed Workflows for Apache Airflow Serverless implements admission control using DynamoDB-based counters to manage resource utilization across the multi-tenant environment. Contact Amazon Web Services Support to request quota increases if you need higher limits for your use case.</p>
            capo_mwaa_serverless.errors.throttling_exception.ThrottlingException: <p>The request was denied because too many requests were made in a short period, exceeding the service rate limits. Amazon Managed Workflows for Apache Airflow Serverless implements throttling controls to ensure fair resource allocation across all customers in the multi-tenant environment. This helps maintain service stability and performance. If you encounter throttling, implement exponential backoff and retry logic in your applications, or consider distributing your API calls over a longer time period.</p>
            capo_mwaa_serverless.errors.validation_exception.ValidationException: <p>The specified request parameters are invalid, missing, or inconsistent with Amazon Managed Workflows for Apache Airflow Serverless service requirements. This can occur when workflow definitions contain unsupported operators, when required IAM permissions are missing, when S3 locations are inaccessible, or when network configurations are invalid. The service validates workflow definitions, execution roles, and resource configurations to ensure compatibility with the managed Airflow environment and security requirements.</p>
            capo_mwaa_serverless.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mwaa_serverless.types.update_workflow_request.UpdateWorkflowRequest]",
        ) -> AsyncOperationResponse[
            "capo_mwaa_serverless.types.update_workflow_response.UpdateWorkflowResponse"
        ]:
            import capo_mwaa_serverless._operations.amazon_mwaa_serverless.update_workflow

            (
                output,
                http_response,
            ) = await capo_mwaa_serverless._operations.amazon_mwaa_serverless.update_workflow.async_update_workflow(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_mwaa_serverless.types.update_workflow_request.UpdateWorkflowRequest",
        ) -> dict[str, Any]:
            import capo_mwaa_serverless.types.update_workflow_request

            return capo_mwaa_serverless.types.update_workflow_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("UpdateWorkflow", redact_input=_redact_input),
        )
        input_: capo_mwaa_serverless.types.update_workflow_request.UpdateWorkflowRequest = {
            "workflow_arn": workflow_arn,
            "definition_s3_location": definition_s3_location,
            "role_arn": role_arn,
        }
        if code is not None:
            input_["code"] = code
        if description is not None:
            input_["description"] = description
        if logging_configuration is not None:
            input_["logging_configuration"] = logging_configuration
        if engine_version is not None:
            input_["engine_version"] = engine_version
        if network_configuration is not None:
            input_["network_configuration"] = network_configuration
        if environment is not None:
            input_["environment"] = environment
        if trigger_mode is not None:
            input_["trigger_mode"] = trigger_mode
        if on_behalf_of is not None:
            input_["on_behalf_of"] = on_behalf_of

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_workflow(
        self,
        *,
        workflow_arn: "capo_mwaa_serverless.types.workflow_arn.WorkflowArn",
        config_overrides: Optional[AsyncMWAAServerlessClientConfig] = None,
        workflow_version: Optional[
            "capo_mwaa_serverless.types.workflow_version.WorkflowVersion"
        ] = None,
    ) -> "capo_mwaa_serverless.types.delete_workflow_response.DeleteWorkflowResponse":
        """<p>Deletes a workflow. By default, this operation deletes the workflow and all of its versions. To delete only a specific version, provide the <code>WorkflowVersion</code> parameter. This operation is permanent and can't be undone.</p>

        Args:
            workflow_arn (str): <p>The Amazon Resource Name (ARN) of the workflow you want to delete.</p>
            workflow_version (str, optional): <p>Optional. The specific version of the workflow to delete. If not specified, all versions of the workflow are deleted.</p>

        Raises:
            capo_mwaa_serverless.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permission to perform this action.</p>
            capo_mwaa_serverless.errors.internal_server_exception.InternalServerException: <p>An unexpected server-side error occurred during request processing.</p>
            capo_mwaa_serverless.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_mwaa_serverless.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. You can only access or modify a resource that already exists.</p>
            capo_mwaa_serverless.errors.throttling_exception.ThrottlingException: <p>The request was denied because too many requests were made in a short period, exceeding the service rate limits. Amazon Managed Workflows for Apache Airflow Serverless implements throttling controls to ensure fair resource allocation across all customers in the multi-tenant environment. This helps maintain service stability and performance. If you encounter throttling, implement exponential backoff and retry logic in your applications, or consider distributing your API calls over a longer time period.</p>
            capo_mwaa_serverless.errors.validation_exception.ValidationException: <p>The specified request parameters are invalid, missing, or inconsistent with Amazon Managed Workflows for Apache Airflow Serverless service requirements. This can occur when workflow definitions contain unsupported operators, when required IAM permissions are missing, when S3 locations are inaccessible, or when network configurations are invalid. The service validates workflow definitions, execution roles, and resource configurations to ensure compatibility with the managed Airflow environment and security requirements.</p>
            capo_mwaa_serverless.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mwaa_serverless.types.delete_workflow_request.DeleteWorkflowRequest]",
        ) -> AsyncOperationResponse[
            "capo_mwaa_serverless.types.delete_workflow_response.DeleteWorkflowResponse"
        ]:
            import capo_mwaa_serverless._operations.amazon_mwaa_serverless.delete_workflow

            (
                output,
                http_response,
            ) = await capo_mwaa_serverless._operations.amazon_mwaa_serverless.delete_workflow.async_delete_workflow(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteWorkflow")
        )
        input_: capo_mwaa_serverless.types.delete_workflow_request.DeleteWorkflowRequest = {
            "workflow_arn": workflow_arn
        }
        if workflow_version is not None:
            input_["workflow_version"] = workflow_version

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_workflows(
        self,
        *,
        config_overrides: Optional[AsyncMWAAServerlessClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[str] = None,
    ) -> "capo_mwaa_serverless.types.list_workflows_response.ListWorkflowsResponse":
        """<p>Lists all workflows in your account, with optional pagination support. This operation returns summary information for workflows, showing only the most recently created version of each workflow. Amazon Managed Workflows for Apache Airflow Serverless maintains workflow metadata in a highly available, distributed storage system that enables efficient querying and filtering. The service implements proper access controls to ensure you can only view workflows that you have permissions to access, supporting both individual and team-based workflow management scenarios.</p>

        Args:
            max_results (int, optional): <p>The maximum number of workflows you want to return in a single response.</p>
            next_token (str, optional): <p>The pagination token you need to use to retrieve the next set of results. This value is returned from a previous call to <code>ListWorkflows</code>.</p>

        Raises:
            capo_mwaa_serverless.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permission to perform this action.</p>
            capo_mwaa_serverless.errors.internal_server_exception.InternalServerException: <p>An unexpected server-side error occurred during request processing.</p>
            capo_mwaa_serverless.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_mwaa_serverless.errors.throttling_exception.ThrottlingException: <p>The request was denied because too many requests were made in a short period, exceeding the service rate limits. Amazon Managed Workflows for Apache Airflow Serverless implements throttling controls to ensure fair resource allocation across all customers in the multi-tenant environment. This helps maintain service stability and performance. If you encounter throttling, implement exponential backoff and retry logic in your applications, or consider distributing your API calls over a longer time period.</p>
            capo_mwaa_serverless.errors.validation_exception.ValidationException: <p>The specified request parameters are invalid, missing, or inconsistent with Amazon Managed Workflows for Apache Airflow Serverless service requirements. This can occur when workflow definitions contain unsupported operators, when required IAM permissions are missing, when S3 locations are inaccessible, or when network configurations are invalid. The service validates workflow definitions, execution roles, and resource configurations to ensure compatibility with the managed Airflow environment and security requirements.</p>
            capo_mwaa_serverless.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mwaa_serverless.types.list_workflows_request.ListWorkflowsRequest]",
        ) -> AsyncOperationResponse[
            "capo_mwaa_serverless.types.list_workflows_response.ListWorkflowsResponse"
        ]:
            import capo_mwaa_serverless._operations.amazon_mwaa_serverless.list_workflows

            (
                output,
                http_response,
            ) = await capo_mwaa_serverless._operations.amazon_mwaa_serverless.list_workflows.async_list_workflows(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListWorkflows")
        )
        input_: capo_mwaa_serverless.types.list_workflows_request.ListWorkflowsRequest = {}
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

    async def iter_list_workflows(
        self,
        *,
        config_overrides: Optional[AsyncMWAAServerlessClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[str] = None,
    ) -> "AsyncIterator[capo_mwaa_serverless.types.workflow_summary.WorkflowSummary]":
        _token = next_token
        while True:
            _response = await self.list_workflows(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("workflows",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def start_workflow_run(
        self,
        *,
        workflow_arn: "capo_mwaa_serverless.types.workflow_arn.WorkflowArn",
        config_overrides: Optional[AsyncMWAAServerlessClientConfig] = None,
        client_token: Optional[
            "capo_mwaa_serverless.types.idempotency_token_string.IdempotencyTokenString"
        ] = None,
        override_parameters: Optional[
            "capo_mwaa_serverless.types.object_map.ObjectMap"
        ] = None,
        workflow_version: Optional[
            "capo_mwaa_serverless.types.version_id.VersionId"
        ] = None,
    ) -> "capo_mwaa_serverless.types.start_workflow_run_response.StartWorkflowRunResponse":
        """<p>Starts a new execution of a workflow. This operation creates a workflow run that executes the tasks that are defined in the workflow. Amazon Managed Workflows for Apache Airflow Serverless schedules the workflow execution across its managed Airflow environment, automatically scaling ECS worker tasks based on the workload. The service handles task isolation, dependency resolution, and provides comprehensive monitoring and logging throughout the execution lifecycle.</p>

        Args:
            workflow_arn (str): <p>The Amazon Resource Name (ARN) of the workflow you want to run.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. This token prevents duplicate workflow run requests.</p>
            override_parameters (dict[str, object], optional): <p>Optional parameters to override default workflow parameters for this specific run. These parameters are passed to the workflow during execution and can be used to customize behavior without modifying the workflow definition. Parameters are made available as environment variables to tasks and you can reference them within the YAML workflow definition using standard parameter substitution syntax.</p>
            workflow_version (str, optional): <p>Optional. The specific version of the workflow to execute. If you don't specify a version, we use the latest version.</p>

        Raises:
            capo_mwaa_serverless.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permission to perform this action.</p>
            capo_mwaa_serverless.errors.conflict_exception.ConflictException: <p>You cannot create a resource that already exists, or the resource is in a state that prevents the requested operation.</p>
            capo_mwaa_serverless.errors.internal_server_exception.InternalServerException: <p>An unexpected server-side error occurred during request processing.</p>
            capo_mwaa_serverless.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_mwaa_serverless.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. You can only access or modify a resource that already exists.</p>
            capo_mwaa_serverless.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request exceeds the service quota for Amazon Managed Workflows for Apache Airflow Serverless resources. This can occur when you attempt to create more workflows than allowed, exceed concurrent workflow run limits, or surpass task execution limits. Amazon Managed Workflows for Apache Airflow Serverless implements admission control using DynamoDB-based counters to manage resource utilization across the multi-tenant environment. Contact Amazon Web Services Support to request quota increases if you need higher limits for your use case.</p>
            capo_mwaa_serverless.errors.throttling_exception.ThrottlingException: <p>The request was denied because too many requests were made in a short period, exceeding the service rate limits. Amazon Managed Workflows for Apache Airflow Serverless implements throttling controls to ensure fair resource allocation across all customers in the multi-tenant environment. This helps maintain service stability and performance. If you encounter throttling, implement exponential backoff and retry logic in your applications, or consider distributing your API calls over a longer time period.</p>
            capo_mwaa_serverless.errors.validation_exception.ValidationException: <p>The specified request parameters are invalid, missing, or inconsistent with Amazon Managed Workflows for Apache Airflow Serverless service requirements. This can occur when workflow definitions contain unsupported operators, when required IAM permissions are missing, when S3 locations are inaccessible, or when network configurations are invalid. The service validates workflow definitions, execution roles, and resource configurations to ensure compatibility with the managed Airflow environment and security requirements.</p>
            capo_mwaa_serverless.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mwaa_serverless.types.start_workflow_run_request.StartWorkflowRunRequest]",
        ) -> AsyncOperationResponse[
            "capo_mwaa_serverless.types.start_workflow_run_response.StartWorkflowRunResponse"
        ]:
            import capo_mwaa_serverless._operations.amazon_mwaa_serverless.start_workflow_run

            (
                output,
                http_response,
            ) = await capo_mwaa_serverless._operations.amazon_mwaa_serverless.start_workflow_run.async_start_workflow_run(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_mwaa_serverless.types.start_workflow_run_request.StartWorkflowRunRequest",
        ) -> dict[str, Any]:
            import capo_mwaa_serverless.types.start_workflow_run_request

            return (
                capo_mwaa_serverless.types.start_workflow_run_request._redact_sensitive(
                    input_
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("StartWorkflowRun", redact_input=_redact_input),
        )
        input_: capo_mwaa_serverless.types.start_workflow_run_request.StartWorkflowRunRequest = {
            "workflow_arn": workflow_arn
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if override_parameters is not None:
            input_["override_parameters"] = override_parameters
        if workflow_version is not None:
            input_["workflow_version"] = workflow_version

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_workflow_run(
        self,
        *,
        workflow_arn: "capo_mwaa_serverless.types.workflow_arn.WorkflowArn",
        run_id: "capo_mwaa_serverless.types.id_string.IdString",
        config_overrides: Optional[AsyncMWAAServerlessClientConfig] = None,
    ) -> "capo_mwaa_serverless.types.get_workflow_run_response.GetWorkflowRunResponse":
        """<p>Retrieves detailed information about a specific workflow run, including its status, execution details, and task instances.</p>

        Args:
            workflow_arn (str): <p>The Amazon Resource Name (ARN) of the workflow that contains the run.</p>
            run_id (str): <p>The unique identifier of the workflow run to retrieve.</p>

        Raises:
            capo_mwaa_serverless.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permission to perform this action.</p>
            capo_mwaa_serverless.errors.internal_server_exception.InternalServerException: <p>An unexpected server-side error occurred during request processing.</p>
            capo_mwaa_serverless.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_mwaa_serverless.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. You can only access or modify a resource that already exists.</p>
            capo_mwaa_serverless.errors.throttling_exception.ThrottlingException: <p>The request was denied because too many requests were made in a short period, exceeding the service rate limits. Amazon Managed Workflows for Apache Airflow Serverless implements throttling controls to ensure fair resource allocation across all customers in the multi-tenant environment. This helps maintain service stability and performance. If you encounter throttling, implement exponential backoff and retry logic in your applications, or consider distributing your API calls over a longer time period.</p>
            capo_mwaa_serverless.errors.validation_exception.ValidationException: <p>The specified request parameters are invalid, missing, or inconsistent with Amazon Managed Workflows for Apache Airflow Serverless service requirements. This can occur when workflow definitions contain unsupported operators, when required IAM permissions are missing, when S3 locations are inaccessible, or when network configurations are invalid. The service validates workflow definitions, execution roles, and resource configurations to ensure compatibility with the managed Airflow environment and security requirements.</p>
            capo_mwaa_serverless.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mwaa_serverless.types.get_workflow_run_request.GetWorkflowRunRequest]",
        ) -> AsyncOperationResponse[
            "capo_mwaa_serverless.types.get_workflow_run_response.GetWorkflowRunResponse"
        ]:
            import capo_mwaa_serverless._operations.amazon_mwaa_serverless.get_workflow_run

            (
                output,
                http_response,
            ) = await capo_mwaa_serverless._operations.amazon_mwaa_serverless.get_workflow_run.async_get_workflow_run(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_mwaa_serverless.types.get_workflow_run_response.GetWorkflowRunResponse",
        ) -> dict[str, Any]:
            import capo_mwaa_serverless.types.get_workflow_run_response

            return (
                capo_mwaa_serverless.types.get_workflow_run_response._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetWorkflowRun", redact_output=_redact_output),
        )
        input_: capo_mwaa_serverless.types.get_workflow_run_request.GetWorkflowRunRequest = {
            "workflow_arn": workflow_arn,
            "run_id": run_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def stop_workflow_run(
        self,
        *,
        workflow_arn: "capo_mwaa_serverless.types.workflow_arn.WorkflowArn",
        run_id: "capo_mwaa_serverless.types.id_string.IdString",
        config_overrides: Optional[AsyncMWAAServerlessClientConfig] = None,
    ) -> (
        "capo_mwaa_serverless.types.stop_workflow_run_response.StopWorkflowRunResponse"
    ):
        """<p>Stops a running workflow execution. This operation terminates all running tasks and prevents new tasks from starting. Amazon Managed Workflows for Apache Airflow Serverless gracefully shuts down the workflow execution by stopping task scheduling and terminating active ECS worker containers. The operation transitions the workflow run to a <code>STOPPING</code> state and then to <code>STOPPED</code> once all cleanup is complete. In-flight tasks may complete or be terminated depending on their current execution state.</p>

        Args:
            workflow_arn (str): <p>The Amazon Resource Name (ARN) of the workflow that contains the run you want to stop.</p>
            run_id (str): <p>The unique identifier of the workflow run to stop.</p>

        Raises:
            capo_mwaa_serverless.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permission to perform this action.</p>
            capo_mwaa_serverless.errors.internal_server_exception.InternalServerException: <p>An unexpected server-side error occurred during request processing.</p>
            capo_mwaa_serverless.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_mwaa_serverless.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. You can only access or modify a resource that already exists.</p>
            capo_mwaa_serverless.errors.throttling_exception.ThrottlingException: <p>The request was denied because too many requests were made in a short period, exceeding the service rate limits. Amazon Managed Workflows for Apache Airflow Serverless implements throttling controls to ensure fair resource allocation across all customers in the multi-tenant environment. This helps maintain service stability and performance. If you encounter throttling, implement exponential backoff and retry logic in your applications, or consider distributing your API calls over a longer time period.</p>
            capo_mwaa_serverless.errors.validation_exception.ValidationException: <p>The specified request parameters are invalid, missing, or inconsistent with Amazon Managed Workflows for Apache Airflow Serverless service requirements. This can occur when workflow definitions contain unsupported operators, when required IAM permissions are missing, when S3 locations are inaccessible, or when network configurations are invalid. The service validates workflow definitions, execution roles, and resource configurations to ensure compatibility with the managed Airflow environment and security requirements.</p>
            capo_mwaa_serverless.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mwaa_serverless.types.stop_workflow_run_request.StopWorkflowRunRequest]",
        ) -> AsyncOperationResponse[
            "capo_mwaa_serverless.types.stop_workflow_run_response.StopWorkflowRunResponse"
        ]:
            import capo_mwaa_serverless._operations.amazon_mwaa_serverless.stop_workflow_run

            (
                output,
                http_response,
            ) = await capo_mwaa_serverless._operations.amazon_mwaa_serverless.stop_workflow_run.async_stop_workflow_run(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StopWorkflowRun")
        )
        input_: capo_mwaa_serverless.types.stop_workflow_run_request.StopWorkflowRunRequest = {
            "workflow_arn": workflow_arn,
            "run_id": run_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_workflow_runs(
        self,
        *,
        workflow_arn: "capo_mwaa_serverless.types.workflow_arn.WorkflowArn",
        config_overrides: Optional[AsyncMWAAServerlessClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[str] = None,
        workflow_version: Optional[
            "capo_mwaa_serverless.types.version_id.VersionId"
        ] = None,
    ) -> "capo_mwaa_serverless.types.list_workflow_runs_response.ListWorkflowRunsResponse":
        """<p>Lists all runs for a specified workflow, with optional pagination and filtering support.</p>

        Args:
            max_results (int, optional): <p>The maximum number of workflow runs to return in a single response.</p>
            next_token (str, optional): <p>The pagination token you need to use to retrieve the next set of results. This value is returned from a previous call to <code>ListWorkflowRuns</code>.</p>
            workflow_arn (str): <p>The Amazon Resource Name (ARN) of the workflow for which you want a list of runs.</p>
            workflow_version (str, optional): <p>Optional. The specific version of the workflow for which you want a list of runs. If not specified, runs for all versions are returned.</p>

        Raises:
            capo_mwaa_serverless.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permission to perform this action.</p>
            capo_mwaa_serverless.errors.internal_server_exception.InternalServerException: <p>An unexpected server-side error occurred during request processing.</p>
            capo_mwaa_serverless.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_mwaa_serverless.errors.throttling_exception.ThrottlingException: <p>The request was denied because too many requests were made in a short period, exceeding the service rate limits. Amazon Managed Workflows for Apache Airflow Serverless implements throttling controls to ensure fair resource allocation across all customers in the multi-tenant environment. This helps maintain service stability and performance. If you encounter throttling, implement exponential backoff and retry logic in your applications, or consider distributing your API calls over a longer time period.</p>
            capo_mwaa_serverless.errors.validation_exception.ValidationException: <p>The specified request parameters are invalid, missing, or inconsistent with Amazon Managed Workflows for Apache Airflow Serverless service requirements. This can occur when workflow definitions contain unsupported operators, when required IAM permissions are missing, when S3 locations are inaccessible, or when network configurations are invalid. The service validates workflow definitions, execution roles, and resource configurations to ensure compatibility with the managed Airflow environment and security requirements.</p>
            capo_mwaa_serverless.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mwaa_serverless.types.list_workflow_runs_request.ListWorkflowRunsRequest]",
        ) -> AsyncOperationResponse[
            "capo_mwaa_serverless.types.list_workflow_runs_response.ListWorkflowRunsResponse"
        ]:
            import capo_mwaa_serverless._operations.amazon_mwaa_serverless.list_workflow_runs

            (
                output,
                http_response,
            ) = await capo_mwaa_serverless._operations.amazon_mwaa_serverless.list_workflow_runs.async_list_workflow_runs(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListWorkflowRuns")
        )
        input_: capo_mwaa_serverless.types.list_workflow_runs_request.ListWorkflowRunsRequest = {
            "workflow_arn": workflow_arn
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if workflow_version is not None:
            input_["workflow_version"] = workflow_version

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_workflow_runs(
        self,
        *,
        workflow_arn: "capo_mwaa_serverless.types.workflow_arn.WorkflowArn",
        config_overrides: Optional[AsyncMWAAServerlessClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[str] = None,
        workflow_version: Optional[
            "capo_mwaa_serverless.types.version_id.VersionId"
        ] = None,
    ) -> "AsyncIterator[capo_mwaa_serverless.types.workflow_run_summary.WorkflowRunSummary]":
        _token = next_token
        while True:
            _response = await self.list_workflow_runs(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
                workflow_arn=workflow_arn,
                workflow_version=workflow_version,
            )
            _page = _resolve_path(_response, ("workflow_runs",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_workflow_versions(
        self,
        *,
        workflow_arn: "capo_mwaa_serverless.types.workflow_arn.WorkflowArn",
        config_overrides: Optional[AsyncMWAAServerlessClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[str] = None,
    ) -> "capo_mwaa_serverless.types.list_workflow_versions_response.ListWorkflowVersionsResponse":
        """<p>Lists all versions of a specified workflow, with optional pagination support.</p>

        Args:
            max_results (int, optional): <p>The maximum number of workflow versions to return in a single response.</p>
            next_token (str, optional): <p>The pagination token you need to use to retrieve the next set of results. This value is returned from a previous call to <code>ListWorkflowVersions</code>.</p>
            workflow_arn (str): <p>The Amazon Resource Name (ARN) of the workflow for which you want to list versions.</p>

        Raises:
            capo_mwaa_serverless.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permission to perform this action.</p>
            capo_mwaa_serverless.errors.internal_server_exception.InternalServerException: <p>An unexpected server-side error occurred during request processing.</p>
            capo_mwaa_serverless.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_mwaa_serverless.errors.throttling_exception.ThrottlingException: <p>The request was denied because too many requests were made in a short period, exceeding the service rate limits. Amazon Managed Workflows for Apache Airflow Serverless implements throttling controls to ensure fair resource allocation across all customers in the multi-tenant environment. This helps maintain service stability and performance. If you encounter throttling, implement exponential backoff and retry logic in your applications, or consider distributing your API calls over a longer time period.</p>
            capo_mwaa_serverless.errors.validation_exception.ValidationException: <p>The specified request parameters are invalid, missing, or inconsistent with Amazon Managed Workflows for Apache Airflow Serverless service requirements. This can occur when workflow definitions contain unsupported operators, when required IAM permissions are missing, when S3 locations are inaccessible, or when network configurations are invalid. The service validates workflow definitions, execution roles, and resource configurations to ensure compatibility with the managed Airflow environment and security requirements.</p>
            capo_mwaa_serverless.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mwaa_serverless.types.list_workflow_versions_request.ListWorkflowVersionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_mwaa_serverless.types.list_workflow_versions_response.ListWorkflowVersionsResponse"
        ]:
            import capo_mwaa_serverless._operations.amazon_mwaa_serverless.list_workflow_versions

            (
                output,
                http_response,
            ) = await capo_mwaa_serverless._operations.amazon_mwaa_serverless.list_workflow_versions.async_list_workflow_versions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListWorkflowVersions")
        )
        input_: capo_mwaa_serverless.types.list_workflow_versions_request.ListWorkflowVersionsRequest = {
            "workflow_arn": workflow_arn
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

    async def iter_list_workflow_versions(
        self,
        *,
        workflow_arn: "capo_mwaa_serverless.types.workflow_arn.WorkflowArn",
        config_overrides: Optional[AsyncMWAAServerlessClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[str] = None,
    ) -> "AsyncIterator[capo_mwaa_serverless.types.workflow_version_summary.WorkflowVersionSummary]":
        _token = next_token
        while True:
            _response = await self.list_workflow_versions(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
                workflow_arn=workflow_arn,
            )
            _page = _resolve_path(_response, ("workflow_versions",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, exc_type: Any, exc: Any, tb: Any):
        await self._client.aclose()
