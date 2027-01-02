"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#NGRHServiceCore``."""

import datetime
import random
import time
import uuid
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

import jmespath
from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_resiliencehubv2._auth._signers
import capo_resiliencehubv2._auth._sigv4
from capo_resiliencehubv2._async import anysleep
from capo_resiliencehubv2._auth._identity import Credentials
from capo_resiliencehubv2._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_resiliencehubv2._auth._zapros_handler import AuthMiddleware
from capo_resiliencehubv2._pagination import resolve_path as _resolve_path
from capo_resiliencehubv2._resources.ngrh_service_core.iam_app_resource import (
    AsyncIamAppResource,
)
from capo_resiliencehubv2._resources.ngrh_service_core.iam_policy_resource import (
    AsyncIamPolicyResource,
)
from capo_resiliencehubv2._resources.ngrh_service_core.iam_resiliency_policy_resource import (
    AsyncIamResiliencyPolicyResource,
)
from capo_resiliencehubv2._resources.ngrh_service_core.iam_service_resource import (
    AsyncIamServiceResource,
)
from capo_resiliencehubv2._resources.ngrh_service_core.iam_system_resource import (
    AsyncIamSystemResource,
)
from capo_resiliencehubv2._services._aws_config import aaws_config
from capo_resiliencehubv2._services._pipeline import (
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
from capo_resiliencehubv2._waiters import path_matches
from capo_resiliencehubv2.errors import (
    ServiceError,
    WaiterFailedError,
    WaiterTimeoutError,
)

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.account_id
    import capo_resiliencehubv2.types.arn
    import capo_resiliencehubv2.types.assertion
    import capo_resiliencehubv2.types.assertion_source
    import capo_resiliencehubv2.types.assertion_text
    import capo_resiliencehubv2.types.assessment_sort_field
    import capo_resiliencehubv2.types.assessment_status
    import capo_resiliencehubv2.types.assessment_status_list
    import capo_resiliencehubv2.types.assessment_summary
    import capo_resiliencehubv2.types.associated_system_list
    import capo_resiliencehubv2.types.availability_slo
    import capo_resiliencehubv2.types.aws_region
    import capo_resiliencehubv2.types.client_token
    import capo_resiliencehubv2.types.create_assertion_request
    import capo_resiliencehubv2.types.create_assertion_response
    import capo_resiliencehubv2.types.create_input_source_request
    import capo_resiliencehubv2.types.create_input_source_response
    import capo_resiliencehubv2.types.create_policy_request
    import capo_resiliencehubv2.types.create_policy_response
    import capo_resiliencehubv2.types.create_report_request
    import capo_resiliencehubv2.types.create_report_response
    import capo_resiliencehubv2.types.create_service_function_request
    import capo_resiliencehubv2.types.create_service_function_resources_request
    import capo_resiliencehubv2.types.create_service_function_resources_response
    import capo_resiliencehubv2.types.create_service_function_response
    import capo_resiliencehubv2.types.create_service_request
    import capo_resiliencehubv2.types.create_service_response
    import capo_resiliencehubv2.types.create_system_request
    import capo_resiliencehubv2.types.create_system_response
    import capo_resiliencehubv2.types.create_test_request
    import capo_resiliencehubv2.types.create_test_response
    import capo_resiliencehubv2.types.create_test_template_request
    import capo_resiliencehubv2.types.create_test_template_response
    import capo_resiliencehubv2.types.create_test_template_version_request
    import capo_resiliencehubv2.types.create_test_template_version_response
    import capo_resiliencehubv2.types.create_user_journey_request
    import capo_resiliencehubv2.types.create_user_journey_response
    import capo_resiliencehubv2.types.data_recovery_targets
    import capo_resiliencehubv2.types.delete_assertion_request
    import capo_resiliencehubv2.types.delete_assertion_response
    import capo_resiliencehubv2.types.delete_input_source_request
    import capo_resiliencehubv2.types.delete_input_source_response
    import capo_resiliencehubv2.types.delete_policy_request
    import capo_resiliencehubv2.types.delete_policy_response
    import capo_resiliencehubv2.types.delete_service_function_request
    import capo_resiliencehubv2.types.delete_service_function_resources_request
    import capo_resiliencehubv2.types.delete_service_function_resources_response
    import capo_resiliencehubv2.types.delete_service_function_response
    import capo_resiliencehubv2.types.delete_service_request
    import capo_resiliencehubv2.types.delete_service_response
    import capo_resiliencehubv2.types.delete_system_request
    import capo_resiliencehubv2.types.delete_system_response
    import capo_resiliencehubv2.types.delete_test_request
    import capo_resiliencehubv2.types.delete_test_response
    import capo_resiliencehubv2.types.delete_test_sources_request
    import capo_resiliencehubv2.types.delete_test_sources_response
    import capo_resiliencehubv2.types.delete_test_template_request
    import capo_resiliencehubv2.types.delete_test_template_response
    import capo_resiliencehubv2.types.delete_user_journey_request
    import capo_resiliencehubv2.types.delete_user_journey_response
    import capo_resiliencehubv2.types.dependency_criticality
    import capo_resiliencehubv2.types.dependency_discovery_input
    import capo_resiliencehubv2.types.dependency_summary
    import capo_resiliencehubv2.types.dev_ops_agent_configuration
    import capo_resiliencehubv2.types.enablement_status
    import capo_resiliencehubv2.types.entity_description
    import capo_resiliencehubv2.types.entity_id
    import capo_resiliencehubv2.types.entity_label
    import capo_resiliencehubv2.types.entity_name
    import capo_resiliencehubv2.types.failure_category
    import capo_resiliencehubv2.types.finding_severity
    import capo_resiliencehubv2.types.finding_status
    import capo_resiliencehubv2.types.finding_summary
    import capo_resiliencehubv2.types.get_dependency_insights_request
    import capo_resiliencehubv2.types.get_dependency_insights_response
    import capo_resiliencehubv2.types.get_failure_mode_finding_request
    import capo_resiliencehubv2.types.get_failure_mode_finding_response
    import capo_resiliencehubv2.types.get_policy_request
    import capo_resiliencehubv2.types.get_policy_response
    import capo_resiliencehubv2.types.get_resilience_score_request
    import capo_resiliencehubv2.types.get_resilience_score_response
    import capo_resiliencehubv2.types.get_scoring_configuration_request
    import capo_resiliencehubv2.types.get_scoring_configuration_response
    import capo_resiliencehubv2.types.get_service_request
    import capo_resiliencehubv2.types.get_service_response
    import capo_resiliencehubv2.types.get_system_request
    import capo_resiliencehubv2.types.get_system_response
    import capo_resiliencehubv2.types.get_test_request
    import capo_resiliencehubv2.types.get_test_response
    import capo_resiliencehubv2.types.get_test_run_request
    import capo_resiliencehubv2.types.get_test_run_response
    import capo_resiliencehubv2.types.get_test_template_request
    import capo_resiliencehubv2.types.get_test_template_response
    import capo_resiliencehubv2.types.get_user_journey_request
    import capo_resiliencehubv2.types.get_user_journey_response
    import capo_resiliencehubv2.types.iam_role_name
    import capo_resiliencehubv2.types.import_app_request
    import capo_resiliencehubv2.types.import_app_response
    import capo_resiliencehubv2.types.import_policy_request
    import capo_resiliencehubv2.types.import_policy_response
    import capo_resiliencehubv2.types.input_source_id
    import capo_resiliencehubv2.types.input_source_summary
    import capo_resiliencehubv2.types.input_source_type
    import capo_resiliencehubv2.types.kms_key_id
    import capo_resiliencehubv2.types.list_assertions_request
    import capo_resiliencehubv2.types.list_assertions_response
    import capo_resiliencehubv2.types.list_dependencies_request
    import capo_resiliencehubv2.types.list_dependencies_response
    import capo_resiliencehubv2.types.list_failure_mode_assessments_request
    import capo_resiliencehubv2.types.list_failure_mode_assessments_response
    import capo_resiliencehubv2.types.list_failure_mode_findings_request
    import capo_resiliencehubv2.types.list_failure_mode_findings_response
    import capo_resiliencehubv2.types.list_input_sources_request
    import capo_resiliencehubv2.types.list_input_sources_response
    import capo_resiliencehubv2.types.list_policies_request
    import capo_resiliencehubv2.types.list_policies_response
    import capo_resiliencehubv2.types.list_policy_events_request
    import capo_resiliencehubv2.types.list_policy_events_response
    import capo_resiliencehubv2.types.list_reports_request
    import capo_resiliencehubv2.types.list_reports_response
    import capo_resiliencehubv2.types.list_resolved_test_run_target_resources_request
    import capo_resiliencehubv2.types.list_resolved_test_run_target_resources_response
    import capo_resiliencehubv2.types.list_resources_request
    import capo_resiliencehubv2.types.list_resources_response
    import capo_resiliencehubv2.types.list_service_events_request
    import capo_resiliencehubv2.types.list_service_events_response
    import capo_resiliencehubv2.types.list_service_functions_request
    import capo_resiliencehubv2.types.list_service_functions_response
    import capo_resiliencehubv2.types.list_service_score_events_request
    import capo_resiliencehubv2.types.list_service_score_events_response
    import capo_resiliencehubv2.types.list_service_topology_edges_request
    import capo_resiliencehubv2.types.list_service_topology_edges_response
    import capo_resiliencehubv2.types.list_services_request
    import capo_resiliencehubv2.types.list_services_response
    import capo_resiliencehubv2.types.list_system_events_request
    import capo_resiliencehubv2.types.list_system_events_response
    import capo_resiliencehubv2.types.list_systems_request
    import capo_resiliencehubv2.types.list_systems_response
    import capo_resiliencehubv2.types.list_tags_for_resource_request
    import capo_resiliencehubv2.types.list_tags_for_resource_response
    import capo_resiliencehubv2.types.list_test_run_dependencies_request
    import capo_resiliencehubv2.types.list_test_run_dependencies_response
    import capo_resiliencehubv2.types.list_test_run_events_request
    import capo_resiliencehubv2.types.list_test_run_events_response
    import capo_resiliencehubv2.types.list_test_run_source_events_request
    import capo_resiliencehubv2.types.list_test_run_source_events_response
    import capo_resiliencehubv2.types.list_test_run_sources_request
    import capo_resiliencehubv2.types.list_test_run_sources_response
    import capo_resiliencehubv2.types.list_test_runs_request
    import capo_resiliencehubv2.types.list_test_runs_response
    import capo_resiliencehubv2.types.list_test_sources_request
    import capo_resiliencehubv2.types.list_test_sources_response
    import capo_resiliencehubv2.types.list_test_template_versions_request
    import capo_resiliencehubv2.types.list_test_template_versions_response
    import capo_resiliencehubv2.types.list_test_templates_request
    import capo_resiliencehubv2.types.list_test_templates_response
    import capo_resiliencehubv2.types.list_tests_request
    import capo_resiliencehubv2.types.list_tests_response
    import capo_resiliencehubv2.types.list_user_journeys_request
    import capo_resiliencehubv2.types.list_user_journeys_response
    import capo_resiliencehubv2.types.logging_configuration
    import capo_resiliencehubv2.types.long_description
    import capo_resiliencehubv2.types.max_results
    import capo_resiliencehubv2.types.multi_az_disaster_recovery_approach
    import capo_resiliencehubv2.types.multi_az_targets
    import capo_resiliencehubv2.types.multi_region_disaster_recovery_approach
    import capo_resiliencehubv2.types.multi_region_targets
    import capo_resiliencehubv2.types.next_token
    import capo_resiliencehubv2.types.ou_id
    import capo_resiliencehubv2.types.permission_model
    import capo_resiliencehubv2.types.policy_event
    import capo_resiliencehubv2.types.policy_event_type_list
    import capo_resiliencehubv2.types.policy_summary
    import capo_resiliencehubv2.types.put_scoring_configuration_request
    import capo_resiliencehubv2.types.put_scoring_configuration_response
    import capo_resiliencehubv2.types.put_test_sources_request
    import capo_resiliencehubv2.types.put_test_sources_response
    import capo_resiliencehubv2.types.query_granularity
    import capo_resiliencehubv2.types.region_list
    import capo_resiliencehubv2.types.report_generation_result
    import capo_resiliencehubv2.types.report_type
    import capo_resiliencehubv2.types.resolved_target_resource
    import capo_resiliencehubv2.types.resource_configuration
    import capo_resiliencehubv2.types.resource_list
    import capo_resiliencehubv2.types.resource_type_filter_list
    import capo_resiliencehubv2.types.score_thresholds
    import capo_resiliencehubv2.types.scoring_configuration_scope
    import capo_resiliencehubv2.types.scoring_signals
    import capo_resiliencehubv2.types.service_event
    import capo_resiliencehubv2.types.service_event_type_list
    import capo_resiliencehubv2.types.service_function
    import capo_resiliencehubv2.types.service_function_criticality
    import capo_resiliencehubv2.types.service_owned_arn
    import capo_resiliencehubv2.types.service_report_configuration
    import capo_resiliencehubv2.types.service_resource
    import capo_resiliencehubv2.types.service_score_event
    import capo_resiliencehubv2.types.service_summary
    import capo_resiliencehubv2.types.service_topology_edge_summary
    import capo_resiliencehubv2.types.sort_order
    import capo_resiliencehubv2.types.start_dependency_insights_request
    import capo_resiliencehubv2.types.start_dependency_insights_response
    import capo_resiliencehubv2.types.start_failure_mode_assessment_request
    import capo_resiliencehubv2.types.start_failure_mode_assessment_response
    import capo_resiliencehubv2.types.start_test_run_request
    import capo_resiliencehubv2.types.start_test_run_response
    import capo_resiliencehubv2.types.stop_condition_list
    import capo_resiliencehubv2.types.stop_test_run_request
    import capo_resiliencehubv2.types.stop_test_run_response
    import capo_resiliencehubv2.types.system_event
    import capo_resiliencehubv2.types.system_event_type_list
    import capo_resiliencehubv2.types.system_summary
    import capo_resiliencehubv2.types.tag_key_list
    import capo_resiliencehubv2.types.tag_map
    import capo_resiliencehubv2.types.tag_resource_request
    import capo_resiliencehubv2.types.tag_resource_response
    import capo_resiliencehubv2.types.test_id
    import capo_resiliencehubv2.types.test_parameters
    import capo_resiliencehubv2.types.test_run_dependency_summary
    import capo_resiliencehubv2.types.test_run_event
    import capo_resiliencehubv2.types.test_run_id
    import capo_resiliencehubv2.types.test_run_source_arn
    import capo_resiliencehubv2.types.test_run_source_event
    import capo_resiliencehubv2.types.test_run_source_summary
    import capo_resiliencehubv2.types.test_run_source_type
    import capo_resiliencehubv2.types.test_run_summary
    import capo_resiliencehubv2.types.test_source_input_list
    import capo_resiliencehubv2.types.test_source_summary
    import capo_resiliencehubv2.types.test_source_type
    import capo_resiliencehubv2.types.test_summary
    import capo_resiliencehubv2.types.test_template_action_inputs_list
    import capo_resiliencehubv2.types.test_template_evaluation_criteria
    import capo_resiliencehubv2.types.test_template_source
    import capo_resiliencehubv2.types.test_template_summary
    import capo_resiliencehubv2.types.test_template_test_boundary
    import capo_resiliencehubv2.types.test_template_version_id
    import capo_resiliencehubv2.types.test_template_version_summary
    import capo_resiliencehubv2.types.untag_resource_request
    import capo_resiliencehubv2.types.untag_resource_response
    import capo_resiliencehubv2.types.update_assertion_request
    import capo_resiliencehubv2.types.update_assertion_response
    import capo_resiliencehubv2.types.update_dependency_request
    import capo_resiliencehubv2.types.update_dependency_response
    import capo_resiliencehubv2.types.update_failure_mode_finding_request
    import capo_resiliencehubv2.types.update_failure_mode_finding_response
    import capo_resiliencehubv2.types.update_policy_request
    import capo_resiliencehubv2.types.update_policy_response
    import capo_resiliencehubv2.types.update_service_function_request
    import capo_resiliencehubv2.types.update_service_function_response
    import capo_resiliencehubv2.types.update_service_request
    import capo_resiliencehubv2.types.update_service_response
    import capo_resiliencehubv2.types.update_system_request
    import capo_resiliencehubv2.types.update_system_response
    import capo_resiliencehubv2.types.update_test_request
    import capo_resiliencehubv2.types.update_test_response
    import capo_resiliencehubv2.types.update_test_template_request
    import capo_resiliencehubv2.types.update_test_template_response
    import capo_resiliencehubv2.types.update_user_journey_request
    import capo_resiliencehubv2.types.update_user_journey_response
    import capo_resiliencehubv2.types.user_journey_id
    import capo_resiliencehubv2.types.user_journey_summary
    import capo_resiliencehubv2.types.uuid


class Asyncresiliencehubv2ClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    region: str | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class Asyncresiliencehubv2Client:
    """A client for the ``resiliencehubv2`` service.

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
        http_handler: AsyncBaseHandler | None = None,
        operation_interceptors: Iterable[AsyncInterceptor[Any, Any]] | None = None,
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
        self._config = Asyncresiliencehubv2ClientConfig(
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
        self.iam_app_resource = AsyncIamAppResource(self)
        self.iam_policy_resource = AsyncIamPolicyResource(self)
        self.iam_resiliency_policy_resource = AsyncIamResiliencyPolicyResource(self)
        self.iam_service_resource = AsyncIamServiceResource(self)
        self.iam_system_resource = AsyncIamSystemResource(self)

    def _operation_options(
        self,
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: Asyncresiliencehubv2ClientConfig = config_overrides or {}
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

    async def create_assertion(
        self,
        *,
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        text: "capo_resiliencehubv2.types.assertion_text.AssertionText",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        client_token: Optional[
            "capo_resiliencehubv2.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_resiliencehubv2.types.create_assertion_response.CreateAssertionResponse":
        """<p>Creates a resilience assertion for a service.</p>

        Args:
            text (str): <p>The text content of the assertion.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.conflict_exception.ConflictException: <p>Conflict — resource already exists.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>Service quota exceeded.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.create_assertion_request.CreateAssertionRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.create_assertion_response.CreateAssertionResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.create_assertion

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.create_assertion.async_create_assertion(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateAssertion")
        )
        input_: capo_resiliencehubv2.types.create_assertion_request.CreateAssertionRequest = {
            "service_arn": service_arn,
            "text": text,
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

    async def create_input_source(
        self,
        *,
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        resource_configuration: "capo_resiliencehubv2.types.resource_configuration.ResourceConfiguration",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        client_token: Optional[
            "capo_resiliencehubv2.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_resiliencehubv2.types.create_input_source_response.CreateInputSourceResponse":
        """<p>Creates an input source for a service.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.conflict_exception.ConflictException: <p>Conflict — resource already exists.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>Service quota exceeded.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.create_input_source_request.CreateInputSourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.create_input_source_response.CreateInputSourceResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.create_input_source

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.create_input_source.async_create_input_source(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_resiliencehubv2.types.create_input_source_request.CreateInputSourceRequest",
        ) -> dict[str, Any]:
            import capo_resiliencehubv2.types.create_input_source_request

            return capo_resiliencehubv2.types.create_input_source_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateInputSource", redact_input=_redact_input),
        )
        input_: capo_resiliencehubv2.types.create_input_source_request.CreateInputSourceRequest = {
            "service_arn": service_arn,
            "resource_configuration": resource_configuration,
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

    async def create_policy(
        self,
        *,
        name: "capo_resiliencehubv2.types.entity_name.EntityName",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        description: Optional[
            "capo_resiliencehubv2.types.long_description.LongDescription"
        ] = None,
        availability_slo: Optional[
            "capo_resiliencehubv2.types.availability_slo.AvailabilitySlo"
        ] = None,
        multi_az: Optional[
            "capo_resiliencehubv2.types.multi_az_targets.MultiAzTargets"
        ] = None,
        multi_region: Optional[
            "capo_resiliencehubv2.types.multi_region_targets.MultiRegionTargets"
        ] = None,
        data_recovery: Optional[
            "capo_resiliencehubv2.types.data_recovery_targets.DataRecoveryTargets"
        ] = None,
        sharing_enabled: Optional[bool] = None,
        kms_key_id: Optional["capo_resiliencehubv2.types.kms_key_id.KmsKeyId"] = None,
        tags: Optional["capo_resiliencehubv2.types.tag_map.TagMap"] = None,
        client_token: Optional[
            "capo_resiliencehubv2.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_resiliencehubv2.types.create_policy_response.CreatePolicyResponse":
        """<p>Creates a resilience policy that defines availability and disaster recovery requirements.</p>

        Args:
            availability_slo (capo_resiliencehubv2.types.availability_slo.AvailabilitySlo, optional): <p>The availability SLO for the resilience policy.</p>
            multi_az (capo_resiliencehubv2.types.multi_az_targets.MultiAzTargets, optional): <p>The multi-AZ disaster recovery targets for the resilience policy.</p>
            multi_region (capo_resiliencehubv2.types.multi_region_targets.MultiRegionTargets, optional): <p>The multi-Region disaster recovery targets for the resilience policy.</p>
            data_recovery (capo_resiliencehubv2.types.data_recovery_targets.DataRecoveryTargets, optional): <p>The data recovery targets for the resilience policy.</p>
            sharing_enabled (bool, optional): <p>Specifies whether cross-account sharing is enabled for the policy. Only a delegated administrator or the management account can enable sharing.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.conflict_exception.ConflictException: <p>Conflict — resource already exists.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>Service quota exceeded.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.create_policy_request.CreatePolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.create_policy_response.CreatePolicyResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.create_policy

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.create_policy.async_create_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_resiliencehubv2.types.create_policy_request.CreatePolicyRequest",
        ) -> dict[str, Any]:
            import capo_resiliencehubv2.types.create_policy_request

            return capo_resiliencehubv2.types.create_policy_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_resiliencehubv2.types.create_policy_response.CreatePolicyResponse",
        ) -> dict[str, Any]:
            import capo_resiliencehubv2.types.create_policy_response

            return capo_resiliencehubv2.types.create_policy_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreatePolicy", redact_input=_redact_input, redact_output=_redact_output
            ),
        )
        input_: capo_resiliencehubv2.types.create_policy_request.CreatePolicyRequest = {
            "name": name
        }
        if description is not None:
            input_["description"] = description
        if availability_slo is not None:
            input_["availability_slo"] = availability_slo
        if multi_az is not None:
            input_["multi_az"] = multi_az
        if multi_region is not None:
            input_["multi_region"] = multi_region
        if data_recovery is not None:
            input_["data_recovery"] = data_recovery
        if sharing_enabled is not None:
            input_["sharing_enabled"] = sharing_enabled
        if kms_key_id is not None:
            input_["kms_key_id"] = kms_key_id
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

    async def create_report(
        self,
        *,
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        report_type: "capo_resiliencehubv2.types.report_type.ReportType",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        test_run_id: Optional[
            "capo_resiliencehubv2.types.test_run_id.TestRunId"
        ] = None,
        client_token: Optional[
            "capo_resiliencehubv2.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_resiliencehubv2.types.create_report_response.CreateReportResponse":
        """<p>On-demand report creation. Idempotent — duplicate requests with same clientToken return existing result.</p>

        Args:
            report_type (capo_resiliencehubv2.types.report_type.ReportType): <p>The type of report to generate.</p>
            test_run_id (str, optional): <p>The identifier of the test run to generate the report for. Required when reportType is TESTING, and not supported for other report types.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.conflict_exception.ConflictException: <p>Conflict — resource already exists.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.throttling_exception.ThrottlingException: <p>Too many requests — rate limit exceeded.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.create_report_request.CreateReportRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.create_report_response.CreateReportResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.create_report

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.create_report.async_create_report(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateReport")
        )
        input_: capo_resiliencehubv2.types.create_report_request.CreateReportRequest = {
            "service_arn": service_arn,
            "report_type": report_type,
        }
        if test_run_id is not None:
            input_["test_run_id"] = test_run_id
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

    async def create_service(
        self,
        *,
        name: "capo_resiliencehubv2.types.entity_name.EntityName",
        regions: "capo_resiliencehubv2.types.region_list.RegionList",
        permission_model: "capo_resiliencehubv2.types.permission_model.PermissionModel",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        description: Optional[
            "capo_resiliencehubv2.types.long_description.LongDescription"
        ] = None,
        associated_systems: Optional[
            "capo_resiliencehubv2.types.associated_system_list.AssociatedSystemList"
        ] = None,
        policy_arn: Optional["capo_resiliencehubv2.types.arn.Arn"] = None,
        dependency_discovery: Optional[
            "capo_resiliencehubv2.types.dependency_discovery_input.DependencyDiscoveryInput"
        ] = None,
        report_configuration: Optional[
            "capo_resiliencehubv2.types.service_report_configuration.ServiceReportConfiguration"
        ] = None,
        kms_key_id: Optional["capo_resiliencehubv2.types.kms_key_id.KmsKeyId"] = None,
        dev_ops_agent_configuration: Optional[
            "capo_resiliencehubv2.types.dev_ops_agent_configuration.DevOpsAgentConfiguration"
        ] = None,
        tags: Optional["capo_resiliencehubv2.types.tag_map.TagMap"] = None,
        client_token: Optional[
            "capo_resiliencehubv2.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_resiliencehubv2.types.create_service_response.CreateServiceResponse":
        """<p>Creates a service.</p>

        Args:
            associated_systems (list[capo_resiliencehubv2.types.associated_system.AssociatedSystem], optional): <p>The systems to associate with the service.</p>
            regions (list[str]): <p>The Regions where the service operates.</p>
            permission_model (capo_resiliencehubv2.types.permission_model.PermissionModel): <p>The permission model for the service.</p>
            dev_ops_agent_configuration (capo_resiliencehubv2.types.dev_ops_agent_configuration.DevOpsAgentConfiguration, optional): <p>The optional DevOps Agent integration configuration to apply to the new service. If you omit this field, the new service has no DevOps Agent integration.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.conflict_exception.ConflictException: <p>Conflict — resource already exists.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>Service quota exceeded.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.create_service_request.CreateServiceRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.create_service_response.CreateServiceResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.create_service

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.create_service.async_create_service(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_resiliencehubv2.types.create_service_request.CreateServiceRequest",
        ) -> dict[str, Any]:
            import capo_resiliencehubv2.types.create_service_request

            return capo_resiliencehubv2.types.create_service_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_resiliencehubv2.types.create_service_response.CreateServiceResponse",
        ) -> dict[str, Any]:
            import capo_resiliencehubv2.types.create_service_response

            return capo_resiliencehubv2.types.create_service_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreateService",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_resiliencehubv2.types.create_service_request.CreateServiceRequest = {
            "name": name,
            "regions": regions,
            "permission_model": permission_model,
        }
        if description is not None:
            input_["description"] = description
        if associated_systems is not None:
            input_["associated_systems"] = associated_systems
        if policy_arn is not None:
            input_["policy_arn"] = policy_arn
        if dependency_discovery is not None:
            input_["dependency_discovery"] = dependency_discovery
        if report_configuration is not None:
            input_["report_configuration"] = report_configuration
        if kms_key_id is not None:
            input_["kms_key_id"] = kms_key_id
        if dev_ops_agent_configuration is not None:
            input_["dev_ops_agent_configuration"] = dev_ops_agent_configuration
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

    async def create_service_function(
        self,
        *,
        name: "capo_resiliencehubv2.types.entity_label.EntityLabel",
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        criticality: "capo_resiliencehubv2.types.service_function_criticality.ServiceFunctionCriticality",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        description: Optional[
            "capo_resiliencehubv2.types.entity_description.EntityDescription"
        ] = None,
        client_token: Optional[
            "capo_resiliencehubv2.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_resiliencehubv2.types.create_service_function_response.CreateServiceFunctionResponse":
        """<p>Creates a service function within a service.</p>

        Args:
            criticality (capo_resiliencehubv2.types.service_function_criticality.ServiceFunctionCriticality): <p>The criticality level of the service function.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.conflict_exception.ConflictException: <p>Conflict — resource already exists.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>Service quota exceeded.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.create_service_function_request.CreateServiceFunctionRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.create_service_function_response.CreateServiceFunctionResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.create_service_function

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.create_service_function.async_create_service_function(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateServiceFunction")
        )
        input_: capo_resiliencehubv2.types.create_service_function_request.CreateServiceFunctionRequest = {
            "name": name,
            "service_arn": service_arn,
            "criticality": criticality,
        }
        if description is not None:
            input_["description"] = description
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

    async def create_service_function_resources(
        self,
        *,
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        service_function_id: "capo_resiliencehubv2.types.entity_id.EntityId",
        resources: "capo_resiliencehubv2.types.resource_list.ResourceList",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
    ) -> "capo_resiliencehubv2.types.create_service_function_resources_response.CreateServiceFunctionResourcesResponse":
        """<p>Associates resources with a service function.</p>

        Args:
            service_function_id (str): <p>The identifier of the service function to associate resources with.</p>
            resources (list[str]): <p>The list of resources to associate with the service function.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.conflict_exception.ConflictException: <p>Conflict — resource already exists.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.create_service_function_resources_request.CreateServiceFunctionResourcesRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.create_service_function_resources_response.CreateServiceFunctionResourcesResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.create_service_function_resources

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.create_service_function_resources.async_create_service_function_resources(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateServiceFunctionResources")
        )
        input_: capo_resiliencehubv2.types.create_service_function_resources_request.CreateServiceFunctionResourcesRequest = {
            "service_arn": service_arn,
            "service_function_id": service_function_id,
            "resources": resources,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_system(
        self,
        *,
        name: "capo_resiliencehubv2.types.entity_name.EntityName",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        description: Optional[
            "capo_resiliencehubv2.types.entity_description.EntityDescription"
        ] = None,
        sharing_enabled: Optional[bool] = None,
        kms_key_id: Optional["capo_resiliencehubv2.types.kms_key_id.KmsKeyId"] = None,
        tags: Optional["capo_resiliencehubv2.types.tag_map.TagMap"] = None,
        client_token: Optional[
            "capo_resiliencehubv2.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_resiliencehubv2.types.create_system_response.CreateSystemResponse":
        """<p>Creates a system that represents a logical grouping of services.</p>

        Args:
            sharing_enabled (bool, optional): <p>Indicates whether cross-account sharing is enabled for the system.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.conflict_exception.ConflictException: <p>Conflict — resource already exists.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>Service quota exceeded.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.create_system_request.CreateSystemRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.create_system_response.CreateSystemResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.create_system

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.create_system.async_create_system(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_resiliencehubv2.types.create_system_request.CreateSystemRequest",
        ) -> dict[str, Any]:
            import capo_resiliencehubv2.types.create_system_request

            return capo_resiliencehubv2.types.create_system_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_resiliencehubv2.types.create_system_response.CreateSystemResponse",
        ) -> dict[str, Any]:
            import capo_resiliencehubv2.types.create_system_response

            return capo_resiliencehubv2.types.create_system_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreateSystem", redact_input=_redact_input, redact_output=_redact_output
            ),
        )
        input_: capo_resiliencehubv2.types.create_system_request.CreateSystemRequest = {
            "name": name
        }
        if description is not None:
            input_["description"] = description
        if sharing_enabled is not None:
            input_["sharing_enabled"] = sharing_enabled
        if kms_key_id is not None:
            input_["kms_key_id"] = kms_key_id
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

    async def create_test(
        self,
        *,
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        test_template_arn: "capo_resiliencehubv2.types.service_owned_arn.ServiceOwnedArn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        logging_configuration: Optional[
            "capo_resiliencehubv2.types.logging_configuration.LoggingConfiguration"
        ] = None,
        stop_conditions: Optional[
            "capo_resiliencehubv2.types.stop_condition_list.StopConditionList"
        ] = None,
        role_name: Optional[
            "capo_resiliencehubv2.types.iam_role_name.IamRoleName"
        ] = None,
        parameters: Optional[
            "capo_resiliencehubv2.types.test_parameters.TestParameters"
        ] = None,
        test_template_version: Optional[
            "capo_resiliencehubv2.types.test_template_version_id.TestTemplateVersionId"
        ] = None,
    ) -> "capo_resiliencehubv2.types.create_test_response.CreateTestResponse":
        """<p>Creates a test for a service by configuring a test template. Each service has one test per template.</p>

        Args:
            service_arn (str): <p>The ARN of the service to create the test for.</p>
            test_template_arn (str): <p>The ARN of the test template to configure.</p>
            logging_configuration (capo_resiliencehubv2.types.logging_configuration.LoggingConfiguration, optional): <p>The logging configuration for the test.</p>
            stop_conditions (list[capo_resiliencehubv2.types.stop_condition.StopCondition], optional): <p>The stop conditions for the test.</p>
            role_name (str, optional): <p>The name of the IAM execution role to use when running the test.</p>
            parameters (dict[str, list[str]], optional): <p>The parameter values for the test.</p>
            test_template_version (str, optional): <p>The version of a custom test template to create the test from. If you don't specify a version, the test uses the latest version. Member accounts can use only the latest version of a shared test template, and recommended test templates have only version 1.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.conflict_exception.ConflictException: <p>Conflict — resource already exists.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.create_test_request.CreateTestRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.create_test_response.CreateTestResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.create_test

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.create_test.async_create_test(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateTest")
        )
        input_: capo_resiliencehubv2.types.create_test_request.CreateTestRequest = {
            "service_arn": service_arn,
            "test_template_arn": test_template_arn,
        }
        if logging_configuration is not None:
            input_["logging_configuration"] = logging_configuration
        if stop_conditions is not None:
            input_["stop_conditions"] = stop_conditions
        if role_name is not None:
            input_["role_name"] = role_name
        if parameters is not None:
            input_["parameters"] = parameters
        if test_template_version is not None:
            input_["test_template_version"] = test_template_version

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_test_template(
        self,
        *,
        name: "capo_resiliencehubv2.types.entity_name.EntityName",
        description: "capo_resiliencehubv2.types.entity_description.EntityDescription",
        test_boundary: "capo_resiliencehubv2.types.test_template_test_boundary.TestTemplateTestBoundary",
        evaluation_criteria: "capo_resiliencehubv2.types.test_template_evaluation_criteria.TestTemplateEvaluationCriteria",
        actions: "capo_resiliencehubv2.types.test_template_action_inputs_list.TestTemplateActionInputsList",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        tags: Optional["capo_resiliencehubv2.types.tag_map.TagMap"] = None,
        sharing_enabled: Optional[bool] = None,
        client_token: Optional[
            "capo_resiliencehubv2.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_resiliencehubv2.types.create_test_template_response.CreateTestTemplateResponse":
        """<p>The <code>CreateTestTemplate</code> operation creates a custom test template in AWS Resilience Hub. A custom test template defines the fault actions to run, the order to run them in, the test boundary, and the evaluation criteria. You can then create tests for your services from the template. The new template starts at version 1.</p> <p>You don't specify a test duration. The maximum duration of a test run is the duration of the longest chain of actions in the template, up to 720 minutes. Each account has a quota of 100 test templates. If you exceed this quota, the operation fails with a <code>ServiceQuotaExceededException</code>.</p>

        Args:
            name (str): <p>The name of the test template. The name must meet the following requirements:</p> <ul> <li> <p>Contains 2-60 letters, numbers, hyphens, or underscores, and starts with a letter or number.</p> </li> <li> <p>Doesn't start with <code>aws</code>, in any combination of uppercase and lowercase letters.</p> </li> <li> <p>Is unique among the test templates in your account and Region.</p> </li> </ul> <p>You can't change the name after you create the template.</p>
            description (str): <p>A description of the test template. You must provide a description, and it can't be blank.</p>
            test_boundary (capo_resiliencehubv2.types.test_template_test_boundary.TestTemplateTestBoundary): <p>The scope of the disruption that the test template simulates. You can't change the test boundary after you create the template.</p>
            evaluation_criteria (capo_resiliencehubv2.types.test_template_evaluation_criteria.TestTemplateEvaluationCriteria): <p>How AWS Resilience Hub evaluates the runs of tests that you create from this template.</p>
            actions (list[capo_resiliencehubv2.types.test_template_action_input.TestTemplateActionInput]): <p>The fault actions that the test template runs. A template can have up to 10 actions, including wait actions.</p>
            tags (dict[str, str], optional): <p>The tags to add to the test template.</p>
            sharing_enabled (bool, optional): <p>Specifies whether you share the test template with your organization. To enable sharing, you must be the delegated administrator or the management account of your organization. The default is false.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If this token matches a previous request, AWS Resilience Hub ignores the request, but doesn't return an error, and returns the test template that the first request created.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.conflict_exception.ConflictException: <p>Conflict — resource already exists.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>Service quota exceeded.</p>
            capo_resiliencehubv2.errors.throttling_exception.ThrottlingException: <p>Too many requests — rate limit exceeded.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.create_test_template_request.CreateTestTemplateRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.create_test_template_response.CreateTestTemplateResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.create_test_template

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.create_test_template.async_create_test_template(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_resiliencehubv2.types.create_test_template_request.CreateTestTemplateRequest",
        ) -> dict[str, Any]:
            import capo_resiliencehubv2.types.create_test_template_request

            return capo_resiliencehubv2.types.create_test_template_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_resiliencehubv2.types.create_test_template_response.CreateTestTemplateResponse",
        ) -> dict[str, Any]:
            import capo_resiliencehubv2.types.create_test_template_response

            return capo_resiliencehubv2.types.create_test_template_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreateTestTemplate",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_resiliencehubv2.types.create_test_template_request.CreateTestTemplateRequest = {
            "name": name,
            "description": description,
            "test_boundary": test_boundary,
            "evaluation_criteria": evaluation_criteria,
            "actions": actions,
        }
        if tags is not None:
            input_["tags"] = tags
        if sharing_enabled is not None:
            input_["sharing_enabled"] = sharing_enabled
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

    async def create_test_template_version(
        self,
        *,
        test_template_arn: "capo_resiliencehubv2.types.service_owned_arn.ServiceOwnedArn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        evaluation_criteria: Optional[
            "capo_resiliencehubv2.types.test_template_evaluation_criteria.TestTemplateEvaluationCriteria"
        ] = None,
        actions: Optional[
            "capo_resiliencehubv2.types.test_template_action_inputs_list.TestTemplateActionInputsList"
        ] = None,
        version_description: Optional[
            "capo_resiliencehubv2.types.entity_description.EntityDescription"
        ] = None,
        client_token: Optional[
            "capo_resiliencehubv2.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_resiliencehubv2.types.create_test_template_version_response.CreateTestTemplateVersionResponse":
        """<p>Creates a new version of a custom test template. You must specify at least one of <code>evaluationCriteria</code>, <code>actions</code>, or <code>versionDescription</code>. Every request creates a new version, even if it matches the previous version. The new version becomes the latest version of the template, and fields that you don't specify keep their values from the previous latest version.</p> <p>Tests that you pinned to an earlier version keep using that version until you update them. You can't create versions of recommended test templates.</p>

        Args:
            test_template_arn (str): <p>The ARN of the test template to create a version of.</p>
            evaluation_criteria (capo_resiliencehubv2.types.test_template_evaluation_criteria.TestTemplateEvaluationCriteria, optional): <p>How AWS Resilience Hub evaluates the runs of tests that use this version.</p>
            actions (list[capo_resiliencehubv2.types.test_template_action_input.TestTemplateActionInput], optional): <p>The fault actions for the new version. When specified, this list replaces all of the actions of the previous version.</p>
            version_description (str, optional): <p>A description of the changes in this version.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If this token matches a previous request, AWS Resilience Hub ignores the request, but doesn't return an error.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.conflict_exception.ConflictException: <p>Conflict — resource already exists.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.throttling_exception.ThrottlingException: <p>Too many requests — rate limit exceeded.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.create_test_template_version_request.CreateTestTemplateVersionRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.create_test_template_version_response.CreateTestTemplateVersionResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.create_test_template_version

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.create_test_template_version.async_create_test_template_version(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_resiliencehubv2.types.create_test_template_version_response.CreateTestTemplateVersionResponse",
        ) -> dict[str, Any]:
            import capo_resiliencehubv2.types.create_test_template_version_response

            return capo_resiliencehubv2.types.create_test_template_version_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateTestTemplateVersion", redact_output=_redact_output),
        )
        input_: capo_resiliencehubv2.types.create_test_template_version_request.CreateTestTemplateVersionRequest = {
            "test_template_arn": test_template_arn
        }
        if evaluation_criteria is not None:
            input_["evaluation_criteria"] = evaluation_criteria
        if actions is not None:
            input_["actions"] = actions
        if version_description is not None:
            input_["version_description"] = version_description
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

    async def create_user_journey(
        self,
        *,
        system_arn: "capo_resiliencehubv2.types.arn.Arn",
        name: "capo_resiliencehubv2.types.entity_label.EntityLabel",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        description: Optional[
            "capo_resiliencehubv2.types.entity_description.EntityDescription"
        ] = None,
        policy_arn: Optional["capo_resiliencehubv2.types.arn.Arn"] = None,
        client_token: Optional[
            "capo_resiliencehubv2.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_resiliencehubv2.types.create_user_journey_response.CreateUserJourneyResponse":
        """<p>Creates a user journey within a system.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.conflict_exception.ConflictException: <p>Conflict — resource already exists.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>Service quota exceeded.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.create_user_journey_request.CreateUserJourneyRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.create_user_journey_response.CreateUserJourneyResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.create_user_journey

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.create_user_journey.async_create_user_journey(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateUserJourney")
        )
        input_: capo_resiliencehubv2.types.create_user_journey_request.CreateUserJourneyRequest = {
            "system_arn": system_arn,
            "name": name,
        }
        if description is not None:
            input_["description"] = description
        if policy_arn is not None:
            input_["policy_arn"] = policy_arn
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

    async def delete_assertion(
        self,
        *,
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        assertion_id: "capo_resiliencehubv2.types.uuid.Uuid",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
    ) -> "capo_resiliencehubv2.types.delete_assertion_response.DeleteAssertionResponse":
        """<p>Deletes a resilience assertion from a service.</p>

        Args:
            assertion_id (str): <p>The unique identifier of the assertion to delete.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.delete_assertion_request.DeleteAssertionRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.delete_assertion_response.DeleteAssertionResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.delete_assertion

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.delete_assertion.async_delete_assertion(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteAssertion")
        )
        input_: capo_resiliencehubv2.types.delete_assertion_request.DeleteAssertionRequest = {
            "service_arn": service_arn,
            "assertion_id": assertion_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_input_source(
        self,
        *,
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        input_source_id: "capo_resiliencehubv2.types.input_source_id.InputSourceId",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
    ) -> "capo_resiliencehubv2.types.delete_input_source_response.DeleteInputSourceResponse":
        """<p>Deletes an input source.</p>

        Args:
            input_source_id (str): <p>The identifier of the input source to delete.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.delete_input_source_request.DeleteInputSourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.delete_input_source_response.DeleteInputSourceResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.delete_input_source

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.delete_input_source.async_delete_input_source(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteInputSource")
        )
        input_: capo_resiliencehubv2.types.delete_input_source_request.DeleteInputSourceRequest = {
            "service_arn": service_arn,
            "input_source_id": input_source_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_policy(
        self,
        *,
        policy_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
    ) -> "capo_resiliencehubv2.types.delete_policy_response.DeletePolicyResponse":
        """<p>Deletes a resilience policy.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.conflict_exception.ConflictException: <p>Conflict — resource already exists.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.delete_policy_request.DeletePolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.delete_policy_response.DeletePolicyResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.delete_policy

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.delete_policy.async_delete_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeletePolicy")
        )
        input_: capo_resiliencehubv2.types.delete_policy_request.DeletePolicyRequest = {
            "policy_arn": policy_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_service(
        self,
        *,
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
    ) -> "capo_resiliencehubv2.types.delete_service_response.DeleteServiceResponse":
        """<p>Deletes a service.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.conflict_exception.ConflictException: <p>Conflict — resource already exists.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.delete_service_request.DeleteServiceRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.delete_service_response.DeleteServiceResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.delete_service

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.delete_service.async_delete_service(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteService")
        )
        input_: capo_resiliencehubv2.types.delete_service_request.DeleteServiceRequest = {
            "service_arn": service_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_service_function(
        self,
        *,
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        service_function_id: "capo_resiliencehubv2.types.entity_id.EntityId",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
    ) -> "capo_resiliencehubv2.types.delete_service_function_response.DeleteServiceFunctionResponse":
        """<p>Deletes a service function.</p>

        Args:
            service_function_id (str): <p>The identifier of the service function to delete.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.conflict_exception.ConflictException: <p>Conflict — resource already exists.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.delete_service_function_request.DeleteServiceFunctionRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.delete_service_function_response.DeleteServiceFunctionResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.delete_service_function

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.delete_service_function.async_delete_service_function(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteServiceFunction")
        )
        input_: capo_resiliencehubv2.types.delete_service_function_request.DeleteServiceFunctionRequest = {
            "service_arn": service_arn,
            "service_function_id": service_function_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_service_function_resources(
        self,
        *,
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        service_function_id: "capo_resiliencehubv2.types.entity_id.EntityId",
        resources: "capo_resiliencehubv2.types.resource_list.ResourceList",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
    ) -> "capo_resiliencehubv2.types.delete_service_function_resources_response.DeleteServiceFunctionResourcesResponse":
        """<p>Removes resources from a service function.</p>

        Args:
            service_function_id (str): <p>The identifier of the service function to remove resources from.</p>
            resources (list[str]): <p>The list of resources to remove from the service function.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.conflict_exception.ConflictException: <p>Conflict — resource already exists.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.delete_service_function_resources_request.DeleteServiceFunctionResourcesRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.delete_service_function_resources_response.DeleteServiceFunctionResourcesResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.delete_service_function_resources

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.delete_service_function_resources.async_delete_service_function_resources(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteServiceFunctionResources")
        )
        input_: capo_resiliencehubv2.types.delete_service_function_resources_request.DeleteServiceFunctionResourcesRequest = {
            "service_arn": service_arn,
            "service_function_id": service_function_id,
            "resources": resources,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_system(
        self,
        *,
        system_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
    ) -> "capo_resiliencehubv2.types.delete_system_response.DeleteSystemResponse":
        """<p>Deletes a system.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.conflict_exception.ConflictException: <p>Conflict — resource already exists.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.delete_system_request.DeleteSystemRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.delete_system_response.DeleteSystemResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.delete_system

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.delete_system.async_delete_system(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteSystem")
        )
        input_: capo_resiliencehubv2.types.delete_system_request.DeleteSystemRequest = {
            "system_arn": system_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_test(
        self,
        *,
        test_id: "capo_resiliencehubv2.types.test_id.TestId",
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
    ) -> "capo_resiliencehubv2.types.delete_test_response.DeleteTestResponse":
        """<p>Deletes a test.</p>

        Args:
            test_id (str): <p>The identifier of the test to delete.</p>
            service_arn (str): <p>The ARN of the service the test belongs to.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.conflict_exception.ConflictException: <p>Conflict — resource already exists.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.delete_test_request.DeleteTestRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.delete_test_response.DeleteTestResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.delete_test

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.delete_test.async_delete_test(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteTest")
        )
        input_: capo_resiliencehubv2.types.delete_test_request.DeleteTestRequest = {
            "test_id": test_id,
            "service_arn": service_arn,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_test_sources(
        self,
        *,
        test_id: "capo_resiliencehubv2.types.test_id.TestId",
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        test_sources: "capo_resiliencehubv2.types.test_source_input_list.TestSourceInputList",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
    ) -> "capo_resiliencehubv2.types.delete_test_sources_response.DeleteTestSourcesResponse":
        """<p>Removes monitoring sources from a test. The operation is transactional and idempotent — removing a source that is not attached is a no-op.</p>

        Args:
            test_id (str): <p>The identifier of the test to remove sources from.</p>
            service_arn (str): <p>The ARN of the service the test belongs to.</p>
            test_sources (list[capo_resiliencehubv2.types.test_source_input.TestSourceInput]): <p>The monitoring sources to remove.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.conflict_exception.ConflictException: <p>Conflict — resource already exists.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.delete_test_sources_request.DeleteTestSourcesRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.delete_test_sources_response.DeleteTestSourcesResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.delete_test_sources

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.delete_test_sources.async_delete_test_sources(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteTestSources")
        )
        input_: capo_resiliencehubv2.types.delete_test_sources_request.DeleteTestSourcesRequest = {
            "test_id": test_id,
            "service_arn": service_arn,
            "test_sources": test_sources,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_test_template(
        self,
        *,
        test_template_arn: "capo_resiliencehubv2.types.service_owned_arn.ServiceOwnedArn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
    ) -> "capo_resiliencehubv2.types.delete_test_template_response.DeleteTestTemplateResponse":
        """<p>Deletes a custom test template and all of its versions. You can't delete recommended test templates.</p>

        Args:
            test_template_arn (str): <p>The ARN of the test template to delete.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.conflict_exception.ConflictException: <p>Conflict — resource already exists.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.throttling_exception.ThrottlingException: <p>Too many requests — rate limit exceeded.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.delete_test_template_request.DeleteTestTemplateRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.delete_test_template_response.DeleteTestTemplateResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.delete_test_template

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.delete_test_template.async_delete_test_template(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteTestTemplate")
        )
        input_: capo_resiliencehubv2.types.delete_test_template_request.DeleteTestTemplateRequest = {
            "test_template_arn": test_template_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_user_journey(
        self,
        *,
        system_arn: "capo_resiliencehubv2.types.arn.Arn",
        user_journey_id: "capo_resiliencehubv2.types.user_journey_id.UserJourneyId",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
    ) -> "capo_resiliencehubv2.types.delete_user_journey_response.DeleteUserJourneyResponse":
        """<p>Deletes a user journey.</p>

        Args:
            user_journey_id (str): <p>The identifier of the user journey to delete.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.conflict_exception.ConflictException: <p>Conflict — resource already exists.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.delete_user_journey_request.DeleteUserJourneyRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.delete_user_journey_response.DeleteUserJourneyResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.delete_user_journey

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.delete_user_journey.async_delete_user_journey(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteUserJourney")
        )
        input_: capo_resiliencehubv2.types.delete_user_journey_request.DeleteUserJourneyRequest = {
            "system_arn": system_arn,
            "user_journey_id": user_journey_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_dependency_insights(
        self,
        *,
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
    ) -> "capo_resiliencehubv2.types.get_dependency_insights_response.GetDependencyInsightsResponse":
        """<p>Retrieves the dependency insights generated for a service. The response reports the current generation status; insights are populated once generation has completed. If generation failed, the response includes an error code, whose possible values are listed under the response's errorCode field, and a message describing the cause. To use this operation, you must have the <code>resiliencehub:GetDependencyInsights</code> permission on the service.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.throttling_exception.ThrottlingException: <p>Too many requests — rate limit exceeded.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.get_dependency_insights_request.GetDependencyInsightsRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.get_dependency_insights_response.GetDependencyInsightsResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.get_dependency_insights

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.get_dependency_insights.async_get_dependency_insights(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetDependencyInsights")
        )
        input_: capo_resiliencehubv2.types.get_dependency_insights_request.GetDependencyInsightsRequest = {
            "service_arn": service_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_failure_mode_finding(
        self,
        *,
        finding_id: "capo_resiliencehubv2.types.uuid.Uuid",
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
    ) -> "capo_resiliencehubv2.types.get_failure_mode_finding_response.GetFailureModeFindingResponse":
        """<p>Retrieves a finding by findingId.</p>

        Args:
            finding_id (str): <p>The unique identifier of the finding to retrieve.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.get_failure_mode_finding_request.GetFailureModeFindingRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.get_failure_mode_finding_response.GetFailureModeFindingResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.get_failure_mode_finding

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.get_failure_mode_finding.async_get_failure_mode_finding(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetFailureModeFinding")
        )
        input_: capo_resiliencehubv2.types.get_failure_mode_finding_request.GetFailureModeFindingRequest = {
            "finding_id": finding_id,
            "service_arn": service_arn,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_policy(
        self,
        *,
        policy_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
    ) -> "capo_resiliencehubv2.types.get_policy_response.GetPolicyResponse":
        """<p>Retrieves a resilience policy by ARN.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.get_policy_request.GetPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.get_policy_response.GetPolicyResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.get_policy

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.get_policy.async_get_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_resiliencehubv2.types.get_policy_response.GetPolicyResponse",
        ) -> dict[str, Any]:
            import capo_resiliencehubv2.types.get_policy_response

            return capo_resiliencehubv2.types.get_policy_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetPolicy", redact_output=_redact_output),
        )
        input_: capo_resiliencehubv2.types.get_policy_request.GetPolicyRequest = {
            "policy_arn": policy_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_resilience_score(
        self,
        *,
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        signals: Optional[
            "capo_resiliencehubv2.types.scoring_signals.ScoringSignals"
        ] = None,
        score_thresholds: Optional[
            "capo_resiliencehubv2.types.score_thresholds.ScoreThresholds"
        ] = None,
    ) -> "capo_resiliencehubv2.types.get_resilience_score_response.GetResilienceScoreResponse":
        """<p>Retrieves the resilience score of a service, or previews it under a proposed scoring configuration.</p>

        Args:
            service_arn (str): <p>The ARN of the service to retrieve the score for.</p>
            signals (capo_resiliencehubv2.types.scoring_signals.ScoringSignals, optional): <p>The signal settings of a proposed scoring configuration to preview.</p>
            score_thresholds (capo_resiliencehubv2.types.score_thresholds.ScoreThresholds, optional): <p>The score thresholds of a proposed scoring configuration to preview.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.throttling_exception.ThrottlingException: <p>Too many requests — rate limit exceeded.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.get_resilience_score_request.GetResilienceScoreRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.get_resilience_score_response.GetResilienceScoreResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.get_resilience_score

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.get_resilience_score.async_get_resilience_score(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetResilienceScore")
        )
        input_: capo_resiliencehubv2.types.get_resilience_score_request.GetResilienceScoreRequest = {
            "service_arn": service_arn
        }
        if signals is not None:
            input_["signals"] = signals
        if score_thresholds is not None:
            input_["score_thresholds"] = score_thresholds

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_scoring_configuration(
        self, *, config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None
    ) -> "capo_resiliencehubv2.types.get_scoring_configuration_response.GetScoringConfigurationResponse":
        """<p>Retrieves the active resilience scoring configuration for your account.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.get_scoring_configuration_request.GetScoringConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.get_scoring_configuration_response.GetScoringConfigurationResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.get_scoring_configuration

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.get_scoring_configuration.async_get_scoring_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetScoringConfiguration")
        )
        input_: capo_resiliencehubv2.types.get_scoring_configuration_request.GetScoringConfigurationRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_service(
        self,
        *,
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
    ) -> "capo_resiliencehubv2.types.get_service_response.GetServiceResponse":
        """<p>Retrieves a service by ARN.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.get_service_request.GetServiceRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.get_service_response.GetServiceResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.get_service

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.get_service.async_get_service(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_resiliencehubv2.types.get_service_response.GetServiceResponse",
        ) -> dict[str, Any]:
            import capo_resiliencehubv2.types.get_service_response

            return capo_resiliencehubv2.types.get_service_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetService", redact_output=_redact_output),
        )
        input_: capo_resiliencehubv2.types.get_service_request.GetServiceRequest = {
            "service_arn": service_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def wait_until_service_assessment_completed(
        self,
        *,
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        max_wait_time: float,
        min_delay: float = 30,
        max_delay: float = 120,
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
    ) -> "capo_resiliencehubv2.types.get_service_response.GetServiceResponse":
        """Wait until a service assessment completes successfully

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_resiliencehubv2.types.get_service_response.GetServiceResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_service(  # noqa: F841
                    config_overrides=config_overrides, service_arn=service_arn
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("service.assessment_status", op_output),
                "stringEquals",
                "SUCCESS",
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("service.assessment_status", op_output),
                "stringEquals",
                "FAILED",
            ):
                raise WaiterFailedError(
                    "service_assessment_completed",
                    "output service.assessmentStatus stringEquals FAILED (state=failure)",
                )
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("service_assessment_completed", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def wait_until_service_resource_discovery_completed(
        self,
        *,
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        max_wait_time: float,
        min_delay: float = 30,
        max_delay: float = 120,
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
    ) -> "capo_resiliencehubv2.types.get_service_response.GetServiceResponse":
        """Wait until service resource discovery completes

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_resiliencehubv2.types.get_service_response.GetServiceResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_service(  # noqa: F841
                    config_overrides=config_overrides, service_arn=service_arn
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("service.resource_discovery.status", op_output),
                "stringEquals",
                "SUCCEEDED",
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("service.resource_discovery.status", op_output),
                "stringEquals",
                "COMPLETED_WITH_FAILURES",
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("service.resource_discovery.status", op_output),
                "stringEquals",
                "FAILED",
            ):
                raise WaiterFailedError(
                    "service_resource_discovery_completed",
                    "output service.resourceDiscovery.status stringEquals FAILED (state=failure)",
                )
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError(
                    "service_resource_discovery_completed", max_wait_time
                )
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def get_system(
        self,
        *,
        system_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
    ) -> "capo_resiliencehubv2.types.get_system_response.GetSystemResponse":
        """<p>Retrieves a system by ARN.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.get_system_request.GetSystemRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.get_system_response.GetSystemResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.get_system

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.get_system.async_get_system(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_resiliencehubv2.types.get_system_response.GetSystemResponse",
        ) -> dict[str, Any]:
            import capo_resiliencehubv2.types.get_system_response

            return capo_resiliencehubv2.types.get_system_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetSystem", redact_output=_redact_output),
        )
        input_: capo_resiliencehubv2.types.get_system_request.GetSystemRequest = {
            "system_arn": system_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_test(
        self,
        *,
        test_id: "capo_resiliencehubv2.types.test_id.TestId",
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
    ) -> "capo_resiliencehubv2.types.get_test_response.GetTestResponse":
        """<p>Retrieves a test by ID.</p>

        Args:
            test_id (str): <p>The identifier of the test to retrieve.</p>
            service_arn (str): <p>The ARN of the service the test belongs to.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.get_test_request.GetTestRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.get_test_response.GetTestResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.get_test

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.get_test.async_get_test(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTest")
        )
        input_: capo_resiliencehubv2.types.get_test_request.GetTestRequest = {
            "test_id": test_id,
            "service_arn": service_arn,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_test_run(
        self,
        *,
        test_run_id: "capo_resiliencehubv2.types.test_run_id.TestRunId",
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
    ) -> "capo_resiliencehubv2.types.get_test_run_response.GetTestRunResponse":
        """<p>Retrieves a test run by ID, including its status, results, and the configuration snapshotted when the run started.</p>

        Args:
            test_run_id (str): <p>The identifier of the test run to retrieve.</p>
            service_arn (str): <p>The ARN of the service the test run belongs to.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.get_test_run_request.GetTestRunRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.get_test_run_response.GetTestRunResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.get_test_run

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.get_test_run.async_get_test_run(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTestRun")
        )
        input_: capo_resiliencehubv2.types.get_test_run_request.GetTestRunRequest = {
            "test_run_id": test_run_id,
            "service_arn": service_arn,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_test_template(
        self,
        *,
        test_template_arn: "capo_resiliencehubv2.types.service_owned_arn.ServiceOwnedArn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        test_template_version: Optional[
            "capo_resiliencehubv2.types.test_template_version_id.TestTemplateVersionId"
        ] = None,
    ) -> (
        "capo_resiliencehubv2.types.get_test_template_response.GetTestTemplateResponse"
    ):
        """<p>Retrieves a resilience test template by ARN, including the parameters it accepts and the fault actions it runs.</p>

        Args:
            test_template_arn (str): <p>The ARN of the test template to retrieve.</p>
            test_template_version (str, optional): <p>The version of the test template to retrieve. If you don't specify a version, the operation returns the latest version.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.throttling_exception.ThrottlingException: <p>Too many requests — rate limit exceeded.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.get_test_template_request.GetTestTemplateRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.get_test_template_response.GetTestTemplateResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.get_test_template

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.get_test_template.async_get_test_template(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_resiliencehubv2.types.get_test_template_response.GetTestTemplateResponse",
        ) -> dict[str, Any]:
            import capo_resiliencehubv2.types.get_test_template_response

            return (
                capo_resiliencehubv2.types.get_test_template_response._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetTestTemplate", redact_output=_redact_output),
        )
        input_: capo_resiliencehubv2.types.get_test_template_request.GetTestTemplateRequest = {
            "test_template_arn": test_template_arn
        }
        if test_template_version is not None:
            input_["test_template_version"] = test_template_version

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_user_journey(
        self,
        *,
        system_arn: "capo_resiliencehubv2.types.arn.Arn",
        user_journey_id: "capo_resiliencehubv2.types.user_journey_id.UserJourneyId",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
    ) -> "capo_resiliencehubv2.types.get_user_journey_response.GetUserJourneyResponse":
        """<p>Retrieves a user journey.</p>

        Args:
            user_journey_id (str): <p>The identifier of the user journey to retrieve.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.get_user_journey_request.GetUserJourneyRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.get_user_journey_response.GetUserJourneyResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.get_user_journey

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.get_user_journey.async_get_user_journey(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetUserJourney")
        )
        input_: capo_resiliencehubv2.types.get_user_journey_request.GetUserJourneyRequest = {
            "system_arn": system_arn,
            "user_journey_id": user_journey_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def import_app(
        self,
        *,
        v1_app_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        policy_arn: Optional["capo_resiliencehubv2.types.arn.Arn"] = None,
        kms_key_id: Optional["capo_resiliencehubv2.types.kms_key_id.KmsKeyId"] = None,
        skip_manually_added_resources: Optional[bool] = None,
        associated_systems: Optional[
            "capo_resiliencehubv2.types.associated_system_list.AssociatedSystemList"
        ] = None,
        tags: Optional["capo_resiliencehubv2.types.tag_map.TagMap"] = None,
        client_token: Optional[
            "capo_resiliencehubv2.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_resiliencehubv2.types.import_app_response.ImportAppResponse":
        """<p>Imports a V1 app into the V2 resource model, creating a service with the same name.</p>

        Args:
            skip_manually_added_resources (bool, optional): <p>Whether to skip manually added resources during import.</p>
            associated_systems (list[capo_resiliencehubv2.types.associated_system.AssociatedSystem], optional): <p>The systems to associate with the imported service.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.conflict_exception.ConflictException: <p>Conflict — resource already exists.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>Service quota exceeded.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.import_app_request.ImportAppRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.import_app_response.ImportAppResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.import_app

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.import_app.async_import_app(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_resiliencehubv2.types.import_app_request.ImportAppRequest",
        ) -> dict[str, Any]:
            import capo_resiliencehubv2.types.import_app_request

            return capo_resiliencehubv2.types.import_app_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_resiliencehubv2.types.import_app_response.ImportAppResponse",
        ) -> dict[str, Any]:
            import capo_resiliencehubv2.types.import_app_response

            return capo_resiliencehubv2.types.import_app_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "ImportApp", redact_input=_redact_input, redact_output=_redact_output
            ),
        )
        input_: capo_resiliencehubv2.types.import_app_request.ImportAppRequest = {
            "v1_app_arn": v1_app_arn
        }
        if policy_arn is not None:
            input_["policy_arn"] = policy_arn
        if kms_key_id is not None:
            input_["kms_key_id"] = kms_key_id
        if skip_manually_added_resources is not None:
            input_["skip_manually_added_resources"] = skip_manually_added_resources
        if associated_systems is not None:
            input_["associated_systems"] = associated_systems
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

    async def import_policy(
        self,
        *,
        v1_policy_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        kms_key_id: Optional["capo_resiliencehubv2.types.kms_key_id.KmsKeyId"] = None,
        availability_slo: Optional[
            "capo_resiliencehubv2.types.availability_slo.AvailabilitySlo"
        ] = None,
        multi_az_disaster_recovery_approach: Optional[
            "capo_resiliencehubv2.types.multi_az_disaster_recovery_approach.MultiAzDisasterRecoveryApproach"
        ] = None,
        multi_region_disaster_recovery_approach: Optional[
            "capo_resiliencehubv2.types.multi_region_disaster_recovery_approach.MultiRegionDisasterRecoveryApproach"
        ] = None,
        tags: Optional["capo_resiliencehubv2.types.tag_map.TagMap"] = None,
        client_token: Optional[
            "capo_resiliencehubv2.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_resiliencehubv2.types.import_policy_response.ImportPolicyResponse":
        """<p>Imports a V1 policy into V2, mapping RTO/RPO values from V1 scenarios.</p>

        Args:
            availability_slo (capo_resiliencehubv2.types.availability_slo.AvailabilitySlo, optional): <p>The availability SLO to set on the imported policy.</p>
            multi_az_disaster_recovery_approach (capo_resiliencehubv2.types.multi_az_disaster_recovery_approach.MultiAzDisasterRecoveryApproach, optional): <p>The multi-AZ disaster recovery approach for the imported policy.</p>
            multi_region_disaster_recovery_approach (capo_resiliencehubv2.types.multi_region_disaster_recovery_approach.MultiRegionDisasterRecoveryApproach, optional): <p>The multi-Region disaster recovery approach for the imported policy.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.conflict_exception.ConflictException: <p>Conflict — resource already exists.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>Service quota exceeded.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.import_policy_request.ImportPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.import_policy_response.ImportPolicyResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.import_policy

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.import_policy.async_import_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_resiliencehubv2.types.import_policy_request.ImportPolicyRequest",
        ) -> dict[str, Any]:
            import capo_resiliencehubv2.types.import_policy_request

            return capo_resiliencehubv2.types.import_policy_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_resiliencehubv2.types.import_policy_response.ImportPolicyResponse",
        ) -> dict[str, Any]:
            import capo_resiliencehubv2.types.import_policy_response

            return capo_resiliencehubv2.types.import_policy_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "ImportPolicy", redact_input=_redact_input, redact_output=_redact_output
            ),
        )
        input_: capo_resiliencehubv2.types.import_policy_request.ImportPolicyRequest = {
            "v1_policy_arn": v1_policy_arn
        }
        if kms_key_id is not None:
            input_["kms_key_id"] = kms_key_id
        if availability_slo is not None:
            input_["availability_slo"] = availability_slo
        if multi_az_disaster_recovery_approach is not None:
            input_["multi_az_disaster_recovery_approach"] = (
                multi_az_disaster_recovery_approach
            )
        if multi_region_disaster_recovery_approach is not None:
            input_["multi_region_disaster_recovery_approach"] = (
                multi_region_disaster_recovery_approach
            )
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

    async def list_assertions(
        self,
        *,
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        source: Optional[
            "capo_resiliencehubv2.types.assertion_source.AssertionSource"
        ] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "capo_resiliencehubv2.types.list_assertions_response.ListAssertionsResponse":
        """<p>Lists resilience assertions for a service.</p>

        Args:
            source (capo_resiliencehubv2.types.assertion_source.AssertionSource, optional): <p>Filter assertions by source type.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.list_assertions_request.ListAssertionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.list_assertions_response.ListAssertionsResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.list_assertions

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.list_assertions.async_list_assertions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAssertions")
        )
        input_: capo_resiliencehubv2.types.list_assertions_request.ListAssertionsRequest = {
            "service_arn": service_arn
        }
        if source is not None:
            input_["source"] = source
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

    async def iter_list_assertions(
        self,
        *,
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        source: Optional[
            "capo_resiliencehubv2.types.assertion_source.AssertionSource"
        ] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_resiliencehubv2.types.assertion.Assertion]":
        _token = next_token
        while True:
            _response = await self.list_assertions(
                config_overrides=config_overrides,
                service_arn=service_arn,
                source=source,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("assertions",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_dependencies(
        self,
        *,
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        service_arn: Optional["capo_resiliencehubv2.types.arn.Arn"] = None,
        query_range_start_time: Optional[datetime.datetime] = None,
        query_range_end_time: Optional[datetime.datetime] = None,
        query_range_granularity: Optional[
            "capo_resiliencehubv2.types.query_granularity.QueryGranularity"
        ] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> (
        "capo_resiliencehubv2.types.list_dependencies_response.ListDependenciesResponse"
    ):
        """<p>Lists dependencies discovered for services.</p>

        Args:
            query_range_start_time (datetime.datetime, optional): <p>The start time for the dependency query range.</p>
            query_range_end_time (datetime.datetime, optional): <p>The end time for the dependency query range.</p>
            query_range_granularity (capo_resiliencehubv2.types.query_granularity.QueryGranularity, optional): <p>The granularity for the dependency query range.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.list_dependencies_request.ListDependenciesRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.list_dependencies_response.ListDependenciesResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.list_dependencies

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.list_dependencies.async_list_dependencies(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListDependencies")
        )
        input_: capo_resiliencehubv2.types.list_dependencies_request.ListDependenciesRequest = {}
        if service_arn is not None:
            input_["service_arn"] = service_arn
        if query_range_start_time is not None:
            input_["query_range_start_time"] = query_range_start_time
        if query_range_end_time is not None:
            input_["query_range_end_time"] = query_range_end_time
        if query_range_granularity is not None:
            input_["query_range_granularity"] = query_range_granularity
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

    async def iter_list_dependencies(
        self,
        *,
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        service_arn: Optional["capo_resiliencehubv2.types.arn.Arn"] = None,
        query_range_start_time: Optional[datetime.datetime] = None,
        query_range_end_time: Optional[datetime.datetime] = None,
        query_range_granularity: Optional[
            "capo_resiliencehubv2.types.query_granularity.QueryGranularity"
        ] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> (
        "AsyncIterator[capo_resiliencehubv2.types.dependency_summary.DependencySummary]"
    ):
        _token = next_token
        while True:
            _response = await self.list_dependencies(
                config_overrides=config_overrides,
                service_arn=service_arn,
                query_range_start_time=query_range_start_time,
                query_range_end_time=query_range_end_time,
                query_range_granularity=query_range_granularity,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("dependency_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_failure_mode_assessments(
        self,
        *,
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        assessment_statuses: Optional[
            "capo_resiliencehubv2.types.assessment_status_list.AssessmentStatusList"
        ] = None,
        started_after: Optional[datetime.datetime] = None,
        ended_before: Optional[datetime.datetime] = None,
        sort_by: Optional[
            "capo_resiliencehubv2.types.assessment_sort_field.AssessmentSortField"
        ] = None,
        sort_order: Optional["capo_resiliencehubv2.types.sort_order.SortOrder"] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "capo_resiliencehubv2.types.list_failure_mode_assessments_response.ListFailureModeAssessmentsResponse":
        """<p>Lists failure mode assessments.</p>

        Args:
            assessment_statuses (list[capo_resiliencehubv2.types.assessment_status.AssessmentStatus], optional): <p>Specifies the assessment statuses to include in the results.</p>
            started_after (datetime.datetime, optional): <p>Specifies that only assessments that started at or after this timestamp appear in the results.</p>
            ended_before (datetime.datetime, optional): <p>Specifies that only assessments that ended at or before this timestamp appear in the results.</p>
            sort_by (capo_resiliencehubv2.types.assessment_sort_field.AssessmentSortField, optional): <p>The field to use for sorting failure mode assessments.</p>
            sort_order (capo_resiliencehubv2.types.sort_order.SortOrder, optional): <p>The sort order for results.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.list_failure_mode_assessments_request.ListFailureModeAssessmentsRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.list_failure_mode_assessments_response.ListFailureModeAssessmentsResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.list_failure_mode_assessments

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.list_failure_mode_assessments.async_list_failure_mode_assessments(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListFailureModeAssessments")
        )
        input_: capo_resiliencehubv2.types.list_failure_mode_assessments_request.ListFailureModeAssessmentsRequest = {
            "service_arn": service_arn
        }
        if assessment_statuses is not None:
            input_["assessment_statuses"] = assessment_statuses
        if started_after is not None:
            input_["started_after"] = started_after
        if ended_before is not None:
            input_["ended_before"] = ended_before
        if sort_by is not None:
            input_["sort_by"] = sort_by
        if sort_order is not None:
            input_["sort_order"] = sort_order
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

    async def iter_list_failure_mode_assessments(
        self,
        *,
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        assessment_statuses: Optional[
            "capo_resiliencehubv2.types.assessment_status_list.AssessmentStatusList"
        ] = None,
        started_after: Optional[datetime.datetime] = None,
        ended_before: Optional[datetime.datetime] = None,
        sort_by: Optional[
            "capo_resiliencehubv2.types.assessment_sort_field.AssessmentSortField"
        ] = None,
        sort_order: Optional["capo_resiliencehubv2.types.sort_order.SortOrder"] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> (
        "AsyncIterator[capo_resiliencehubv2.types.assessment_summary.AssessmentSummary]"
    ):
        _token = next_token
        while True:
            _response = await self.list_failure_mode_assessments(
                config_overrides=config_overrides,
                service_arn=service_arn,
                assessment_statuses=assessment_statuses,
                started_after=started_after,
                ended_before=ended_before,
                sort_by=sort_by,
                sort_order=sort_order,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("assessment_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def wait_until_failure_mode_assessment_success(
        self,
        *,
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        max_wait_time: float,
        min_delay: float = 30,
        max_delay: float = 120,
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        assessment_statuses: Optional[
            "capo_resiliencehubv2.types.assessment_status_list.AssessmentStatusList"
        ] = None,
        started_after: Optional[datetime.datetime] = None,
        ended_before: Optional[datetime.datetime] = None,
        sort_by: Optional[
            "capo_resiliencehubv2.types.assessment_sort_field.AssessmentSortField"
        ] = None,
        sort_order: Optional["capo_resiliencehubv2.types.sort_order.SortOrder"] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "capo_resiliencehubv2.types.list_failure_mode_assessments_response.ListFailureModeAssessmentsResponse":
        """Wait until a failure mode assessment completes successfully

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            assessment_statuses (list[capo_resiliencehubv2.types.assessment_status.AssessmentStatus], optional): <p>Specifies the assessment statuses to include in the results.</p>
            started_after (datetime.datetime, optional): <p>Specifies that only assessments that started at or after this timestamp appear in the results.</p>
            ended_before (datetime.datetime, optional): <p>Specifies that only assessments that ended at or before this timestamp appear in the results.</p>
            sort_by (capo_resiliencehubv2.types.assessment_sort_field.AssessmentSortField, optional): <p>The field to use for sorting failure mode assessments.</p>
            sort_order (capo_resiliencehubv2.types.sort_order.SortOrder, optional): <p>The sort order for results.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_resiliencehubv2.types.list_failure_mode_assessments_response.ListFailureModeAssessmentsResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.list_failure_mode_assessments(  # noqa: F841
                    config_overrides=config_overrides,
                    service_arn=service_arn,
                    assessment_statuses=assessment_statuses,
                    started_after=started_after,
                    ended_before=ended_before,
                    sort_by=sort_by,
                    sort_order=sort_order,
                    max_results=max_results,
                    next_token=next_token,
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("length(assessment_summaries[]) == `0`", op_output),
                "booleanEquals",
                "true",
            ):
                pass
            elif op_output is not None and path_matches(
                jmespath.search("assessment_summaries[].assessment_status", op_output),
                "allStringEquals",
                "SUCCESS",
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("assessment_summaries[].assessment_status", op_output),
                "anyStringEquals",
                "FAILED",
            ):
                raise WaiterFailedError(
                    "failure_mode_assessment_success",
                    "output assessmentSummaries[].assessmentStatus anyStringEquals FAILED (state=failure)",
                )
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError(
                    "failure_mode_assessment_success", max_wait_time
                )
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def list_failure_mode_findings(
        self,
        *,
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        severity: Optional[
            "capo_resiliencehubv2.types.finding_severity.FindingSeverity"
        ] = None,
        failure_category: Optional[
            "capo_resiliencehubv2.types.failure_category.FailureCategory"
        ] = None,
        status: Optional[
            "capo_resiliencehubv2.types.finding_status.FindingStatus"
        ] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "capo_resiliencehubv2.types.list_failure_mode_findings_response.ListFailureModeFindingsResponse":
        """<p>List findings.</p>

        Args:
            severity (capo_resiliencehubv2.types.finding_severity.FindingSeverity, optional): <p>Filter findings by severity.</p>
            failure_category (capo_resiliencehubv2.types.failure_category.FailureCategory, optional): <p>Filter findings by failure category.</p>
            status (capo_resiliencehubv2.types.finding_status.FindingStatus, optional): <p>Filter findings by status.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.list_failure_mode_findings_request.ListFailureModeFindingsRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.list_failure_mode_findings_response.ListFailureModeFindingsResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.list_failure_mode_findings

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.list_failure_mode_findings.async_list_failure_mode_findings(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListFailureModeFindings")
        )
        input_: capo_resiliencehubv2.types.list_failure_mode_findings_request.ListFailureModeFindingsRequest = {
            "service_arn": service_arn
        }
        if severity is not None:
            input_["severity"] = severity
        if failure_category is not None:
            input_["failure_category"] = failure_category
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

    async def iter_list_failure_mode_findings(
        self,
        *,
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        severity: Optional[
            "capo_resiliencehubv2.types.finding_severity.FindingSeverity"
        ] = None,
        failure_category: Optional[
            "capo_resiliencehubv2.types.failure_category.FailureCategory"
        ] = None,
        status: Optional[
            "capo_resiliencehubv2.types.finding_status.FindingStatus"
        ] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_resiliencehubv2.types.finding_summary.FindingSummary]":
        _token = next_token
        while True:
            _response = await self.list_failure_mode_findings(
                config_overrides=config_overrides,
                service_arn=service_arn,
                severity=severity,
                failure_category=failure_category,
                status=status,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("findings_summary",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_input_sources(
        self,
        *,
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        type: Optional[
            "capo_resiliencehubv2.types.input_source_type.InputSourceType"
        ] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "capo_resiliencehubv2.types.list_input_sources_response.ListInputSourcesResponse":
        """<p>Lists input sources for a service.</p>

        Args:
            type (capo_resiliencehubv2.types.input_source_type.InputSourceType, optional): <p>Filter input sources by type.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.list_input_sources_request.ListInputSourcesRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.list_input_sources_response.ListInputSourcesResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.list_input_sources

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.list_input_sources.async_list_input_sources(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_resiliencehubv2.types.list_input_sources_response.ListInputSourcesResponse",
        ) -> dict[str, Any]:
            import capo_resiliencehubv2.types.list_input_sources_response

            return capo_resiliencehubv2.types.list_input_sources_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListInputSources", redact_output=_redact_output),
        )
        input_: capo_resiliencehubv2.types.list_input_sources_request.ListInputSourcesRequest = {
            "service_arn": service_arn
        }
        if type is not None:
            input_["type"] = type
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

    async def iter_list_input_sources(
        self,
        *,
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        type: Optional[
            "capo_resiliencehubv2.types.input_source_type.InputSourceType"
        ] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_resiliencehubv2.types.input_source_summary.InputSourceSummary]":
        _token = next_token
        while True:
            _response = await self.list_input_sources(
                config_overrides=config_overrides,
                service_arn=service_arn,
                type=type,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("input_source_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_policies(
        self,
        *,
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        account_id: Optional["capo_resiliencehubv2.types.account_id.AccountId"] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "capo_resiliencehubv2.types.list_policies_response.ListPoliciesResponse":
        """<p>Lists resilience policies.</p>

        Args:
            account_id (str, optional): <p>The identifier of the account that owns the policies to include in the results.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.list_policies_request.ListPoliciesRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.list_policies_response.ListPoliciesResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.list_policies

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.list_policies.async_list_policies(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListPolicies")
        )
        input_: capo_resiliencehubv2.types.list_policies_request.ListPoliciesRequest = {}
        if account_id is not None:
            input_["account_id"] = account_id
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

    async def iter_list_policies(
        self,
        *,
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        account_id: Optional["capo_resiliencehubv2.types.account_id.AccountId"] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_resiliencehubv2.types.policy_summary.PolicySummary]":
        _token = next_token
        while True:
            _response = await self.list_policies(
                config_overrides=config_overrides,
                account_id=account_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("policy_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_policy_events(
        self,
        *,
        policy_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        event_types: Optional[
            "capo_resiliencehubv2.types.policy_event_type_list.PolicyEventTypeList"
        ] = None,
        start_time: Optional[datetime.datetime] = None,
        end_time: Optional[datetime.datetime] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "capo_resiliencehubv2.types.list_policy_events_response.ListPolicyEventsResponse":
        """<p>Lists events for a resilience policy, including services that started or stopped using it, changes to cross-account sharing, and deletion of the policy.</p>

        Args:
            event_types (list[capo_resiliencehubv2.types.policy_event_type.PolicyEventType], optional): <p>The type of events to include in the results.</p>
            start_time (datetime.datetime, optional): <p>The start time for filtering events.</p>
            end_time (datetime.datetime, optional): <p>The end time for filtering events.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.list_policy_events_request.ListPolicyEventsRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.list_policy_events_response.ListPolicyEventsResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.list_policy_events

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.list_policy_events.async_list_policy_events(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListPolicyEvents")
        )
        input_: capo_resiliencehubv2.types.list_policy_events_request.ListPolicyEventsRequest = {
            "policy_arn": policy_arn
        }
        if event_types is not None:
            input_["event_types"] = event_types
        if start_time is not None:
            input_["start_time"] = start_time
        if end_time is not None:
            input_["end_time"] = end_time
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

    async def iter_list_policy_events(
        self,
        *,
        policy_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        event_types: Optional[
            "capo_resiliencehubv2.types.policy_event_type_list.PolicyEventTypeList"
        ] = None,
        start_time: Optional[datetime.datetime] = None,
        end_time: Optional[datetime.datetime] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_resiliencehubv2.types.policy_event.PolicyEvent]":
        _token = next_token
        while True:
            _response = await self.list_policy_events(
                config_overrides=config_overrides,
                policy_arn=policy_arn,
                event_types=event_types,
                start_time=start_time,
                end_time=end_time,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("events",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_reports(
        self,
        *,
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        service_arn: Optional["capo_resiliencehubv2.types.arn.Arn"] = None,
        report_type: Optional[
            "capo_resiliencehubv2.types.report_type.ReportType"
        ] = None,
        test_run_id: Optional[
            "capo_resiliencehubv2.types.test_run_id.TestRunId"
        ] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "capo_resiliencehubv2.types.list_reports_response.ListReportsResponse":
        """<p>List reports for a service, or all reports owned by the account if serviceArn is not provided.</p>

        Args:
            service_arn (str, optional): <p>Optional. If not provided, lists all reports owned by the account.</p>
            report_type (capo_resiliencehubv2.types.report_type.ReportType, optional): <p>Filter reports by type.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.throttling_exception.ThrottlingException: <p>Too many requests — rate limit exceeded.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.list_reports_request.ListReportsRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.list_reports_response.ListReportsResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.list_reports

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.list_reports.async_list_reports(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListReports")
        )
        input_: capo_resiliencehubv2.types.list_reports_request.ListReportsRequest = {}
        if service_arn is not None:
            input_["service_arn"] = service_arn
        if report_type is not None:
            input_["report_type"] = report_type
        if test_run_id is not None:
            input_["test_run_id"] = test_run_id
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

    async def iter_list_reports(
        self,
        *,
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        service_arn: Optional["capo_resiliencehubv2.types.arn.Arn"] = None,
        report_type: Optional[
            "capo_resiliencehubv2.types.report_type.ReportType"
        ] = None,
        test_run_id: Optional[
            "capo_resiliencehubv2.types.test_run_id.TestRunId"
        ] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_resiliencehubv2.types.report_generation_result.ReportGenerationResult]":
        _token = next_token
        while True:
            _response = await self.list_reports(
                config_overrides=config_overrides,
                service_arn=service_arn,
                report_type=report_type,
                test_run_id=test_run_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("report_generation_results",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def wait_until_report_succeeded(
        self,
        *,
        max_wait_time: float,
        min_delay: float = 30,
        max_delay: float = 120,
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        service_arn: Optional["capo_resiliencehubv2.types.arn.Arn"] = None,
        report_type: Optional[
            "capo_resiliencehubv2.types.report_type.ReportType"
        ] = None,
        test_run_id: Optional[
            "capo_resiliencehubv2.types.test_run_id.TestRunId"
        ] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "capo_resiliencehubv2.types.list_reports_response.ListReportsResponse":
        """Wait until report generation succeeds

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            service_arn (str, optional): <p>Optional. If not provided, lists all reports owned by the account.</p>
            report_type (capo_resiliencehubv2.types.report_type.ReportType, optional): <p>Filter reports by type.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_resiliencehubv2.types.list_reports_response.ListReportsResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.list_reports(  # noqa: F841
                    config_overrides=config_overrides,
                    service_arn=service_arn,
                    report_type=report_type,
                    test_run_id=test_run_id,
                    max_results=max_results,
                    next_token=next_token,
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search(
                    "length(report_generation_results[]) == `0`", op_output
                ),
                "booleanEquals",
                "true",
            ):
                pass
            elif op_output is not None and path_matches(
                jmespath.search("report_generation_results[].status", op_output),
                "allStringEquals",
                "SUCCEEDED",
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("report_generation_results[].status", op_output),
                "anyStringEquals",
                "FAILED",
            ):
                raise WaiterFailedError(
                    "report_succeeded",
                    "output reportGenerationResults[].status anyStringEquals FAILED (state=failure)",
                )
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("report_succeeded", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def list_resolved_test_run_target_resources(
        self,
        *,
        test_run_id: "capo_resiliencehubv2.types.test_run_id.TestRunId",
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "capo_resiliencehubv2.types.list_resolved_test_run_target_resources_response.ListResolvedTestRunTargetResourcesResponse":
        """<p>Lists the AWS resources that AWS Fault Injection Service (AWS FIS) resolved as targets for a test run.</p>

        Args:
            test_run_id (str): <p>The identifier of the test run to list resolved target resources for.</p>
            service_arn (str): <p>The ARN of the service the test run belongs to.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.list_resolved_test_run_target_resources_request.ListResolvedTestRunTargetResourcesRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.list_resolved_test_run_target_resources_response.ListResolvedTestRunTargetResourcesResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.list_resolved_test_run_target_resources

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.list_resolved_test_run_target_resources.async_list_resolved_test_run_target_resources(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListResolvedTestRunTargetResources")
        )
        input_: capo_resiliencehubv2.types.list_resolved_test_run_target_resources_request.ListResolvedTestRunTargetResourcesRequest = {
            "test_run_id": test_run_id,
            "service_arn": service_arn,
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

    async def iter_list_resolved_test_run_target_resources(
        self,
        *,
        test_run_id: "capo_resiliencehubv2.types.test_run_id.TestRunId",
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_resiliencehubv2.types.resolved_target_resource.ResolvedTargetResource]":
        _token = next_token
        while True:
            _response = await self.list_resolved_test_run_target_resources(
                config_overrides=config_overrides,
                test_run_id=test_run_id,
                service_arn=service_arn,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("resolved_target_resources",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_resources(
        self,
        *,
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        service_function_id: Optional[
            "capo_resiliencehubv2.types.entity_id.EntityId"
        ] = None,
        aws_region: Optional["capo_resiliencehubv2.types.aws_region.AwsRegion"] = None,
        resource_types: Optional[
            "capo_resiliencehubv2.types.resource_type_filter_list.ResourceTypeFilterList"
        ] = None,
        billable: Optional[bool] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "capo_resiliencehubv2.types.list_resources_response.ListResourcesResponse":
        """<p>List resources.</p>

        Args:
            service_function_id (str, optional): <p>Filter resources by service function identifier.</p>
            aws_region (str, optional): <p>Filter resources by AWS Region.</p>
            resource_types (list[str], optional): <p>The CloudFormation resource types to include in the response.</p>
            billable (bool, optional): <p>Specifies whether to filter non-billable resources. When true (the default), the operation returns only billable resources.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.list_resources_request.ListResourcesRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.list_resources_response.ListResourcesResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.list_resources

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.list_resources.async_list_resources(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListResources")
        )
        input_: capo_resiliencehubv2.types.list_resources_request.ListResourcesRequest = {
            "service_arn": service_arn
        }
        if service_function_id is not None:
            input_["service_function_id"] = service_function_id
        if aws_region is not None:
            input_["aws_region"] = aws_region
        if resource_types is not None:
            input_["resource_types"] = resource_types
        if billable is not None:
            input_["billable"] = billable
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

    async def iter_list_resources(
        self,
        *,
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        service_function_id: Optional[
            "capo_resiliencehubv2.types.entity_id.EntityId"
        ] = None,
        aws_region: Optional["capo_resiliencehubv2.types.aws_region.AwsRegion"] = None,
        resource_types: Optional[
            "capo_resiliencehubv2.types.resource_type_filter_list.ResourceTypeFilterList"
        ] = None,
        billable: Optional[bool] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_resiliencehubv2.types.service_resource.ServiceResource]":
        _token = next_token
        while True:
            _response = await self.list_resources(
                config_overrides=config_overrides,
                service_arn=service_arn,
                service_function_id=service_function_id,
                aws_region=aws_region,
                resource_types=resource_types,
                billable=billable,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("service_resources",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_service_events(
        self,
        *,
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        event_types: Optional[
            "capo_resiliencehubv2.types.service_event_type_list.ServiceEventTypeList"
        ] = None,
        start_time: Optional[datetime.datetime] = None,
        end_time: Optional[datetime.datetime] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "capo_resiliencehubv2.types.list_service_events_response.ListServiceEventsResponse":
        """<p>Lists events for a service.</p>

        Args:
            event_types (list[capo_resiliencehubv2.types.service_event_type.ServiceEventType], optional): <p>The type of events to include in the results.</p>
            start_time (datetime.datetime, optional): <p>The start time for filtering events.</p>
            end_time (datetime.datetime, optional): <p>The end time for filtering events.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.list_service_events_request.ListServiceEventsRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.list_service_events_response.ListServiceEventsResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.list_service_events

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.list_service_events.async_list_service_events(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListServiceEvents")
        )
        input_: capo_resiliencehubv2.types.list_service_events_request.ListServiceEventsRequest = {
            "service_arn": service_arn
        }
        if event_types is not None:
            input_["event_types"] = event_types
        if start_time is not None:
            input_["start_time"] = start_time
        if end_time is not None:
            input_["end_time"] = end_time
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

    async def iter_list_service_events(
        self,
        *,
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        event_types: Optional[
            "capo_resiliencehubv2.types.service_event_type_list.ServiceEventTypeList"
        ] = None,
        start_time: Optional[datetime.datetime] = None,
        end_time: Optional[datetime.datetime] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_resiliencehubv2.types.service_event.ServiceEvent]":
        _token = next_token
        while True:
            _response = await self.list_service_events(
                config_overrides=config_overrides,
                service_arn=service_arn,
                event_types=event_types,
                start_time=start_time,
                end_time=end_time,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("events",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_service_functions(
        self,
        *,
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "capo_resiliencehubv2.types.list_service_functions_response.ListServiceFunctionsResponse":
        """<p>Lists service functions for a service.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.list_service_functions_request.ListServiceFunctionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.list_service_functions_response.ListServiceFunctionsResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.list_service_functions

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.list_service_functions.async_list_service_functions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListServiceFunctions")
        )
        input_: capo_resiliencehubv2.types.list_service_functions_request.ListServiceFunctionsRequest = {
            "service_arn": service_arn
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

    async def iter_list_service_functions(
        self,
        *,
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_resiliencehubv2.types.service_function.ServiceFunction]":
        _token = next_token
        while True:
            _response = await self.list_service_functions(
                config_overrides=config_overrides,
                service_arn=service_arn,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("service_functions",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_services(
        self,
        *,
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        system_arn: Optional["capo_resiliencehubv2.types.arn.Arn"] = None,
        user_journey_id: Optional[
            "capo_resiliencehubv2.types.user_journey_id.UserJourneyId"
        ] = None,
        ou_id: Optional["capo_resiliencehubv2.types.ou_id.OuId"] = None,
        account_id: Optional["capo_resiliencehubv2.types.account_id.AccountId"] = None,
        assessment_status: Optional[
            "capo_resiliencehubv2.types.assessment_status.AssessmentStatus"
        ] = None,
        policy_arn: Optional["capo_resiliencehubv2.types.arn.Arn"] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "capo_resiliencehubv2.types.list_services_response.ListServicesResponse":
        """<p>Lists services.</p>

        Args:
            user_journey_id (str, optional): <p>Filter services by user journey identifier.</p>
            ou_id (str, optional): <p>Filter services by organizational unit (OU) identifier.</p>
            account_id (str, optional): <p>Filter services by AWS account ID.</p>
            assessment_status (capo_resiliencehubv2.types.assessment_status.AssessmentStatus, optional): <p>Filter services by assessment status.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.list_services_request.ListServicesRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.list_services_response.ListServicesResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.list_services

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.list_services.async_list_services(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListServices")
        )
        input_: capo_resiliencehubv2.types.list_services_request.ListServicesRequest = {}
        if system_arn is not None:
            input_["system_arn"] = system_arn
        if user_journey_id is not None:
            input_["user_journey_id"] = user_journey_id
        if ou_id is not None:
            input_["ou_id"] = ou_id
        if account_id is not None:
            input_["account_id"] = account_id
        if assessment_status is not None:
            input_["assessment_status"] = assessment_status
        if policy_arn is not None:
            input_["policy_arn"] = policy_arn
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

    async def iter_list_services(
        self,
        *,
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        system_arn: Optional["capo_resiliencehubv2.types.arn.Arn"] = None,
        user_journey_id: Optional[
            "capo_resiliencehubv2.types.user_journey_id.UserJourneyId"
        ] = None,
        ou_id: Optional["capo_resiliencehubv2.types.ou_id.OuId"] = None,
        account_id: Optional["capo_resiliencehubv2.types.account_id.AccountId"] = None,
        assessment_status: Optional[
            "capo_resiliencehubv2.types.assessment_status.AssessmentStatus"
        ] = None,
        policy_arn: Optional["capo_resiliencehubv2.types.arn.Arn"] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_resiliencehubv2.types.service_summary.ServiceSummary]":
        _token = next_token
        while True:
            _response = await self.list_services(
                config_overrides=config_overrides,
                system_arn=system_arn,
                user_journey_id=user_journey_id,
                ou_id=ou_id,
                account_id=account_id,
                assessment_status=assessment_status,
                policy_arn=policy_arn,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("service_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_service_score_events(
        self,
        *,
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        start_time: Optional[datetime.datetime] = None,
        end_time: Optional[datetime.datetime] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "capo_resiliencehubv2.types.list_service_score_events_response.ListServiceScoreEventsResponse":
        """<p>Lists score events for a service.</p>

        Args:
            service_arn (str): <p>The ARN of the service to list score events for.</p>
            start_time (datetime.datetime, optional): <p>The start time for filtering events.</p>
            end_time (datetime.datetime, optional): <p>The end time for filtering events.</p>
            max_results (int, optional): <p>The maximum number of events to return, from 1 to 100. The default is 100.</p>
            next_token (str, optional): <p>The token for the next page of results.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.list_service_score_events_request.ListServiceScoreEventsRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.list_service_score_events_response.ListServiceScoreEventsResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.list_service_score_events

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.list_service_score_events.async_list_service_score_events(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListServiceScoreEvents")
        )
        input_: capo_resiliencehubv2.types.list_service_score_events_request.ListServiceScoreEventsRequest = {
            "service_arn": service_arn
        }
        if start_time is not None:
            input_["start_time"] = start_time
        if end_time is not None:
            input_["end_time"] = end_time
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

    async def iter_list_service_score_events(
        self,
        *,
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        start_time: Optional[datetime.datetime] = None,
        end_time: Optional[datetime.datetime] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_resiliencehubv2.types.service_score_event.ServiceScoreEvent]":
        _token = next_token
        while True:
            _response = await self.list_service_score_events(
                config_overrides=config_overrides,
                service_arn=service_arn,
                start_time=start_time,
                end_time=end_time,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("events",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_service_topology_edges(
        self,
        *,
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "capo_resiliencehubv2.types.list_service_topology_edges_response.ListServiceTopologyEdgesResponse":
        """<p>Lists topology edges for a service.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.list_service_topology_edges_request.ListServiceTopologyEdgesRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.list_service_topology_edges_response.ListServiceTopologyEdgesResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.list_service_topology_edges

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.list_service_topology_edges.async_list_service_topology_edges(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListServiceTopologyEdges")
        )
        input_: capo_resiliencehubv2.types.list_service_topology_edges_request.ListServiceTopologyEdgesRequest = {
            "service_arn": service_arn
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

    async def iter_list_service_topology_edges(
        self,
        *,
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_resiliencehubv2.types.service_topology_edge_summary.ServiceTopologyEdgeSummary]":
        _token = next_token
        while True:
            _response = await self.list_service_topology_edges(
                config_overrides=config_overrides,
                service_arn=service_arn,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("service_topology_edge_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_system_events(
        self,
        *,
        system_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        event_types: Optional[
            "capo_resiliencehubv2.types.system_event_type_list.SystemEventTypeList"
        ] = None,
        start_time: Optional[datetime.datetime] = None,
        end_time: Optional[datetime.datetime] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "capo_resiliencehubv2.types.list_system_events_response.ListSystemEventsResponse":
        """<p>Lists events for a system.</p>

        Args:
            event_types (list[capo_resiliencehubv2.types.system_event_type.SystemEventType], optional): <p>The type of events to include in the results.</p>
            start_time (datetime.datetime, optional): <p>The start time for filtering events.</p>
            end_time (datetime.datetime, optional): <p>The end time for filtering events.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.list_system_events_request.ListSystemEventsRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.list_system_events_response.ListSystemEventsResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.list_system_events

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.list_system_events.async_list_system_events(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListSystemEvents")
        )
        input_: capo_resiliencehubv2.types.list_system_events_request.ListSystemEventsRequest = {
            "system_arn": system_arn
        }
        if event_types is not None:
            input_["event_types"] = event_types
        if start_time is not None:
            input_["start_time"] = start_time
        if end_time is not None:
            input_["end_time"] = end_time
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

    async def iter_list_system_events(
        self,
        *,
        system_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        event_types: Optional[
            "capo_resiliencehubv2.types.system_event_type_list.SystemEventTypeList"
        ] = None,
        start_time: Optional[datetime.datetime] = None,
        end_time: Optional[datetime.datetime] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_resiliencehubv2.types.system_event.SystemEvent]":
        _token = next_token
        while True:
            _response = await self.list_system_events(
                config_overrides=config_overrides,
                system_arn=system_arn,
                event_types=event_types,
                start_time=start_time,
                end_time=end_time,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("events",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_systems(
        self,
        *,
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        ou_id: Optional["capo_resiliencehubv2.types.ou_id.OuId"] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "capo_resiliencehubv2.types.list_systems_response.ListSystemsResponse":
        """<p>Lists systems.</p>

        Args:
            ou_id (str, optional): <p>Filter systems by organizational unit (OU) identifier.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.list_systems_request.ListSystemsRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.list_systems_response.ListSystemsResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.list_systems

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.list_systems.async_list_systems(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListSystems")
        )
        input_: capo_resiliencehubv2.types.list_systems_request.ListSystemsRequest = {}
        if ou_id is not None:
            input_["ou_id"] = ou_id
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

    async def iter_list_systems(
        self,
        *,
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        ou_id: Optional["capo_resiliencehubv2.types.ou_id.OuId"] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_resiliencehubv2.types.system_summary.SystemSummary]":
        _token = next_token
        while True:
            _response = await self.list_systems(
                config_overrides=config_overrides,
                ou_id=ou_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("system_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_tags_for_resource(
        self,
        *,
        resource_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
    ) -> "capo_resiliencehubv2.types.list_tags_for_resource_response.ListTagsForResourceResponse":
        """<p>Lists the tags for a resource.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.throttling_exception.ThrottlingException: <p>Too many requests — rate limit exceeded.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_resiliencehubv2.types.list_tags_for_resource_response.ListTagsForResourceResponse",
        ) -> dict[str, Any]:
            import capo_resiliencehubv2.types.list_tags_for_resource_response

            return capo_resiliencehubv2.types.list_tags_for_resource_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListTagsForResource", redact_output=_redact_output),
        )
        input_: capo_resiliencehubv2.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
            "resource_arn": resource_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_test_run_dependencies(
        self,
        *,
        test_run_id: "capo_resiliencehubv2.types.test_run_id.TestRunId",
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "capo_resiliencehubv2.types.list_test_run_dependencies_response.ListTestRunDependenciesResponse":
        """<p>Lists the dependencies that a test run blocked. Each dependency reflects the discovered classification captured when the run started, so results do not change if a dependency is reclassified after the run.</p>

        Args:
            test_run_id (str): <p>The identifier of the test run to list dependencies for.</p>
            service_arn (str): <p>The ARN of the service the test run belongs to.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.list_test_run_dependencies_request.ListTestRunDependenciesRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.list_test_run_dependencies_response.ListTestRunDependenciesResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.list_test_run_dependencies

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.list_test_run_dependencies.async_list_test_run_dependencies(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTestRunDependencies")
        )
        input_: capo_resiliencehubv2.types.list_test_run_dependencies_request.ListTestRunDependenciesRequest = {
            "test_run_id": test_run_id,
            "service_arn": service_arn,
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

    async def iter_list_test_run_dependencies(
        self,
        *,
        test_run_id: "capo_resiliencehubv2.types.test_run_id.TestRunId",
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_resiliencehubv2.types.test_run_dependency_summary.TestRunDependencySummary]":
        _token = next_token
        while True:
            _response = await self.list_test_run_dependencies(
                config_overrides=config_overrides,
                test_run_id=test_run_id,
                service_arn=service_arn,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("dependencies",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_test_run_events(
        self,
        *,
        test_run_id: "capo_resiliencehubv2.types.test_run_id.TestRunId",
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        started_at: Optional[datetime.datetime] = None,
        ended_at: Optional[datetime.datetime] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "capo_resiliencehubv2.types.list_test_run_events_response.ListTestRunEventsResponse":
        """<p>Lists the events in a test run's timeline.</p>

        Args:
            test_run_id (str): <p>The identifier of the test run to list events for.</p>
            service_arn (str): <p>The ARN of the service the test run belongs to.</p>
            started_at (datetime.datetime, optional): <p>Return events at or after this timestamp.</p>
            ended_at (datetime.datetime, optional): <p>Return events at or before this timestamp.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.list_test_run_events_request.ListTestRunEventsRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.list_test_run_events_response.ListTestRunEventsResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.list_test_run_events

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.list_test_run_events.async_list_test_run_events(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTestRunEvents")
        )
        input_: capo_resiliencehubv2.types.list_test_run_events_request.ListTestRunEventsRequest = {
            "test_run_id": test_run_id,
            "service_arn": service_arn,
        }
        if started_at is not None:
            input_["started_at"] = started_at
        if ended_at is not None:
            input_["ended_at"] = ended_at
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

    async def iter_list_test_run_events(
        self,
        *,
        test_run_id: "capo_resiliencehubv2.types.test_run_id.TestRunId",
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        started_at: Optional[datetime.datetime] = None,
        ended_at: Optional[datetime.datetime] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_resiliencehubv2.types.test_run_event.TestRunEvent]":
        _token = next_token
        while True:
            _response = await self.list_test_run_events(
                config_overrides=config_overrides,
                test_run_id=test_run_id,
                service_arn=service_arn,
                started_at=started_at,
                ended_at=ended_at,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("events",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_test_runs(
        self,
        *,
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        test_id: Optional["capo_resiliencehubv2.types.test_id.TestId"] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "capo_resiliencehubv2.types.list_test_runs_response.ListTestRunsResponse":
        """<p>Lists the runs of a test, or all test runs for a service.</p>

        Args:
            service_arn (str): <p>The ARN of the service to list test runs for.</p>
            test_id (str, optional): <p>Filter test runs by test identifier.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.list_test_runs_request.ListTestRunsRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.list_test_runs_response.ListTestRunsResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.list_test_runs

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.list_test_runs.async_list_test_runs(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTestRuns")
        )
        input_: capo_resiliencehubv2.types.list_test_runs_request.ListTestRunsRequest = {
            "service_arn": service_arn
        }
        if test_id is not None:
            input_["test_id"] = test_id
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

    async def iter_list_test_runs(
        self,
        *,
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        test_id: Optional["capo_resiliencehubv2.types.test_id.TestId"] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_resiliencehubv2.types.test_run_summary.TestRunSummary]":
        _token = next_token
        while True:
            _response = await self.list_test_runs(
                config_overrides=config_overrides,
                service_arn=service_arn,
                test_id=test_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("test_runs",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_test_run_source_events(
        self,
        *,
        test_run_id: "capo_resiliencehubv2.types.test_run_id.TestRunId",
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        source_arn: "capo_resiliencehubv2.types.test_run_source_arn.TestRunSourceArn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "capo_resiliencehubv2.types.list_test_run_source_events_response.ListTestRunSourceEventsResponse":
        """<p>Lists the state-change events observed for a test run monitoring source. Events are returned for one source per call, in chronological order.</p>

        Args:
            test_run_id (str): <p>The identifier of the test run to list source events for.</p>
            service_arn (str): <p>The ARN of the service the test run belongs to.</p>
            source_arn (str): <p>The ARN of the monitoring source to list events for, such as the ARN of a CloudWatch alarm. If the source was not monitored during the test run, the response is an empty list.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.list_test_run_source_events_request.ListTestRunSourceEventsRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.list_test_run_source_events_response.ListTestRunSourceEventsResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.list_test_run_source_events

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.list_test_run_source_events.async_list_test_run_source_events(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTestRunSourceEvents")
        )
        input_: capo_resiliencehubv2.types.list_test_run_source_events_request.ListTestRunSourceEventsRequest = {
            "test_run_id": test_run_id,
            "service_arn": service_arn,
            "source_arn": source_arn,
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

    async def iter_list_test_run_source_events(
        self,
        *,
        test_run_id: "capo_resiliencehubv2.types.test_run_id.TestRunId",
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        source_arn: "capo_resiliencehubv2.types.test_run_source_arn.TestRunSourceArn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_resiliencehubv2.types.test_run_source_event.TestRunSourceEvent]":
        _token = next_token
        while True:
            _response = await self.list_test_run_source_events(
                config_overrides=config_overrides,
                test_run_id=test_run_id,
                service_arn=service_arn,
                source_arn=source_arn,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("test_run_source_events",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_test_run_sources(
        self,
        *,
        test_run_id: "capo_resiliencehubv2.types.test_run_id.TestRunId",
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        type: Optional[
            "capo_resiliencehubv2.types.test_run_source_type.TestRunSourceType"
        ] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "capo_resiliencehubv2.types.list_test_run_sources_response.ListTestRunSourcesResponse":
        """<p>Lists the monitoring source snapshots captured for a test run, optionally filtered by type.</p>

        Args:
            test_run_id (str): <p>The identifier of the test run to list sources for.</p>
            service_arn (str): <p>The ARN of the service the test run belongs to.</p>
            type (capo_resiliencehubv2.types.test_run_source_type.TestRunSourceType, optional): <p>Filter sources by type.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.list_test_run_sources_request.ListTestRunSourcesRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.list_test_run_sources_response.ListTestRunSourcesResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.list_test_run_sources

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.list_test_run_sources.async_list_test_run_sources(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTestRunSources")
        )
        input_: capo_resiliencehubv2.types.list_test_run_sources_request.ListTestRunSourcesRequest = {
            "test_run_id": test_run_id,
            "service_arn": service_arn,
        }
        if type is not None:
            input_["type"] = type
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

    async def iter_list_test_run_sources(
        self,
        *,
        test_run_id: "capo_resiliencehubv2.types.test_run_id.TestRunId",
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        type: Optional[
            "capo_resiliencehubv2.types.test_run_source_type.TestRunSourceType"
        ] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_resiliencehubv2.types.test_run_source_summary.TestRunSourceSummary]":
        _token = next_token
        while True:
            _response = await self.list_test_run_sources(
                config_overrides=config_overrides,
                test_run_id=test_run_id,
                service_arn=service_arn,
                type=type,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("test_run_sources",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_tests(
        self,
        *,
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "capo_resiliencehubv2.types.list_tests_response.ListTestsResponse":
        """<p>Lists the tests configured for a service.</p>

        Args:
            service_arn (str): <p>The ARN of the service to list tests for.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.list_tests_request.ListTestsRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.list_tests_response.ListTestsResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.list_tests

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.list_tests.async_list_tests(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTests")
        )
        input_: capo_resiliencehubv2.types.list_tests_request.ListTestsRequest = {
            "service_arn": service_arn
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

    async def iter_list_tests(
        self,
        *,
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_resiliencehubv2.types.test_summary.TestSummary]":
        _token = next_token
        while True:
            _response = await self.list_tests(
                config_overrides=config_overrides,
                service_arn=service_arn,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("tests",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_test_sources(
        self,
        *,
        test_id: "capo_resiliencehubv2.types.test_id.TestId",
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        type: Optional[
            "capo_resiliencehubv2.types.test_source_type.TestSourceType"
        ] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> (
        "capo_resiliencehubv2.types.list_test_sources_response.ListTestSourcesResponse"
    ):
        """<p>Lists the monitoring sources attached to a test, optionally filtered by type.</p>

        Args:
            test_id (str): <p>The identifier of the test to list sources for.</p>
            service_arn (str): <p>The ARN of the service the test belongs to.</p>
            type (capo_resiliencehubv2.types.test_source_type.TestSourceType, optional): <p>Filter sources by type.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.list_test_sources_request.ListTestSourcesRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.list_test_sources_response.ListTestSourcesResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.list_test_sources

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.list_test_sources.async_list_test_sources(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTestSources")
        )
        input_: capo_resiliencehubv2.types.list_test_sources_request.ListTestSourcesRequest = {
            "test_id": test_id,
            "service_arn": service_arn,
        }
        if type is not None:
            input_["type"] = type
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

    async def iter_list_test_sources(
        self,
        *,
        test_id: "capo_resiliencehubv2.types.test_id.TestId",
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        type: Optional[
            "capo_resiliencehubv2.types.test_source_type.TestSourceType"
        ] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_resiliencehubv2.types.test_source_summary.TestSourceSummary]":
        _token = next_token
        while True:
            _response = await self.list_test_sources(
                config_overrides=config_overrides,
                test_id=test_id,
                service_arn=service_arn,
                type=type,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("test_sources",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_test_templates(
        self,
        *,
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        source: Optional[
            "capo_resiliencehubv2.types.test_template_source.TestTemplateSource"
        ] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "capo_resiliencehubv2.types.list_test_templates_response.ListTestTemplatesResponse":
        """<p>Lists the available resilience test templates. A test template is a pre-configured, AWS recommended test that defines which resilience capability to validate.</p>

        Args:
            source (capo_resiliencehubv2.types.test_template_source.TestTemplateSource, optional): <p>Filters the test templates by where they come from. If you don't specify a source, the operation returns test templates from all sources.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.throttling_exception.ThrottlingException: <p>Too many requests — rate limit exceeded.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.list_test_templates_request.ListTestTemplatesRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.list_test_templates_response.ListTestTemplatesResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.list_test_templates

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.list_test_templates.async_list_test_templates(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTestTemplates")
        )
        input_: capo_resiliencehubv2.types.list_test_templates_request.ListTestTemplatesRequest = {}
        if source is not None:
            input_["source"] = source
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

    async def iter_list_test_templates(
        self,
        *,
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        source: Optional[
            "capo_resiliencehubv2.types.test_template_source.TestTemplateSource"
        ] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_resiliencehubv2.types.test_template_summary.TestTemplateSummary]":
        _token = next_token
        while True:
            _response = await self.list_test_templates(
                config_overrides=config_overrides,
                source=source,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("test_templates",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_test_template_versions(
        self,
        *,
        test_template_arn: "capo_resiliencehubv2.types.service_owned_arn.ServiceOwnedArn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "capo_resiliencehubv2.types.list_test_template_versions_response.ListTestTemplateVersionsResponse":
        """<p>Lists the versions of a test template. We recommend using pagination to ensure that the operation returns quickly and successfully.</p>

        Args:
            test_template_arn (str): <p>The ARN of the test template to list versions for.</p>
            max_results (int, optional): <p>The maximum number of results to return in a single call. The default is 100.</p>
            next_token (str, optional): <p>The token for the next page of results.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.throttling_exception.ThrottlingException: <p>Too many requests — rate limit exceeded.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.list_test_template_versions_request.ListTestTemplateVersionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.list_test_template_versions_response.ListTestTemplateVersionsResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.list_test_template_versions

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.list_test_template_versions.async_list_test_template_versions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTestTemplateVersions")
        )
        input_: capo_resiliencehubv2.types.list_test_template_versions_request.ListTestTemplateVersionsRequest = {
            "test_template_arn": test_template_arn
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

    async def iter_list_test_template_versions(
        self,
        *,
        test_template_arn: "capo_resiliencehubv2.types.service_owned_arn.ServiceOwnedArn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_resiliencehubv2.types.test_template_version_summary.TestTemplateVersionSummary]":
        _token = next_token
        while True:
            _response = await self.list_test_template_versions(
                config_overrides=config_overrides,
                test_template_arn=test_template_arn,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("test_template_versions",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_user_journeys(
        self,
        *,
        system_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "capo_resiliencehubv2.types.list_user_journeys_response.ListUserJourneysResponse":
        """<p>Lists user journeys for a system.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.list_user_journeys_request.ListUserJourneysRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.list_user_journeys_response.ListUserJourneysResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.list_user_journeys

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.list_user_journeys.async_list_user_journeys(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListUserJourneys")
        )
        input_: capo_resiliencehubv2.types.list_user_journeys_request.ListUserJourneysRequest = {
            "system_arn": system_arn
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

    async def iter_list_user_journeys(
        self,
        *,
        system_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        max_results: Optional[
            "capo_resiliencehubv2.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_resiliencehubv2.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_resiliencehubv2.types.user_journey_summary.UserJourneySummary]":
        _token = next_token
        while True:
            _response = await self.list_user_journeys(
                config_overrides=config_overrides,
                system_arn=system_arn,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("user_journey_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def put_scoring_configuration(
        self,
        *,
        status: "capo_resiliencehubv2.types.enablement_status.EnablementStatus",
        scope: "capo_resiliencehubv2.types.scoring_configuration_scope.ScoringConfigurationScope",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        signals: Optional[
            "capo_resiliencehubv2.types.scoring_signals.ScoringSignals"
        ] = None,
        score_thresholds: Optional[
            "capo_resiliencehubv2.types.score_thresholds.ScoreThresholds"
        ] = None,
    ) -> "capo_resiliencehubv2.types.put_scoring_configuration_response.PutScoringConfigurationResponse":
        """<p>Sets the resilience scoring configuration for your account.</p>

        Args:
            status (capo_resiliencehubv2.types.enablement_status.EnablementStatus): <p>The enablement status of scoring for your account.</p>
            scope (capo_resiliencehubv2.types.scoring_configuration_scope.ScoringConfigurationScope): <p>The scope of the scoring configuration.</p>
            signals (capo_resiliencehubv2.types.scoring_signals.ScoringSignals, optional): <p>The settings of the signals that contribute to the resilience score.</p>
            score_thresholds (capo_resiliencehubv2.types.score_thresholds.ScoreThresholds, optional): <p>The score thresholds that define the score bands.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.put_scoring_configuration_request.PutScoringConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.put_scoring_configuration_response.PutScoringConfigurationResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.put_scoring_configuration

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.put_scoring_configuration.async_put_scoring_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutScoringConfiguration")
        )
        input_: capo_resiliencehubv2.types.put_scoring_configuration_request.PutScoringConfigurationRequest = {
            "status": status,
            "scope": scope,
        }
        if signals is not None:
            input_["signals"] = signals
        if score_thresholds is not None:
            input_["score_thresholds"] = score_thresholds

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_test_sources(
        self,
        *,
        test_id: "capo_resiliencehubv2.types.test_id.TestId",
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        test_sources: "capo_resiliencehubv2.types.test_source_input_list.TestSourceInputList",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
    ) -> "capo_resiliencehubv2.types.put_test_sources_response.PutTestSourcesResponse":
        """<p>Adds or updates the monitoring sources on a test. The operation is transactional — either every source is written or the call fails and nothing is written.</p>

        Args:
            test_id (str): <p>The identifier of the test to add sources to.</p>
            service_arn (str): <p>The ARN of the service the test belongs to.</p>
            test_sources (list[capo_resiliencehubv2.types.test_source_input.TestSourceInput]): <p>The monitoring sources to add or update.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.conflict_exception.ConflictException: <p>Conflict — resource already exists.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>Service quota exceeded.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.put_test_sources_request.PutTestSourcesRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.put_test_sources_response.PutTestSourcesResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.put_test_sources

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.put_test_sources.async_put_test_sources(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutTestSources")
        )
        input_: capo_resiliencehubv2.types.put_test_sources_request.PutTestSourcesRequest = {
            "test_id": test_id,
            "service_arn": service_arn,
            "test_sources": test_sources,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_dependency_insights(
        self,
        *,
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        client_token: Optional[
            "capo_resiliencehubv2.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_resiliencehubv2.types.start_dependency_insights_response.StartDependencyInsightsResponse":
        """<p>Starts generating dependency insights for a service. Generation runs asynchronously; the response returns the initial status, and you retrieve the results with GetDependencyInsights. To use this operation, you must have the <code>resiliencehub:StartDependencyInsights</code> permission on the service.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.conflict_exception.ConflictException: <p>Conflict — resource already exists.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.throttling_exception.ThrottlingException: <p>Too many requests — rate limit exceeded.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.start_dependency_insights_request.StartDependencyInsightsRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.start_dependency_insights_response.StartDependencyInsightsResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.start_dependency_insights

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.start_dependency_insights.async_start_dependency_insights(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartDependencyInsights")
        )
        input_: capo_resiliencehubv2.types.start_dependency_insights_request.StartDependencyInsightsRequest = {
            "service_arn": service_arn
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

    async def start_failure_mode_assessment(
        self,
        *,
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        client_token: Optional[
            "capo_resiliencehubv2.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_resiliencehubv2.types.start_failure_mode_assessment_response.StartFailureModeAssessmentResponse":
        """<p>Starts a failure mode assessment.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.conflict_exception.ConflictException: <p>Conflict — resource already exists.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.throttling_exception.ThrottlingException: <p>Too many requests — rate limit exceeded.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.start_failure_mode_assessment_request.StartFailureModeAssessmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.start_failure_mode_assessment_response.StartFailureModeAssessmentResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.start_failure_mode_assessment

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.start_failure_mode_assessment.async_start_failure_mode_assessment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartFailureModeAssessment")
        )
        input_: capo_resiliencehubv2.types.start_failure_mode_assessment_request.StartFailureModeAssessmentRequest = {
            "service_arn": service_arn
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

    async def start_test_run(
        self,
        *,
        test_id: "capo_resiliencehubv2.types.test_id.TestId",
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
    ) -> "capo_resiliencehubv2.types.start_test_run_response.StartTestRunResponse":
        """<p>Starts a run of a test. Each run scopes to the current resources in the service and produces a pass or fail outcome.</p>

        Args:
            test_id (str): <p>The identifier of the test to run.</p>
            service_arn (str): <p>The ARN of the service the test belongs to.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.conflict_exception.ConflictException: <p>Conflict — resource already exists.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.start_test_run_request.StartTestRunRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.start_test_run_response.StartTestRunResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.start_test_run

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.start_test_run.async_start_test_run(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartTestRun")
        )
        input_: capo_resiliencehubv2.types.start_test_run_request.StartTestRunRequest = {
            "test_id": test_id,
            "service_arn": service_arn,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def stop_test_run(
        self,
        *,
        test_run_id: "capo_resiliencehubv2.types.test_run_id.TestRunId",
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
    ) -> "capo_resiliencehubv2.types.stop_test_run_response.StopTestRunResponse":
        """<p>Stops an in-progress test run.</p>

        Args:
            test_run_id (str): <p>The identifier of the test run to stop.</p>
            service_arn (str): <p>The ARN of the service the test run belongs to.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.conflict_exception.ConflictException: <p>Conflict — resource already exists.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.stop_test_run_request.StopTestRunRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.stop_test_run_response.StopTestRunResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.stop_test_run

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.stop_test_run.async_stop_test_run(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StopTestRun")
        )
        input_: capo_resiliencehubv2.types.stop_test_run_request.StopTestRunRequest = {
            "test_run_id": test_run_id,
            "service_arn": service_arn,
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
        resource_arn: "capo_resiliencehubv2.types.arn.Arn",
        tags: "capo_resiliencehubv2.types.tag_map.TagMap",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
    ) -> "capo_resiliencehubv2.types.tag_resource_response.TagResourceResponse":
        """<p>Adds tags to a resource.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.throttling_exception.ThrottlingException: <p>Too many requests — rate limit exceeded.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.tag_resource_request.TagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.tag_resource_response.TagResourceResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.tag_resource

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_resiliencehubv2.types.tag_resource_request.TagResourceRequest",
        ) -> dict[str, Any]:
            import capo_resiliencehubv2.types.tag_resource_request

            return capo_resiliencehubv2.types.tag_resource_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("TagResource", redact_input=_redact_input),
        )
        input_: capo_resiliencehubv2.types.tag_resource_request.TagResourceRequest = {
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
        resource_arn: "capo_resiliencehubv2.types.arn.Arn",
        tag_keys: "capo_resiliencehubv2.types.tag_key_list.TagKeyList",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
    ) -> "capo_resiliencehubv2.types.untag_resource_response.UntagResourceResponse":
        """<p>Removes tags from a resource.</p>

        Args:
            tag_keys (list[str]): <p>The tag keys to remove from the resource.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.throttling_exception.ThrottlingException: <p>Too many requests — rate limit exceeded.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.untag_resource_request.UntagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.untag_resource_response.UntagResourceResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.untag_resource

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_resiliencehubv2.types.untag_resource_request.UntagResourceRequest",
        ) -> dict[str, Any]:
            import capo_resiliencehubv2.types.untag_resource_request

            return capo_resiliencehubv2.types.untag_resource_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("UntagResource", redact_input=_redact_input),
        )
        input_: capo_resiliencehubv2.types.untag_resource_request.UntagResourceRequest = {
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

    async def update_assertion(
        self,
        *,
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        assertion_id: "capo_resiliencehubv2.types.uuid.Uuid",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        text: Optional[
            "capo_resiliencehubv2.types.assertion_text.AssertionText"
        ] = None,
    ) -> "capo_resiliencehubv2.types.update_assertion_response.UpdateAssertionResponse":
        """<p>Updates a resilience assertion.</p>

        Args:
            assertion_id (str): <p>The unique identifier of the assertion to update.</p>
            text (str, optional): <p>The updated text content of the assertion.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.conflict_exception.ConflictException: <p>Conflict — resource already exists.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.update_assertion_request.UpdateAssertionRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.update_assertion_response.UpdateAssertionResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.update_assertion

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.update_assertion.async_update_assertion(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateAssertion")
        )
        input_: capo_resiliencehubv2.types.update_assertion_request.UpdateAssertionRequest = {
            "service_arn": service_arn,
            "assertion_id": assertion_id,
        }
        if text is not None:
            input_["text"] = text

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_dependency(
        self,
        *,
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        dependency_id: "capo_resiliencehubv2.types.uuid.Uuid",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        criticality: Optional[
            "capo_resiliencehubv2.types.dependency_criticality.DependencyCriticality"
        ] = None,
        comment: Optional[str] = None,
    ) -> (
        "capo_resiliencehubv2.types.update_dependency_response.UpdateDependencyResponse"
    ):
        """<p>Updates a dependency classification.</p>

        Args:
            dependency_id (str): <p>The identifier of the dependency to update.</p>
            criticality (capo_resiliencehubv2.types.dependency_criticality.DependencyCriticality, optional): <p>The updated criticality level of the dependency.</p>
            comment (str, optional): <p>A comment about the dependency.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.conflict_exception.ConflictException: <p>Conflict — resource already exists.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.update_dependency_request.UpdateDependencyRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.update_dependency_response.UpdateDependencyResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.update_dependency

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.update_dependency.async_update_dependency(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateDependency")
        )
        input_: capo_resiliencehubv2.types.update_dependency_request.UpdateDependencyRequest = {
            "service_arn": service_arn,
            "dependency_id": dependency_id,
        }
        if criticality is not None:
            input_["criticality"] = criticality
        if comment is not None:
            input_["comment"] = comment

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_failure_mode_finding(
        self,
        *,
        finding_id: "capo_resiliencehubv2.types.uuid.Uuid",
        status: "capo_resiliencehubv2.types.finding_status.FindingStatus",
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        comment: Optional[str] = None,
    ) -> "capo_resiliencehubv2.types.update_failure_mode_finding_response.UpdateFailureModeFindingResponse":
        """<p>Updates an existing finding.</p>

        Args:
            finding_id (str): <p>The identifier of the finding to update.</p>
            status (capo_resiliencehubv2.types.finding_status.FindingStatus): <p>The new status for the finding.</p>
            comment (str, optional): <p>A comment about the finding update.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.conflict_exception.ConflictException: <p>Conflict — resource already exists.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.update_failure_mode_finding_request.UpdateFailureModeFindingRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.update_failure_mode_finding_response.UpdateFailureModeFindingResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.update_failure_mode_finding

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.update_failure_mode_finding.async_update_failure_mode_finding(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateFailureModeFinding")
        )
        input_: capo_resiliencehubv2.types.update_failure_mode_finding_request.UpdateFailureModeFindingRequest = {
            "finding_id": finding_id,
            "status": status,
            "service_arn": service_arn,
        }
        if comment is not None:
            input_["comment"] = comment

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_policy(
        self,
        *,
        policy_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        description: Optional[
            "capo_resiliencehubv2.types.long_description.LongDescription"
        ] = None,
        availability_slo: Optional[
            "capo_resiliencehubv2.types.availability_slo.AvailabilitySlo"
        ] = None,
        multi_az: Optional[
            "capo_resiliencehubv2.types.multi_az_targets.MultiAzTargets"
        ] = None,
        multi_region: Optional[
            "capo_resiliencehubv2.types.multi_region_targets.MultiRegionTargets"
        ] = None,
        data_recovery: Optional[
            "capo_resiliencehubv2.types.data_recovery_targets.DataRecoveryTargets"
        ] = None,
        sharing_enabled: Optional[bool] = None,
    ) -> "capo_resiliencehubv2.types.update_policy_response.UpdatePolicyResponse":
        """<p>Updates an existing resilience policy.</p>

        Args:
            availability_slo (capo_resiliencehubv2.types.availability_slo.AvailabilitySlo, optional): <p>The updated availability SLO for the policy.</p>
            multi_az (capo_resiliencehubv2.types.multi_az_targets.MultiAzTargets, optional): <p>The updated multi-AZ disaster recovery targets for the policy.</p>
            multi_region (capo_resiliencehubv2.types.multi_region_targets.MultiRegionTargets, optional): <p>The updated multi-Region disaster recovery targets for the policy.</p>
            data_recovery (capo_resiliencehubv2.types.data_recovery_targets.DataRecoveryTargets, optional): <p>The updated data recovery targets for the policy.</p>
            sharing_enabled (bool, optional): <p>Specifies whether cross-account sharing is enabled for the policy. Disabling sharing stops member services from using the policy.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.conflict_exception.ConflictException: <p>Conflict — resource already exists.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.update_policy_request.UpdatePolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.update_policy_response.UpdatePolicyResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.update_policy

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.update_policy.async_update_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_resiliencehubv2.types.update_policy_response.UpdatePolicyResponse",
        ) -> dict[str, Any]:
            import capo_resiliencehubv2.types.update_policy_response

            return capo_resiliencehubv2.types.update_policy_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("UpdatePolicy", redact_output=_redact_output),
        )
        input_: capo_resiliencehubv2.types.update_policy_request.UpdatePolicyRequest = {
            "policy_arn": policy_arn
        }
        if description is not None:
            input_["description"] = description
        if availability_slo is not None:
            input_["availability_slo"] = availability_slo
        if multi_az is not None:
            input_["multi_az"] = multi_az
        if multi_region is not None:
            input_["multi_region"] = multi_region
        if data_recovery is not None:
            input_["data_recovery"] = data_recovery
        if sharing_enabled is not None:
            input_["sharing_enabled"] = sharing_enabled

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_service(
        self,
        *,
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        description: Optional[
            "capo_resiliencehubv2.types.long_description.LongDescription"
        ] = None,
        associated_systems: Optional[
            "capo_resiliencehubv2.types.associated_system_list.AssociatedSystemList"
        ] = None,
        policy_arn: Optional["capo_resiliencehubv2.types.arn.Arn"] = None,
        regions: Optional["capo_resiliencehubv2.types.region_list.RegionList"] = None,
        permission_model: Optional[
            "capo_resiliencehubv2.types.permission_model.PermissionModel"
        ] = None,
        dependency_discovery: Optional[
            "capo_resiliencehubv2.types.dependency_discovery_input.DependencyDiscoveryInput"
        ] = None,
        report_configuration: Optional[
            "capo_resiliencehubv2.types.service_report_configuration.ServiceReportConfiguration"
        ] = None,
        dev_ops_agent_configuration: Optional[
            "capo_resiliencehubv2.types.dev_ops_agent_configuration.DevOpsAgentConfiguration"
        ] = None,
    ) -> "capo_resiliencehubv2.types.update_service_response.UpdateServiceResponse":
        """<p>Updates an existing service.</p>

        Args:
            associated_systems (list[capo_resiliencehubv2.types.associated_system.AssociatedSystem], optional): <p>The updated systems to associate with the service.</p>
            regions (list[str], optional): <p>The updated AWS Regions where the service operates.</p>
            permission_model (capo_resiliencehubv2.types.permission_model.PermissionModel, optional): <p>The updated permission model for the service.</p>
            dev_ops_agent_configuration (capo_resiliencehubv2.types.dev_ops_agent_configuration.DevOpsAgentConfiguration, optional): <p>The optional DevOps Agent integration configuration to set, replace, or disconnect for the service. If you omit this field, the existing DevOps Agent linkage stays unchanged.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.conflict_exception.ConflictException: <p>Conflict — resource already exists.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>Service quota exceeded.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.update_service_request.UpdateServiceRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.update_service_response.UpdateServiceResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.update_service

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.update_service.async_update_service(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_resiliencehubv2.types.update_service_response.UpdateServiceResponse",
        ) -> dict[str, Any]:
            import capo_resiliencehubv2.types.update_service_response

            return capo_resiliencehubv2.types.update_service_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("UpdateService", redact_output=_redact_output),
        )
        input_: capo_resiliencehubv2.types.update_service_request.UpdateServiceRequest = {
            "service_arn": service_arn
        }
        if description is not None:
            input_["description"] = description
        if associated_systems is not None:
            input_["associated_systems"] = associated_systems
        if policy_arn is not None:
            input_["policy_arn"] = policy_arn
        if regions is not None:
            input_["regions"] = regions
        if permission_model is not None:
            input_["permission_model"] = permission_model
        if dependency_discovery is not None:
            input_["dependency_discovery"] = dependency_discovery
        if report_configuration is not None:
            input_["report_configuration"] = report_configuration
        if dev_ops_agent_configuration is not None:
            input_["dev_ops_agent_configuration"] = dev_ops_agent_configuration

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_service_function(
        self,
        *,
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        service_function_id: "capo_resiliencehubv2.types.entity_id.EntityId",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        name: Optional["capo_resiliencehubv2.types.entity_label.EntityLabel"] = None,
        description: Optional[
            "capo_resiliencehubv2.types.entity_description.EntityDescription"
        ] = None,
        criticality: Optional[
            "capo_resiliencehubv2.types.service_function_criticality.ServiceFunctionCriticality"
        ] = None,
    ) -> "capo_resiliencehubv2.types.update_service_function_response.UpdateServiceFunctionResponse":
        """<p>Updates a service function.</p>

        Args:
            service_function_id (str): <p>The identifier of the service function to update.</p>
            criticality (capo_resiliencehubv2.types.service_function_criticality.ServiceFunctionCriticality, optional): <p>The updated criticality level of the service function.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.conflict_exception.ConflictException: <p>Conflict — resource already exists.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.update_service_function_request.UpdateServiceFunctionRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.update_service_function_response.UpdateServiceFunctionResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.update_service_function

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.update_service_function.async_update_service_function(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateServiceFunction")
        )
        input_: capo_resiliencehubv2.types.update_service_function_request.UpdateServiceFunctionRequest = {
            "service_arn": service_arn,
            "service_function_id": service_function_id,
        }
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description
        if criticality is not None:
            input_["criticality"] = criticality

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_system(
        self,
        *,
        system_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        description: Optional[
            "capo_resiliencehubv2.types.entity_description.EntityDescription"
        ] = None,
        sharing_enabled: Optional[bool] = None,
    ) -> "capo_resiliencehubv2.types.update_system_response.UpdateSystemResponse":
        """<p>Updates an existing system.</p>

        Args:
            sharing_enabled (bool, optional): <p>Whether cross-account sharing is enabled for the system.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.conflict_exception.ConflictException: <p>Conflict — resource already exists.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.update_system_request.UpdateSystemRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.update_system_response.UpdateSystemResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.update_system

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.update_system.async_update_system(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_resiliencehubv2.types.update_system_response.UpdateSystemResponse",
        ) -> dict[str, Any]:
            import capo_resiliencehubv2.types.update_system_response

            return capo_resiliencehubv2.types.update_system_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("UpdateSystem", redact_output=_redact_output),
        )
        input_: capo_resiliencehubv2.types.update_system_request.UpdateSystemRequest = {
            "system_arn": system_arn
        }
        if description is not None:
            input_["description"] = description
        if sharing_enabled is not None:
            input_["sharing_enabled"] = sharing_enabled

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_test(
        self,
        *,
        test_id: "capo_resiliencehubv2.types.test_id.TestId",
        service_arn: "capo_resiliencehubv2.types.arn.Arn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        logging_configuration: Optional[
            "capo_resiliencehubv2.types.logging_configuration.LoggingConfiguration"
        ] = None,
        stop_conditions: Optional[
            "capo_resiliencehubv2.types.stop_condition_list.StopConditionList"
        ] = None,
        role_name: Optional[
            "capo_resiliencehubv2.types.iam_role_name.IamRoleName"
        ] = None,
        parameters: Optional[
            "capo_resiliencehubv2.types.test_parameters.TestParameters"
        ] = None,
        test_template_version: Optional[
            "capo_resiliencehubv2.types.test_template_version_id.TestTemplateVersionId"
        ] = None,
    ) -> "capo_resiliencehubv2.types.update_test_response.UpdateTestResponse":
        """<p>Updates the configuration of an existing test.</p>

        Args:
            test_id (str): <p>The identifier of the test to update.</p>
            service_arn (str): <p>The ARN of the service the test belongs to.</p>
            logging_configuration (capo_resiliencehubv2.types.logging_configuration.LoggingConfiguration, optional): <p>The updated logging configuration for the test.</p>
            stop_conditions (list[capo_resiliencehubv2.types.stop_condition.StopCondition], optional): <p>The updated stop conditions for the test.</p>
            role_name (str, optional): <p>The updated IAM execution role name.</p>
            parameters (dict[str, list[str]], optional): <p>The updated parameter values for the test.</p>
            test_template_version (str, optional): <p>The version of the custom test template to pin the test to. The test takes the actions, evaluation criteria, and duration of that version. Member accounts can use only the latest version of a shared test template. You can't change the version of a test that you created from a recommended test template.</p> <p>AWS Resilience Hub checks the test boundary and RTO again for the new version. If the version can't be used, the operation fails with the message <code>Version N can't be used for this test</code>, followed by the reason.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.conflict_exception.ConflictException: <p>Conflict — resource already exists.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.update_test_request.UpdateTestRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.update_test_response.UpdateTestResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.update_test

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.update_test.async_update_test(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateTest")
        )
        input_: capo_resiliencehubv2.types.update_test_request.UpdateTestRequest = {
            "test_id": test_id,
            "service_arn": service_arn,
        }
        if logging_configuration is not None:
            input_["logging_configuration"] = logging_configuration
        if stop_conditions is not None:
            input_["stop_conditions"] = stop_conditions
        if role_name is not None:
            input_["role_name"] = role_name
        if parameters is not None:
            input_["parameters"] = parameters
        if test_template_version is not None:
            input_["test_template_version"] = test_template_version

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_test_template(
        self,
        *,
        test_template_arn: "capo_resiliencehubv2.types.service_owned_arn.ServiceOwnedArn",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        description: Optional[
            "capo_resiliencehubv2.types.entity_description.EntityDescription"
        ] = None,
        sharing_enabled: Optional[bool] = None,
    ) -> "capo_resiliencehubv2.types.update_test_template_response.UpdateTestTemplateResponse":
        """<p>Updates the description and organization sharing of a custom test template. These settings apply to the template as a whole and don't create a new version. To change the actions or evaluation criteria, use <code>CreateTestTemplateVersion</code>.</p>

        Args:
            test_template_arn (str): <p>The Amazon Resource Name (ARN) of the test template to update.</p>
            description (str, optional): <p>The new description of the test template.</p>
            sharing_enabled (bool, optional): <p>Specifies whether you share the test template with your organization. To enable sharing, you must be the delegated administrator or the management account of your organization.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.conflict_exception.ConflictException: <p>Conflict — resource already exists.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.throttling_exception.ThrottlingException: <p>Too many requests — rate limit exceeded.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.update_test_template_request.UpdateTestTemplateRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.update_test_template_response.UpdateTestTemplateResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.update_test_template

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.update_test_template.async_update_test_template(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_resiliencehubv2.types.update_test_template_response.UpdateTestTemplateResponse",
        ) -> dict[str, Any]:
            import capo_resiliencehubv2.types.update_test_template_response

            return capo_resiliencehubv2.types.update_test_template_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("UpdateTestTemplate", redact_output=_redact_output),
        )
        input_: capo_resiliencehubv2.types.update_test_template_request.UpdateTestTemplateRequest = {
            "test_template_arn": test_template_arn
        }
        if description is not None:
            input_["description"] = description
        if sharing_enabled is not None:
            input_["sharing_enabled"] = sharing_enabled

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_user_journey(
        self,
        *,
        system_arn: "capo_resiliencehubv2.types.arn.Arn",
        user_journey_id: "capo_resiliencehubv2.types.user_journey_id.UserJourneyId",
        config_overrides: Optional[Asyncresiliencehubv2ClientConfig] = None,
        name: Optional["capo_resiliencehubv2.types.entity_label.EntityLabel"] = None,
        description: Optional[
            "capo_resiliencehubv2.types.entity_description.EntityDescription"
        ] = None,
        policy_arn: Optional["capo_resiliencehubv2.types.arn.Arn"] = None,
    ) -> "capo_resiliencehubv2.types.update_user_journey_response.UpdateUserJourneyResponse":
        """<p>Updates an existing user journey.</p>

        Args:
            user_journey_id (str): <p>The identifier of the user journey to update.</p>

        Raises:
            capo_resiliencehubv2.errors.access_denied_exception.AccessDeniedException: <p>Access denied — caller lacks required permissions.</p>
            capo_resiliencehubv2.errors.conflict_exception.ConflictException: <p>Conflict — resource already exists.</p>
            capo_resiliencehubv2.errors.internal_server_exception.InternalServerException: <p>Internal service error.</p>
            capo_resiliencehubv2.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource not found.</p>
            capo_resiliencehubv2.errors.validation_exception.ValidationException: <p>Validation error — invalid input parameters.</p>
            capo_resiliencehubv2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_resiliencehubv2.types.update_user_journey_request.UpdateUserJourneyRequest]",
        ) -> AsyncOperationResponse[
            "capo_resiliencehubv2.types.update_user_journey_response.UpdateUserJourneyResponse"
        ]:
            import capo_resiliencehubv2._operations.ngrh_service_core.update_user_journey

            (
                output,
                http_response,
            ) = await capo_resiliencehubv2._operations.ngrh_service_core.update_user_journey.async_update_user_journey(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateUserJourney")
        )
        input_: capo_resiliencehubv2.types.update_user_journey_request.UpdateUserJourneyRequest = {
            "system_arn": system_arn,
            "user_journey_id": user_journey_id,
        }
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description
        if policy_arn is not None:
            input_["policy_arn"] = policy_arn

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
