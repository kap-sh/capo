"""Generated from Smithy shape ``com.amazonaws.novaact#AmazonNovaAgentsDataPlane``."""

import uuid
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_nova_act._auth._signers
import capo_nova_act._auth._sigv4
from capo_nova_act._auth._identity import Credentials
from capo_nova_act._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_nova_act._auth._zapros_handler import AuthMiddleware
from capo_nova_act._pagination import resolve_path as _resolve_path
from capo_nova_act._resources.amazon_nova_agents_data_plane.act_resource import (
    AsyncActResource,
)
from capo_nova_act._resources.amazon_nova_agents_data_plane.model_resource import (
    AsyncModelResource,
)
from capo_nova_act._resources.amazon_nova_agents_data_plane.service_linked_role_resource import (
    AsyncServiceLinkedRoleResource,
)
from capo_nova_act._resources.amazon_nova_agents_data_plane.session_resource import (
    AsyncSessionResource,
)
from capo_nova_act._resources.amazon_nova_agents_data_plane.workflow_definition_resource import (
    AsyncWorkflowDefinitionResource,
)
from capo_nova_act._resources.amazon_nova_agents_data_plane.workflow_run_resource import (
    AsyncWorkflowRunResource,
)
from capo_nova_act._services._aws_config import aaws_config
from capo_nova_act._services._pipeline import (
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
    import capo_nova_act.types.act_error
    import capo_nova_act.types.act_status
    import capo_nova_act.types.act_summary
    import capo_nova_act.types.call_results
    import capo_nova_act.types.client_info
    import capo_nova_act.types.client_token
    import capo_nova_act.types.cloud_watch_log_group_name
    import capo_nova_act.types.create_act_request
    import capo_nova_act.types.create_act_response
    import capo_nova_act.types.create_session_request
    import capo_nova_act.types.create_session_response
    import capo_nova_act.types.create_workflow_definition_request
    import capo_nova_act.types.create_workflow_definition_response
    import capo_nova_act.types.create_workflow_run_request
    import capo_nova_act.types.create_workflow_run_response
    import capo_nova_act.types.delete_workflow_definition_request
    import capo_nova_act.types.delete_workflow_definition_response
    import capo_nova_act.types.delete_workflow_run_request
    import capo_nova_act.types.delete_workflow_run_response
    import capo_nova_act.types.get_workflow_definition_request
    import capo_nova_act.types.get_workflow_definition_response
    import capo_nova_act.types.get_workflow_run_request
    import capo_nova_act.types.get_workflow_run_response
    import capo_nova_act.types.invoke_act_step_request
    import capo_nova_act.types.invoke_act_step_response
    import capo_nova_act.types.list_acts_request
    import capo_nova_act.types.list_acts_response
    import capo_nova_act.types.list_models_request
    import capo_nova_act.types.list_models_response
    import capo_nova_act.types.list_sessions_request
    import capo_nova_act.types.list_sessions_response
    import capo_nova_act.types.list_workflow_definitions_request
    import capo_nova_act.types.list_workflow_definitions_response
    import capo_nova_act.types.list_workflow_runs_request
    import capo_nova_act.types.list_workflow_runs_response
    import capo_nova_act.types.max_results
    import capo_nova_act.types.model_id
    import capo_nova_act.types.next_token
    import capo_nova_act.types.session_summary
    import capo_nova_act.types.sort_order
    import capo_nova_act.types.task
    import capo_nova_act.types.tool_specs
    import capo_nova_act.types.update_act_request
    import capo_nova_act.types.update_act_response
    import capo_nova_act.types.update_workflow_run_request
    import capo_nova_act.types.update_workflow_run_response
    import capo_nova_act.types.uuid_string
    import capo_nova_act.types.workflow_definition_name
    import capo_nova_act.types.workflow_definition_summary
    import capo_nova_act.types.workflow_description
    import capo_nova_act.types.workflow_export_config
    import capo_nova_act.types.workflow_run_status
    import capo_nova_act.types.workflow_run_summary


class AsyncNovaActClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    region: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncNovaActClient:
    """A client for the ``NovaAct`` service.

    Args:
        http_handler: HTTP handler for sending requests. If not provided, creates a default handler.
        operation_interceptors: Interceptors that wrap every operation call. If not provided, defaults to an empty list.
        retry_max_attempts: Maximum number of times to retry a failed operation. Defaults to 3.
        retry_mode: ``"standard"`` (the default) or ``"adaptive"``, which also slows the whole client down when the service throttles it.
        use_dual_stack: The value of the ``AWS::UseDualStack`` endpoint parameter.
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
        use_dual_stack: bool | None = None,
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
        self._config = AsyncNovaActClientConfig(
            {
                "operation_interceptors": operation_interceptors or [],
                "retry_max_attempts": retry_max_attempts,
                "retry_mode": retry_mode,
                "use_dual_stack": use_dual_stack,
                "use_fips": use_fips,
                "endpoint": endpoint,
                "region": region,
                "credentials_provider": resolved_credentials_provider,
                "anonymous": anonymous,
            }
        )

        # resources
        self.act_resource = AsyncActResource(self)
        self.model_resource = AsyncModelResource(self)
        self.service_linked_role_resource = AsyncServiceLinkedRoleResource(self)
        self.session_resource = AsyncSessionResource(self)
        self.workflow_definition_resource = AsyncWorkflowDefinitionResource(self)
        self.workflow_run_resource = AsyncWorkflowRunResource(self)

    def _operation_options(
        self,
        config_overrides: Optional[AsyncNovaActClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncNovaActClientConfig = config_overrides or {}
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
            use_dual_stack=overrides.get(
                "use_dual_stack", self._config.get("use_dual_stack")
            ),
            use_fips=overrides.get("use_fips", self._config.get("use_fips")),
            endpoint=overrides.get("endpoint", self._config.get("endpoint")),
            region=overrides.get("region", self._config.get("region")),
            credentials_provider=overrides.get(
                "credentials_provider", self._config.get("credentials_provider")
            ),
            anonymous=overrides.get("anonymous", self._config.get("anonymous")),
        )
        return interceptors_, options_

    async def create_act(
        self,
        *,
        workflow_definition_name: "capo_nova_act.types.workflow_definition_name.WorkflowDefinitionName",
        workflow_run_id: "capo_nova_act.types.uuid_string.UuidString",
        session_id: "capo_nova_act.types.uuid_string.UuidString",
        task: "capo_nova_act.types.task.Task",
        config_overrides: Optional[AsyncNovaActClientConfig] = None,
        tool_specs: Optional["capo_nova_act.types.tool_specs.ToolSpecs"] = None,
        client_token: Optional["capo_nova_act.types.client_token.ClientToken"] = None,
    ) -> "capo_nova_act.types.create_act_response.CreateActResponse":
        """<p>Creates a new AI task (act) within a session that can interact with tools and perform specific actions.</p>

        Args:
            workflow_definition_name (str): <p>The name of the workflow definition containing the session.</p>
            workflow_run_id (str): <p>The unique identifier of the workflow run containing the session.</p>
            session_id (str): <p>The unique identifier of the session to create the act in.</p>
            task (str): <p>The task description that defines what the act should accomplish.</p>
            tool_specs (list[capo_nova_act.types.tool_spec.ToolSpec], optional): <p>A list of tool specifications that the act can invoke to complete its task.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>

        Raises:
            capo_nova_act.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient permissions to perform this action.</p>
            capo_nova_act.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource.</p>
            capo_nova_act.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Please try again later.</p>
            capo_nova_act.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_nova_act.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota limit.</p>
            capo_nova_act.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please try again later.</p>
            capo_nova_act.errors.validation_exception.ValidationException: <p>The input parameters for the request are invalid.</p>
            capo_nova_act.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_nova_act.types.create_act_request.CreateActRequest]",
        ) -> AsyncOperationResponse[
            "capo_nova_act.types.create_act_response.CreateActResponse"
        ]:
            import capo_nova_act._operations.amazon_nova_agents_data_plane.create_act

            (
                output,
                http_response,
            ) = await capo_nova_act._operations.amazon_nova_agents_data_plane.create_act.async_create_act(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_nova_act.types.create_act_request.CreateActRequest",
        ) -> dict[str, Any]:
            import capo_nova_act.types.create_act_request

            return capo_nova_act.types.create_act_request._redact_sensitive(input_)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateAct", redact_input=_redact_input)
        )
        input_: capo_nova_act.types.create_act_request.CreateActRequest = {
            "workflow_definition_name": workflow_definition_name,
            "workflow_run_id": workflow_run_id,
            "session_id": session_id,
            "task": task,
        }
        if tool_specs is not None:
            input_["tool_specs"] = tool_specs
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

    async def list_acts(
        self,
        *,
        workflow_definition_name: "capo_nova_act.types.workflow_definition_name.WorkflowDefinitionName",
        config_overrides: Optional[AsyncNovaActClientConfig] = None,
        workflow_run_id: Optional["capo_nova_act.types.uuid_string.UuidString"] = None,
        session_id: Optional["capo_nova_act.types.uuid_string.UuidString"] = None,
        max_results: Optional["capo_nova_act.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_nova_act.types.next_token.NextToken"] = None,
        sort_order: Optional["capo_nova_act.types.sort_order.SortOrder"] = None,
    ) -> "capo_nova_act.types.list_acts_response.ListActsResponse":
        """<p>Lists all acts within a specific session with their current status and execution details.</p>

        Args:
            workflow_definition_name (str): <p>The name of the workflow definition containing the session.</p>
            workflow_run_id (str, optional): <p>The unique identifier of the workflow run containing the session.</p>
            session_id (str, optional): <p>The unique identifier of the session to list acts for.</p>
            max_results (int, optional): <p>The maximum number of acts to return in a single response.</p>
            next_token (str, optional): <p>The token for retrieving the next page of results.</p>
            sort_order (capo_nova_act.types.sort_order.SortOrder, optional): <p>The sort order for the returned acts (ascending or descending).</p>

        Raises:
            capo_nova_act.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient permissions to perform this action.</p>
            capo_nova_act.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource.</p>
            capo_nova_act.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Please try again later.</p>
            capo_nova_act.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_nova_act.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please try again later.</p>
            capo_nova_act.errors.validation_exception.ValidationException: <p>The input parameters for the request are invalid.</p>
            capo_nova_act.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_nova_act.types.list_acts_request.ListActsRequest]",
        ) -> AsyncOperationResponse[
            "capo_nova_act.types.list_acts_response.ListActsResponse"
        ]:
            import capo_nova_act._operations.amazon_nova_agents_data_plane.list_acts

            (
                output,
                http_response,
            ) = await capo_nova_act._operations.amazon_nova_agents_data_plane.list_acts.async_list_acts(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListActs")
        )
        input_: capo_nova_act.types.list_acts_request.ListActsRequest = {
            "workflow_definition_name": workflow_definition_name
        }
        if workflow_run_id is not None:
            input_["workflow_run_id"] = workflow_run_id
        if session_id is not None:
            input_["session_id"] = session_id
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if sort_order is not None:
            input_["sort_order"] = sort_order

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_acts(
        self,
        *,
        workflow_definition_name: "capo_nova_act.types.workflow_definition_name.WorkflowDefinitionName",
        config_overrides: Optional[AsyncNovaActClientConfig] = None,
        workflow_run_id: Optional["capo_nova_act.types.uuid_string.UuidString"] = None,
        session_id: Optional["capo_nova_act.types.uuid_string.UuidString"] = None,
        max_results: Optional["capo_nova_act.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_nova_act.types.next_token.NextToken"] = None,
        sort_order: Optional["capo_nova_act.types.sort_order.SortOrder"] = None,
    ) -> "AsyncIterator[capo_nova_act.types.act_summary.ActSummary]":
        _token = next_token
        while True:
            _response = await self.list_acts(
                config_overrides=config_overrides,
                workflow_definition_name=workflow_definition_name,
                workflow_run_id=workflow_run_id,
                session_id=session_id,
                max_results=max_results,
                next_token=_token,
                sort_order=sort_order,
            )
            _page = _resolve_path(_response, ("act_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def invoke_act_step(
        self,
        *,
        workflow_definition_name: "capo_nova_act.types.workflow_definition_name.WorkflowDefinitionName",
        workflow_run_id: "capo_nova_act.types.uuid_string.UuidString",
        session_id: "capo_nova_act.types.uuid_string.UuidString",
        act_id: "capo_nova_act.types.uuid_string.UuidString",
        call_results: "capo_nova_act.types.call_results.CallResults",
        config_overrides: Optional[AsyncNovaActClientConfig] = None,
        previous_step_id: Optional["capo_nova_act.types.uuid_string.UuidString"] = None,
    ) -> "capo_nova_act.types.invoke_act_step_response.InvokeActStepResponse":
        """<p>Executes the next step of an act, processing tool call results and returning new tool calls if needed.</p>

        Args:
            workflow_definition_name (str): <p>The name of the workflow definition containing the act.</p>
            workflow_run_id (str): <p>The unique identifier of the workflow run containing the act.</p>
            session_id (str): <p>The unique identifier of the session containing the act.</p>
            act_id (str): <p>The unique identifier of the act to invoke the next step for.</p>
            call_results (list[capo_nova_act.types.call_result.CallResult]): <p>The results from previous tool calls that the act requested.</p>
            previous_step_id (str, optional): <p>The identifier of the previous step, used for tracking execution flow.</p>

        Raises:
            capo_nova_act.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient permissions to perform this action.</p>
            capo_nova_act.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource.</p>
            capo_nova_act.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Please try again later.</p>
            capo_nova_act.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_nova_act.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota limit.</p>
            capo_nova_act.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please try again later.</p>
            capo_nova_act.errors.validation_exception.ValidationException: <p>The input parameters for the request are invalid.</p>
            capo_nova_act.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_nova_act.types.invoke_act_step_request.InvokeActStepRequest]",
        ) -> AsyncOperationResponse[
            "capo_nova_act.types.invoke_act_step_response.InvokeActStepResponse"
        ]:
            import capo_nova_act._operations.amazon_nova_agents_data_plane.invoke_act_step

            (
                output,
                http_response,
            ) = await capo_nova_act._operations.amazon_nova_agents_data_plane.invoke_act_step.async_invoke_act_step(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_nova_act.types.invoke_act_step_request.InvokeActStepRequest",
        ) -> dict[str, Any]:
            import capo_nova_act.types.invoke_act_step_request

            return capo_nova_act.types.invoke_act_step_request._redact_sensitive(input_)

        def _redact_output(
            output: "capo_nova_act.types.invoke_act_step_response.InvokeActStepResponse",
        ) -> dict[str, Any]:
            import capo_nova_act.types.invoke_act_step_response

            return capo_nova_act.types.invoke_act_step_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "InvokeActStep",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_nova_act.types.invoke_act_step_request.InvokeActStepRequest = {
            "workflow_definition_name": workflow_definition_name,
            "workflow_run_id": workflow_run_id,
            "session_id": session_id,
            "act_id": act_id,
            "call_results": call_results,
        }
        if previous_step_id is not None:
            input_["previous_step_id"] = previous_step_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_act(
        self,
        *,
        workflow_definition_name: "capo_nova_act.types.workflow_definition_name.WorkflowDefinitionName",
        workflow_run_id: "capo_nova_act.types.uuid_string.UuidString",
        session_id: "capo_nova_act.types.uuid_string.UuidString",
        act_id: "capo_nova_act.types.uuid_string.UuidString",
        status: "capo_nova_act.types.act_status.ActStatus",
        config_overrides: Optional[AsyncNovaActClientConfig] = None,
        error: Optional["capo_nova_act.types.act_error.ActError"] = None,
    ) -> "capo_nova_act.types.update_act_response.UpdateActResponse":
        """<p>Updates an existing act's configuration, status, or error information.</p>

        Args:
            workflow_definition_name (str): <p>The name of the workflow definition containing the act.</p>
            workflow_run_id (str): <p>The unique identifier of the workflow run containing the act.</p>
            session_id (str): <p>The unique identifier of the session containing the act.</p>
            act_id (str): <p>The unique identifier of the act to update.</p>
            status (capo_nova_act.types.act_status.ActStatus): <p>The new status to set for the act.</p>
            error (capo_nova_act.types.act_error.ActError, optional): <p>Error information to associate with the act, if applicable.</p>

        Raises:
            capo_nova_act.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient permissions to perform this action.</p>
            capo_nova_act.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource.</p>
            capo_nova_act.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Please try again later.</p>
            capo_nova_act.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_nova_act.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please try again later.</p>
            capo_nova_act.errors.validation_exception.ValidationException: <p>The input parameters for the request are invalid.</p>
            capo_nova_act.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_nova_act.types.update_act_request.UpdateActRequest]",
        ) -> AsyncOperationResponse[
            "capo_nova_act.types.update_act_response.UpdateActResponse"
        ]:
            import capo_nova_act._operations.amazon_nova_agents_data_plane.update_act

            (
                output,
                http_response,
            ) = await capo_nova_act._operations.amazon_nova_agents_data_plane.update_act.async_update_act(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_nova_act.types.update_act_request.UpdateActRequest",
        ) -> dict[str, Any]:
            import capo_nova_act.types.update_act_request

            return capo_nova_act.types.update_act_request._redact_sensitive(input_)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateAct", redact_input=_redact_input)
        )
        input_: capo_nova_act.types.update_act_request.UpdateActRequest = {
            "workflow_definition_name": workflow_definition_name,
            "workflow_run_id": workflow_run_id,
            "session_id": session_id,
            "act_id": act_id,
            "status": status,
        }
        if error is not None:
            input_["error"] = error

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_models(
        self,
        *,
        client_compatibility_version: int,
        config_overrides: Optional[AsyncNovaActClientConfig] = None,
    ) -> "capo_nova_act.types.list_models_response.ListModelsResponse":
        """<p>Lists all available AI models that can be used for workflow execution, including their status and compatibility information.</p>

        Args:
            client_compatibility_version (int): <p>The client compatibility version to filter models by compatibility.</p>

        Raises:
            capo_nova_act.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient permissions to perform this action.</p>
            capo_nova_act.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Please try again later.</p>
            capo_nova_act.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please try again later.</p>
            capo_nova_act.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_nova_act.types.list_models_request.ListModelsRequest]",
        ) -> AsyncOperationResponse[
            "capo_nova_act.types.list_models_response.ListModelsResponse"
        ]:
            import capo_nova_act._operations.amazon_nova_agents_data_plane.list_models

            (
                output,
                http_response,
            ) = await capo_nova_act._operations.amazon_nova_agents_data_plane.list_models.async_list_models(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListModels")
        )
        input_: capo_nova_act.types.list_models_request.ListModelsRequest = {
            "client_compatibility_version": client_compatibility_version
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_session(
        self,
        *,
        workflow_definition_name: "capo_nova_act.types.workflow_definition_name.WorkflowDefinitionName",
        workflow_run_id: "capo_nova_act.types.uuid_string.UuidString",
        config_overrides: Optional[AsyncNovaActClientConfig] = None,
        client_token: Optional["capo_nova_act.types.client_token.ClientToken"] = None,
    ) -> "capo_nova_act.types.create_session_response.CreateSessionResponse":
        """<p>Creates a new session context within a workflow run to manage conversation state and acts.</p>

        Args:
            workflow_definition_name (str): <p>The name of the workflow definition containing the workflow run.</p>
            workflow_run_id (str): <p>The unique identifier of the workflow run to create the session in.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>

        Raises:
            capo_nova_act.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient permissions to perform this action.</p>
            capo_nova_act.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource.</p>
            capo_nova_act.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Please try again later.</p>
            capo_nova_act.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_nova_act.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota limit.</p>
            capo_nova_act.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please try again later.</p>
            capo_nova_act.errors.validation_exception.ValidationException: <p>The input parameters for the request are invalid.</p>
            capo_nova_act.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_nova_act.types.create_session_request.CreateSessionRequest]",
        ) -> AsyncOperationResponse[
            "capo_nova_act.types.create_session_response.CreateSessionResponse"
        ]:
            import capo_nova_act._operations.amazon_nova_agents_data_plane.create_session

            (
                output,
                http_response,
            ) = await capo_nova_act._operations.amazon_nova_agents_data_plane.create_session.async_create_session(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateSession")
        )
        input_: capo_nova_act.types.create_session_request.CreateSessionRequest = {
            "workflow_definition_name": workflow_definition_name,
            "workflow_run_id": workflow_run_id,
        }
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

    async def list_sessions(
        self,
        *,
        workflow_definition_name: "capo_nova_act.types.workflow_definition_name.WorkflowDefinitionName",
        workflow_run_id: "capo_nova_act.types.uuid_string.UuidString",
        config_overrides: Optional[AsyncNovaActClientConfig] = None,
        max_results: Optional["capo_nova_act.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_nova_act.types.next_token.NextToken"] = None,
        sort_order: Optional["capo_nova_act.types.sort_order.SortOrder"] = None,
    ) -> "capo_nova_act.types.list_sessions_response.ListSessionsResponse":
        """<p>Lists all sessions within a specific workflow run.</p>

        Args:
            workflow_definition_name (str): <p>The name of the workflow definition containing the workflow run.</p>
            workflow_run_id (str): <p>The unique identifier of the workflow run to list sessions for.</p>
            max_results (int, optional): <p>The maximum number of sessions to return in a single response.</p>
            next_token (str, optional): <p>The token for retrieving the next page of results.</p>
            sort_order (capo_nova_act.types.sort_order.SortOrder, optional): <p>The sort order for the returned sessions (ascending or descending).</p>

        Raises:
            capo_nova_act.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient permissions to perform this action.</p>
            capo_nova_act.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource.</p>
            capo_nova_act.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Please try again later.</p>
            capo_nova_act.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_nova_act.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please try again later.</p>
            capo_nova_act.errors.validation_exception.ValidationException: <p>The input parameters for the request are invalid.</p>
            capo_nova_act.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_nova_act.types.list_sessions_request.ListSessionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_nova_act.types.list_sessions_response.ListSessionsResponse"
        ]:
            import capo_nova_act._operations.amazon_nova_agents_data_plane.list_sessions

            (
                output,
                http_response,
            ) = await capo_nova_act._operations.amazon_nova_agents_data_plane.list_sessions.async_list_sessions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListSessions")
        )
        input_: capo_nova_act.types.list_sessions_request.ListSessionsRequest = {
            "workflow_definition_name": workflow_definition_name,
            "workflow_run_id": workflow_run_id,
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if sort_order is not None:
            input_["sort_order"] = sort_order

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_sessions(
        self,
        *,
        workflow_definition_name: "capo_nova_act.types.workflow_definition_name.WorkflowDefinitionName",
        workflow_run_id: "capo_nova_act.types.uuid_string.UuidString",
        config_overrides: Optional[AsyncNovaActClientConfig] = None,
        max_results: Optional["capo_nova_act.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_nova_act.types.next_token.NextToken"] = None,
        sort_order: Optional["capo_nova_act.types.sort_order.SortOrder"] = None,
    ) -> "AsyncIterator[capo_nova_act.types.session_summary.SessionSummary]":
        _token = next_token
        while True:
            _response = await self.list_sessions(
                config_overrides=config_overrides,
                workflow_definition_name=workflow_definition_name,
                workflow_run_id=workflow_run_id,
                max_results=max_results,
                next_token=_token,
                sort_order=sort_order,
            )
            _page = _resolve_path(_response, ("session_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def create_workflow_definition(
        self,
        *,
        name: "capo_nova_act.types.workflow_definition_name.WorkflowDefinitionName",
        config_overrides: Optional[AsyncNovaActClientConfig] = None,
        description: Optional[
            "capo_nova_act.types.workflow_description.WorkflowDescription"
        ] = None,
        export_config: Optional[
            "capo_nova_act.types.workflow_export_config.WorkflowExportConfig"
        ] = None,
        client_token: Optional["capo_nova_act.types.client_token.ClientToken"] = None,
    ) -> "capo_nova_act.types.create_workflow_definition_response.CreateWorkflowDefinitionResponse":
        """<p>Creates a new workflow definition template that can be used to execute multiple workflow runs.</p>

        Args:
            name (str): <p>The name of the workflow definition. Must be unique within your account and region.</p>
            description (str, optional): <p>An optional description of the workflow definition's purpose and functionality.</p>
            export_config (capo_nova_act.types.workflow_export_config.WorkflowExportConfig, optional): <p>Configuration for exporting workflow execution data to Amazon Simple Storage Service.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>

        Raises:
            capo_nova_act.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient permissions to perform this action.</p>
            capo_nova_act.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource.</p>
            capo_nova_act.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Please try again later.</p>
            capo_nova_act.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota limit.</p>
            capo_nova_act.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please try again later.</p>
            capo_nova_act.errors.validation_exception.ValidationException: <p>The input parameters for the request are invalid.</p>
            capo_nova_act.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_nova_act.types.create_workflow_definition_request.CreateWorkflowDefinitionRequest]",
        ) -> AsyncOperationResponse[
            "capo_nova_act.types.create_workflow_definition_response.CreateWorkflowDefinitionResponse"
        ]:
            import capo_nova_act._operations.amazon_nova_agents_data_plane.create_workflow_definition

            (
                output,
                http_response,
            ) = await capo_nova_act._operations.amazon_nova_agents_data_plane.create_workflow_definition.async_create_workflow_definition(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_nova_act.types.create_workflow_definition_request.CreateWorkflowDefinitionRequest",
        ) -> dict[str, Any]:
            import capo_nova_act.types.create_workflow_definition_request

            return capo_nova_act.types.create_workflow_definition_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateWorkflowDefinition", redact_input=_redact_input),
        )
        input_: capo_nova_act.types.create_workflow_definition_request.CreateWorkflowDefinitionRequest = {
            "name": name
        }
        if description is not None:
            input_["description"] = description
        if export_config is not None:
            input_["export_config"] = export_config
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

    async def get_workflow_definition(
        self,
        *,
        workflow_definition_name: "capo_nova_act.types.workflow_definition_name.WorkflowDefinitionName",
        config_overrides: Optional[AsyncNovaActClientConfig] = None,
    ) -> "capo_nova_act.types.get_workflow_definition_response.GetWorkflowDefinitionResponse":
        """<p>Retrieves the details and configuration of a specific workflow definition.</p>

        Args:
            workflow_definition_name (str): <p>The name of the workflow definition to retrieve.</p>

        Raises:
            capo_nova_act.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient permissions to perform this action.</p>
            capo_nova_act.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Please try again later.</p>
            capo_nova_act.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_nova_act.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please try again later.</p>
            capo_nova_act.errors.validation_exception.ValidationException: <p>The input parameters for the request are invalid.</p>
            capo_nova_act.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_nova_act.types.get_workflow_definition_request.GetWorkflowDefinitionRequest]",
        ) -> AsyncOperationResponse[
            "capo_nova_act.types.get_workflow_definition_response.GetWorkflowDefinitionResponse"
        ]:
            import capo_nova_act._operations.amazon_nova_agents_data_plane.get_workflow_definition

            (
                output,
                http_response,
            ) = await capo_nova_act._operations.amazon_nova_agents_data_plane.get_workflow_definition.async_get_workflow_definition(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_nova_act.types.get_workflow_definition_response.GetWorkflowDefinitionResponse",
        ) -> dict[str, Any]:
            import capo_nova_act.types.get_workflow_definition_response

            return (
                capo_nova_act.types.get_workflow_definition_response._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetWorkflowDefinition", redact_output=_redact_output),
        )
        input_: capo_nova_act.types.get_workflow_definition_request.GetWorkflowDefinitionRequest = {
            "workflow_definition_name": workflow_definition_name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_workflow_definition(
        self,
        *,
        workflow_definition_name: "capo_nova_act.types.workflow_definition_name.WorkflowDefinitionName",
        config_overrides: Optional[AsyncNovaActClientConfig] = None,
    ) -> "capo_nova_act.types.delete_workflow_definition_response.DeleteWorkflowDefinitionResponse":
        """<p>Deletes a workflow definition and all associated resources. This operation cannot be undone.</p>

        Args:
            workflow_definition_name (str): <p>The name of the workflow definition to delete.</p>

        Raises:
            capo_nova_act.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient permissions to perform this action.</p>
            capo_nova_act.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource.</p>
            capo_nova_act.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Please try again later.</p>
            capo_nova_act.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_nova_act.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please try again later.</p>
            capo_nova_act.errors.validation_exception.ValidationException: <p>The input parameters for the request are invalid.</p>
            capo_nova_act.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_nova_act.types.delete_workflow_definition_request.DeleteWorkflowDefinitionRequest]",
        ) -> AsyncOperationResponse[
            "capo_nova_act.types.delete_workflow_definition_response.DeleteWorkflowDefinitionResponse"
        ]:
            import capo_nova_act._operations.amazon_nova_agents_data_plane.delete_workflow_definition

            (
                output,
                http_response,
            ) = await capo_nova_act._operations.amazon_nova_agents_data_plane.delete_workflow_definition.async_delete_workflow_definition(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteWorkflowDefinition")
        )
        input_: capo_nova_act.types.delete_workflow_definition_request.DeleteWorkflowDefinitionRequest = {
            "workflow_definition_name": workflow_definition_name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_workflow_definitions(
        self,
        *,
        config_overrides: Optional[AsyncNovaActClientConfig] = None,
        max_results: Optional["capo_nova_act.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_nova_act.types.next_token.NextToken"] = None,
        sort_order: Optional["capo_nova_act.types.sort_order.SortOrder"] = None,
    ) -> "capo_nova_act.types.list_workflow_definitions_response.ListWorkflowDefinitionsResponse":
        """<p>Lists all workflow definitions in your account with optional filtering and pagination.</p>

        Args:
            max_results (int, optional): <p>The maximum number of workflow definitions to return in a single response.</p>
            next_token (str, optional): <p>The token for retrieving the next page of results.</p>
            sort_order (capo_nova_act.types.sort_order.SortOrder, optional): <p>The sort order for the returned workflow definitions (ascending or descending).</p>

        Raises:
            capo_nova_act.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient permissions to perform this action.</p>
            capo_nova_act.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Please try again later.</p>
            capo_nova_act.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please try again later.</p>
            capo_nova_act.errors.validation_exception.ValidationException: <p>The input parameters for the request are invalid.</p>
            capo_nova_act.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_nova_act.types.list_workflow_definitions_request.ListWorkflowDefinitionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_nova_act.types.list_workflow_definitions_response.ListWorkflowDefinitionsResponse"
        ]:
            import capo_nova_act._operations.amazon_nova_agents_data_plane.list_workflow_definitions

            (
                output,
                http_response,
            ) = await capo_nova_act._operations.amazon_nova_agents_data_plane.list_workflow_definitions.async_list_workflow_definitions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListWorkflowDefinitions")
        )
        input_: capo_nova_act.types.list_workflow_definitions_request.ListWorkflowDefinitionsRequest = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if sort_order is not None:
            input_["sort_order"] = sort_order

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_workflow_definitions(
        self,
        *,
        config_overrides: Optional[AsyncNovaActClientConfig] = None,
        max_results: Optional["capo_nova_act.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_nova_act.types.next_token.NextToken"] = None,
        sort_order: Optional["capo_nova_act.types.sort_order.SortOrder"] = None,
    ) -> "AsyncIterator[capo_nova_act.types.workflow_definition_summary.WorkflowDefinitionSummary]":
        _token = next_token
        while True:
            _response = await self.list_workflow_definitions(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
                sort_order=sort_order,
            )
            _page = _resolve_path(_response, ("workflow_definition_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def create_workflow_run(
        self,
        *,
        workflow_definition_name: "capo_nova_act.types.workflow_definition_name.WorkflowDefinitionName",
        model_id: "capo_nova_act.types.model_id.ModelId",
        client_info: "capo_nova_act.types.client_info.ClientInfo",
        config_overrides: Optional[AsyncNovaActClientConfig] = None,
        client_token: Optional["capo_nova_act.types.client_token.ClientToken"] = None,
        log_group_name: Optional[
            "capo_nova_act.types.cloud_watch_log_group_name.CloudWatchLogGroupName"
        ] = None,
    ) -> "capo_nova_act.types.create_workflow_run_response.CreateWorkflowRunResponse":
        """<p>Creates a new execution instance of a workflow definition with specified parameters.</p>

        Args:
            workflow_definition_name (str): <p>The name of the workflow definition to execute.</p>
            model_id (str): <p>The ID of the AI model to use for workflow execution.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>
            log_group_name (str, optional): <p>The CloudWatch log group name for storing workflow execution logs.</p>
            client_info (capo_nova_act.types.client_info.ClientInfo): <p>Information about the client making the request, including compatibility version and SDK version.</p>

        Raises:
            capo_nova_act.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient permissions to perform this action.</p>
            capo_nova_act.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource.</p>
            capo_nova_act.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Please try again later.</p>
            capo_nova_act.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_nova_act.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please try again later.</p>
            capo_nova_act.errors.validation_exception.ValidationException: <p>The input parameters for the request are invalid.</p>
            capo_nova_act.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_nova_act.types.create_workflow_run_request.CreateWorkflowRunRequest]",
        ) -> AsyncOperationResponse[
            "capo_nova_act.types.create_workflow_run_response.CreateWorkflowRunResponse"
        ]:
            import capo_nova_act._operations.amazon_nova_agents_data_plane.create_workflow_run

            (
                output,
                http_response,
            ) = await capo_nova_act._operations.amazon_nova_agents_data_plane.create_workflow_run.async_create_workflow_run(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateWorkflowRun")
        )
        input_: capo_nova_act.types.create_workflow_run_request.CreateWorkflowRunRequest = {
            "workflow_definition_name": workflow_definition_name,
            "model_id": model_id,
            "client_info": client_info,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if log_group_name is not None:
            input_["log_group_name"] = log_group_name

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
        workflow_definition_name: "capo_nova_act.types.workflow_definition_name.WorkflowDefinitionName",
        workflow_run_id: "capo_nova_act.types.uuid_string.UuidString",
        config_overrides: Optional[AsyncNovaActClientConfig] = None,
    ) -> "capo_nova_act.types.get_workflow_run_response.GetWorkflowRunResponse":
        """<p>Retrieves the current state, configuration, and execution details of a workflow run.</p>

        Args:
            workflow_definition_name (str): <p>The name of the workflow definition containing the workflow run.</p>
            workflow_run_id (str): <p>The unique identifier of the workflow run to retrieve.</p>

        Raises:
            capo_nova_act.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient permissions to perform this action.</p>
            capo_nova_act.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource.</p>
            capo_nova_act.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Please try again later.</p>
            capo_nova_act.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_nova_act.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please try again later.</p>
            capo_nova_act.errors.validation_exception.ValidationException: <p>The input parameters for the request are invalid.</p>
            capo_nova_act.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_nova_act.types.get_workflow_run_request.GetWorkflowRunRequest]",
        ) -> AsyncOperationResponse[
            "capo_nova_act.types.get_workflow_run_response.GetWorkflowRunResponse"
        ]:
            import capo_nova_act._operations.amazon_nova_agents_data_plane.get_workflow_run

            (
                output,
                http_response,
            ) = await capo_nova_act._operations.amazon_nova_agents_data_plane.get_workflow_run.async_get_workflow_run(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetWorkflowRun")
        )
        input_: capo_nova_act.types.get_workflow_run_request.GetWorkflowRunRequest = {
            "workflow_definition_name": workflow_definition_name,
            "workflow_run_id": workflow_run_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_workflow_run(
        self,
        *,
        workflow_definition_name: "capo_nova_act.types.workflow_definition_name.WorkflowDefinitionName",
        workflow_run_id: "capo_nova_act.types.uuid_string.UuidString",
        status: "capo_nova_act.types.workflow_run_status.WorkflowRunStatus",
        config_overrides: Optional[AsyncNovaActClientConfig] = None,
    ) -> "capo_nova_act.types.update_workflow_run_response.UpdateWorkflowRunResponse":
        """<p>Updates the configuration or state of an active workflow run.</p>

        Args:
            workflow_definition_name (str): <p>The name of the workflow definition containing the workflow run.</p>
            workflow_run_id (str): <p>The unique identifier of the workflow run to update.</p>
            status (capo_nova_act.types.workflow_run_status.WorkflowRunStatus): <p>The new status to set for the workflow run.</p>

        Raises:
            capo_nova_act.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient permissions to perform this action.</p>
            capo_nova_act.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource.</p>
            capo_nova_act.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Please try again later.</p>
            capo_nova_act.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_nova_act.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please try again later.</p>
            capo_nova_act.errors.validation_exception.ValidationException: <p>The input parameters for the request are invalid.</p>
            capo_nova_act.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_nova_act.types.update_workflow_run_request.UpdateWorkflowRunRequest]",
        ) -> AsyncOperationResponse[
            "capo_nova_act.types.update_workflow_run_response.UpdateWorkflowRunResponse"
        ]:
            import capo_nova_act._operations.amazon_nova_agents_data_plane.update_workflow_run

            (
                output,
                http_response,
            ) = await capo_nova_act._operations.amazon_nova_agents_data_plane.update_workflow_run.async_update_workflow_run(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateWorkflowRun")
        )
        input_: capo_nova_act.types.update_workflow_run_request.UpdateWorkflowRunRequest = {
            "workflow_definition_name": workflow_definition_name,
            "workflow_run_id": workflow_run_id,
            "status": status,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_workflow_run(
        self,
        *,
        workflow_definition_name: "capo_nova_act.types.workflow_definition_name.WorkflowDefinitionName",
        workflow_run_id: "capo_nova_act.types.uuid_string.UuidString",
        config_overrides: Optional[AsyncNovaActClientConfig] = None,
    ) -> "capo_nova_act.types.delete_workflow_run_response.DeleteWorkflowRunResponse":
        """<p>Terminates and cleans up a workflow run, stopping all associated acts and sessions.</p>

        Args:
            workflow_definition_name (str): <p>The name of the workflow definition containing the workflow run.</p>
            workflow_run_id (str): <p>The unique identifier of the workflow run to delete.</p>

        Raises:
            capo_nova_act.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient permissions to perform this action.</p>
            capo_nova_act.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource.</p>
            capo_nova_act.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Please try again later.</p>
            capo_nova_act.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_nova_act.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please try again later.</p>
            capo_nova_act.errors.validation_exception.ValidationException: <p>The input parameters for the request are invalid.</p>
            capo_nova_act.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_nova_act.types.delete_workflow_run_request.DeleteWorkflowRunRequest]",
        ) -> AsyncOperationResponse[
            "capo_nova_act.types.delete_workflow_run_response.DeleteWorkflowRunResponse"
        ]:
            import capo_nova_act._operations.amazon_nova_agents_data_plane.delete_workflow_run

            (
                output,
                http_response,
            ) = await capo_nova_act._operations.amazon_nova_agents_data_plane.delete_workflow_run.async_delete_workflow_run(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteWorkflowRun")
        )
        input_: capo_nova_act.types.delete_workflow_run_request.DeleteWorkflowRunRequest = {
            "workflow_definition_name": workflow_definition_name,
            "workflow_run_id": workflow_run_id,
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
        workflow_definition_name: "capo_nova_act.types.workflow_definition_name.WorkflowDefinitionName",
        config_overrides: Optional[AsyncNovaActClientConfig] = None,
        max_results: Optional["capo_nova_act.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_nova_act.types.next_token.NextToken"] = None,
        sort_order: Optional["capo_nova_act.types.sort_order.SortOrder"] = None,
    ) -> "capo_nova_act.types.list_workflow_runs_response.ListWorkflowRunsResponse":
        """<p>Lists all workflow runs for a specific workflow definition with optional filtering and pagination.</p>

        Args:
            workflow_definition_name (str): <p>The name of the workflow definition to list workflow runs for.</p>
            max_results (int, optional): <p>The maximum number of workflow runs to return in a single response.</p>
            next_token (str, optional): <p>The token for retrieving the next page of results.</p>
            sort_order (capo_nova_act.types.sort_order.SortOrder, optional): <p>The sort order for the returned workflow runs (ascending or descending).</p>

        Raises:
            capo_nova_act.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient permissions to perform this action.</p>
            capo_nova_act.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource.</p>
            capo_nova_act.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Please try again later.</p>
            capo_nova_act.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_nova_act.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please try again later.</p>
            capo_nova_act.errors.validation_exception.ValidationException: <p>The input parameters for the request are invalid.</p>
            capo_nova_act.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_nova_act.types.list_workflow_runs_request.ListWorkflowRunsRequest]",
        ) -> AsyncOperationResponse[
            "capo_nova_act.types.list_workflow_runs_response.ListWorkflowRunsResponse"
        ]:
            import capo_nova_act._operations.amazon_nova_agents_data_plane.list_workflow_runs

            (
                output,
                http_response,
            ) = await capo_nova_act._operations.amazon_nova_agents_data_plane.list_workflow_runs.async_list_workflow_runs(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListWorkflowRuns")
        )
        input_: capo_nova_act.types.list_workflow_runs_request.ListWorkflowRunsRequest = {
            "workflow_definition_name": workflow_definition_name
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if sort_order is not None:
            input_["sort_order"] = sort_order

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
        workflow_definition_name: "capo_nova_act.types.workflow_definition_name.WorkflowDefinitionName",
        config_overrides: Optional[AsyncNovaActClientConfig] = None,
        max_results: Optional["capo_nova_act.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_nova_act.types.next_token.NextToken"] = None,
        sort_order: Optional["capo_nova_act.types.sort_order.SortOrder"] = None,
    ) -> "AsyncIterator[capo_nova_act.types.workflow_run_summary.WorkflowRunSummary]":
        _token = next_token
        while True:
            _response = await self.list_workflow_runs(
                config_overrides=config_overrides,
                workflow_definition_name=workflow_definition_name,
                max_results=max_results,
                next_token=_token,
                sort_order=sort_order,
            )
            _page = _resolve_path(_response, ("workflow_run_summaries",))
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
