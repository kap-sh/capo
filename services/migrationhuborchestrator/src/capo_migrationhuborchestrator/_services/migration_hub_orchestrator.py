"""Generated from Smithy shape ``com.amazonaws.migrationhuborchestrator#AWSMigrationHubOrchestrator``."""

import uuid
import warnings
from collections.abc import Iterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import BaseHandler, Client

import capo_migrationhuborchestrator._auth._signers
import capo_migrationhuborchestrator._auth._sigv4
from capo_migrationhuborchestrator._auth._identity import Credentials
from capo_migrationhuborchestrator._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_migrationhuborchestrator._auth._zapros_handler import AuthMiddleware
from capo_migrationhuborchestrator._pagination import resolve_path as _resolve_path
from capo_migrationhuborchestrator._resources.aws_migration_hub_orchestrator.migration_workflow import (
    MigrationWorkflow,
)
from capo_migrationhuborchestrator._resources.aws_migration_hub_orchestrator.migration_workflow_template import (
    MigrationWorkflowTemplate,
)
from capo_migrationhuborchestrator._resources.aws_migration_hub_orchestrator.plugin import (
    Plugin,
)
from capo_migrationhuborchestrator._resources.aws_migration_hub_orchestrator.template_step import (
    TemplateStep,
)
from capo_migrationhuborchestrator._resources.aws_migration_hub_orchestrator.template_step_group import (
    TemplateStepGroup,
)
from capo_migrationhuborchestrator._resources.aws_migration_hub_orchestrator.template_step_groups import (
    TemplateStepGroups,
)
from capo_migrationhuborchestrator._resources.aws_migration_hub_orchestrator.workflow_step import (
    WorkflowStep,
)
from capo_migrationhuborchestrator._resources.aws_migration_hub_orchestrator.workflow_step_group import (
    WorkflowStepGroup,
)
from capo_migrationhuborchestrator._services._aws_config import aws_config
from capo_migrationhuborchestrator._services._pipeline import (
    Interceptor,
    OperationLogging,
    OperationOptions,
    OperationRequest,
    OperationResponse,
    ThreadSafeRateLimiter,
    ThreadSafeRetryQuota,
    execute_pipeline,
    log_operation,
    rate_limit,
    retry,
)

if TYPE_CHECKING:
    import capo_migrationhuborchestrator.types.application_configuration_name
    import capo_migrationhuborchestrator.types.client_token
    import capo_migrationhuborchestrator.types.create_migration_workflow_request
    import capo_migrationhuborchestrator.types.create_migration_workflow_response
    import capo_migrationhuborchestrator.types.create_template_request
    import capo_migrationhuborchestrator.types.create_template_response
    import capo_migrationhuborchestrator.types.create_workflow_step_group_request
    import capo_migrationhuborchestrator.types.create_workflow_step_group_response
    import capo_migrationhuborchestrator.types.create_workflow_step_request
    import capo_migrationhuborchestrator.types.create_workflow_step_response
    import capo_migrationhuborchestrator.types.delete_migration_workflow_request
    import capo_migrationhuborchestrator.types.delete_migration_workflow_response
    import capo_migrationhuborchestrator.types.delete_template_request
    import capo_migrationhuborchestrator.types.delete_template_response
    import capo_migrationhuborchestrator.types.delete_workflow_step_group_request
    import capo_migrationhuborchestrator.types.delete_workflow_step_group_response
    import capo_migrationhuborchestrator.types.delete_workflow_step_request
    import capo_migrationhuborchestrator.types.delete_workflow_step_response
    import capo_migrationhuborchestrator.types.get_migration_workflow_request
    import capo_migrationhuborchestrator.types.get_migration_workflow_response
    import capo_migrationhuborchestrator.types.get_migration_workflow_template_request
    import capo_migrationhuborchestrator.types.get_migration_workflow_template_response
    import capo_migrationhuborchestrator.types.get_template_step_group_request
    import capo_migrationhuborchestrator.types.get_template_step_group_response
    import capo_migrationhuborchestrator.types.get_template_step_request
    import capo_migrationhuborchestrator.types.get_template_step_response
    import capo_migrationhuborchestrator.types.get_workflow_step_group_request
    import capo_migrationhuborchestrator.types.get_workflow_step_group_response
    import capo_migrationhuborchestrator.types.get_workflow_step_request
    import capo_migrationhuborchestrator.types.get_workflow_step_response
    import capo_migrationhuborchestrator.types.list_migration_workflow_templates_request
    import capo_migrationhuborchestrator.types.list_migration_workflow_templates_response
    import capo_migrationhuborchestrator.types.list_migration_workflows_request
    import capo_migrationhuborchestrator.types.list_migration_workflows_response
    import capo_migrationhuborchestrator.types.list_plugins_request
    import capo_migrationhuborchestrator.types.list_plugins_response
    import capo_migrationhuborchestrator.types.list_tags_for_resource_request
    import capo_migrationhuborchestrator.types.list_tags_for_resource_response
    import capo_migrationhuborchestrator.types.list_template_step_groups_request
    import capo_migrationhuborchestrator.types.list_template_step_groups_response
    import capo_migrationhuborchestrator.types.list_template_steps_request
    import capo_migrationhuborchestrator.types.list_template_steps_response
    import capo_migrationhuborchestrator.types.list_workflow_step_groups_request
    import capo_migrationhuborchestrator.types.list_workflow_step_groups_response
    import capo_migrationhuborchestrator.types.list_workflow_steps_request
    import capo_migrationhuborchestrator.types.list_workflow_steps_response
    import capo_migrationhuborchestrator.types.max_results
    import capo_migrationhuborchestrator.types.migration_workflow_description
    import capo_migrationhuborchestrator.types.migration_workflow_id
    import capo_migrationhuborchestrator.types.migration_workflow_name
    import capo_migrationhuborchestrator.types.migration_workflow_status_enum
    import capo_migrationhuborchestrator.types.migration_workflow_summary
    import capo_migrationhuborchestrator.types.next_token
    import capo_migrationhuborchestrator.types.plugin_summary
    import capo_migrationhuborchestrator.types.resource_arn
    import capo_migrationhuborchestrator.types.retry_workflow_step_request
    import capo_migrationhuborchestrator.types.retry_workflow_step_response
    import capo_migrationhuborchestrator.types.start_migration_workflow_request
    import capo_migrationhuborchestrator.types.start_migration_workflow_response
    import capo_migrationhuborchestrator.types.step_action_type
    import capo_migrationhuborchestrator.types.step_description
    import capo_migrationhuborchestrator.types.step_group_description
    import capo_migrationhuborchestrator.types.step_group_id
    import capo_migrationhuborchestrator.types.step_group_name
    import capo_migrationhuborchestrator.types.step_id
    import capo_migrationhuborchestrator.types.step_input_parameters
    import capo_migrationhuborchestrator.types.step_name
    import capo_migrationhuborchestrator.types.step_status
    import capo_migrationhuborchestrator.types.stop_migration_workflow_request
    import capo_migrationhuborchestrator.types.stop_migration_workflow_response
    import capo_migrationhuborchestrator.types.string_list
    import capo_migrationhuborchestrator.types.string_map
    import capo_migrationhuborchestrator.types.tag_key_list
    import capo_migrationhuborchestrator.types.tag_map
    import capo_migrationhuborchestrator.types.tag_resource_request
    import capo_migrationhuborchestrator.types.tag_resource_response
    import capo_migrationhuborchestrator.types.template_id
    import capo_migrationhuborchestrator.types.template_name
    import capo_migrationhuborchestrator.types.template_source
    import capo_migrationhuborchestrator.types.template_step_group_summary
    import capo_migrationhuborchestrator.types.template_step_summary
    import capo_migrationhuborchestrator.types.template_summary
    import capo_migrationhuborchestrator.types.untag_resource_request
    import capo_migrationhuborchestrator.types.untag_resource_response
    import capo_migrationhuborchestrator.types.update_migration_workflow_request
    import capo_migrationhuborchestrator.types.update_migration_workflow_response
    import capo_migrationhuborchestrator.types.update_template_request
    import capo_migrationhuborchestrator.types.update_template_response
    import capo_migrationhuborchestrator.types.update_workflow_step_group_request
    import capo_migrationhuborchestrator.types.update_workflow_step_group_response
    import capo_migrationhuborchestrator.types.update_workflow_step_request
    import capo_migrationhuborchestrator.types.update_workflow_step_response
    import capo_migrationhuborchestrator.types.workflow_step_automation_configuration
    import capo_migrationhuborchestrator.types.workflow_step_group_summary
    import capo_migrationhuborchestrator.types.workflow_step_output_list
    import capo_migrationhuborchestrator.types.workflow_step_summary


class MigrationHubOrchestratorClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[Interceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    region: str | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class MigrationHubOrchestratorClient:
    """A client for the ``MigrationHubOrchestrator`` service.

    Args:
        http_handler: HTTP handler for sending requests. If not provided, creates a default handler.
        operation_interceptors: Interceptors that wrap every operation call. If not provided, defaults to an empty list.
        retry_max_attempts: Maximum number of times to retry a failed operation. Defaults to 3.
        retry_mode: ``"standard"`` (the default) or ``"adaptive"``, which also slows the whole client down when the service throttles it.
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
        http_handler: BaseHandler | None = None,
        operation_interceptors: Iterable[Interceptor[Any, Any]] | None = None,
        retry_max_attempts: int | None = None,
        retry_mode: Literal["standard", "adaptive"] | None = None,
        region: str | None = None,
        use_dual_stack: bool | None = None,
        use_fips: bool | None = None,
        endpoint: str | None = None,
        credentials: Credentials | None = None,
        credentials_provider: CredentialsProvider | None = None,
        anonymous: bool | None = None,
    ):
        client = Client(http_handler)
        # The handler the user gave us, or the default one for this environment.
        # The SDK middlewares wrap it below, and the credential resolvers borrow
        # it for their one-off calls.
        raw_handler = client.handler
        self._client = client.wrap_with_middleware(lambda next: AuthMiddleware(next))
        # One retry quota for all of this client's operations.
        self._retry_quota = ThreadSafeRetryQuota()
        # One send-rate limiter too, used when retry_mode is adaptive.
        self._rate_limiter = ThreadSafeRateLimiter()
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
                Client(raw_handler), region=region
            )
        self._config = MigrationHubOrchestratorClientConfig(
            {
                "operation_interceptors": operation_interceptors or [],
                "retry_max_attempts": retry_max_attempts,
                "retry_mode": retry_mode,
                "region": region,
                "use_dual_stack": use_dual_stack,
                "use_fips": use_fips,
                "endpoint": endpoint,
                "credentials_provider": resolved_credentials_provider,
                "anonymous": anonymous,
            }
        )

        # resources
        self.migration_workflow = MigrationWorkflow(self)
        self.migration_workflow_template = MigrationWorkflowTemplate(self)
        self.plugin = Plugin(self)
        self.template_step = TemplateStep(self)
        self.template_step_group = TemplateStepGroup(self)
        self.template_step_groups = TemplateStepGroups(self)
        self.workflow_step = WorkflowStep(self)
        self.workflow_step_group = WorkflowStepGroup(self)

    def _operation_options(
        self,
        config_overrides: Optional[MigrationHubOrchestratorClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[Interceptor[Any, Any]], OperationOptions]:
        overrides: MigrationHubOrchestratorClientConfig = config_overrides or {}
        interceptors_: list[Interceptor[Any, Any]] = [
            *overrides.get(
                "operation_interceptors", self._config.get("operation_interceptors", [])
            ),
            aws_config(),
        ]
        if operation_logging is not None:
            interceptors_.append(log_operation(operation_logging))
        interceptors_.append(retry())
        interceptors_.append(rate_limit())
        options_: OperationOptions = OperationOptions(
            client=self._client,
            retry_quota=self._retry_quota,
            rate_limiter=self._rate_limiter,
            retry_max_attempts=overrides.get(
                "retry_max_attempts", self._config.get("retry_max_attempts")
            ),
            retry_mode=overrides.get("retry_mode", self._config.get("retry_mode")),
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

    def list_tags_for_resource(
        self,
        *,
        resource_arn: "capo_migrationhuborchestrator.types.resource_arn.ResourceArn",
        config_overrides: Optional[MigrationHubOrchestratorClientConfig] = None,
    ) -> "capo_migrationhuborchestrator.types.list_tags_for_resource_response.ListTagsForResourceResponse":
        """<p>List the tags added to a resource.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource.</p>

        Raises:
            capo_migrationhuborchestrator.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource is not available.</p>
            capo_migrationhuborchestrator.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_migrationhuborchestrator.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_migrationhuborchestrator.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> OperationResponse[
            "capo_migrationhuborchestrator.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            import capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.list_tags_for_resource

            output, http_response = (
                capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.list_tags_for_resource.list_tags_for_resource(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_migrationhuborchestrator.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
            "resource_arn": resource_arn
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def tag_resource(
        self,
        *,
        resource_arn: "capo_migrationhuborchestrator.types.resource_arn.ResourceArn",
        tags: "capo_migrationhuborchestrator.types.tag_map.TagMap",
        config_overrides: Optional[MigrationHubOrchestratorClientConfig] = None,
    ) -> (
        "capo_migrationhuborchestrator.types.tag_resource_response.TagResourceResponse"
    ):
        """<p>Tag a resource by specifying its Amazon Resource Name (ARN).</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource to which you want to add tags.</p>
            tags (dict[str, str]): <p>A collection of labels, in the form of key:value pairs, that apply to this resource.</p>

        Raises:
            capo_migrationhuborchestrator.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource is not available.</p>
            capo_migrationhuborchestrator.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_migrationhuborchestrator.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_migrationhuborchestrator.types.tag_resource_request.TagResourceRequest]",
        ) -> OperationResponse[
            "capo_migrationhuborchestrator.types.tag_resource_response.TagResourceResponse"
        ]:
            import capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.tag_resource

            output, http_response = (
                capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.tag_resource.tag_resource(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_migrationhuborchestrator.types.tag_resource_request.TagResourceRequest = {
            "resource_arn": resource_arn,
            "tags": tags,
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def untag_resource(
        self,
        *,
        resource_arn: "capo_migrationhuborchestrator.types.resource_arn.ResourceArn",
        tag_keys: "capo_migrationhuborchestrator.types.tag_key_list.TagKeyList",
        config_overrides: Optional[MigrationHubOrchestratorClientConfig] = None,
    ) -> "capo_migrationhuborchestrator.types.untag_resource_response.UntagResourceResponse":
        """<p>Deletes the tags for a resource.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource from which you want to remove tags.</p>
            tag_keys (list[str]): <p>One or more tag keys. Specify only the tag keys, not the tag values.</p>

        Raises:
            capo_migrationhuborchestrator.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource is not available.</p>
            capo_migrationhuborchestrator.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_migrationhuborchestrator.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_migrationhuborchestrator.types.untag_resource_request.UntagResourceRequest]",
        ) -> OperationResponse[
            "capo_migrationhuborchestrator.types.untag_resource_response.UntagResourceResponse"
        ]:
            import capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.untag_resource

            output, http_response = (
                capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.untag_resource.untag_resource(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_migrationhuborchestrator.types.untag_resource_request.UntagResourceRequest = {
            "resource_arn": resource_arn,
            "tag_keys": tag_keys,
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def create_workflow(
        self,
        *,
        name: str,
        template_id: str,
        input_parameters: "capo_migrationhuborchestrator.types.step_input_parameters.StepInputParameters",
        config_overrides: Optional[MigrationHubOrchestratorClientConfig] = None,
        description: Optional[str] = None,
        application_configuration_id: Optional[str] = None,
        step_targets: Optional[
            "capo_migrationhuborchestrator.types.string_list.StringList"
        ] = None,
        tags: Optional[
            "capo_migrationhuborchestrator.types.string_map.StringMap"
        ] = None,
    ) -> "capo_migrationhuborchestrator.types.create_migration_workflow_response.CreateMigrationWorkflowResponse":
        """<p>Create a workflow to orchestrate your migrations.</p>

        Args:
            name (str): <p>The name of the migration workflow.</p>
            description (str, optional): <p>The description of the migration workflow.</p>
            template_id (str): <p>The ID of the template.</p>
            application_configuration_id (str, optional): <p>The configuration ID of the application configured in Application Discovery Service.</p>
            input_parameters (dict[str, capo_migrationhuborchestrator.types.step_input.StepInput]): <p>The input parameters required to create a migration workflow.</p>
            step_targets (list[str], optional): <p>The servers on which a step will be run.</p>
            tags (dict[str, str], optional): <p>The tags to add on a migration workflow.</p>

        Raises:
            capo_migrationhuborchestrator.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_migrationhuborchestrator.errors.internal_server_exception.InternalServerException: <p>An internal error has occurred.</p>
            capo_migrationhuborchestrator.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_migrationhuborchestrator.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_migrationhuborchestrator.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_migrationhuborchestrator.types.create_migration_workflow_request.CreateMigrationWorkflowRequest]",
        ) -> OperationResponse[
            "capo_migrationhuborchestrator.types.create_migration_workflow_response.CreateMigrationWorkflowResponse"
        ]:
            import capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.create_workflow

            output, http_response = (
                capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.create_workflow.create_workflow(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_migrationhuborchestrator.types.create_migration_workflow_request.CreateMigrationWorkflowRequest",
        ) -> dict[str, Any]:
            import capo_migrationhuborchestrator.types.create_migration_workflow_request

            return capo_migrationhuborchestrator.types.create_migration_workflow_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_migrationhuborchestrator.types.create_migration_workflow_response.CreateMigrationWorkflowResponse",
        ) -> dict[str, Any]:
            import capo_migrationhuborchestrator.types.create_migration_workflow_response

            return capo_migrationhuborchestrator.types.create_migration_workflow_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreateWorkflow",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_migrationhuborchestrator.types.create_migration_workflow_request.CreateMigrationWorkflowRequest = {
            "name": name,
            "template_id": template_id,
            "input_parameters": input_parameters,
        }
        if description is not None:
            input_["description"] = description
        if application_configuration_id is not None:
            input_["application_configuration_id"] = application_configuration_id
        if step_targets is not None:
            input_["step_targets"] = step_targets
        if tags is not None:
            input_["tags"] = tags

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def get_workflow(
        self,
        *,
        id: "capo_migrationhuborchestrator.types.migration_workflow_id.MigrationWorkflowId",
        config_overrides: Optional[MigrationHubOrchestratorClientConfig] = None,
    ) -> "capo_migrationhuborchestrator.types.get_migration_workflow_response.GetMigrationWorkflowResponse":
        """<p>Get migration workflow.</p>

        Args:
            id (str): <p>The ID of the migration workflow.</p>

        Raises:
            capo_migrationhuborchestrator.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_migrationhuborchestrator.errors.internal_server_exception.InternalServerException: <p>An internal error has occurred.</p>
            capo_migrationhuborchestrator.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource is not available.</p>
            capo_migrationhuborchestrator.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_migrationhuborchestrator.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_migrationhuborchestrator.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_migrationhuborchestrator.types.get_migration_workflow_request.GetMigrationWorkflowRequest]",
        ) -> OperationResponse[
            "capo_migrationhuborchestrator.types.get_migration_workflow_response.GetMigrationWorkflowResponse"
        ]:
            import capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.get_workflow

            output, http_response = (
                capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.get_workflow.get_workflow(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_migrationhuborchestrator.types.get_migration_workflow_response.GetMigrationWorkflowResponse",
        ) -> dict[str, Any]:
            import capo_migrationhuborchestrator.types.get_migration_workflow_response

            return capo_migrationhuborchestrator.types.get_migration_workflow_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetWorkflow", redact_output=_redact_output),
        )
        input_: capo_migrationhuborchestrator.types.get_migration_workflow_request.GetMigrationWorkflowRequest = {
            "id": id
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def update_workflow(
        self,
        *,
        id: "capo_migrationhuborchestrator.types.migration_workflow_id.MigrationWorkflowId",
        config_overrides: Optional[MigrationHubOrchestratorClientConfig] = None,
        name: Optional[str] = None,
        description: Optional[str] = None,
        input_parameters: Optional[
            "capo_migrationhuborchestrator.types.step_input_parameters.StepInputParameters"
        ] = None,
        step_targets: Optional[
            "capo_migrationhuborchestrator.types.string_list.StringList"
        ] = None,
    ) -> "capo_migrationhuborchestrator.types.update_migration_workflow_response.UpdateMigrationWorkflowResponse":
        """<p>Update a migration workflow.</p>

        Args:
            id (str): <p>The ID of the migration workflow.</p>
            name (str, optional): <p>The name of the migration workflow.</p>
            description (str, optional): <p>The description of the migration workflow.</p>
            input_parameters (dict[str, capo_migrationhuborchestrator.types.step_input.StepInput], optional): <p>The input parameters required to update a migration workflow.</p>
            step_targets (list[str], optional): <p>The servers on which a step will be run.</p>

        Raises:
            capo_migrationhuborchestrator.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_migrationhuborchestrator.errors.internal_server_exception.InternalServerException: <p>An internal error has occurred.</p>
            capo_migrationhuborchestrator.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource is not available.</p>
            capo_migrationhuborchestrator.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_migrationhuborchestrator.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_migrationhuborchestrator.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_migrationhuborchestrator.types.update_migration_workflow_request.UpdateMigrationWorkflowRequest]",
        ) -> OperationResponse[
            "capo_migrationhuborchestrator.types.update_migration_workflow_response.UpdateMigrationWorkflowResponse"
        ]:
            import capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.update_workflow

            output, http_response = (
                capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.update_workflow.update_workflow(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_migrationhuborchestrator.types.update_migration_workflow_request.UpdateMigrationWorkflowRequest",
        ) -> dict[str, Any]:
            import capo_migrationhuborchestrator.types.update_migration_workflow_request

            return capo_migrationhuborchestrator.types.update_migration_workflow_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_migrationhuborchestrator.types.update_migration_workflow_response.UpdateMigrationWorkflowResponse",
        ) -> dict[str, Any]:
            import capo_migrationhuborchestrator.types.update_migration_workflow_response

            return capo_migrationhuborchestrator.types.update_migration_workflow_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "UpdateWorkflow",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_migrationhuborchestrator.types.update_migration_workflow_request.UpdateMigrationWorkflowRequest = {
            "id": id
        }
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description
        if input_parameters is not None:
            input_["input_parameters"] = input_parameters
        if step_targets is not None:
            input_["step_targets"] = step_targets

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def delete_workflow(
        self,
        *,
        id: "capo_migrationhuborchestrator.types.migration_workflow_id.MigrationWorkflowId",
        config_overrides: Optional[MigrationHubOrchestratorClientConfig] = None,
    ) -> "capo_migrationhuborchestrator.types.delete_migration_workflow_response.DeleteMigrationWorkflowResponse":
        """<p>Delete a migration workflow. You must pause a running workflow in Migration Hub Orchestrator console to delete it.</p>

        Args:
            id (str): <p>The ID of the migration workflow you want to delete.</p>

        Raises:
            capo_migrationhuborchestrator.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_migrationhuborchestrator.errors.internal_server_exception.InternalServerException: <p>An internal error has occurred.</p>
            capo_migrationhuborchestrator.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource is not available.</p>
            capo_migrationhuborchestrator.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_migrationhuborchestrator.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_migrationhuborchestrator.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_migrationhuborchestrator.types.delete_migration_workflow_request.DeleteMigrationWorkflowRequest]",
        ) -> OperationResponse[
            "capo_migrationhuborchestrator.types.delete_migration_workflow_response.DeleteMigrationWorkflowResponse"
        ]:
            import capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.delete_workflow

            output, http_response = (
                capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.delete_workflow.delete_workflow(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteWorkflow")
        )
        input_: capo_migrationhuborchestrator.types.delete_migration_workflow_request.DeleteMigrationWorkflowRequest = {
            "id": id
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def list_workflows(
        self,
        *,
        config_overrides: Optional[MigrationHubOrchestratorClientConfig] = None,
        max_results: Optional[
            "capo_migrationhuborchestrator.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_migrationhuborchestrator.types.next_token.NextToken"
        ] = None,
        template_id: Optional[
            "capo_migrationhuborchestrator.types.template_id.TemplateId"
        ] = None,
        ads_application_configuration_name: Optional[
            "capo_migrationhuborchestrator.types.application_configuration_name.ApplicationConfigurationName"
        ] = None,
        status: Optional[
            "capo_migrationhuborchestrator.types.migration_workflow_status_enum.MigrationWorkflowStatusEnum"
        ] = None,
        name: Optional[str] = None,
    ) -> "capo_migrationhuborchestrator.types.list_migration_workflows_response.ListMigrationWorkflowsResponse":
        """<p>List the migration workflows.</p>

        Args:
            max_results (int, optional): <p>The maximum number of results that can be returned.</p>
            next_token (str, optional): <p>The pagination token.</p>
            template_id (str, optional): <p>The ID of the template.</p>
            ads_application_configuration_name (str, optional): <p>The name of the application configured in Application Discovery Service.</p>
            status (str, optional): <p>The status of the migration workflow.</p>
            name (str, optional): <p>The name of the migration workflow.</p>

        Raises:
            capo_migrationhuborchestrator.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_migrationhuborchestrator.errors.internal_server_exception.InternalServerException: <p>An internal error has occurred.</p>
            capo_migrationhuborchestrator.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource is not available.</p>
            capo_migrationhuborchestrator.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_migrationhuborchestrator.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_migrationhuborchestrator.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_migrationhuborchestrator.types.list_migration_workflows_request.ListMigrationWorkflowsRequest]",
        ) -> OperationResponse[
            "capo_migrationhuborchestrator.types.list_migration_workflows_response.ListMigrationWorkflowsResponse"
        ]:
            import capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.list_workflows

            output, http_response = (
                capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.list_workflows.list_workflows(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListWorkflows")
        )
        input_: capo_migrationhuborchestrator.types.list_migration_workflows_request.ListMigrationWorkflowsRequest = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if template_id is not None:
            input_["template_id"] = template_id
        if ads_application_configuration_name is not None:
            input_["ads_application_configuration_name"] = (
                ads_application_configuration_name
            )
        if status is not None:
            input_["status"] = status
        if name is not None:
            input_["name"] = name

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def iter_list_workflows(
        self,
        *,
        config_overrides: Optional[MigrationHubOrchestratorClientConfig] = None,
        max_results: Optional[
            "capo_migrationhuborchestrator.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_migrationhuborchestrator.types.next_token.NextToken"
        ] = None,
        template_id: Optional[
            "capo_migrationhuborchestrator.types.template_id.TemplateId"
        ] = None,
        ads_application_configuration_name: Optional[
            "capo_migrationhuborchestrator.types.application_configuration_name.ApplicationConfigurationName"
        ] = None,
        status: Optional[
            "capo_migrationhuborchestrator.types.migration_workflow_status_enum.MigrationWorkflowStatusEnum"
        ] = None,
        name: Optional[str] = None,
    ) -> "Iterator[capo_migrationhuborchestrator.types.migration_workflow_summary.MigrationWorkflowSummary]":
        _token = next_token
        while True:
            _response = self.list_workflows(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
                template_id=template_id,
                ads_application_configuration_name=ads_application_configuration_name,
                status=status,
                name=name,
            )
            _page = _resolve_path(_response, ("migration_workflow_summary",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    def start_workflow(
        self,
        *,
        id: "capo_migrationhuborchestrator.types.migration_workflow_id.MigrationWorkflowId",
        config_overrides: Optional[MigrationHubOrchestratorClientConfig] = None,
    ) -> "capo_migrationhuborchestrator.types.start_migration_workflow_response.StartMigrationWorkflowResponse":
        """<p>Start a migration workflow.</p>

        Args:
            id (str): <p>The ID of the migration workflow.</p>

        Raises:
            capo_migrationhuborchestrator.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_migrationhuborchestrator.errors.internal_server_exception.InternalServerException: <p>An internal error has occurred.</p>
            capo_migrationhuborchestrator.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource is not available.</p>
            capo_migrationhuborchestrator.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_migrationhuborchestrator.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_migrationhuborchestrator.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_migrationhuborchestrator.types.start_migration_workflow_request.StartMigrationWorkflowRequest]",
        ) -> OperationResponse[
            "capo_migrationhuborchestrator.types.start_migration_workflow_response.StartMigrationWorkflowResponse"
        ]:
            import capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.start_workflow

            output, http_response = (
                capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.start_workflow.start_workflow(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartWorkflow")
        )
        input_: capo_migrationhuborchestrator.types.start_migration_workflow_request.StartMigrationWorkflowRequest = {
            "id": id
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def stop_workflow(
        self,
        *,
        id: "capo_migrationhuborchestrator.types.migration_workflow_id.MigrationWorkflowId",
        config_overrides: Optional[MigrationHubOrchestratorClientConfig] = None,
    ) -> "capo_migrationhuborchestrator.types.stop_migration_workflow_response.StopMigrationWorkflowResponse":
        """<p>Stop an ongoing migration workflow.</p>

        Args:
            id (str): <p>The ID of the migration workflow.</p>

        Raises:
            capo_migrationhuborchestrator.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_migrationhuborchestrator.errors.internal_server_exception.InternalServerException: <p>An internal error has occurred.</p>
            capo_migrationhuborchestrator.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource is not available.</p>
            capo_migrationhuborchestrator.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_migrationhuborchestrator.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_migrationhuborchestrator.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_migrationhuborchestrator.types.stop_migration_workflow_request.StopMigrationWorkflowRequest]",
        ) -> OperationResponse[
            "capo_migrationhuborchestrator.types.stop_migration_workflow_response.StopMigrationWorkflowResponse"
        ]:
            import capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.stop_workflow

            output, http_response = (
                capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.stop_workflow.stop_workflow(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StopWorkflow")
        )
        input_: capo_migrationhuborchestrator.types.stop_migration_workflow_request.StopMigrationWorkflowRequest = {
            "id": id
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def create_template(
        self,
        *,
        template_name: str,
        template_source: "capo_migrationhuborchestrator.types.template_source.TemplateSource",
        config_overrides: Optional[MigrationHubOrchestratorClientConfig] = None,
        template_description: Optional[str] = None,
        client_token: Optional[
            "capo_migrationhuborchestrator.types.client_token.ClientToken"
        ] = None,
        tags: Optional["capo_migrationhuborchestrator.types.tag_map.TagMap"] = None,
    ) -> "capo_migrationhuborchestrator.types.create_template_response.CreateTemplateResponse":
        """<p>Creates a migration workflow template.</p>

        Args:
            template_name (str): <p>The name of the migration workflow template.</p>
            template_description (str, optional): <p>A description of the migration workflow template.</p>
            template_source (capo_migrationhuborchestrator.types.template_source.TemplateSource): <p>The source of the migration workflow template.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see <a href="https://smithy.io/2.0/spec/behavior-traits.html#idempotencytoken-trait">Idempotency</a> in the Smithy documentation.</p>
            tags (dict[str, str], optional): <p>The tags to add to the migration workflow template.</p>

        Raises:
            capo_migrationhuborchestrator.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_migrationhuborchestrator.errors.conflict_exception.ConflictException: <p>This exception is thrown when an attempt to update or delete a resource would cause an inconsistent state.</p>
            capo_migrationhuborchestrator.errors.internal_server_exception.InternalServerException: <p>An internal error has occurred.</p>
            capo_migrationhuborchestrator.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_migrationhuborchestrator.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_migrationhuborchestrator.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_migrationhuborchestrator.types.create_template_request.CreateTemplateRequest]",
        ) -> OperationResponse[
            "capo_migrationhuborchestrator.types.create_template_response.CreateTemplateResponse"
        ]:
            import capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.create_template

            output, http_response = (
                capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.create_template.create_template(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateTemplate")
        )
        input_: capo_migrationhuborchestrator.types.create_template_request.CreateTemplateRequest = {
            "template_name": template_name,
            "template_source": template_source,
        }
        if template_description is not None:
            input_["template_description"] = template_description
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

    def get_template(
        self,
        *,
        id: "capo_migrationhuborchestrator.types.template_id.TemplateId",
        config_overrides: Optional[MigrationHubOrchestratorClientConfig] = None,
    ) -> "capo_migrationhuborchestrator.types.get_migration_workflow_template_response.GetMigrationWorkflowTemplateResponse":
        """<p>Get the template you want to use for creating a migration workflow.</p>

        Args:
            id (str): <p>The ID of the template.</p>

        Raises:
            capo_migrationhuborchestrator.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_migrationhuborchestrator.errors.internal_server_exception.InternalServerException: <p>An internal error has occurred.</p>
            capo_migrationhuborchestrator.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource is not available.</p>
            capo_migrationhuborchestrator.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_migrationhuborchestrator.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_migrationhuborchestrator.types.get_migration_workflow_template_request.GetMigrationWorkflowTemplateRequest]",
        ) -> OperationResponse[
            "capo_migrationhuborchestrator.types.get_migration_workflow_template_response.GetMigrationWorkflowTemplateResponse"
        ]:
            import capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.get_template

            output, http_response = (
                capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.get_template.get_template(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTemplate")
        )
        input_: capo_migrationhuborchestrator.types.get_migration_workflow_template_request.GetMigrationWorkflowTemplateRequest = {
            "id": id
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def update_template(
        self,
        *,
        id: "capo_migrationhuborchestrator.types.template_id.TemplateId",
        config_overrides: Optional[MigrationHubOrchestratorClientConfig] = None,
        template_name: Optional[str] = None,
        template_description: Optional[str] = None,
        client_token: Optional[
            "capo_migrationhuborchestrator.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_migrationhuborchestrator.types.update_template_response.UpdateTemplateResponse":
        """<p>Updates a migration workflow template.</p>

        Args:
            id (str): <p>The ID of the request to update a migration workflow template.</p>
            template_name (str, optional): <p>The name of the migration workflow template to update.</p>
            template_description (str, optional): <p>The description of the migration workflow template to update.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>

        Raises:
            capo_migrationhuborchestrator.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_migrationhuborchestrator.errors.internal_server_exception.InternalServerException: <p>An internal error has occurred.</p>
            capo_migrationhuborchestrator.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource is not available.</p>
            capo_migrationhuborchestrator.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_migrationhuborchestrator.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_migrationhuborchestrator.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_migrationhuborchestrator.types.update_template_request.UpdateTemplateRequest]",
        ) -> OperationResponse[
            "capo_migrationhuborchestrator.types.update_template_response.UpdateTemplateResponse"
        ]:
            import capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.update_template

            output, http_response = (
                capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.update_template.update_template(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateTemplate")
        )
        input_: capo_migrationhuborchestrator.types.update_template_request.UpdateTemplateRequest = {
            "id": id
        }
        if template_name is not None:
            input_["template_name"] = template_name
        if template_description is not None:
            input_["template_description"] = template_description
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

    def delete_template(
        self,
        *,
        id: "capo_migrationhuborchestrator.types.template_id.TemplateId",
        config_overrides: Optional[MigrationHubOrchestratorClientConfig] = None,
    ) -> "capo_migrationhuborchestrator.types.delete_template_response.DeleteTemplateResponse":
        """<p>Deletes a migration workflow template.</p>

        Args:
            id (str): <p>The ID of the request to delete a migration workflow template.</p>

        Raises:
            capo_migrationhuborchestrator.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_migrationhuborchestrator.errors.internal_server_exception.InternalServerException: <p>An internal error has occurred.</p>
            capo_migrationhuborchestrator.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource is not available.</p>
            capo_migrationhuborchestrator.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_migrationhuborchestrator.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_migrationhuborchestrator.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_migrationhuborchestrator.types.delete_template_request.DeleteTemplateRequest]",
        ) -> OperationResponse[
            "capo_migrationhuborchestrator.types.delete_template_response.DeleteTemplateResponse"
        ]:
            import capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.delete_template

            output, http_response = (
                capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.delete_template.delete_template(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteTemplate")
        )
        input_: capo_migrationhuborchestrator.types.delete_template_request.DeleteTemplateRequest = {
            "id": id
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def list_templates(
        self,
        *,
        config_overrides: Optional[MigrationHubOrchestratorClientConfig] = None,
        max_results: Optional[
            "capo_migrationhuborchestrator.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_migrationhuborchestrator.types.next_token.NextToken"
        ] = None,
        name: Optional[
            "capo_migrationhuborchestrator.types.template_name.TemplateName"
        ] = None,
    ) -> "capo_migrationhuborchestrator.types.list_migration_workflow_templates_response.ListMigrationWorkflowTemplatesResponse":
        """<p>List the templates available in Migration Hub Orchestrator to create a migration workflow.</p>

        Args:
            max_results (int, optional): <p>The maximum number of results that can be returned.</p>
            next_token (str, optional): <p>The pagination token.</p>
            name (str, optional): <p>The name of the template.</p>

        Raises:
            capo_migrationhuborchestrator.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_migrationhuborchestrator.errors.internal_server_exception.InternalServerException: <p>An internal error has occurred.</p>
            capo_migrationhuborchestrator.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_migrationhuborchestrator.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_migrationhuborchestrator.types.list_migration_workflow_templates_request.ListMigrationWorkflowTemplatesRequest]",
        ) -> OperationResponse[
            "capo_migrationhuborchestrator.types.list_migration_workflow_templates_response.ListMigrationWorkflowTemplatesResponse"
        ]:
            import capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.list_templates

            output, http_response = (
                capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.list_templates.list_templates(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTemplates")
        )
        input_: capo_migrationhuborchestrator.types.list_migration_workflow_templates_request.ListMigrationWorkflowTemplatesRequest = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if name is not None:
            input_["name"] = name

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def iter_list_templates(
        self,
        *,
        config_overrides: Optional[MigrationHubOrchestratorClientConfig] = None,
        max_results: Optional[
            "capo_migrationhuborchestrator.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_migrationhuborchestrator.types.next_token.NextToken"
        ] = None,
        name: Optional[
            "capo_migrationhuborchestrator.types.template_name.TemplateName"
        ] = None,
    ) -> (
        "Iterator[capo_migrationhuborchestrator.types.template_summary.TemplateSummary]"
    ):
        _token = next_token
        while True:
            _response = self.list_templates(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
                name=name,
            )
            _page = _resolve_path(_response, ("template_summary",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    def list_plugins(
        self,
        *,
        config_overrides: Optional[MigrationHubOrchestratorClientConfig] = None,
        max_results: Optional[
            "capo_migrationhuborchestrator.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_migrationhuborchestrator.types.next_token.NextToken"
        ] = None,
    ) -> (
        "capo_migrationhuborchestrator.types.list_plugins_response.ListPluginsResponse"
    ):
        """<p>List AWS Migration Hub Orchestrator plugins.</p>

        Args:
            max_results (int, optional): <p>The maximum number of plugins that can be returned.</p>
            next_token (str, optional): <p>The pagination token.</p>

        Raises:
            capo_migrationhuborchestrator.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_migrationhuborchestrator.errors.internal_server_exception.InternalServerException: <p>An internal error has occurred.</p>
            capo_migrationhuborchestrator.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_migrationhuborchestrator.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_migrationhuborchestrator.types.list_plugins_request.ListPluginsRequest]",
        ) -> OperationResponse[
            "capo_migrationhuborchestrator.types.list_plugins_response.ListPluginsResponse"
        ]:
            import capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.list_plugins

            output, http_response = (
                capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.list_plugins.list_plugins(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListPlugins")
        )
        input_: capo_migrationhuborchestrator.types.list_plugins_request.ListPluginsRequest = {}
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

    def iter_list_plugins(
        self,
        *,
        config_overrides: Optional[MigrationHubOrchestratorClientConfig] = None,
        max_results: Optional[
            "capo_migrationhuborchestrator.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_migrationhuborchestrator.types.next_token.NextToken"
        ] = None,
    ) -> "Iterator[capo_migrationhuborchestrator.types.plugin_summary.PluginSummary]":
        _token = next_token
        while True:
            _response = self.list_plugins(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("plugins",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    def get_template_step(
        self,
        *,
        id: "capo_migrationhuborchestrator.types.step_id.StepId",
        template_id: "capo_migrationhuborchestrator.types.template_id.TemplateId",
        step_group_id: "capo_migrationhuborchestrator.types.step_group_id.StepGroupId",
        config_overrides: Optional[MigrationHubOrchestratorClientConfig] = None,
    ) -> "capo_migrationhuborchestrator.types.get_template_step_response.GetTemplateStepResponse":
        """<p>Get a specific step in a template.</p>

        Args:
            id (str): <p>The ID of the step.</p>
            template_id (str): <p>The ID of the template.</p>
            step_group_id (str): <p>The ID of the step group.</p>

        Raises:
            capo_migrationhuborchestrator.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_migrationhuborchestrator.errors.internal_server_exception.InternalServerException: <p>An internal error has occurred.</p>
            capo_migrationhuborchestrator.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource is not available.</p>
            capo_migrationhuborchestrator.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_migrationhuborchestrator.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_migrationhuborchestrator.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_migrationhuborchestrator.types.get_template_step_request.GetTemplateStepRequest]",
        ) -> OperationResponse[
            "capo_migrationhuborchestrator.types.get_template_step_response.GetTemplateStepResponse"
        ]:
            import capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.get_template_step

            output, http_response = (
                capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.get_template_step.get_template_step(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTemplateStep")
        )
        input_: capo_migrationhuborchestrator.types.get_template_step_request.GetTemplateStepRequest = {
            "id": id,
            "template_id": template_id,
            "step_group_id": step_group_id,
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def list_template_steps(
        self,
        *,
        template_id: "capo_migrationhuborchestrator.types.template_id.TemplateId",
        step_group_id: "capo_migrationhuborchestrator.types.step_group_id.StepGroupId",
        config_overrides: Optional[MigrationHubOrchestratorClientConfig] = None,
        max_results: Optional[
            "capo_migrationhuborchestrator.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_migrationhuborchestrator.types.next_token.NextToken"
        ] = None,
    ) -> "capo_migrationhuborchestrator.types.list_template_steps_response.ListTemplateStepsResponse":
        """<p>List the steps in a template.</p>

        Args:
            max_results (int, optional): <p>The maximum number of results that can be returned.</p>
            next_token (str, optional): <p>The pagination token.</p>
            template_id (str): <p>The ID of the template.</p>
            step_group_id (str): <p>The ID of the step group.</p>

        Raises:
            capo_migrationhuborchestrator.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_migrationhuborchestrator.errors.internal_server_exception.InternalServerException: <p>An internal error has occurred.</p>
            capo_migrationhuborchestrator.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource is not available.</p>
            capo_migrationhuborchestrator.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_migrationhuborchestrator.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_migrationhuborchestrator.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_migrationhuborchestrator.types.list_template_steps_request.ListTemplateStepsRequest]",
        ) -> OperationResponse[
            "capo_migrationhuborchestrator.types.list_template_steps_response.ListTemplateStepsResponse"
        ]:
            import capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.list_template_steps

            output, http_response = (
                capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.list_template_steps.list_template_steps(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTemplateSteps")
        )
        input_: capo_migrationhuborchestrator.types.list_template_steps_request.ListTemplateStepsRequest = {
            "template_id": template_id,
            "step_group_id": step_group_id,
        }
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

    def iter_list_template_steps(
        self,
        *,
        template_id: "capo_migrationhuborchestrator.types.template_id.TemplateId",
        step_group_id: "capo_migrationhuborchestrator.types.step_group_id.StepGroupId",
        config_overrides: Optional[MigrationHubOrchestratorClientConfig] = None,
        max_results: Optional[
            "capo_migrationhuborchestrator.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_migrationhuborchestrator.types.next_token.NextToken"
        ] = None,
    ) -> "Iterator[capo_migrationhuborchestrator.types.template_step_summary.TemplateStepSummary]":
        _token = next_token
        while True:
            _response = self.list_template_steps(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
                template_id=template_id,
                step_group_id=step_group_id,
            )
            _page = _resolve_path(_response, ("template_step_summary_list",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    def get_template_step_group(
        self,
        *,
        template_id: "capo_migrationhuborchestrator.types.template_id.TemplateId",
        id: "capo_migrationhuborchestrator.types.step_group_id.StepGroupId",
        config_overrides: Optional[MigrationHubOrchestratorClientConfig] = None,
    ) -> "capo_migrationhuborchestrator.types.get_template_step_group_response.GetTemplateStepGroupResponse":
        """<p>Get a step group in a template.</p>

        Args:
            template_id (str): <p>The ID of the template.</p>
            id (str): <p>The ID of the step group.</p>

        Raises:
            capo_migrationhuborchestrator.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_migrationhuborchestrator.errors.internal_server_exception.InternalServerException: <p>An internal error has occurred.</p>
            capo_migrationhuborchestrator.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource is not available.</p>
            capo_migrationhuborchestrator.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_migrationhuborchestrator.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_migrationhuborchestrator.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_migrationhuborchestrator.types.get_template_step_group_request.GetTemplateStepGroupRequest]",
        ) -> OperationResponse[
            "capo_migrationhuborchestrator.types.get_template_step_group_response.GetTemplateStepGroupResponse"
        ]:
            import capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.get_template_step_group

            output, http_response = (
                capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.get_template_step_group.get_template_step_group(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTemplateStepGroup")
        )
        input_: capo_migrationhuborchestrator.types.get_template_step_group_request.GetTemplateStepGroupRequest = {
            "template_id": template_id,
            "id": id,
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def list_template_step_groups(
        self,
        *,
        template_id: "capo_migrationhuborchestrator.types.template_id.TemplateId",
        config_overrides: Optional[MigrationHubOrchestratorClientConfig] = None,
        max_results: Optional[
            "capo_migrationhuborchestrator.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_migrationhuborchestrator.types.next_token.NextToken"
        ] = None,
    ) -> "capo_migrationhuborchestrator.types.list_template_step_groups_response.ListTemplateStepGroupsResponse":
        """<p>List the step groups in a template.</p>

        Args:
            max_results (int, optional): <p>The maximum number of results that can be returned.</p>
            next_token (str, optional): <p>The pagination token.</p>
            template_id (str): <p>The ID of the template.</p>

        Raises:
            capo_migrationhuborchestrator.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_migrationhuborchestrator.errors.internal_server_exception.InternalServerException: <p>An internal error has occurred.</p>
            capo_migrationhuborchestrator.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource is not available.</p>
            capo_migrationhuborchestrator.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_migrationhuborchestrator.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_migrationhuborchestrator.types.list_template_step_groups_request.ListTemplateStepGroupsRequest]",
        ) -> OperationResponse[
            "capo_migrationhuborchestrator.types.list_template_step_groups_response.ListTemplateStepGroupsResponse"
        ]:
            import capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.list_template_step_groups

            output, http_response = (
                capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.list_template_step_groups.list_template_step_groups(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTemplateStepGroups")
        )
        input_: capo_migrationhuborchestrator.types.list_template_step_groups_request.ListTemplateStepGroupsRequest = {
            "template_id": template_id
        }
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

    def iter_list_template_step_groups(
        self,
        *,
        template_id: "capo_migrationhuborchestrator.types.template_id.TemplateId",
        config_overrides: Optional[MigrationHubOrchestratorClientConfig] = None,
        max_results: Optional[
            "capo_migrationhuborchestrator.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_migrationhuborchestrator.types.next_token.NextToken"
        ] = None,
    ) -> "Iterator[capo_migrationhuborchestrator.types.template_step_group_summary.TemplateStepGroupSummary]":
        _token = next_token
        while True:
            _response = self.list_template_step_groups(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
                template_id=template_id,
            )
            _page = _resolve_path(_response, ("template_step_group_summary",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    def create_workflow_step(
        self,
        *,
        name: "capo_migrationhuborchestrator.types.migration_workflow_name.MigrationWorkflowName",
        step_group_id: "capo_migrationhuborchestrator.types.step_group_id.StepGroupId",
        workflow_id: "capo_migrationhuborchestrator.types.migration_workflow_id.MigrationWorkflowId",
        step_action_type: "capo_migrationhuborchestrator.types.step_action_type.StepActionType",
        config_overrides: Optional[MigrationHubOrchestratorClientConfig] = None,
        description: Optional[
            "capo_migrationhuborchestrator.types.migration_workflow_description.MigrationWorkflowDescription"
        ] = None,
        workflow_step_automation_configuration: Optional[
            "capo_migrationhuborchestrator.types.workflow_step_automation_configuration.WorkflowStepAutomationConfiguration"
        ] = None,
        step_target: Optional[
            "capo_migrationhuborchestrator.types.string_list.StringList"
        ] = None,
        outputs: Optional[
            "capo_migrationhuborchestrator.types.workflow_step_output_list.WorkflowStepOutputList"
        ] = None,
        previous: Optional[
            "capo_migrationhuborchestrator.types.string_list.StringList"
        ] = None,
        next: Optional[
            "capo_migrationhuborchestrator.types.string_list.StringList"
        ] = None,
    ) -> "capo_migrationhuborchestrator.types.create_workflow_step_response.CreateWorkflowStepResponse":
        """<p>Create a step in the migration workflow.</p>

        Args:
            name (str): <p>The name of the step.</p>
            step_group_id (str): <p>The ID of the step group.</p>
            workflow_id (str): <p>The ID of the migration workflow.</p>
            step_action_type (str): <p>The action type of the step. You must run and update the status of a manual step for the workflow to continue after the completion of the step.</p>
            description (str, optional): <p>The description of the step.</p>
            workflow_step_automation_configuration (capo_migrationhuborchestrator.types.workflow_step_automation_configuration.WorkflowStepAutomationConfiguration, optional): <p>The custom script to run tests on source or target environments.</p>
            step_target (list[str], optional): <p>The servers on which a step will be run.</p>
            outputs (list[capo_migrationhuborchestrator.types.workflow_step_output.WorkflowStepOutput], optional): <p>The key value pairs added for the expected output.</p>
            previous (list[str], optional): <p>The previous step.</p>
            next (list[str], optional): <p>The next step.</p>

        Raises:
            capo_migrationhuborchestrator.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_migrationhuborchestrator.errors.internal_server_exception.InternalServerException: <p>An internal error has occurred.</p>
            capo_migrationhuborchestrator.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_migrationhuborchestrator.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_migrationhuborchestrator.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_migrationhuborchestrator.types.create_workflow_step_request.CreateWorkflowStepRequest]",
        ) -> OperationResponse[
            "capo_migrationhuborchestrator.types.create_workflow_step_response.CreateWorkflowStepResponse"
        ]:
            import capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.create_workflow_step

            output, http_response = (
                capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.create_workflow_step.create_workflow_step(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateWorkflowStep")
        )
        input_: capo_migrationhuborchestrator.types.create_workflow_step_request.CreateWorkflowStepRequest = {
            "name": name,
            "step_group_id": step_group_id,
            "workflow_id": workflow_id,
            "step_action_type": step_action_type,
        }
        if description is not None:
            input_["description"] = description
        if workflow_step_automation_configuration is not None:
            input_["workflow_step_automation_configuration"] = (
                workflow_step_automation_configuration
            )
        if step_target is not None:
            input_["step_target"] = step_target
        if outputs is not None:
            input_["outputs"] = outputs
        if previous is not None:
            input_["previous"] = previous
        if next is not None:
            input_["next"] = next

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def get_workflow_step(
        self,
        *,
        workflow_id: "capo_migrationhuborchestrator.types.migration_workflow_id.MigrationWorkflowId",
        step_group_id: "capo_migrationhuborchestrator.types.step_group_id.StepGroupId",
        id: "capo_migrationhuborchestrator.types.step_id.StepId",
        config_overrides: Optional[MigrationHubOrchestratorClientConfig] = None,
    ) -> "capo_migrationhuborchestrator.types.get_workflow_step_response.GetWorkflowStepResponse":
        """<p>Get a step in the migration workflow.</p>

        Args:
            workflow_id (str): <p>The ID of the migration workflow.</p>
            step_group_id (str): <p>The ID of the step group.</p>
            id (str): <p>The ID of the step.</p>

        Raises:
            capo_migrationhuborchestrator.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_migrationhuborchestrator.errors.internal_server_exception.InternalServerException: <p>An internal error has occurred.</p>
            capo_migrationhuborchestrator.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource is not available.</p>
            capo_migrationhuborchestrator.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_migrationhuborchestrator.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_migrationhuborchestrator.types.get_workflow_step_request.GetWorkflowStepRequest]",
        ) -> OperationResponse[
            "capo_migrationhuborchestrator.types.get_workflow_step_response.GetWorkflowStepResponse"
        ]:
            import capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.get_workflow_step

            output, http_response = (
                capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.get_workflow_step.get_workflow_step(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetWorkflowStep")
        )
        input_: capo_migrationhuborchestrator.types.get_workflow_step_request.GetWorkflowStepRequest = {
            "workflow_id": workflow_id,
            "step_group_id": step_group_id,
            "id": id,
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def update_workflow_step(
        self,
        *,
        id: "capo_migrationhuborchestrator.types.step_id.StepId",
        step_group_id: "capo_migrationhuborchestrator.types.step_group_id.StepGroupId",
        workflow_id: "capo_migrationhuborchestrator.types.migration_workflow_id.MigrationWorkflowId",
        config_overrides: Optional[MigrationHubOrchestratorClientConfig] = None,
        name: Optional["capo_migrationhuborchestrator.types.step_name.StepName"] = None,
        description: Optional[
            "capo_migrationhuborchestrator.types.step_description.StepDescription"
        ] = None,
        step_action_type: Optional[
            "capo_migrationhuborchestrator.types.step_action_type.StepActionType"
        ] = None,
        workflow_step_automation_configuration: Optional[
            "capo_migrationhuborchestrator.types.workflow_step_automation_configuration.WorkflowStepAutomationConfiguration"
        ] = None,
        step_target: Optional[
            "capo_migrationhuborchestrator.types.string_list.StringList"
        ] = None,
        outputs: Optional[
            "capo_migrationhuborchestrator.types.workflow_step_output_list.WorkflowStepOutputList"
        ] = None,
        previous: Optional[
            "capo_migrationhuborchestrator.types.string_list.StringList"
        ] = None,
        next: Optional[
            "capo_migrationhuborchestrator.types.string_list.StringList"
        ] = None,
        status: Optional[
            "capo_migrationhuborchestrator.types.step_status.StepStatus"
        ] = None,
    ) -> "capo_migrationhuborchestrator.types.update_workflow_step_response.UpdateWorkflowStepResponse":
        """<p>Update a step in a migration workflow.</p>

        Args:
            id (str): <p>The ID of the step.</p>
            step_group_id (str): <p>The ID of the step group.</p>
            workflow_id (str): <p>The ID of the migration workflow.</p>
            name (str, optional): <p>The name of the step.</p>
            description (str, optional): <p>The description of the step.</p>
            step_action_type (str, optional): <p>The action type of the step. You must run and update the status of a manual step for the workflow to continue after the completion of the step.</p>
            workflow_step_automation_configuration (capo_migrationhuborchestrator.types.workflow_step_automation_configuration.WorkflowStepAutomationConfiguration, optional): <p>The custom script to run tests on the source and target environments.</p>
            step_target (list[str], optional): <p>The servers on which a step will be run.</p>
            outputs (list[capo_migrationhuborchestrator.types.workflow_step_output.WorkflowStepOutput], optional): <p>The outputs of a step.</p>
            previous (list[str], optional): <p>The previous step.</p>
            next (list[str], optional): <p>The next step.</p>
            status (str, optional): <p>The status of the step.</p>

        Raises:
            capo_migrationhuborchestrator.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_migrationhuborchestrator.errors.internal_server_exception.InternalServerException: <p>An internal error has occurred.</p>
            capo_migrationhuborchestrator.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_migrationhuborchestrator.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_migrationhuborchestrator.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_migrationhuborchestrator.types.update_workflow_step_request.UpdateWorkflowStepRequest]",
        ) -> OperationResponse[
            "capo_migrationhuborchestrator.types.update_workflow_step_response.UpdateWorkflowStepResponse"
        ]:
            import capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.update_workflow_step

            output, http_response = (
                capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.update_workflow_step.update_workflow_step(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateWorkflowStep")
        )
        input_: capo_migrationhuborchestrator.types.update_workflow_step_request.UpdateWorkflowStepRequest = {
            "id": id,
            "step_group_id": step_group_id,
            "workflow_id": workflow_id,
        }
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description
        if step_action_type is not None:
            input_["step_action_type"] = step_action_type
        if workflow_step_automation_configuration is not None:
            input_["workflow_step_automation_configuration"] = (
                workflow_step_automation_configuration
            )
        if step_target is not None:
            input_["step_target"] = step_target
        if outputs is not None:
            input_["outputs"] = outputs
        if previous is not None:
            input_["previous"] = previous
        if next is not None:
            input_["next"] = next
        if status is not None:
            input_["status"] = status

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def delete_workflow_step(
        self,
        *,
        id: "capo_migrationhuborchestrator.types.step_id.StepId",
        step_group_id: "capo_migrationhuborchestrator.types.step_group_id.StepGroupId",
        workflow_id: "capo_migrationhuborchestrator.types.migration_workflow_id.MigrationWorkflowId",
        config_overrides: Optional[MigrationHubOrchestratorClientConfig] = None,
    ) -> "capo_migrationhuborchestrator.types.delete_workflow_step_response.DeleteWorkflowStepResponse":
        """<p>Delete a step in a migration workflow. Pause the workflow to delete a running step.</p>

        Args:
            id (str): <p>The ID of the step you want to delete.</p>
            step_group_id (str): <p>The ID of the step group that contains the step you want to delete.</p>
            workflow_id (str): <p>The ID of the migration workflow.</p>

        Raises:
            capo_migrationhuborchestrator.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_migrationhuborchestrator.errors.internal_server_exception.InternalServerException: <p>An internal error has occurred.</p>
            capo_migrationhuborchestrator.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource is not available.</p>
            capo_migrationhuborchestrator.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_migrationhuborchestrator.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_migrationhuborchestrator.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_migrationhuborchestrator.types.delete_workflow_step_request.DeleteWorkflowStepRequest]",
        ) -> OperationResponse[
            "capo_migrationhuborchestrator.types.delete_workflow_step_response.DeleteWorkflowStepResponse"
        ]:
            import capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.delete_workflow_step

            output, http_response = (
                capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.delete_workflow_step.delete_workflow_step(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteWorkflowStep")
        )
        input_: capo_migrationhuborchestrator.types.delete_workflow_step_request.DeleteWorkflowStepRequest = {
            "id": id,
            "step_group_id": step_group_id,
            "workflow_id": workflow_id,
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def list_workflow_steps(
        self,
        *,
        workflow_id: "capo_migrationhuborchestrator.types.migration_workflow_id.MigrationWorkflowId",
        step_group_id: "capo_migrationhuborchestrator.types.step_group_id.StepGroupId",
        config_overrides: Optional[MigrationHubOrchestratorClientConfig] = None,
        next_token: Optional[
            "capo_migrationhuborchestrator.types.next_token.NextToken"
        ] = None,
        max_results: Optional[
            "capo_migrationhuborchestrator.types.max_results.MaxResults"
        ] = None,
    ) -> "capo_migrationhuborchestrator.types.list_workflow_steps_response.ListWorkflowStepsResponse":
        """<p>List the steps in a workflow.</p>

        Args:
            next_token (str, optional): <p>The pagination token.</p>
            max_results (int, optional): <p>The maximum number of results that can be returned.</p>
            workflow_id (str): <p>The ID of the migration workflow.</p>
            step_group_id (str): <p>The ID of the step group.</p>

        Raises:
            capo_migrationhuborchestrator.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_migrationhuborchestrator.errors.internal_server_exception.InternalServerException: <p>An internal error has occurred.</p>
            capo_migrationhuborchestrator.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_migrationhuborchestrator.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_migrationhuborchestrator.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_migrationhuborchestrator.types.list_workflow_steps_request.ListWorkflowStepsRequest]",
        ) -> OperationResponse[
            "capo_migrationhuborchestrator.types.list_workflow_steps_response.ListWorkflowStepsResponse"
        ]:
            import capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.list_workflow_steps

            output, http_response = (
                capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.list_workflow_steps.list_workflow_steps(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListWorkflowSteps")
        )
        input_: capo_migrationhuborchestrator.types.list_workflow_steps_request.ListWorkflowStepsRequest = {
            "workflow_id": workflow_id,
            "step_group_id": step_group_id,
        }
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def iter_list_workflow_steps(
        self,
        *,
        workflow_id: "capo_migrationhuborchestrator.types.migration_workflow_id.MigrationWorkflowId",
        step_group_id: "capo_migrationhuborchestrator.types.step_group_id.StepGroupId",
        config_overrides: Optional[MigrationHubOrchestratorClientConfig] = None,
        next_token: Optional[
            "capo_migrationhuborchestrator.types.next_token.NextToken"
        ] = None,
        max_results: Optional[
            "capo_migrationhuborchestrator.types.max_results.MaxResults"
        ] = None,
    ) -> "Iterator[capo_migrationhuborchestrator.types.workflow_step_summary.WorkflowStepSummary]":
        _token = next_token
        while True:
            _response = self.list_workflow_steps(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
                workflow_id=workflow_id,
                step_group_id=step_group_id,
            )
            _page = _resolve_path(_response, ("workflow_steps_summary",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    def retry_workflow_step(
        self,
        *,
        workflow_id: "capo_migrationhuborchestrator.types.migration_workflow_id.MigrationWorkflowId",
        step_group_id: "capo_migrationhuborchestrator.types.step_group_id.StepGroupId",
        id: "capo_migrationhuborchestrator.types.step_id.StepId",
        config_overrides: Optional[MigrationHubOrchestratorClientConfig] = None,
    ) -> "capo_migrationhuborchestrator.types.retry_workflow_step_response.RetryWorkflowStepResponse":
        """<p>Retry a failed step in a migration workflow.</p>

        Args:
            workflow_id (str): <p>The ID of the migration workflow.</p>
            step_group_id (str): <p>The ID of the step group.</p>
            id (str): <p>The ID of the step.</p>

        Raises:
            capo_migrationhuborchestrator.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_migrationhuborchestrator.errors.internal_server_exception.InternalServerException: <p>An internal error has occurred.</p>
            capo_migrationhuborchestrator.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource is not available.</p>
            capo_migrationhuborchestrator.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_migrationhuborchestrator.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_migrationhuborchestrator.types.retry_workflow_step_request.RetryWorkflowStepRequest]",
        ) -> OperationResponse[
            "capo_migrationhuborchestrator.types.retry_workflow_step_response.RetryWorkflowStepResponse"
        ]:
            import capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.retry_workflow_step

            output, http_response = (
                capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.retry_workflow_step.retry_workflow_step(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RetryWorkflowStep")
        )
        input_: capo_migrationhuborchestrator.types.retry_workflow_step_request.RetryWorkflowStepRequest = {
            "workflow_id": workflow_id,
            "step_group_id": step_group_id,
            "id": id,
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def create_workflow_step_group(
        self,
        *,
        workflow_id: "capo_migrationhuborchestrator.types.migration_workflow_id.MigrationWorkflowId",
        name: "capo_migrationhuborchestrator.types.step_group_name.StepGroupName",
        config_overrides: Optional[MigrationHubOrchestratorClientConfig] = None,
        description: Optional[
            "capo_migrationhuborchestrator.types.step_group_description.StepGroupDescription"
        ] = None,
        next: Optional[
            "capo_migrationhuborchestrator.types.string_list.StringList"
        ] = None,
        previous: Optional[
            "capo_migrationhuborchestrator.types.string_list.StringList"
        ] = None,
    ) -> "capo_migrationhuborchestrator.types.create_workflow_step_group_response.CreateWorkflowStepGroupResponse":
        """<p>Create a step group in a migration workflow.</p>

        Args:
            workflow_id (str): <p>The ID of the migration workflow that will contain the step group.</p>
            name (str): <p>The name of the step group.</p>
            description (str, optional): <p>The description of the step group.</p>
            next (list[str], optional): <p>The next step group.</p>
            previous (list[str], optional): <p>The previous step group.</p>

        Raises:
            capo_migrationhuborchestrator.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_migrationhuborchestrator.errors.internal_server_exception.InternalServerException: <p>An internal error has occurred.</p>
            capo_migrationhuborchestrator.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_migrationhuborchestrator.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_migrationhuborchestrator.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_migrationhuborchestrator.types.create_workflow_step_group_request.CreateWorkflowStepGroupRequest]",
        ) -> OperationResponse[
            "capo_migrationhuborchestrator.types.create_workflow_step_group_response.CreateWorkflowStepGroupResponse"
        ]:
            import capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.create_workflow_step_group

            output, http_response = (
                capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.create_workflow_step_group.create_workflow_step_group(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateWorkflowStepGroup")
        )
        input_: capo_migrationhuborchestrator.types.create_workflow_step_group_request.CreateWorkflowStepGroupRequest = {
            "workflow_id": workflow_id,
            "name": name,
        }
        if description is not None:
            input_["description"] = description
        if next is not None:
            input_["next"] = next
        if previous is not None:
            input_["previous"] = previous

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def get_workflow_step_group(
        self,
        *,
        id: "capo_migrationhuborchestrator.types.step_group_id.StepGroupId",
        workflow_id: "capo_migrationhuborchestrator.types.migration_workflow_id.MigrationWorkflowId",
        config_overrides: Optional[MigrationHubOrchestratorClientConfig] = None,
    ) -> "capo_migrationhuborchestrator.types.get_workflow_step_group_response.GetWorkflowStepGroupResponse":
        """<p>Get the step group of a migration workflow.</p>

        Args:
            id (str): <p>The ID of the step group.</p>
            workflow_id (str): <p>The ID of the migration workflow.</p>

        Raises:
            capo_migrationhuborchestrator.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_migrationhuborchestrator.errors.internal_server_exception.InternalServerException: <p>An internal error has occurred.</p>
            capo_migrationhuborchestrator.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource is not available.</p>
            capo_migrationhuborchestrator.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_migrationhuborchestrator.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_migrationhuborchestrator.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_migrationhuborchestrator.types.get_workflow_step_group_request.GetWorkflowStepGroupRequest]",
        ) -> OperationResponse[
            "capo_migrationhuborchestrator.types.get_workflow_step_group_response.GetWorkflowStepGroupResponse"
        ]:
            import capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.get_workflow_step_group

            output, http_response = (
                capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.get_workflow_step_group.get_workflow_step_group(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetWorkflowStepGroup")
        )
        input_: capo_migrationhuborchestrator.types.get_workflow_step_group_request.GetWorkflowStepGroupRequest = {
            "id": id,
            "workflow_id": workflow_id,
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def update_workflow_step_group(
        self,
        *,
        workflow_id: "capo_migrationhuborchestrator.types.migration_workflow_id.MigrationWorkflowId",
        id: "capo_migrationhuborchestrator.types.step_group_id.StepGroupId",
        config_overrides: Optional[MigrationHubOrchestratorClientConfig] = None,
        name: Optional[
            "capo_migrationhuborchestrator.types.step_group_name.StepGroupName"
        ] = None,
        description: Optional[
            "capo_migrationhuborchestrator.types.step_group_description.StepGroupDescription"
        ] = None,
        next: Optional[
            "capo_migrationhuborchestrator.types.string_list.StringList"
        ] = None,
        previous: Optional[
            "capo_migrationhuborchestrator.types.string_list.StringList"
        ] = None,
    ) -> "capo_migrationhuborchestrator.types.update_workflow_step_group_response.UpdateWorkflowStepGroupResponse":
        """<p>Update the step group in a migration workflow.</p>

        Args:
            workflow_id (str): <p>The ID of the migration workflow.</p>
            id (str): <p>The ID of the step group.</p>
            name (str, optional): <p>The name of the step group.</p>
            description (str, optional): <p>The description of the step group.</p>
            next (list[str], optional): <p>The next step group.</p>
            previous (list[str], optional): <p>The previous step group.</p>

        Raises:
            capo_migrationhuborchestrator.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_migrationhuborchestrator.errors.internal_server_exception.InternalServerException: <p>An internal error has occurred.</p>
            capo_migrationhuborchestrator.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource is not available.</p>
            capo_migrationhuborchestrator.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_migrationhuborchestrator.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_migrationhuborchestrator.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_migrationhuborchestrator.types.update_workflow_step_group_request.UpdateWorkflowStepGroupRequest]",
        ) -> OperationResponse[
            "capo_migrationhuborchestrator.types.update_workflow_step_group_response.UpdateWorkflowStepGroupResponse"
        ]:
            import capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.update_workflow_step_group

            output, http_response = (
                capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.update_workflow_step_group.update_workflow_step_group(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateWorkflowStepGroup")
        )
        input_: capo_migrationhuborchestrator.types.update_workflow_step_group_request.UpdateWorkflowStepGroupRequest = {
            "workflow_id": workflow_id,
            "id": id,
        }
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description
        if next is not None:
            input_["next"] = next
        if previous is not None:
            input_["previous"] = previous

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def delete_workflow_step_group(
        self,
        *,
        workflow_id: "capo_migrationhuborchestrator.types.migration_workflow_id.MigrationWorkflowId",
        id: "capo_migrationhuborchestrator.types.step_group_id.StepGroupId",
        config_overrides: Optional[MigrationHubOrchestratorClientConfig] = None,
    ) -> "capo_migrationhuborchestrator.types.delete_workflow_step_group_response.DeleteWorkflowStepGroupResponse":
        """<p>Delete a step group in a migration workflow.</p>

        Args:
            workflow_id (str): <p>The ID of the migration workflow.</p>
            id (str): <p>The ID of the step group you want to delete.</p>

        Raises:
            capo_migrationhuborchestrator.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_migrationhuborchestrator.errors.internal_server_exception.InternalServerException: <p>An internal error has occurred.</p>
            capo_migrationhuborchestrator.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource is not available.</p>
            capo_migrationhuborchestrator.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_migrationhuborchestrator.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_migrationhuborchestrator.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_migrationhuborchestrator.types.delete_workflow_step_group_request.DeleteWorkflowStepGroupRequest]",
        ) -> OperationResponse[
            "capo_migrationhuborchestrator.types.delete_workflow_step_group_response.DeleteWorkflowStepGroupResponse"
        ]:
            import capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.delete_workflow_step_group

            output, http_response = (
                capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.delete_workflow_step_group.delete_workflow_step_group(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteWorkflowStepGroup")
        )
        input_: capo_migrationhuborchestrator.types.delete_workflow_step_group_request.DeleteWorkflowStepGroupRequest = {
            "workflow_id": workflow_id,
            "id": id,
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def list_workflow_step_groups(
        self,
        *,
        workflow_id: "capo_migrationhuborchestrator.types.migration_workflow_id.MigrationWorkflowId",
        config_overrides: Optional[MigrationHubOrchestratorClientConfig] = None,
        next_token: Optional[
            "capo_migrationhuborchestrator.types.next_token.NextToken"
        ] = None,
        max_results: Optional[
            "capo_migrationhuborchestrator.types.max_results.MaxResults"
        ] = None,
    ) -> "capo_migrationhuborchestrator.types.list_workflow_step_groups_response.ListWorkflowStepGroupsResponse":
        """<p>List the step groups in a migration workflow.</p>

        Args:
            next_token (str, optional): <p>The pagination token.</p>
            max_results (int, optional): <p>The maximum number of results that can be returned.</p>
            workflow_id (str): <p>The ID of the migration workflow.</p>

        Raises:
            capo_migrationhuborchestrator.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_migrationhuborchestrator.errors.internal_server_exception.InternalServerException: <p>An internal error has occurred.</p>
            capo_migrationhuborchestrator.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource is not available.</p>
            capo_migrationhuborchestrator.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_migrationhuborchestrator.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_migrationhuborchestrator.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_migrationhuborchestrator.types.list_workflow_step_groups_request.ListWorkflowStepGroupsRequest]",
        ) -> OperationResponse[
            "capo_migrationhuborchestrator.types.list_workflow_step_groups_response.ListWorkflowStepGroupsResponse"
        ]:
            import capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.list_workflow_step_groups

            output, http_response = (
                capo_migrationhuborchestrator._operations.aws_migration_hub_orchestrator.list_workflow_step_groups.list_workflow_step_groups(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListWorkflowStepGroups")
        )
        input_: capo_migrationhuborchestrator.types.list_workflow_step_groups_request.ListWorkflowStepGroupsRequest = {
            "workflow_id": workflow_id
        }
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def iter_list_workflow_step_groups(
        self,
        *,
        workflow_id: "capo_migrationhuborchestrator.types.migration_workflow_id.MigrationWorkflowId",
        config_overrides: Optional[MigrationHubOrchestratorClientConfig] = None,
        next_token: Optional[
            "capo_migrationhuborchestrator.types.next_token.NextToken"
        ] = None,
        max_results: Optional[
            "capo_migrationhuborchestrator.types.max_results.MaxResults"
        ] = None,
    ) -> "Iterator[capo_migrationhuborchestrator.types.workflow_step_group_summary.WorkflowStepGroupSummary]":
        _token = next_token
        while True:
            _response = self.list_workflow_step_groups(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
                workflow_id=workflow_id,
            )
            _page = _resolve_path(_response, ("workflow_step_groups_summary",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    def __enter__(self) -> Self:
        return self

    def __exit__(self, exc_type: Any, exc: Any, tb: Any):
        self._client.close()
