"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#CloudWatchOmniFrontend``."""

import datetime
import uuid
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_cloudwatchomni._auth._signers
import capo_cloudwatchomni._auth._sigv4
from capo_cloudwatchomni._auth._identity import Credentials
from capo_cloudwatchomni._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_cloudwatchomni._auth._zapros_handler import AuthMiddleware
from capo_cloudwatchomni._pagination import resolve_path as _resolve_path
from capo_cloudwatchomni._resources.cloud_watch_omni_frontend.experiment import (
    AsyncExperiment,
)
from capo_cloudwatchomni._resources.cloud_watch_omni_frontend.space_resource import (
    AsyncSpaceResource,
)
from capo_cloudwatchomni._services._aws_config import aaws_config
from capo_cloudwatchomni._services._pipeline import (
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
    import capo_cloudwatchomni.types.access_grant_permission
    import capo_cloudwatchomni.types.access_grant_principal
    import capo_cloudwatchomni.types.access_grant_principal_type
    import capo_cloudwatchomni.types.access_grant_summary
    import capo_cloudwatchomni.types.access_profile_name
    import capo_cloudwatchomni.types.access_profile_summary
    import capo_cloudwatchomni.types.account_id
    import capo_cloudwatchomni.types.agent_core_evaluation_role_configuration
    import capo_cloudwatchomni.types.alert_filter_criteria
    import capo_cloudwatchomni.types.alert_id
    import capo_cloudwatchomni.types.alert_sort_field
    import capo_cloudwatchomni.types.alert_sort_order
    import capo_cloudwatchomni.types.alert_summary
    import capo_cloudwatchomni.types.anomaly
    import capo_cloudwatchomni.types.anomaly_id_list
    import capo_cloudwatchomni.types.anomaly_signal_type_list
    import capo_cloudwatchomni.types.arn
    import capo_cloudwatchomni.types.auto_investigation_entry_list
    import capo_cloudwatchomni.types.batch_get_omni_slo_report_input
    import capo_cloudwatchomni.types.batch_get_omni_slo_report_output
    import capo_cloudwatchomni.types.client_token
    import capo_cloudwatchomni.types.complete_experiment_run_input
    import capo_cloudwatchomni.types.complete_experiment_run_output
    import capo_cloudwatchomni.types.control_source
    import capo_cloudwatchomni.types.create_access_grant_input
    import capo_cloudwatchomni.types.create_access_grant_output
    import capo_cloudwatchomni.types.create_access_profile_input
    import capo_cloudwatchomni.types.create_access_profile_output
    import capo_cloudwatchomni.types.create_alert_input
    import capo_cloudwatchomni.types.create_alert_output
    import capo_cloudwatchomni.types.create_domain_access_grant_for_organization_input
    import capo_cloudwatchomni.types.create_domain_access_grant_for_organization_output
    import capo_cloudwatchomni.types.create_domain_for_organization_input
    import capo_cloudwatchomni.types.create_domain_for_organization_output
    import capo_cloudwatchomni.types.create_domain_input
    import capo_cloudwatchomni.types.create_domain_output
    import capo_cloudwatchomni.types.create_experiment_input
    import capo_cloudwatchomni.types.create_experiment_output
    import capo_cloudwatchomni.types.create_integration_input
    import capo_cloudwatchomni.types.create_integration_output
    import capo_cloudwatchomni.types.create_lookup_request
    import capo_cloudwatchomni.types.create_lookup_response
    import capo_cloudwatchomni.types.create_omni_dashboard_input
    import capo_cloudwatchomni.types.create_omni_dashboard_output
    import capo_cloudwatchomni.types.create_omni_slo_input
    import capo_cloudwatchomni.types.create_omni_slo_output
    import capo_cloudwatchomni.types.create_one_time_deep_link_code_input
    import capo_cloudwatchomni.types.create_one_time_deep_link_code_output
    import capo_cloudwatchomni.types.create_provisioning_roles_for_organization_input
    import capo_cloudwatchomni.types.create_provisioning_roles_for_organization_output
    import capo_cloudwatchomni.types.create_space_input
    import capo_cloudwatchomni.types.create_space_output
    import capo_cloudwatchomni.types.create_view_request
    import capo_cloudwatchomni.types.create_view_response
    import capo_cloudwatchomni.types.dashboard_id
    import capo_cloudwatchomni.types.data_access_audit_context
    import capo_cloudwatchomni.types.data_access_target_list
    import capo_cloudwatchomni.types.delete_access_grant_input
    import capo_cloudwatchomni.types.delete_access_grant_output
    import capo_cloudwatchomni.types.delete_access_profile_input
    import capo_cloudwatchomni.types.delete_access_profile_output
    import capo_cloudwatchomni.types.delete_alert_input
    import capo_cloudwatchomni.types.delete_alert_output
    import capo_cloudwatchomni.types.delete_domain_access_grant_for_organization_input
    import capo_cloudwatchomni.types.delete_domain_access_grant_for_organization_output
    import capo_cloudwatchomni.types.delete_domain_for_organization_input
    import capo_cloudwatchomni.types.delete_domain_for_organization_output
    import capo_cloudwatchomni.types.delete_domain_input
    import capo_cloudwatchomni.types.delete_domain_output
    import capo_cloudwatchomni.types.delete_experiment_input
    import capo_cloudwatchomni.types.delete_experiment_output
    import capo_cloudwatchomni.types.delete_experiment_run_input
    import capo_cloudwatchomni.types.delete_experiment_run_output
    import capo_cloudwatchomni.types.delete_integration_input
    import capo_cloudwatchomni.types.delete_integration_output
    import capo_cloudwatchomni.types.delete_lookup_request
    import capo_cloudwatchomni.types.delete_lookup_response
    import capo_cloudwatchomni.types.delete_omni_dashboard_input
    import capo_cloudwatchomni.types.delete_omni_dashboard_output
    import capo_cloudwatchomni.types.delete_omni_slo_input
    import capo_cloudwatchomni.types.delete_omni_slo_output
    import capo_cloudwatchomni.types.delete_space_input
    import capo_cloudwatchomni.types.delete_space_output
    import capo_cloudwatchomni.types.delete_view_request
    import capo_cloudwatchomni.types.delete_view_response
    import capo_cloudwatchomni.types.description
    import capo_cloudwatchomni.types.detail_text
    import capo_cloudwatchomni.types.domain_id
    import capo_cloudwatchomni.types.domain_summary
    import capo_cloudwatchomni.types.edge_filters
    import capo_cloudwatchomni.types.encryption_configuration
    import capo_cloudwatchomni.types.experiment_case_result_list
    import capo_cloudwatchomni.types.experiment_config
    import capo_cloudwatchomni.types.experiment_evaluator_list
    import capo_cloudwatchomni.types.experiment_id
    import capo_cloudwatchomni.types.experiment_name
    import capo_cloudwatchomni.types.experiment_rule
    import capo_cloudwatchomni.types.experiment_run_dataset
    import capo_cloudwatchomni.types.experiment_run_id
    import capo_cloudwatchomni.types.experiment_run_id_or_empty
    import capo_cloudwatchomni.types.experiment_run_summary
    import capo_cloudwatchomni.types.experiment_summary
    import capo_cloudwatchomni.types.experiment_target
    import capo_cloudwatchomni.types.experiment_type
    import capo_cloudwatchomni.types.feedback_text
    import capo_cloudwatchomni.types.field
    import capo_cloudwatchomni.types.get_access_grant_input
    import capo_cloudwatchomni.types.get_access_grant_output
    import capo_cloudwatchomni.types.get_access_profile_input
    import capo_cloudwatchomni.types.get_access_profile_output
    import capo_cloudwatchomni.types.get_alert_input
    import capo_cloudwatchomni.types.get_alert_output
    import capo_cloudwatchomni.types.get_context_graph_input
    import capo_cloudwatchomni.types.get_context_graph_output
    import capo_cloudwatchomni.types.get_domain_access_grant_for_organization_input
    import capo_cloudwatchomni.types.get_domain_access_grant_for_organization_output
    import capo_cloudwatchomni.types.get_domain_for_organization_input
    import capo_cloudwatchomni.types.get_domain_for_organization_output
    import capo_cloudwatchomni.types.get_domain_input
    import capo_cloudwatchomni.types.get_domain_output
    import capo_cloudwatchomni.types.get_experiment_input
    import capo_cloudwatchomni.types.get_experiment_output
    import capo_cloudwatchomni.types.get_experiment_run_input
    import capo_cloudwatchomni.types.get_experiment_run_output
    import capo_cloudwatchomni.types.get_integration_input
    import capo_cloudwatchomni.types.get_integration_output
    import capo_cloudwatchomni.types.get_intelligence_configuration_input
    import capo_cloudwatchomni.types.get_intelligence_configuration_output
    import capo_cloudwatchomni.types.get_lookup_data_request
    import capo_cloudwatchomni.types.get_lookup_data_response
    import capo_cloudwatchomni.types.get_lookup_request
    import capo_cloudwatchomni.types.get_lookup_response
    import capo_cloudwatchomni.types.get_omni_dashboard_input
    import capo_cloudwatchomni.types.get_omni_dashboard_output
    import capo_cloudwatchomni.types.get_omni_slo_input
    import capo_cloudwatchomni.types.get_omni_slo_output
    import capo_cloudwatchomni.types.get_space_credentials_for_organization_input
    import capo_cloudwatchomni.types.get_space_credentials_for_organization_output
    import capo_cloudwatchomni.types.get_space_data_access_input
    import capo_cloudwatchomni.types.get_space_data_access_output
    import capo_cloudwatchomni.types.get_space_input
    import capo_cloudwatchomni.types.get_space_output
    import capo_cloudwatchomni.types.get_telemetry_query_results_request
    import capo_cloudwatchomni.types.get_telemetry_query_results_response
    import capo_cloudwatchomni.types.get_view_request
    import capo_cloudwatchomni.types.get_view_response
    import capo_cloudwatchomni.types.grant_id
    import capo_cloudwatchomni.types.iam_role_arn
    import capo_cloudwatchomni.types.identity_provider_configuration
    import capo_cloudwatchomni.types.identity_provider_list
    import capo_cloudwatchomni.types.integration
    import capo_cloudwatchomni.types.integration_credential
    import capo_cloudwatchomni.types.integration_identifier
    import capo_cloudwatchomni.types.integration_status
    import capo_cloudwatchomni.types.integration_type
    import capo_cloudwatchomni.types.intelligence_kms_key_arn
    import capo_cloudwatchomni.types.intelligence_notification_target_list
    import capo_cloudwatchomni.types.intelligence_service_name_list
    import capo_cloudwatchomni.types.intelligence_time_range
    import capo_cloudwatchomni.types.kms_key_arn
    import capo_cloudwatchomni.types.list_access_grants_input
    import capo_cloudwatchomni.types.list_access_grants_output
    import capo_cloudwatchomni.types.list_access_profiles_input
    import capo_cloudwatchomni.types.list_access_profiles_output
    import capo_cloudwatchomni.types.list_alerts_input
    import capo_cloudwatchomni.types.list_alerts_output
    import capo_cloudwatchomni.types.list_anomalies_input
    import capo_cloudwatchomni.types.list_anomalies_output
    import capo_cloudwatchomni.types.list_domain_access_grants_for_organization_input
    import capo_cloudwatchomni.types.list_domain_access_grants_for_organization_output
    import capo_cloudwatchomni.types.list_domains_input
    import capo_cloudwatchomni.types.list_domains_output
    import capo_cloudwatchomni.types.list_experiment_runs_input
    import capo_cloudwatchomni.types.list_experiment_runs_output
    import capo_cloudwatchomni.types.list_experiments_input
    import capo_cloudwatchomni.types.list_experiments_output
    import capo_cloudwatchomni.types.list_integrations_input
    import capo_cloudwatchomni.types.list_integrations_output
    import capo_cloudwatchomni.types.list_lookups_request
    import capo_cloudwatchomni.types.list_lookups_response
    import capo_cloudwatchomni.types.list_observations_input
    import capo_cloudwatchomni.types.list_observations_output
    import capo_cloudwatchomni.types.list_omni_dashboards_input
    import capo_cloudwatchomni.types.list_omni_dashboards_output
    import capo_cloudwatchomni.types.list_omni_slos_input
    import capo_cloudwatchomni.types.list_omni_slos_output
    import capo_cloudwatchomni.types.list_spaces_for_organization_input
    import capo_cloudwatchomni.types.list_spaces_for_organization_output
    import capo_cloudwatchomni.types.list_spaces_input
    import capo_cloudwatchomni.types.list_spaces_output
    import capo_cloudwatchomni.types.list_telemetry_fields_request
    import capo_cloudwatchomni.types.list_telemetry_fields_response
    import capo_cloudwatchomni.types.list_telemetry_query_sessions_request
    import capo_cloudwatchomni.types.list_telemetry_query_sessions_response
    import capo_cloudwatchomni.types.list_views_request
    import capo_cloudwatchomni.types.list_views_response
    import capo_cloudwatchomni.types.lookup_body
    import capo_cloudwatchomni.types.lookup_description
    import capo_cloudwatchomni.types.lookup_identifier
    import capo_cloudwatchomni.types.lookup_name
    import capo_cloudwatchomni.types.lookup_query_id
    import capo_cloudwatchomni.types.lookup_summary
    import capo_cloudwatchomni.types.next_token
    import capo_cloudwatchomni.types.node
    import capo_cloudwatchomni.types.node_filters
    import capo_cloudwatchomni.types.notification_rule_list
    import capo_cloudwatchomni.types.observation
    import capo_cloudwatchomni.types.observation_filters
    import capo_cloudwatchomni.types.observation_id_list
    import capo_cloudwatchomni.types.omni_dashboard_summary
    import capo_cloudwatchomni.types.omni_slo_summary
    import capo_cloudwatchomni.types.organization_access_grant_principal
    import capo_cloudwatchomni.types.organization_access_grant_summary
    import capo_cloudwatchomni.types.organization_credential_type
    import capo_cloudwatchomni.types.organization_grant_permission
    import capo_cloudwatchomni.types.organization_grant_principal_type
    import capo_cloudwatchomni.types.pagination_token
    import capo_cloudwatchomni.types.principal_id
    import capo_cloudwatchomni.types.principal_search_result
    import capo_cloudwatchomni.types.profile_id
    import capo_cloudwatchomni.types.put_experiment_run_results_input
    import capo_cloudwatchomni.types.put_experiment_run_results_output
    import capo_cloudwatchomni.types.put_intelligence_configuration_input
    import capo_cloudwatchomni.types.put_intelligence_configuration_output
    import capo_cloudwatchomni.types.reported_run_info
    import capo_cloudwatchomni.types.row
    import capo_cloudwatchomni.types.rule
    import capo_cloudwatchomni.types.run_metadata_map
    import capo_cloudwatchomni.types.scoped_actions_list
    import capo_cloudwatchomni.types.search_principals_input
    import capo_cloudwatchomni.types.search_principals_next_token
    import capo_cloudwatchomni.types.search_principals_output
    import capo_cloudwatchomni.types.session_summary
    import capo_cloudwatchomni.types.severity
    import capo_cloudwatchomni.types.sli
    import capo_cloudwatchomni.types.slo_description
    import capo_cloudwatchomni.types.slo_filter_criteria
    import capo_cloudwatchomni.types.slo_id
    import capo_cloudwatchomni.types.slo_name
    import capo_cloudwatchomni.types.slo_objective
    import capo_cloudwatchomni.types.slo_report_burn_rate_input
    import capo_cloudwatchomni.types.slo_report_id_list
    import capo_cloudwatchomni.types.slo_service_attributes
    import capo_cloudwatchomni.types.slo_sort_field
    import capo_cloudwatchomni.types.slo_sort_order
    import capo_cloudwatchomni.types.source_account_id_list
    import capo_cloudwatchomni.types.space_credential_request_context
    import capo_cloudwatchomni.types.space_data_access_role_configuration
    import capo_cloudwatchomni.types.space_id
    import capo_cloudwatchomni.types.space_identity_center_configuration
    import capo_cloudwatchomni.types.space_summary
    import capo_cloudwatchomni.types.start_experiment_run_input
    import capo_cloudwatchomni.types.start_experiment_run_output
    import capo_cloudwatchomni.types.start_telemetry_query_request
    import capo_cloudwatchomni.types.start_telemetry_query_response
    import capo_cloudwatchomni.types.start_telemetry_query_session_request
    import capo_cloudwatchomni.types.start_telemetry_query_session_response
    import capo_cloudwatchomni.types.stop_experiment_run_input
    import capo_cloudwatchomni.types.stop_experiment_run_output
    import capo_cloudwatchomni.types.stop_telemetry_query_request
    import capo_cloudwatchomni.types.stop_telemetry_query_response
    import capo_cloudwatchomni.types.stop_telemetry_query_session_request
    import capo_cloudwatchomni.types.stop_telemetry_query_session_response
    import capo_cloudwatchomni.types.string_map
    import capo_cloudwatchomni.types.submit_feedback_input
    import capo_cloudwatchomni.types.submit_feedback_output
    import capo_cloudwatchomni.types.tag_map
    import capo_cloudwatchomni.types.target_config
    import capo_cloudwatchomni.types.telemetry_type
    import capo_cloudwatchomni.types.update_access_profile_input
    import capo_cloudwatchomni.types.update_access_profile_output
    import capo_cloudwatchomni.types.update_alert_input
    import capo_cloudwatchomni.types.update_alert_output
    import capo_cloudwatchomni.types.update_domain_for_organization_input
    import capo_cloudwatchomni.types.update_domain_for_organization_output
    import capo_cloudwatchomni.types.update_domain_input
    import capo_cloudwatchomni.types.update_domain_output
    import capo_cloudwatchomni.types.update_experiment_input
    import capo_cloudwatchomni.types.update_experiment_output
    import capo_cloudwatchomni.types.update_integration_input
    import capo_cloudwatchomni.types.update_integration_output
    import capo_cloudwatchomni.types.update_lookup_request
    import capo_cloudwatchomni.types.update_lookup_response
    import capo_cloudwatchomni.types.update_omni_dashboard_input
    import capo_cloudwatchomni.types.update_omni_dashboard_output
    import capo_cloudwatchomni.types.update_omni_slo_input
    import capo_cloudwatchomni.types.update_omni_slo_output
    import capo_cloudwatchomni.types.update_space_input
    import capo_cloudwatchomni.types.update_space_output
    import capo_cloudwatchomni.types.update_view_request
    import capo_cloudwatchomni.types.update_view_response
    import capo_cloudwatchomni.types.view_definition
    import capo_cloudwatchomni.types.view_description
    import capo_cloudwatchomni.types.view_name
    import capo_cloudwatchomni.types.view_summary
    import capo_cloudwatchomni.types.view_type


class AsyncCloudWatchOmniClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    use_fips: bool | None
    endpoint: str | None
    region: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncCloudWatchOmniClient:
    """A client for the ``CloudWatchOmni`` service.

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
        self._config = AsyncCloudWatchOmniClientConfig(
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
        self.experiment = AsyncExperiment(self)
        self.space_resource = AsyncSpaceResource(self)

    def _operation_options(
        self,
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncCloudWatchOmniClientConfig = config_overrides or {}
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

    async def batch_get_omni_slo_report(
        self,
        *,
        space_id: "capo_cloudwatchomni.types.space_id.SpaceId",
        slo_ids: "capo_cloudwatchomni.types.slo_report_id_list.SloReportIdList",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        burn_rate: Optional[
            "capo_cloudwatchomni.types.slo_report_burn_rate_input.SloReportBurnRateInput"
        ] = None,
    ) -> "capo_cloudwatchomni.types.batch_get_omni_slo_report_output.BatchGetOmniSloReportOutput":
        """Returns the current measurements of up to 50 SLOs in one space: state, attainment, error budget consumed, burn rate over one recent window, and the estimated time the budget runs out. GetOmniSlo and ListOmniSlos report the measurement taken when the state last changed; this operation reports it as of now. Each requested SLO appears exactly once, in reports or in errors. An SLO that does not exist in the space is a NOT_FOUND entry in errors, not a failure of the call.

        Args:
            space_id (str): The unique ID of the space that owns the SLOs.
            slo_ids (list[str]): The SLOs to report on: 1 to 50 identifiers, each at most once.
            burn_rate (capo_cloudwatchomni.types.slo_report_burn_rate_input.SloReportBurnRateInput, optional): The burn-rate window. Omitted means a 60-minute window.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Report on several SLOs
            The following example reports on three SLOs with a 60-minute burn-rate window. Every report carries the same measuredAt. The first SLO is spending its error budget 2.4 times faster than the pace that would use it up over its 30-day window, and estimatedExhaustionTime is when the remaining budget runs out at that rate. The second is in the NODATA state, so its report has the state and measuredAt but no figures. The third does not exist in the space, so it appears in errors instead of failing the request. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.batch_get_omni_slo_report(space_id='a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d', slo_ids=['9f8e7d6c5b4a49382716051a2b3c4d5e', '5e4d3c2b1a0f49e8d7c6b5a4f3e2d1c0', '0123456789abcdef0123456789abcdef'], burn_rate={'windowMinutes': 60})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.batch_get_omni_slo_report_input.BatchGetOmniSloReportInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.batch_get_omni_slo_report_output.BatchGetOmniSloReportOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.batch_get_omni_slo_report

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.batch_get_omni_slo_report.async_batch_get_omni_slo_report(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("BatchGetOmniSloReport")
        )
        input_: capo_cloudwatchomni.types.batch_get_omni_slo_report_input.BatchGetOmniSloReportInput = {
            "space_id": space_id,
            "slo_ids": slo_ids,
        }
        if burn_rate is not None:
            input_["burn_rate"] = burn_rate

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_access_grant(
        self,
        *,
        domain_id: "capo_cloudwatchomni.types.domain_id.DomainId",
        space_id: "capo_cloudwatchomni.types.space_id.SpaceId",
        name: str,
        principal: "capo_cloudwatchomni.types.access_grant_principal.AccessGrantPrincipal",
        permission: "capo_cloudwatchomni.types.access_grant_permission.AccessGrantPermission",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        scoped_actions: Optional[
            "capo_cloudwatchomni.types.scoped_actions_list.ScopedActionsList"
        ] = None,
        tags: Optional["capo_cloudwatchomni.types.tag_map.TagMap"] = None,
        client_token: Optional[
            "capo_cloudwatchomni.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_cloudwatchomni.types.create_access_grant_output.CreateAccessGrantOutput":
        """Creates an AccessGrant that authorizes a principal to perform a set of actions on resources in a space. Optionally narrow the grant with scoped actions that limit it to specific resources and fields. Use ListAccessGrants and GetAccessGrant to retrieve grants, and DeleteAccessGrant to remove them.

        Args:
            domain_id (str): The ID of the domain that contains the space.
            space_id (str): The ID of the space to scope the grant to.
            name (str): A name that identifies the access grant.
            principal (capo_cloudwatchomni.types.access_grant_principal.AccessGrantPrincipal): The principal receiving the grant.
            permission (capo_cloudwatchomni.types.access_grant_permission.AccessGrantPermission): The permission to grant. Exactly one permission is granted per request.
            scoped_actions (list[capo_cloudwatchomni.types.scoped_actions.ScopedActions], optional): Groups of actions to allow, each with the resource scopes and conditions that limit those actions.
            tags (dict[str, str], optional): The tags to associate with the access grant.
            client_token (str, optional): Idempotency token for safe retries. Repeated requests with the same token return the original result instead of creating a duplicate.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: A service quota was exceeded.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create an access grant
            The following example creates a custom access grant that authorizes an Identity Center user to read and update a specific dashboard in a space. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.create_access_grant(domain_id='d-1a2b3c4d5e', space_id='a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d', name='analyst-read-access', principal={'principalType': 'IDC_USER', 'principalId': '94b6c7d8-1a2b-4c3d-9e4f-5a6b7c8d9e0f'}, permission='CUSTOM', scoped_actions=[{'actions': ['cloudwatch:GetOmniDashboard', 'cloudwatch:UpdateOmniDashboard'], 'resources': [{'resourceType': 'OmniDashboard', 'resourceArns': ['arn:aws:cloudwatch:us-east-1:123456789012:omni-dashboard/c3d4e5f6-7a8b-4c9d-8e0f-1a2b3c4d5e6f']}]}], tags={'Team': 'observability'}, client_token='3f2a9c1e-7b04-4d8a-9e15-6c2b8d0f4a73')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.create_access_grant_input.CreateAccessGrantInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.create_access_grant_output.CreateAccessGrantOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.create_access_grant

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.create_access_grant.async_create_access_grant(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateAccessGrant")
        )
        input_: capo_cloudwatchomni.types.create_access_grant_input.CreateAccessGrantInput = {
            "domain_id": domain_id,
            "space_id": space_id,
            "name": name,
            "principal": principal,
            "permission": permission,
        }
        if scoped_actions is not None:
            input_["scoped_actions"] = scoped_actions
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

    async def create_access_profile(
        self,
        *,
        space_id: "capo_cloudwatchomni.types.space_id.SpaceId",
        name: "capo_cloudwatchomni.types.access_profile_name.AccessProfileName",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        description: Optional[str] = None,
        tags: Optional["capo_cloudwatchomni.types.tag_map.TagMap"] = None,
        client_token: Optional[
            "capo_cloudwatchomni.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_cloudwatchomni.types.create_access_profile_output.CreateAccessProfileOutput":
        """Creates an access profile in a space. Use GetAccessProfile and ListAccessProfiles to retrieve profiles, and UpdateAccessProfile to modify one.

        Args:
            space_id (str): The unique ID of the space to create the profile in.
            name (str): A name that identifies the access profile.
            description (str, optional): An optional description of the access profile.
            tags (dict[str, str], optional): The tags to associate with the access profile.
            client_token (str, optional): Idempotency token for safe retries. Repeated requests with the same token return the original result instead of creating a duplicate.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: A service quota was exceeded.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create an access profile
            The following example creates a customer-managed access profile in a space. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.create_access_profile(space_id='a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d', name='Analyst read-only profile', description='Read-only access for analysts.', tags={'Team': 'observability'}, client_token='3f2a9c1e-7b04-4d8a-9e15-6c2b8d0f4a73')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.create_access_profile_input.CreateAccessProfileInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.create_access_profile_output.CreateAccessProfileOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.create_access_profile

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.create_access_profile.async_create_access_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateAccessProfile")
        )
        input_: capo_cloudwatchomni.types.create_access_profile_input.CreateAccessProfileInput = {
            "space_id": space_id,
            "name": name,
        }
        if description is not None:
            input_["description"] = description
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

    async def create_alert(
        self,
        *,
        space_id: "capo_cloudwatchomni.types.space_id.SpaceId",
        profile_id: "capo_cloudwatchomni.types.profile_id.ProfileId",
        name: str,
        rule: "capo_cloudwatchomni.types.rule.Rule",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        description: Optional[str] = None,
        notifications_enabled: Optional[bool] = None,
        tags: Optional["capo_cloudwatchomni.types.tag_map.TagMap"] = None,
        notification_rules: Optional[
            "capo_cloudwatchomni.types.notification_rule_list.NotificationRuleList"
        ] = None,
        client_token: Optional[str] = None,
    ) -> "capo_cloudwatchomni.types.create_alert_output.CreateAlertOutput":
        r"""Creates a new alert within a space. Use GetAlert and ListAlerts to retrieve alerts, UpdateAlert to modify one, and DeleteAlert to remove it.

        Args:
            space_id (str): The unique ID of the space to create the alert in.
            profile_id (str): The ID of the access profile the alert uses to evaluate its query and execute notifications. The caller supplies it: there is no managed alert profile, and the service does not pick one on the caller's behalf.
            name (str): Alert name, for display. Max 256 (the AlarmName budget). Not the alert's identity: the backend mints a separate uuid as the {@link AlertId}, so the name need not be unique within a space and addressing an alert never depends on it. UpdateAlert accepts a new name to rename the alert.
            description (str, optional): An optional description of the alert.
            rule (capo_cloudwatchomni.types.rule.Rule): The rule that defines how the alert is evaluated.
            notifications_enabled (bool, optional): Whether actions (notifications) are enabled for this alert. Defaults to true when omitted.
            tags (dict[str, str], optional): The tags to associate with the alert.
            notification_rules (list[capo_cloudwatchomni.types.notification_rule.NotificationRule], optional): The notification rules that determine when and where notifications are sent.
            client_token (str, optional): Idempotency token for safe retries. Retrying with the same token within the idempotency window returns the original alert instead of creating a duplicate.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: A service quota was exceeded.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create an alert on a field value
            The following example creates an alert whose threshold is compared against a named field of each result row, so every service the query groups by is tracked as its own contributor. FIELD_VALUE requires thresholdField. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.create_alert(space_id='a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d', profile_id='analyst-readonly', name='service-error-count-elevated', description='Alerts when a service logs more errors than its accepted rate.', rule={'telemetryRule': {'query': {'language': 'SQL', 'expression': 'SELECT resource[\'attributes\'][\'service.name\'] AS service, COUNT(*) AS error_count FROM "logs.default" WHERE severityText = \'ERROR\' GROUP BY service'}, 'condition': {'thresholdMode': 'FIELD_VALUE', 'thresholdField': 'error_count', 'comparator': 'GT', 'warningThreshold': 50.0, 'criticalThreshold': 200.0}, 'evaluation': {'intervalSeconds': 300, 'pendingDurationSeconds': 600, 'recoveryDurationSeconds': 300}, 'noData': {'treatAs': 'NODATA'}}}, notifications_enabled=True, notification_rules=[{'trigger': {'stateValues': ['CRITICAL']}, 'target': {'type': 'slack', 'arn': 'arn:aws:cloudwatch:us-east-1:123456789012:integration/a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d', 'metadata': {'channel': 'oncall-alerts'}}}], tags={'Team': 'observability'}, client_token='3f2a9c1e-7b04-4d8a-9e15-6c2b8d0f4a73')
            Create an alert on the number of matching rows
            The following example creates an alert whose threshold is compared against how many rows the query returns, rather than a value within them. COUNT_OF_RESULTS takes no thresholdField. Notifications are created disabled, so the alert evaluates and records state without sending anything, and an empty result set is treated as OK rather than as missing data. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.create_alert(space_id='a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d', profile_id='analyst-readonly', name='service-checkout-5xx-responses', description='Counts checkout responses that returned a server error.', rule={'telemetryRule': {'query': {'language': 'SQL', 'expression': 'SELECT * FROM "logs.default" WHERE resource[\'attributes\'][\'service.name\'] = \'checkout\' AND attributes[\'http.response.status_code\'] >= 500'}, 'condition': {'thresholdMode': 'COUNT_OF_RESULTS', 'comparator': 'GT', 'warningThreshold': 10.0, 'criticalThreshold': 50.0}, 'evaluation': {'intervalSeconds': 60, 'pendingDurationSeconds': 120}, 'noData': {'treatAs': 'OK'}}}, notifications_enabled=False)
            Create an alert from a PromQL query
            The following example creates an alert from a PromQL expression instead of SQL. A PromQL rule compares against the series value, which is carried as the `value` field, so the condition is FIELD_VALUE with thresholdField set to `value`. Notifications go to an Amazon SNS topic, whose ARN is the topic itself rather than an integration. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.create_alert(space_id='a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d', profile_id='analyst-readonly', name='checkout-error-rate-promql', description='Alerts on the checkout server error rate over a five-minute window.', rule={'telemetryRule': {'query': {'language': 'PROMQL', 'expression': 'sum by (service_name) (rate(http_server_errors_total{service_name="checkout"}[5m]))'}, 'condition': {'thresholdMode': 'FIELD_VALUE', 'thresholdField': 'value', 'comparator': 'GT', 'warningThreshold': 0.05, 'criticalThreshold': 0.1}, 'evaluation': {'intervalSeconds': 300, 'pendingDurationSeconds': 300}, 'noData': {'treatAs': 'NODATA'}}}, notification_rules=[{'trigger': {'stateValues': ['WARNING', 'CRITICAL']}, 'target': {'type': 'sns', 'arn': 'arn:aws:sns:us-east-1:123456789012:checkout-oncall'}}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.create_alert_input.CreateAlertInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.create_alert_output.CreateAlertOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.create_alert

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.create_alert.async_create_alert(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateAlert")
        )
        input_: capo_cloudwatchomni.types.create_alert_input.CreateAlertInput = {
            "space_id": space_id,
            "profile_id": profile_id,
            "name": name,
            "rule": rule,
        }
        if description is not None:
            input_["description"] = description
        if notifications_enabled is not None:
            input_["notifications_enabled"] = notifications_enabled
        if tags is not None:
            input_["tags"] = tags
        if notification_rules is not None:
            input_["notification_rules"] = notification_rules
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

    async def create_domain(
        self,
        *,
        name: str,
        identity_providers: "capo_cloudwatchomni.types.identity_provider_list.IdentityProviderList",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        identity_provider_configuration: Optional[
            "capo_cloudwatchomni.types.identity_provider_configuration.IdentityProviderConfiguration"
        ] = None,
        tags: Optional["capo_cloudwatchomni.types.tag_map.TagMap"] = None,
        client_token: Optional[
            "capo_cloudwatchomni.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_cloudwatchomni.types.create_domain_output.CreateDomainOutput":
        """Creates a domain with identity provider configuration. Use GetDomain to retrieve the domain, UpdateDomain to change its configuration, and CreateSpace to add spaces within it.

        Args:
            name (str): A name that identifies the domain. Must be 3-63 characters: lowercase letters, numbers, and hyphens. It must begin and end with a letter or number and cannot contain consecutive hyphens.
            identity_providers (list[capo_cloudwatchomni.types.identity_provider.IdentityProvider]): The identity providers to configure for the domain.
            identity_provider_configuration (capo_cloudwatchomni.types.identity_provider_configuration.IdentityProviderConfiguration, optional): Identity provider configuration for the domain.
            tags (dict[str, str], optional): The tags to associate with the domain.
            client_token (str, optional): Idempotency token for safe retries. Repeated requests with the same token return the original result instead of creating a duplicate.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: A service quota was exceeded.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create a domain
            The following example creates an Identity Center domain and configures it with an Identity Center instance. The name must be 3-63 characters of lowercase letters, numbers, and hyphens, and the endpoint URLs are derived from it. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.create_domain(name='prod-observability', identity_providers=['IDC'], identity_provider_configuration={'identityCenterConfiguration': {'identityCenterInstanceArn': 'arn:aws:sso:::instance/ssoins-1234567890abcdef'}}, tags={'Team': 'observability'}, client_token='3f2a9c1e-7b04-4d8a-9e15-6c2b8d0f4a73')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.create_domain_input.CreateDomainInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.create_domain_output.CreateDomainOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.create_domain

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.create_domain.async_create_domain(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateDomain")
        )
        input_: capo_cloudwatchomni.types.create_domain_input.CreateDomainInput = {
            "name": name,
            "identity_providers": identity_providers,
        }
        if identity_provider_configuration is not None:
            input_["identity_provider_configuration"] = identity_provider_configuration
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

    async def create_domain_access_grant_for_organization(
        self,
        *,
        domain_id: "capo_cloudwatchomni.types.domain_id.DomainId",
        name: str,
        principal: "capo_cloudwatchomni.types.organization_access_grant_principal.OrganizationAccessGrantPrincipal",
        permission: "capo_cloudwatchomni.types.organization_grant_permission.OrganizationGrantPermission",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        tags: Optional["capo_cloudwatchomni.types.tag_map.TagMap"] = None,
        client_token: Optional[
            "capo_cloudwatchomni.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_cloudwatchomni.types.create_domain_access_grant_for_organization_output.CreateDomainAccessGrantForOrganizationOutput":
        """Creates an AccessGrant that authorizes a principal to administer an organization domain.

        Args:
            domain_id (str): The ID of the organization domain to create the grant on.
            name (str): A name that identifies the access grant.
            principal (capo_cloudwatchomni.types.organization_access_grant_principal.OrganizationAccessGrantPrincipal): The principal receiving the grant.
            permission (capo_cloudwatchomni.types.organization_grant_permission.OrganizationGrantPermission): The permission to grant.
            tags (dict[str, str], optional): The tags to associate with the access grant.
            client_token (str, optional): Idempotency token for safe retries. Repeated requests with the same token return the original result instead of creating a duplicate.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: A service quota was exceeded.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create an organization domain access grant
            The following example grants an Identity Center user administrative access to an organization domain. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.create_domain_access_grant_for_organization(domain_id='d-1a2b3c4d5e', name='org-domain-admin', principal={'principalType': 'IDC_USER', 'principalId': '94b6c7d8-1a2b-4c3d-9e4f-5a6b7c8d9e0f'}, permission='ADMIN', tags={'Team': 'observability'}, client_token='3f2a9c1e-7b04-4d8a-9e15-6c2b8d0f4a73')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.create_domain_access_grant_for_organization_input.CreateDomainAccessGrantForOrganizationInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.create_domain_access_grant_for_organization_output.CreateDomainAccessGrantForOrganizationOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.create_domain_access_grant_for_organization

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.create_domain_access_grant_for_organization.async_create_domain_access_grant_for_organization(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateDomainAccessGrantForOrganization")
        )
        input_: capo_cloudwatchomni.types.create_domain_access_grant_for_organization_input.CreateDomainAccessGrantForOrganizationInput = {
            "domain_id": domain_id,
            "name": name,
            "principal": principal,
            "permission": permission,
        }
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

    async def create_domain_for_organization(
        self,
        *,
        name: str,
        identity_providers: "capo_cloudwatchomni.types.identity_provider_list.IdentityProviderList",
        domain_access_role_arn: "capo_cloudwatchomni.types.iam_role_arn.IamRoleArn",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        identity_provider_configuration: Optional[
            "capo_cloudwatchomni.types.identity_provider_configuration.IdentityProviderConfiguration"
        ] = None,
        tags: Optional["capo_cloudwatchomni.types.tag_map.TagMap"] = None,
        client_token: Optional[
            "capo_cloudwatchomni.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_cloudwatchomni.types.create_domain_for_organization_output.CreateDomainForOrganizationOutput":
        """Creates an organization-scoped domain for the caller's AWS Organization. Only the organization's management account can call this operation.

        Args:
            name (str): A name that identifies the organization domain. Must be 3-63 characters: lowercase letters, numbers, and hyphens. It must begin and end with a letter or number and cannot contain consecutive hyphens.
            identity_providers (list[capo_cloudwatchomni.types.identity_provider.IdentityProvider]): The identity providers to configure for the domain.
            identity_provider_configuration (capo_cloudwatchomni.types.identity_provider_configuration.IdentityProviderConfiguration, optional): Identity provider configuration for the domain.
            domain_access_role_arn (str): The ARN of an IAM role in the management account used for domain access. You must create this role, and its trust policy must allow the service principal to assume it.
            tags (dict[str, str], optional): The tags to associate with the domain.
            client_token (str, optional): Idempotency token for safe retries. Repeated requests with the same token return the original result instead of creating a duplicate.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create an organization domain
            The following example creates an organization-scoped domain from the organization's management account, configures it with an Identity Center instance, and supplies an IAM role in the management account for domain access. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.create_domain_for_organization(name='prod-observability-org', identity_providers=['IDC'], identity_provider_configuration={'identityCenterConfiguration': {'identityCenterInstanceArn': 'arn:aws:sso:::instance/ssoins-1234567890abcdef'}}, domain_access_role_arn='arn:aws:iam::123456789012:role/CloudWatchOrganizationDomainAccessRole', tags={'Team': 'observability'}, client_token='3f2a9c1e-7b04-4d8a-9e15-6c2b8d0f4a73')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.create_domain_for_organization_input.CreateDomainForOrganizationInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.create_domain_for_organization_output.CreateDomainForOrganizationOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.create_domain_for_organization

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.create_domain_for_organization.async_create_domain_for_organization(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateDomainForOrganization")
        )
        input_: capo_cloudwatchomni.types.create_domain_for_organization_input.CreateDomainForOrganizationInput = {
            "name": name,
            "identity_providers": identity_providers,
            "domain_access_role_arn": domain_access_role_arn,
        }
        if identity_provider_configuration is not None:
            input_["identity_provider_configuration"] = identity_provider_configuration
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

    async def create_integration(
        self,
        *,
        integration_type: "capo_cloudwatchomni.types.integration_type.IntegrationType",
        name: str,
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        credential: Optional[
            "capo_cloudwatchomni.types.integration_credential.IntegrationCredential"
        ] = None,
        integration_attributes: Optional[
            "capo_cloudwatchomni.types.string_map.StringMap"
        ] = None,
        role_arn: Optional[str] = None,
        tags: Optional["capo_cloudwatchomni.types.tag_map.TagMap"] = None,
        client_token: Optional[str] = None,
    ) -> "capo_cloudwatchomni.types.create_integration_output.CreateIntegrationOutput":
        """Creates an integration with a third-party provider. Returns the integration identifier and its initial status; when the provider requires interactive consent, an authorization URL is returned for the user to complete setup.

        Args:
            integration_type (capo_cloudwatchomni.types.integration_type.IntegrationType): The type of third-party provider to integrate with.
            name (str): The name for the new integration; unique within the account.
            credential (capo_cloudwatchomni.types.integration_credential.IntegrationCredential, optional): The credential used to authenticate with the third-party provider.
            integration_attributes (dict[str, str], optional): Provider-specific attributes to associate with the integration.
            role_arn (str, optional): The Amazon Resource Name of the IAM role assumed to access the integration.
            tags (dict[str, str], optional): Tags to apply to the integration at creation time (Tagris tag-on-create).
            client_token (str, optional): Idempotency token for safe retries. Retrying with the same token returns the original integration instead of creating a duplicate.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create an AWS integration
            The following example creates an AWS_INTEGRATION named my-aws-integration, authorized by an IAM role. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.create_integration(integration_type='AWS_INTEGRATION', name='my-aws-integration', role_arn='arn:aws:iam::123456789012:role/service-role/CloudWatchIntegrationRole', client_token='b3f8c7d6-5b4a-4c3d-9e2f-1a0b2c3d4e5f')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.create_integration_input.CreateIntegrationInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.create_integration_output.CreateIntegrationOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.create_integration

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.create_integration.async_create_integration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_cloudwatchomni.types.create_integration_input.CreateIntegrationInput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.create_integration_input

            return capo_cloudwatchomni.types.create_integration_input._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateIntegration", redact_input=_redact_input),
        )
        input_: capo_cloudwatchomni.types.create_integration_input.CreateIntegrationInput = {
            "integration_type": integration_type,
            "name": name,
        }
        if credential is not None:
            input_["credential"] = credential
        if integration_attributes is not None:
            input_["integration_attributes"] = integration_attributes
        if role_arn is not None:
            input_["role_arn"] = role_arn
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

    async def create_lookup(
        self,
        *,
        name: "capo_cloudwatchomni.types.lookup_name.LookupName",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        description: Optional[
            "capo_cloudwatchomni.types.lookup_description.LookupDescription"
        ] = None,
        body: Optional["capo_cloudwatchomni.types.lookup_body.LookupBody"] = None,
        query_id: Optional[
            "capo_cloudwatchomni.types.lookup_query_id.LookupQueryId"
        ] = None,
        kms_key_arn: Optional["capo_cloudwatchomni.types.kms_key_arn.KmsKeyArn"] = None,
        tags: Optional["capo_cloudwatchomni.types.tag_map.TagMap"] = None,
        client_token: Optional[
            "capo_cloudwatchomni.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_cloudwatchomni.types.create_lookup_response.CreateLookupResponse":
        r"""Creates a lookup table from CSV content. A lookup table is a named set of rows that telemetry queries can join against. Every column is stored as a string. Lookup table names must be unique within the account and Region.

        Args:
            name (str): The name of the lookup table. Lookup table names must be unique within the account and Region.
            description (str, optional): A description of the lookup table. An empty string is equivalent to omitting this field: the table is created with no description.
            body (str, optional): The CSV content of the lookup table. Exactly one of body and queryId must be specified.
            query_id (str, optional): The identifier of a query whose results become the lookup table's content.
            kms_key_arn (str, optional): The ARN of a customer managed KMS key used to encrypt the lookup table's content.
            tags (dict[str, str], optional): Resource tags.
            client_token (str, optional): Idempotency token for safe retries. Retrying with the same token returns the original lookup table instead of creating a duplicate.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: A service quota was exceeded.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create a lookup table
            The following example creates a lookup table from CSV content. The first CSV record is the header and supplies the column names. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.create_lookup(name='service_owners', description='Owning team per service', body='service,team\ncheckout,payments\nsearch,discovery\n', tags={'Team': 'observability'}, client_token='3f2a9c1e-7b04-4d8a-9e15-6c2b8d0f4a73')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.create_lookup_request.CreateLookupRequest]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.create_lookup_response.CreateLookupResponse"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.create_lookup

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.create_lookup.async_create_lookup(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_cloudwatchomni.types.create_lookup_request.CreateLookupRequest",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.create_lookup_request

            return capo_cloudwatchomni.types.create_lookup_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateLookup", redact_input=_redact_input),
        )
        input_: capo_cloudwatchomni.types.create_lookup_request.CreateLookupRequest = {
            "name": name
        }
        if description is not None:
            input_["description"] = description
        if body is not None:
            input_["body"] = body
        if query_id is not None:
            input_["query_id"] = query_id
        if kms_key_arn is not None:
            input_["kms_key_arn"] = kms_key_arn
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

    async def create_omni_dashboard(
        self,
        *,
        space_id: "capo_cloudwatchomni.types.space_id.SpaceId",
        name: str,
        body: str,
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        description: Optional[str] = None,
        tags: Optional["capo_cloudwatchomni.types.tag_map.TagMap"] = None,
        client_token: Optional[
            "capo_cloudwatchomni.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_cloudwatchomni.types.create_omni_dashboard_output.CreateOmniDashboardOutput":
        r"""Creates a new dashboard within a space. Use GetOmniDashboard and ListOmniDashboards to retrieve dashboards, UpdateOmniDashboard to modify one, and DeleteOmniDashboard to remove it.

        Args:
            space_id (str): The unique ID of the space to create the dashboard in.
            name (str): A name that identifies the dashboard.
            body (str): The dashboard definition, as a JSON document. Maximum 1 MiB.
            description (str, optional): An optional description of the dashboard.
            tags (dict[str, str], optional): The tags to associate with the dashboard.
            client_token (str, optional): Idempotency token for safe retries. Repeated requests with the same token return the original result instead of creating a duplicate.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: A service quota was exceeded.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create a dashboard
            The following example creates a dashboard in a space from a JSON dashboard definition. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.create_omni_dashboard(space_id='a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d', name='service-health-overview', body='{"panels":[{"type":"markdown","title":"Overview","layout":{"x":0,"y":0,"w":60,"h":120},"config":{"content":"Service health for OrderProcessor."}},{"type":"explore","title":"Lambda errors","layout":{"x":0,"y":120,"w":60,"h":400},"config":{"queries":[{"queryId":"A","queryLanguage":"promql","queryString":"sum(rate(aws_lambda_errors_sum{function_name=\\"OrderProcessor\\"}[5m]))"}],"visualization":"line"}}]}', description='Overview of service health metrics.', tags={'Team': 'observability'}, client_token='3f2a9c1e-7b04-4d8a-9e15-6c2b8d0f4a73')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.create_omni_dashboard_input.CreateOmniDashboardInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.create_omni_dashboard_output.CreateOmniDashboardOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.create_omni_dashboard

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.create_omni_dashboard.async_create_omni_dashboard(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateOmniDashboard")
        )
        input_: capo_cloudwatchomni.types.create_omni_dashboard_input.CreateOmniDashboardInput = {
            "space_id": space_id,
            "name": name,
            "body": body,
        }
        if description is not None:
            input_["description"] = description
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

    async def create_omni_slo(
        self,
        *,
        space_id: "capo_cloudwatchomni.types.space_id.SpaceId",
        name: "capo_cloudwatchomni.types.slo_name.SloName",
        service_attributes: "capo_cloudwatchomni.types.slo_service_attributes.SloServiceAttributes",
        sli: "capo_cloudwatchomni.types.sli.Sli",
        objective: "capo_cloudwatchomni.types.slo_objective.SloObjective",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        description: Optional[
            "capo_cloudwatchomni.types.slo_description.SloDescription"
        ] = None,
        tags: Optional["capo_cloudwatchomni.types.tag_map.TagMap"] = None,
        client_token: Optional[
            "capo_cloudwatchomni.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_cloudwatchomni.types.create_omni_slo_output.CreateOmniSloOutput":
        """Creates a service level objective (SLO) within a space. The SLO measures a service against a reliability target over a time window.

        Args:
            space_id (str): The unique ID of the space to create the SLO in.
            name (str): The display name of the SLO. Not unique within a space; the sloId returned in the response identifies the SLO.
            description (str, optional): An optional description of the SLO.
            service_attributes (capo_cloudwatchomni.types.slo_service_attributes.SloServiceAttributes): The service the SLO is about. Descriptive only: it is not checked against the SLI and never used for authorization.
            sli (capo_cloudwatchomni.types.sli.Sli): What the SLO measures.
            objective (capo_cloudwatchomni.types.slo_objective.SloObjective): The reliability target, the warning threshold and the window the target is measured over.
            tags (dict[str, str], optional): The tags to associate with the SLO.
            client_token (str, optional): Idempotency token for safe retries. Retrying with the same token returns the original SLO instead of creating a duplicate.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: A service quota was exceeded.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create a request-based SLO
            The following example creates an SLO that 99.9 percent of checkout API requests succeed over a rolling 30 days, and enters the WARNING state once 75 percent of the error budget is consumed. The good and total queries count events over the range the service substitutes for $__interval. The client token makes a retry return this SLO instead of creating a second one. A new SLO has not been evaluated yet, so the response has no state. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.create_omni_slo(space_id='a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d', name='checkout-api-availability', description='99.9 percent of checkout API requests succeed over a rolling 30 days.', service_attributes={'serviceName': 'checkout-api', 'serviceNamespace': 'retail', 'cloudProvider': 'aws', 'cloudAccountId': '123456789012', 'cloudRegion': 'us-east-1', 'deploymentEnvironmentName': 'prod'}, sli={'events': {'good': {'language': 'PROMQL', 'expression': 'sum(increase({"http.server.request.duration_count", "service.name"="checkout-api", "http.response.status_code"!~"5.."}[$__interval]))'}, 'total': {'language': 'PROMQL', 'expression': 'sum(increase({"http.server.request.duration_count", "service.name"="checkout-api"}[$__interval]))'}}}, objective={'target': 99.9, 'warningBudgetConsumedRatio': 0.75, 'timeWindow': {'rolling': {'days': 30}}}, tags={'team': 'payments'}, client_token='3f1c9a2e-7b4d-4e8a-9c6f-1d2e3f4a5b6c')
            Create a time-slice SLO over a calendar week
            The following example creates an SLO that judges each 1-minute period good when its p99 latency is at most 300 milliseconds, with a target of 99.9 percent of periods in each calendar week, starting on Monday in the America/New_York time zone. The error budget is counted in periods and restarts at each week boundary. No warning ratio is set, so the SLO is never in the WARNING state. A new SLO has not been evaluated yet, so the response has no state. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.create_omni_slo(space_id='a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d', name='checkout-api-latency-p99', service_attributes={'serviceName': 'checkout-api', 'deploymentEnvironmentName': 'prod'}, sli={'periods': {'periodMinutes': 1, 'query': {'language': 'PROMQL', 'expression': 'histogram_quantile(0.99, sum by (le) (rate({"http.server.request.duration_bucket", "service.name"="checkout-api"}[$__interval])))'}, 'good': {'comparator': 'LTE', 'threshold': 0.3}}}, objective={'target': 99.9, 'timeWindow': {'calendar': {'unit': 'WEEK', 'weekStartDay': 'MONDAY', 'timeZone': 'America/New_York'}}})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.create_omni_slo_input.CreateOmniSloInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.create_omni_slo_output.CreateOmniSloOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.create_omni_slo

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.create_omni_slo.async_create_omni_slo(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateOmniSlo")
        )
        input_: capo_cloudwatchomni.types.create_omni_slo_input.CreateOmniSloInput = {
            "space_id": space_id,
            "name": name,
            "service_attributes": service_attributes,
            "sli": sli,
            "objective": objective,
        }
        if description is not None:
            input_["description"] = description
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

    async def create_one_time_deep_link_code(
        self,
        *,
        domain_id: "capo_cloudwatchomni.types.domain_id.DomainId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        ttl_seconds: Optional[int] = None,
        redirect_url: Optional[str] = None,
    ) -> "capo_cloudwatchomni.types.create_one_time_deep_link_code_output.CreateOneTimeDeepLinkCodeOutput":
        """Generates a one-time code for deep-link authentication. Direct the user's browser to the returned deepLinkUrl before it expires. The code is exchanged for an authenticated, domain-scoped session and can be used only once.

        Args:
            domain_id (str): The ID of the domain to generate the code for.
            ttl_seconds (int, optional): How long the code remains valid, in seconds. Defaults to 300.
            redirect_url (str, optional): The URL to redirect to after the deep-link code is used. Must be an HTTPS URL in the domain with a path of /auth/callback, and cannot include a query string or fragment. If omitted, no redirect is applied.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create a one-time deep-link code
            The following example creates a one-time deep-link code for a domain that remains valid for 300 seconds and, once used, redirects the browser to the domain's /auth/callback path. Direct the user's browser to the returned deepLinkUrl before it expires; the code can be used only once. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.create_one_time_deep_link_code(domain_id='d-1a2b3c4d5e', ttl_seconds=300, redirect_url='https://d-1a2b3c4d5e.cloudwatch-omni.global.app.aws/auth/callback')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.create_one_time_deep_link_code_input.CreateOneTimeDeepLinkCodeInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.create_one_time_deep_link_code_output.CreateOneTimeDeepLinkCodeOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.create_one_time_deep_link_code

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.create_one_time_deep_link_code.async_create_one_time_deep_link_code(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_cloudwatchomni.types.create_one_time_deep_link_code_output.CreateOneTimeDeepLinkCodeOutput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.create_one_time_deep_link_code_output

            return capo_cloudwatchomni.types.create_one_time_deep_link_code_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateOneTimeDeepLinkCode", redact_output=_redact_output),
        )
        input_: capo_cloudwatchomni.types.create_one_time_deep_link_code_input.CreateOneTimeDeepLinkCodeInput = {
            "domain_id": domain_id
        }
        if ttl_seconds is not None:
            input_["ttl_seconds"] = ttl_seconds
        if redirect_url is not None:
            input_["redirect_url"] = redirect_url

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_provisioning_roles_for_organization(
        self,
        *,
        domain_id: "capo_cloudwatchomni.types.domain_id.DomainId",
        target_account_id: "capo_cloudwatchomni.types.account_id.AccountId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        space_data_access_role_configuration: Optional[
            "capo_cloudwatchomni.types.space_data_access_role_configuration.SpaceDataAccessRoleConfiguration"
        ] = None,
        agent_core_evaluation_role_configuration: Optional[
            "capo_cloudwatchomni.types.agent_core_evaluation_role_configuration.AgentCoreEvaluationRoleConfiguration"
        ] = None,
        client_token: Optional[
            "capo_cloudwatchomni.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_cloudwatchomni.types.create_provisioning_roles_for_organization_output.CreateProvisioningRolesForOrganizationOutput":
        """Creates the IAM roles that an organization member account needs before a space can be set up in it: the provisioning role, the space data access role, and the dataset integration role. It also creates an AgentCore evaluation role when `agentCoreEvaluationRoleConfiguration` is set. The provisioning role is reused when it already exists in the target account. The other roles are created once per `clientToken`: retrying with the same token and input returns the same roles. The caller must be the organization's management account or a delegated administrator with an access grant on the organization domain. The target account must be an active member of the same organization as the domain, and must not be the management account. Fails with ServiceQuotaExceededException when the target member account already has the maximum number of roles of a type the call creates, or has reached an IAM quota.

        Args:
            domain_id (str): The ID of the organization domain.
            target_account_id (str): The ID of the member account to create the roles in.
            space_data_access_role_configuration (capo_cloudwatchomni.types.space_data_access_role_configuration.SpaceDataAccessRoleConfiguration, optional): Settings for the space data access role, which is always created. Omit for the default: only CloudWatchOmniSpaceAccessPolicy is attached.
            agent_core_evaluation_role_configuration (capo_cloudwatchomni.types.agent_core_evaluation_role_configuration.AgentCoreEvaluationRoleConfiguration, optional): Settings for the AgentCore evaluation role. Omit this to create none.
            client_token (str, optional): A unique token that makes retries create a single set of roles. Reusing a token with different input is an error. A concurrent request with the same token returns a ConflictException and can be retried.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: A service quota was exceeded.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create the default provisioning role and other roles required to set up an Omni space and enable dataset forwarding in a member account
            The following example creates the provisioning role, the space data access role, the dataset integration role, and an AgentCore evaluation role in an organization member account. CloudWatchOmniSpaceAccessPolicy is always attached to the space data access role and is not configurable; the example also attaches the optional model inference, DevOps agent, and AWS integration policies to it. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.create_provisioning_roles_for_organization(domain_id='d-1a2b3c4d5e', target_account_id='123456789012', space_data_access_role_configuration={'includePolicies': ['MODEL_INFERENCE', 'DEVOPS_AGENT', 'AWS_INTEGRATION']}, agent_core_evaluation_role_configuration={})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.create_provisioning_roles_for_organization_input.CreateProvisioningRolesForOrganizationInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.create_provisioning_roles_for_organization_output.CreateProvisioningRolesForOrganizationOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.create_provisioning_roles_for_organization

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.create_provisioning_roles_for_organization.async_create_provisioning_roles_for_organization(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateProvisioningRolesForOrganization")
        )
        input_: capo_cloudwatchomni.types.create_provisioning_roles_for_organization_input.CreateProvisioningRolesForOrganizationInput = {
            "domain_id": domain_id,
            "target_account_id": target_account_id,
        }
        if space_data_access_role_configuration is not None:
            input_["space_data_access_role_configuration"] = (
                space_data_access_role_configuration
            )
        if agent_core_evaluation_role_configuration is not None:
            input_["agent_core_evaluation_role_configuration"] = (
                agent_core_evaluation_role_configuration
            )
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

    async def create_space(
        self,
        *,
        name: str,
        domain_id: "capo_cloudwatchomni.types.domain_id.DomainId",
        data_access_role_arn: "capo_cloudwatchomni.types.arn.Arn",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        identity_center_configuration: Optional[
            "capo_cloudwatchomni.types.space_identity_center_configuration.SpaceIdentityCenterConfiguration"
        ] = None,
        agent_core_evaluation_role_arn: Optional[
            "capo_cloudwatchomni.types.arn.Arn"
        ] = None,
        encryption_configuration: Optional[
            "capo_cloudwatchomni.types.encryption_configuration.EncryptionConfiguration"
        ] = None,
        tags: Optional["capo_cloudwatchomni.types.tag_map.TagMap"] = None,
        client_token: Optional[
            "capo_cloudwatchomni.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_cloudwatchomni.types.create_space_output.CreateSpaceOutput":
        """Creates a space in a domain. Use GetSpace to retrieve the space, ListSpaces to enumerate spaces, UpdateSpace to modify it, and DeleteSpace to remove it.

        Args:
            name (str): A name that identifies the space. Must be 3-64 characters: lowercase letters, numbers, and hyphens. It must begin and end with a letter or number and cannot contain consecutive hyphens.
            domain_id (str): The ID of the domain to create the space in.
            identity_center_configuration (capo_cloudwatchomni.types.space_identity_center_configuration.SpaceIdentityCenterConfiguration, optional): Identity Center settings for this space. Omit to use the space's Region.
            data_access_role_arn (str): The ARN of the IAM role used for data access. The role must be in the caller's account.
            agent_core_evaluation_role_arn (str, optional): The ARN of the IAM role used by AgentCore online evaluation. Must be in the caller's account. Omit if the space does not use AgentCore online evaluation.
            encryption_configuration (capo_cloudwatchomni.types.encryption_configuration.EncryptionConfiguration, optional): How to encrypt the space's data at rest. Omit for service owned encryption, which is equivalent to passing `encryptionStrategy` AWS_OWNED.
            tags (dict[str, str], optional): The tags to associate with the space.
            client_token (str, optional): Idempotency token for safe retries. Repeated requests with the same token return the original result instead of creating a duplicate.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: A service quota was exceeded.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create a space
            The following example creates a space in a domain and encrypts its data at rest with a customer managed KMS key. The name must be 3-64 characters of lowercase letters, numbers, and hyphens. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.create_space(name='prod-observability', domain_id='d-1a2b3c4d5e', data_access_role_arn='arn:aws:iam::123456789012:role/CloudWatchSpaceDataAccessRole', agent_core_evaluation_role_arn='arn:aws:iam::123456789012:role/CloudWatchAgentCoreEvaluationRole', encryption_configuration={'encryptionStrategy': 'CUSTOMER_MANAGED', 'kmsKeyArn': 'arn:aws:kms:us-east-1:123456789012:key/1a2b3c4d-5e6f-4a3b-8c9d-0e1f2a3b4c5d'}, tags={'Team': 'observability'}, client_token='3f2a9c1e-7b04-4d8a-9e15-6c2b8d0f4a73')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.create_space_input.CreateSpaceInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.create_space_output.CreateSpaceOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.create_space

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.create_space.async_create_space(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateSpace")
        )
        input_: capo_cloudwatchomni.types.create_space_input.CreateSpaceInput = {
            "name": name,
            "domain_id": domain_id,
            "data_access_role_arn": data_access_role_arn,
        }
        if identity_center_configuration is not None:
            input_["identity_center_configuration"] = identity_center_configuration
        if agent_core_evaluation_role_arn is not None:
            input_["agent_core_evaluation_role_arn"] = agent_core_evaluation_role_arn
        if encryption_configuration is not None:
            input_["encryption_configuration"] = encryption_configuration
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

    async def create_view(
        self,
        *,
        name: "capo_cloudwatchomni.types.view_name.ViewName",
        definition: "capo_cloudwatchomni.types.view_definition.ViewDefinition",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        description: Optional[
            "capo_cloudwatchomni.types.view_description.ViewDescription"
        ] = None,
        tags: Optional["capo_cloudwatchomni.types.tag_map.TagMap"] = None,
        client_token: Optional[str] = None,
    ) -> "capo_cloudwatchomni.types.create_view_response.CreateViewResponse":
        r"""Creates a new SQL view. A view is a named, reusable SQL query that can be referenced from telemetry queries. View names must be unique within the account and region. Only USER views can be created — MANAGED views are provisioned by AWS.

        Args:
            name (str): The name of the view. Must begin with the "view." prefix. View names must be unique within the account and region.
            definition (str): The SQL query that defines the view.
            description (str, optional): A description of the view.
            tags (dict[str, str], optional): Resource tags.
            client_token (str, optional): Idempotency token for safe retries. Retrying with the same token returns the original view instead of creating a duplicate.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create a view
            The following example creates a user view that saves an error-count-by-service query. View names must begin with the view. prefix and be unique within the account and Region. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.create_view(name='view.service_errors', definition='SELECT resource[\'attributes\'][\'service.name\'] AS service, COUNT(*) AS error_count FROM "logs.default" WHERE severityText = \'ERROR\' GROUP BY service', description='Error counts by service', tags={'Team': 'observability'}, client_token='3f2a9c1e-7b04-4d8a-9e15-6c2b8d0f4a73')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.create_view_request.CreateViewRequest]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.create_view_response.CreateViewResponse"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.create_view

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.create_view.async_create_view(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateView")
        )
        input_: capo_cloudwatchomni.types.create_view_request.CreateViewRequest = {
            "name": name,
            "definition": definition,
        }
        if description is not None:
            input_["description"] = description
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

    async def delete_access_grant(
        self,
        *,
        grant_id: "capo_cloudwatchomni.types.grant_id.GrantId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
    ) -> "capo_cloudwatchomni.types.delete_access_grant_output.DeleteAccessGrantOutput":
        """Removes an existing AccessGrant, revoking the access it granted. A service-managed grant cannot be deleted.

        Args:
            grant_id (str): The ID of the access grant to delete.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete an access grant
            The following example deletes an access grant by ID, revoking the access it granted. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.delete_access_grant(grant_id='7f3e9d21-4c8b-4f6a-b1d2-3e4f5a6b7c8d')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.delete_access_grant_input.DeleteAccessGrantInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.delete_access_grant_output.DeleteAccessGrantOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.delete_access_grant

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.delete_access_grant.async_delete_access_grant(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteAccessGrant")
        )
        input_: capo_cloudwatchomni.types.delete_access_grant_input.DeleteAccessGrantInput = {
            "grant_id": grant_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_access_profile(
        self,
        *,
        space_id: "capo_cloudwatchomni.types.space_id.SpaceId",
        profile_id: "capo_cloudwatchomni.types.profile_id.ProfileId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
    ) -> "capo_cloudwatchomni.types.delete_access_profile_output.DeleteAccessProfileOutput":
        """Removes an access profile. An access profile cannot be deleted while access grants reference it.

        Args:
            space_id (str): The unique ID of the space.
            profile_id (str): The unique ID of the access profile to delete.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete an access profile
            The following example deletes an access profile from a space. An access profile cannot be deleted while access grants reference it. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.delete_access_profile(space_id='a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d', profile_id='analyst-readonly')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.delete_access_profile_input.DeleteAccessProfileInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.delete_access_profile_output.DeleteAccessProfileOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.delete_access_profile

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.delete_access_profile.async_delete_access_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteAccessProfile")
        )
        input_: capo_cloudwatchomni.types.delete_access_profile_input.DeleteAccessProfileInput = {
            "space_id": space_id,
            "profile_id": profile_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_alert(
        self,
        *,
        space_id: "capo_cloudwatchomni.types.space_id.SpaceId",
        alert_id: "capo_cloudwatchomni.types.alert_id.AlertId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
    ) -> "capo_cloudwatchomni.types.delete_alert_output.DeleteAlertOutput":
        """Deletes an alert by its identifier. Idempotent: deleting an alert that has already been removed succeeds without error.

        Args:
            space_id (str): The unique ID of the space.
            alert_id (str): The alert to delete.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete an alert
            The following example removes an alert from a space. Deleting an alert that has already been removed succeeds without error. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.delete_alert(space_id='a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d', alert_id='c3d4e5f67a8b4c9d8e0f1a2b3c4d5e6f')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.delete_alert_input.DeleteAlertInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.delete_alert_output.DeleteAlertOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.delete_alert

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.delete_alert.async_delete_alert(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteAlert")
        )
        input_: capo_cloudwatchomni.types.delete_alert_input.DeleteAlertInput = {
            "space_id": space_id,
            "alert_id": alert_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_domain(
        self,
        *,
        domain_id: "capo_cloudwatchomni.types.domain_id.DomainId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
    ) -> "capo_cloudwatchomni.types.delete_domain_output.DeleteDomainOutput":
        """Removes a domain and all of its resources. Call this operation in the Region where the domain was created. A domain cannot be deleted while it contains spaces.

        Args:
            domain_id (str): The unique ID of the domain to delete.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete a domain
            The following example deletes a domain in the Region where it was created. The domain must not contain any spaces. A successful response returns an empty body. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.delete_domain(domain_id='d-1a2b3c4d5e')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.delete_domain_input.DeleteDomainInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.delete_domain_output.DeleteDomainOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.delete_domain

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.delete_domain.async_delete_domain(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteDomain")
        )
        input_: capo_cloudwatchomni.types.delete_domain_input.DeleteDomainInput = {
            "domain_id": domain_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_domain_access_grant_for_organization(
        self,
        *,
        grant_id: "capo_cloudwatchomni.types.grant_id.GrantId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
    ) -> "capo_cloudwatchomni.types.delete_domain_access_grant_for_organization_output.DeleteDomainAccessGrantForOrganizationOutput":
        """Removes an existing organization access grant, revoking the access it granted. A service-managed grant cannot be deleted.

        Args:
            grant_id (str): The ID of the access grant to delete.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete an organization domain access grant
            The following example deletes an organization domain access grant by ID, revoking the access it granted. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.delete_domain_access_grant_for_organization(grant_id='7f3e9d21-4c8b-4f6a-b1d2-3e4f5a6b7c8d')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.delete_domain_access_grant_for_organization_input.DeleteDomainAccessGrantForOrganizationInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.delete_domain_access_grant_for_organization_output.DeleteDomainAccessGrantForOrganizationOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.delete_domain_access_grant_for_organization

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.delete_domain_access_grant_for_organization.async_delete_domain_access_grant_for_organization(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteDomainAccessGrantForOrganization")
        )
        input_: capo_cloudwatchomni.types.delete_domain_access_grant_for_organization_input.DeleteDomainAccessGrantForOrganizationInput = {
            "grant_id": grant_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_domain_for_organization(
        self,
        *,
        domain_id: "capo_cloudwatchomni.types.domain_id.DomainId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
    ) -> "capo_cloudwatchomni.types.delete_domain_for_organization_output.DeleteDomainForOrganizationOutput":
        """Removes an organization domain and all of its resources. Call this operation in the Region where the domain was created. A domain cannot be deleted while it contains spaces.

        Args:
            domain_id (str): The ID of the organization domain to delete.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete an organization domain
            The following example deletes an organization domain in the Region where it was created. The domain must not contain any spaces. A successful response returns an empty body. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.delete_domain_for_organization(domain_id='d-9z8y7x6w5v')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.delete_domain_for_organization_input.DeleteDomainForOrganizationInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.delete_domain_for_organization_output.DeleteDomainForOrganizationOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.delete_domain_for_organization

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.delete_domain_for_organization.async_delete_domain_for_organization(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteDomainForOrganization")
        )
        input_: capo_cloudwatchomni.types.delete_domain_for_organization_input.DeleteDomainForOrganizationInput = {
            "domain_id": domain_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_integration(
        self,
        *,
        identifier: "capo_cloudwatchomni.types.integration_identifier.IntegrationIdentifier",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
    ) -> "capo_cloudwatchomni.types.delete_integration_output.DeleteIntegrationOutput":
        """Deletes an integration. Returns the resulting status.

        Args:
            identifier (capo_cloudwatchomni.types.integration_identifier.IntegrationIdentifier): Identifies the integration to delete — exactly one of integrationId, integrationArn, or integrationName.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete an integration by id
            The following example deletes the integration identified by its id. DeleteIntegration is idempotent and returns an empty response. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.delete_integration(identifier={'integrationId': 'a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d'})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.delete_integration_input.DeleteIntegrationInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.delete_integration_output.DeleteIntegrationOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.delete_integration

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.delete_integration.async_delete_integration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteIntegration")
        )
        input_: capo_cloudwatchomni.types.delete_integration_input.DeleteIntegrationInput = {
            "identifier": identifier
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_lookup(
        self,
        *,
        identifier: "capo_cloudwatchomni.types.lookup_identifier.LookupIdentifier",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
    ) -> "capo_cloudwatchomni.types.delete_lookup_response.DeleteLookupResponse":
        """Deletes the specified lookup table. Queries that join against the lookup table fail after it is deleted.

        Args:
            identifier (str): The id of the lookup table to delete.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete a lookup table
            The following example deletes one specific lookup table by its id. The response body is empty. Queries that join against it fail after it is deleted. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.delete_lookup(identifier='3k7f2m9qx4pd8w1n6v0b5j2tz')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.delete_lookup_request.DeleteLookupRequest]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.delete_lookup_response.DeleteLookupResponse"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.delete_lookup

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.delete_lookup.async_delete_lookup(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteLookup")
        )
        input_: capo_cloudwatchomni.types.delete_lookup_request.DeleteLookupRequest = {
            "identifier": identifier
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_omni_dashboard(
        self,
        *,
        space_id: "capo_cloudwatchomni.types.space_id.SpaceId",
        dashboard_id: "capo_cloudwatchomni.types.dashboard_id.DashboardId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
    ) -> "capo_cloudwatchomni.types.delete_omni_dashboard_output.DeleteOmniDashboardOutput":
        """Removes a dashboard from a space.

        Args:
            space_id (str): The unique ID of the space.
            dashboard_id (str): The unique ID of the dashboard.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete a dashboard
            The following example removes a dashboard from a space. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.delete_omni_dashboard(space_id='a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d', dashboard_id='c3d4e5f6-7a8b-4c9d-8e0f-1a2b3c4d5e6f')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.delete_omni_dashboard_input.DeleteOmniDashboardInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.delete_omni_dashboard_output.DeleteOmniDashboardOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.delete_omni_dashboard

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.delete_omni_dashboard.async_delete_omni_dashboard(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteOmniDashboard")
        )
        input_: capo_cloudwatchomni.types.delete_omni_dashboard_input.DeleteOmniDashboardInput = {
            "space_id": space_id,
            "dashboard_id": dashboard_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_omni_slo(
        self,
        *,
        space_id: "capo_cloudwatchomni.types.space_id.SpaceId",
        slo_id: "capo_cloudwatchomni.types.slo_id.SloId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        force: Optional[bool] = None,
    ) -> "capo_cloudwatchomni.types.delete_omni_slo_output.DeleteOmniSloOutput":
        """Deletes an SLO by its identifier and stops its evaluation. Idempotent: deleting an SLO that has already been removed succeeds without error. An SLO that alerts reference is refused with a ConflictException (conflictType RESOURCE_IN_USE) unless force is true. The error does not name the alerts; ListAlerts with filterCriteria.sloIds lists them. With force, the alerts are not changed: the SLO's metrics stop being published, so they report their noData state (NODATA by default) until they are deleted or pointed at another SLO.

        Args:
            space_id (str): The unique ID of the space that owns the SLO.
            slo_id (str): The SLO to delete.
            force (bool, optional): Delete the SLO even when alerts reference it. Those alerts go to their noData state. Defaults to false.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete an SLO
            The following example deletes an SLO that no alert references. Deleting an SLO that has already been removed succeeds without error. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.delete_omni_slo(space_id='a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d', slo_id='9f8e7d6c5b4a49382716051a2b3c4d5e')
            Delete an SLO that alerts reference
            The following example deletes an SLO even though alerts reference it. Because force is true, the delete succeeds; without force, it would fail with a ConflictException. The referencing alerts are not changed: they report their noData state until they are deleted or pointed at another SLO. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.delete_omni_slo(space_id='a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d', slo_id='7a6b5c4d3e2f41a0b9c8d7e6f5a4b3c2', force=True)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.delete_omni_slo_input.DeleteOmniSloInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.delete_omni_slo_output.DeleteOmniSloOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.delete_omni_slo

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.delete_omni_slo.async_delete_omni_slo(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteOmniSlo")
        )
        input_: capo_cloudwatchomni.types.delete_omni_slo_input.DeleteOmniSloInput = {
            "space_id": space_id,
            "slo_id": slo_id,
        }
        if force is not None:
            input_["force"] = force

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_space(
        self,
        *,
        space_id: "capo_cloudwatchomni.types.space_id.SpaceId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
    ) -> "capo_cloudwatchomni.types.delete_space_output.DeleteSpaceOutput":
        """Removes a space and all of its resources.

        Args:
            space_id (str): The unique ID of the space to delete.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete a space
            The following example removes a space and all of its resources. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.delete_space(space_id='a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.delete_space_input.DeleteSpaceInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.delete_space_output.DeleteSpaceOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.delete_space

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.delete_space.async_delete_space(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteSpace")
        )
        input_: capo_cloudwatchomni.types.delete_space_input.DeleteSpaceInput = {
            "space_id": space_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_view(
        self,
        *,
        name: "capo_cloudwatchomni.types.view_name.ViewName",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
    ) -> "capo_cloudwatchomni.types.delete_view_response.DeleteViewResponse":
        """Deletes the specified view. Queries that reference the view fail after it is deleted. Managed views cannot be deleted.

        Args:
            name (str): The name of the view to delete.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete a view
            The following example deletes a view. The response body is empty. Queries that reference the view fail after it is deleted. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.delete_view(name='view.service_errors')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.delete_view_request.DeleteViewRequest]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.delete_view_response.DeleteViewResponse"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.delete_view

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.delete_view.async_delete_view(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteView")
        )
        input_: capo_cloudwatchomni.types.delete_view_request.DeleteViewRequest = {
            "name": name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_access_grant(
        self,
        *,
        grant_id: "capo_cloudwatchomni.types.grant_id.GrantId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
    ) -> "capo_cloudwatchomni.types.get_access_grant_output.GetAccessGrantOutput":
        """Retrieves the full detail of a single AccessGrant by ID.

        Args:
            grant_id (str): The ID of the access grant to retrieve.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get an access grant
            The following example retrieves the full detail of a single access grant by ID. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.get_access_grant(grant_id='7f3e9d21-4c8b-4f6a-b1d2-3e4f5a6b7c8d')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.get_access_grant_input.GetAccessGrantInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.get_access_grant_output.GetAccessGrantOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_access_grant

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_access_grant.async_get_access_grant(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAccessGrant")
        )
        input_: capo_cloudwatchomni.types.get_access_grant_input.GetAccessGrantInput = {
            "grant_id": grant_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_access_profile(
        self,
        *,
        space_id: "capo_cloudwatchomni.types.space_id.SpaceId",
        profile_id: "capo_cloudwatchomni.types.profile_id.ProfileId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
    ) -> "capo_cloudwatchomni.types.get_access_profile_output.GetAccessProfileOutput":
        """Retrieves an access profile by ID. The response indicates whether the calling principal is currently allowed to assume the profile.

        Args:
            space_id (str): The unique ID of the space.
            profile_id (str): The unique ID of the access profile.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get an access profile
            The following example retrieves an access profile by ID, including whether the calling principal is currently allowed to assume it. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.get_access_profile(space_id='a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d', profile_id='analyst-readonly')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.get_access_profile_input.GetAccessProfileInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.get_access_profile_output.GetAccessProfileOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_access_profile

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_access_profile.async_get_access_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAccessProfile")
        )
        input_: capo_cloudwatchomni.types.get_access_profile_input.GetAccessProfileInput = {
            "space_id": space_id,
            "profile_id": profile_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_alert(
        self,
        *,
        space_id: "capo_cloudwatchomni.types.space_id.SpaceId",
        alert_id: "capo_cloudwatchomni.types.alert_id.AlertId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
    ) -> "capo_cloudwatchomni.types.get_alert_output.GetAlertOutput":
        """Retrieves a single alert by its identifier. Use ListAlerts to enumerate alerts in the space.

        Args:
            space_id (str): The unique ID of the space.
            alert_id (str): The alert to retrieve.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Retrieve an alert
            The following example retrieves an alert by its identifier, including the live evaluation state that CreateAlert does not report. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.get_alert(space_id='a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d', alert_id='c3d4e5f67a8b4c9d8e0f1a2b3c4d5e6f')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.get_alert_input.GetAlertInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.get_alert_output.GetAlertOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_alert

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_alert.async_get_alert(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAlert")
        )
        input_: capo_cloudwatchomni.types.get_alert_input.GetAlertInput = {
            "space_id": space_id,
            "alert_id": alert_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_context_graph(
        self,
        *,
        start_time: datetime.datetime,
        end_time: datetime.datetime,
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        node_filters: Optional[
            "capo_cloudwatchomni.types.node_filters.NodeFilters"
        ] = None,
        edge_filters: Optional[
            "capo_cloudwatchomni.types.edge_filters.EdgeFilters"
        ] = None,
        depth: Optional[int] = None,
        max_results: Optional[int] = None,
        max_edges_per_node: Optional[int] = None,
        include_metadata: Optional[bool] = None,
        next_token: Optional[
            "capo_cloudwatchomni.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_cloudwatchomni.types.get_context_graph_output.GetContextGraphOutput":
        """Queries the context graph with filtering, traversal, and pagination support. Pagination note: nodes and edges are returned together as a coherent subgraph. Pagination cursors advance over nodes (the primary collection); each page includes all edges connecting nodes within that page. Callers should treat nodes as the paginated collection and edges as supplementary relationship data attached to those nodes.

        Args:
            node_filters (capo_cloudwatchomni.types.node_filters.NodeFilters, optional): Criteria restricting which nodes are returned.
            edge_filters (capo_cloudwatchomni.types.edge_filters.EdgeFilters, optional): Criteria restricting which edges are returned.
            start_time (datetime.datetime): Start of the time range (UTC), inclusive.
            end_time (datetime.datetime): End of the time range (UTC), inclusive.
            depth (int, optional): How many hops to traverse out from the nodes matched by nodeFilters. 0 returns only the matched nodes themselves.
            max_results (int, optional): The maximum number of nodes to return in a single page.
            max_edges_per_node (int, optional): The maximum number of edges to return per node, bounding the fan-out of a densely connected node.
            include_metadata (bool, optional): Whether to return the metadata block, semantics included, on each node and edge. Off by default because it costs an extra lookup per returned node.
            next_token (str, optional): Pagination token from a previous response, to retrieve the next page.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Query a service and its immediate dependencies
            The following example returns context graph nodes matching the filter and traverses one hop out to their direct dependencies, over a one-hour window. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.get_context_graph(node_filters={'nodeType': 'SERVICE', 'namespace': ['ecommerce']}, start_time='2026-09-16T00:00:00Z', end_time='2026-09-16T01:00:00Z', depth=1, max_results=100, include_metadata=False)
            Return metric aggregation metadata
            The following example returns aggregation metadata for a metric stream observed on a service over a one-hour window. The metric attributes identify its producing service and instrumentation scope; additional data point dimensions can identify multiple time series. The metric lists the operations it measures, and the node's operationDetails gives the dimension sets that select each one. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.get_context_graph(node_filters={'nodeId': 'svc:checkout-service'}, start_time='2026-09-16T00:00:00Z', end_time='2026-09-16T01:00:00Z', depth=0, max_results=1, include_metadata=True)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.get_context_graph_input.GetContextGraphInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.get_context_graph_output.GetContextGraphOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_context_graph

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_context_graph.async_get_context_graph(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetContextGraph")
        )
        input_: capo_cloudwatchomni.types.get_context_graph_input.GetContextGraphInput = {
            "start_time": start_time,
            "end_time": end_time,
        }
        if node_filters is not None:
            input_["node_filters"] = node_filters
        if edge_filters is not None:
            input_["edge_filters"] = edge_filters
        if depth is not None:
            input_["depth"] = depth
        if max_results is not None:
            input_["max_results"] = max_results
        if max_edges_per_node is not None:
            input_["max_edges_per_node"] = max_edges_per_node
        if include_metadata is not None:
            input_["include_metadata"] = include_metadata
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_get_context_graph(
        self,
        *,
        start_time: datetime.datetime,
        end_time: datetime.datetime,
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        node_filters: Optional[
            "capo_cloudwatchomni.types.node_filters.NodeFilters"
        ] = None,
        edge_filters: Optional[
            "capo_cloudwatchomni.types.edge_filters.EdgeFilters"
        ] = None,
        depth: Optional[int] = None,
        max_results: Optional[int] = None,
        max_edges_per_node: Optional[int] = None,
        include_metadata: Optional[bool] = None,
        next_token: Optional[
            "capo_cloudwatchomni.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_cloudwatchomni.types.node.Node]":
        _token = next_token
        while True:
            _response = await self.get_context_graph(
                config_overrides=config_overrides,
                node_filters=node_filters,
                edge_filters=edge_filters,
                start_time=start_time,
                end_time=end_time,
                depth=depth,
                max_results=max_results,
                max_edges_per_node=max_edges_per_node,
                include_metadata=include_metadata,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("nodes",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_domain(
        self,
        *,
        domain_id: "capo_cloudwatchomni.types.domain_id.DomainId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
    ) -> "capo_cloudwatchomni.types.get_domain_output.GetDomainOutput":
        """Retrieves the details of a domain by ID.

        Args:
            domain_id (str): The unique ID of the domain.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get a domain
            The following example retrieves the configuration and status of an Identity Center domain by its ID. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.get_domain(domain_id='d-1a2b3c4d5e')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.get_domain_input.GetDomainInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.get_domain_output.GetDomainOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_domain

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_domain.async_get_domain(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetDomain")
        )
        input_: capo_cloudwatchomni.types.get_domain_input.GetDomainInput = {
            "domain_id": domain_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_domain_access_grant_for_organization(
        self,
        *,
        grant_id: "capo_cloudwatchomni.types.grant_id.GrantId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
    ) -> "capo_cloudwatchomni.types.get_domain_access_grant_for_organization_output.GetDomainAccessGrantForOrganizationOutput":
        """Retrieves the full detail of a single organization access grant by ID.

        Args:
            grant_id (str): The ID of the access grant to retrieve.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get an organization domain access grant
            The following example retrieves the full detail of a single organization domain access grant by ID. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.get_domain_access_grant_for_organization(grant_id='7f3e9d21-4c8b-4f6a-b1d2-3e4f5a6b7c8d')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.get_domain_access_grant_for_organization_input.GetDomainAccessGrantForOrganizationInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.get_domain_access_grant_for_organization_output.GetDomainAccessGrantForOrganizationOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_domain_access_grant_for_organization

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_domain_access_grant_for_organization.async_get_domain_access_grant_for_organization(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetDomainAccessGrantForOrganization")
        )
        input_: capo_cloudwatchomni.types.get_domain_access_grant_for_organization_input.GetDomainAccessGrantForOrganizationInput = {
            "grant_id": grant_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_domain_for_organization(
        self,
        *,
        domain_id: "capo_cloudwatchomni.types.domain_id.DomainId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
    ) -> "capo_cloudwatchomni.types.get_domain_for_organization_output.GetDomainForOrganizationOutput":
        """Retrieves the details of an organization domain by ID.

        Args:
            domain_id (str): The ID of the organization domain.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get an organization domain
            The following example retrieves the configuration and status of an organization-scoped domain by its ID. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.get_domain_for_organization(domain_id='d-9z8y7x6w5v')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.get_domain_for_organization_input.GetDomainForOrganizationInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.get_domain_for_organization_output.GetDomainForOrganizationOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_domain_for_organization

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_domain_for_organization.async_get_domain_for_organization(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetDomainForOrganization")
        )
        input_: capo_cloudwatchomni.types.get_domain_for_organization_input.GetDomainForOrganizationInput = {
            "domain_id": domain_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_integration(
        self,
        *,
        identifier: "capo_cloudwatchomni.types.integration_identifier.IntegrationIdentifier",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
    ) -> "capo_cloudwatchomni.types.get_integration_output.GetIntegrationOutput":
        """Returns the details of a single integration, identified by its identifier, Amazon Resource Name, or name.

        Args:
            identifier (capo_cloudwatchomni.types.integration_identifier.IntegrationIdentifier): Identifies the integration to return — exactly one of integrationId, integrationArn, or integrationName.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get an integration by id
            The following example returns the integration with the given id. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.get_integration(identifier={'integrationId': 'a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d'})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.get_integration_input.GetIntegrationInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.get_integration_output.GetIntegrationOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_integration

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_integration.async_get_integration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetIntegration")
        )
        input_: capo_cloudwatchomni.types.get_integration_input.GetIntegrationInput = {
            "identifier": identifier
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_intelligence_configuration(
        self, *, config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None
    ) -> "capo_cloudwatchomni.types.get_intelligence_configuration_output.GetIntelligenceConfigurationOutput":
        """Retrieves the intelligence configuration for the calling account in the current Region. The account is the account of the caller's credentials; the request does not name it. If the account has no configuration yet, the response is the default configuration, with intelligenceEnabled set to false.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Retrieve the intelligence configuration
            The following example retrieves the intelligence configuration for the calling account. The request carries no parameters; the account is taken from the caller identity. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.get_intelligence_configuration()
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.get_intelligence_configuration_input.GetIntelligenceConfigurationInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.get_intelligence_configuration_output.GetIntelligenceConfigurationOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_intelligence_configuration

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_intelligence_configuration.async_get_intelligence_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetIntelligenceConfiguration")
        )
        input_: capo_cloudwatchomni.types.get_intelligence_configuration_input.GetIntelligenceConfigurationInput = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_lookup(
        self,
        *,
        identifier: "capo_cloudwatchomni.types.lookup_identifier.LookupIdentifier",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
    ) -> "capo_cloudwatchomni.types.get_lookup_response.GetLookupResponse":
        """Returns the metadata of the specified lookup table.

        Args:
            identifier (str): The id of the lookup table to return.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get a lookup table
            The following example returns a lookup table's metadata. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.get_lookup(identifier='3k7f2m9qx4pd8w1n6v0b5j2tz')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.get_lookup_request.GetLookupRequest]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.get_lookup_response.GetLookupResponse"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_lookup

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_lookup.async_get_lookup(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetLookup")
        )
        input_: capo_cloudwatchomni.types.get_lookup_request.GetLookupRequest = {
            "identifier": identifier
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_lookup_data(
        self,
        *,
        identifier: "capo_cloudwatchomni.types.lookup_identifier.LookupIdentifier",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
    ) -> "capo_cloudwatchomni.types.get_lookup_data_response.GetLookupDataResponse":
        """Returns the content of the specified lookup table as CSV.

        Args:
            identifier (str): The id of the lookup table whose content to return.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Read a lookup table's content
            The following example returns every row of a lookup table as CSV, led by a header record of the column names. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.get_lookup_data(identifier='3k7f2m9qx4pd8w1n6v0b5j2tz')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.get_lookup_data_request.GetLookupDataRequest]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.get_lookup_data_response.GetLookupDataResponse"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_lookup_data

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_lookup_data.async_get_lookup_data(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_cloudwatchomni.types.get_lookup_data_response.GetLookupDataResponse",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.get_lookup_data_response

            return capo_cloudwatchomni.types.get_lookup_data_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetLookupData", redact_output=_redact_output),
        )
        input_: capo_cloudwatchomni.types.get_lookup_data_request.GetLookupDataRequest = {
            "identifier": identifier
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_omni_dashboard(
        self,
        *,
        space_id: "capo_cloudwatchomni.types.space_id.SpaceId",
        dashboard_id: "capo_cloudwatchomni.types.dashboard_id.DashboardId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
    ) -> "capo_cloudwatchomni.types.get_omni_dashboard_output.GetOmniDashboardOutput":
        """Retrieves a dashboard by ID within a space.

        Args:
            space_id (str): The unique ID of the space.
            dashboard_id (str): The unique ID of the dashboard.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get a dashboard
            The following example retrieves a dashboard by ID within a space, including its full body. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.get_omni_dashboard(space_id='a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d', dashboard_id='c3d4e5f6-7a8b-4c9d-8e0f-1a2b3c4d5e6f')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.get_omni_dashboard_input.GetOmniDashboardInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.get_omni_dashboard_output.GetOmniDashboardOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_omni_dashboard

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_omni_dashboard.async_get_omni_dashboard(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetOmniDashboard")
        )
        input_: capo_cloudwatchomni.types.get_omni_dashboard_input.GetOmniDashboardInput = {
            "space_id": space_id,
            "dashboard_id": dashboard_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_omni_slo(
        self,
        *,
        space_id: "capo_cloudwatchomni.types.space_id.SpaceId",
        slo_id: "capo_cloudwatchomni.types.slo_id.SloId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
    ) -> "capo_cloudwatchomni.types.get_omni_slo_output.GetOmniSloOutput":
        """Retrieves a single service level objective (SLO) by its identifier, including its definition and its current state. The state reports the measurement taken when the state last changed, not a live figure. Use ListOmniSlos to enumerate the SLOs in a space.

        Args:
            space_id (str): The unique ID of the space that owns the SLO.
            slo_id (str): The identifier of the SLO to retrieve.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Retrieve an SLO
            The following example retrieves a request-based SLO by its identifier. The state reports the measurement taken when the state last changed: 75.1 percent of the error budget, counted in events, had been consumed, which reached the warning ratio of 0.75, so the SLO entered the WARNING state. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.get_omni_slo(space_id='a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d', slo_id='9f8e7d6c5b4a49382716051a2b3c4d5e')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.get_omni_slo_input.GetOmniSloInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.get_omni_slo_output.GetOmniSloOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_omni_slo

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_omni_slo.async_get_omni_slo(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetOmniSlo")
        )
        input_: capo_cloudwatchomni.types.get_omni_slo_input.GetOmniSloInput = {
            "space_id": space_id,
            "slo_id": slo_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_space(
        self,
        *,
        space_id: "capo_cloudwatchomni.types.space_id.SpaceId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
    ) -> "capo_cloudwatchomni.types.get_space_output.GetSpaceOutput":
        """Retrieves the details of a space by ID.

        Args:
            space_id (str): The unique ID of the space.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get a space
            The following example retrieves the details of a space by ID. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.get_space(space_id='a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.get_space_input.GetSpaceInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.get_space_output.GetSpaceOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_space

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_space.async_get_space(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetSpace")
        )
        input_: capo_cloudwatchomni.types.get_space_input.GetSpaceInput = {
            "space_id": space_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_space_credentials_for_organization(
        self,
        *,
        context: "capo_cloudwatchomni.types.space_credential_request_context.SpaceCredentialRequestContext",
        credential_type: "capo_cloudwatchomni.types.organization_credential_type.OrganizationCredentialType",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
    ) -> "capo_cloudwatchomni.types.get_space_credentials_for_organization_output.GetSpaceCredentialsForOrganizationOutput":
        """Returns temporary credentials for a space in an organization member account. The credentials are valid for one hour. The caller must be the organization's management account or a delegated administrator with access to the target space. The target account must be an active member of the same organization as the domain, and the space must already exist.

        Args:
            context (capo_cloudwatchomni.types.space_credential_request_context.SpaceCredentialRequestContext): Context for credential resolution.
            credential_type (capo_cloudwatchomni.types.organization_credential_type.OrganizationCredentialType): Selects which member-account credential to return.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get space credentials for an organization member account
            The following example returns temporary, space-scoped AWS credentials for an existing space in an organization member account, selected by spaceId. The credentials are valid for one hour, as reflected by the expiration timestamp. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.get_space_credentials_for_organization(context={'spaceId': 'a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d'}, credential_type='SPACE_OPERATION')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.get_space_credentials_for_organization_input.GetSpaceCredentialsForOrganizationInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.get_space_credentials_for_organization_output.GetSpaceCredentialsForOrganizationOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_space_credentials_for_organization

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_space_credentials_for_organization.async_get_space_credentials_for_organization(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_cloudwatchomni.types.get_space_credentials_for_organization_output.GetSpaceCredentialsForOrganizationOutput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.get_space_credentials_for_organization_output

            return capo_cloudwatchomni.types.get_space_credentials_for_organization_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "GetSpaceCredentialsForOrganization", redact_output=_redact_output
            ),
        )
        input_: capo_cloudwatchomni.types.get_space_credentials_for_organization_input.GetSpaceCredentialsForOrganizationInput = {
            "context": context,
            "credential_type": credential_type,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_space_data_access(
        self,
        *,
        space_id: "capo_cloudwatchomni.types.space_id.SpaceId",
        target_scopes: "capo_cloudwatchomni.types.data_access_target_list.DataAccessTargetList",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        duration_seconds: Optional[int] = None,
        audit_context: Optional[
            "capo_cloudwatchomni.types.data_access_audit_context.DataAccessAuditContext"
        ] = None,
    ) -> "capo_cloudwatchomni.types.get_space_data_access_output.GetSpaceDataAccessOutput":
        """Returns temporary credentials for working with data in a space, limited to the actions you request. The credentials allow only the requested actions that can be granted in the space and that your access grants allow. Requested actions that cannot be conferred are ignored rather than rejected.

        Args:
            space_id (str): The unique ID of the space to return credentials for.
            target_scopes (list[capo_cloudwatchomni.types.data_access_target.DataAccessTarget]): The actions to include in the credentials, grouped by service.
            duration_seconds (int, optional): The lifetime of the credentials, in seconds. Defaults to 3600.
            audit_context (dict[str, str], optional): Caller-supplied key-value pairs that are recorded for auditing. They do not affect authorization or the permissions of the credentials.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.policy_too_large_exception.PolicyTooLargeException: The requested actions produce a credential that exceeds the maximum size. Request fewer actions.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get data credentials for log queries
            The following example requests credentials that allow running log queries and reading metric data in a space. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.get_space_data_access(space_id='a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d', target_scopes=[{'actions': ['logs:StartQuery', 'logs:GetQueryResults']}, {'actions': ['cloudwatch:GetMetricData']}], duration_seconds=3600, audit_context={'source': 'logs-console'})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.get_space_data_access_input.GetSpaceDataAccessInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.get_space_data_access_output.GetSpaceDataAccessOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_space_data_access

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_space_data_access.async_get_space_data_access(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_cloudwatchomni.types.get_space_data_access_output.GetSpaceDataAccessOutput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.get_space_data_access_output

            return capo_cloudwatchomni.types.get_space_data_access_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetSpaceDataAccess", redact_output=_redact_output),
        )
        input_: capo_cloudwatchomni.types.get_space_data_access_input.GetSpaceDataAccessInput = {
            "space_id": space_id,
            "target_scopes": target_scopes,
        }
        if duration_seconds is not None:
            input_["duration_seconds"] = duration_seconds
        if audit_context is not None:
            input_["audit_context"] = audit_context

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_telemetry_query_results(
        self,
        *,
        query_id: str,
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        next_token: Optional[str] = None,
        max_results: Optional[int] = None,
    ) -> "capo_cloudwatchomni.types.get_telemetry_query_results_response.GetTelemetryQueryResultsResponse":
        """Returns the results for the specified query.

        Args:
            query_id (str): The unique ID of the query.
            next_token (str, optional): A token to retrieve the next page of results.
            max_results (int, optional): The maximum number of result rows to return per page.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get telemetry query results
            The following example retrieves a page of results for a completed query, along with execution statistics. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.get_telemetry_query_results(query_id='3b2a1c0d-7e6f-4a5b-8c9d-0e1f2a3b4c5d', max_results=100)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.get_telemetry_query_results_request.GetTelemetryQueryResultsRequest]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.get_telemetry_query_results_response.GetTelemetryQueryResultsResponse"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_telemetry_query_results

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_telemetry_query_results.async_get_telemetry_query_results(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTelemetryQueryResults")
        )
        input_: capo_cloudwatchomni.types.get_telemetry_query_results_request.GetTelemetryQueryResultsRequest = {
            "query_id": query_id
        }
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_get_telemetry_query_results(
        self,
        *,
        query_id: str,
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        next_token: Optional[str] = None,
        max_results: Optional[int] = None,
    ) -> "AsyncIterator[capo_cloudwatchomni.types.row.Row]":
        _token = next_token
        while True:
            _response = await self.get_telemetry_query_results(
                config_overrides=config_overrides,
                query_id=query_id,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("rows",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_view(
        self,
        *,
        name: "capo_cloudwatchomni.types.view_name.ViewName",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
    ) -> "capo_cloudwatchomni.types.get_view_response.GetViewResponse":
        """Returns the definition and metadata of the specified view.

        Args:
            name (str): The name of the view.

        Raises:
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get a view
            The following example returns the definition and metadata of a view. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.get_view(name='view.service_errors')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.get_view_request.GetViewRequest]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.get_view_response.GetViewResponse"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_view

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_view.async_get_view(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetView")
        )
        input_: capo_cloudwatchomni.types.get_view_request.GetViewRequest = {
            "name": name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_access_grants(
        self,
        *,
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        domain_id: Optional["capo_cloudwatchomni.types.domain_id.DomainId"] = None,
        space_id: Optional["capo_cloudwatchomni.types.space_id.SpaceId"] = None,
        principal_id: Optional[
            "capo_cloudwatchomni.types.principal_id.PrincipalId"
        ] = None,
        principal_type: Optional[
            "capo_cloudwatchomni.types.access_grant_principal_type.AccessGrantPrincipalType"
        ] = None,
        permission: Optional[
            "capo_cloudwatchomni.types.access_grant_permission.AccessGrantPermission"
        ] = None,
        next_token: Optional["capo_cloudwatchomni.types.next_token.NextToken"] = None,
        max_results: Optional[int] = None,
    ) -> "capo_cloudwatchomni.types.list_access_grants_output.ListAccessGrantsOutput":
        """Returns AccessGrants, with optional filtering by domain, space, principal, or permission. A grant is returned only when it matches every filter supplied. With no filters, returns the grants for the current account and Region.

        Args:
            domain_id (str, optional): Filter by domain ID.
            space_id (str, optional): Filter by space ID.
            principal_id (str, optional): Filter by principal ID.
            principal_type (capo_cloudwatchomni.types.access_grant_principal_type.AccessGrantPrincipalType, optional): Filter by principal type.
            permission (capo_cloudwatchomni.types.access_grant_permission.AccessGrantPermission, optional): Filter by permission level.
            next_token (str, optional): A token to retrieve the next page of results. Supply the same filters used on the request that returned it. Tokens expire after 24 hours.
            max_results (int, optional): The maximum number of access grants to return per page. Defaults to 100. A page can contain fewer results than this value even when more results remain; continue while nextToken is present.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List access grants in a space
            The following example lists the first page of access grants in a space and returns a nextToken to retrieve the next page. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.list_access_grants(domain_id='d-1a2b3c4d5e', space_id='a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d', max_results=50)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.list_access_grants_input.ListAccessGrantsInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.list_access_grants_output.ListAccessGrantsOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.list_access_grants

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.list_access_grants.async_list_access_grants(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAccessGrants")
        )
        input_: capo_cloudwatchomni.types.list_access_grants_input.ListAccessGrantsInput = {}
        if domain_id is not None:
            input_["domain_id"] = domain_id
        if space_id is not None:
            input_["space_id"] = space_id
        if principal_id is not None:
            input_["principal_id"] = principal_id
        if principal_type is not None:
            input_["principal_type"] = principal_type
        if permission is not None:
            input_["permission"] = permission
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_access_grants(
        self,
        *,
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        domain_id: Optional["capo_cloudwatchomni.types.domain_id.DomainId"] = None,
        space_id: Optional["capo_cloudwatchomni.types.space_id.SpaceId"] = None,
        principal_id: Optional[
            "capo_cloudwatchomni.types.principal_id.PrincipalId"
        ] = None,
        principal_type: Optional[
            "capo_cloudwatchomni.types.access_grant_principal_type.AccessGrantPrincipalType"
        ] = None,
        permission: Optional[
            "capo_cloudwatchomni.types.access_grant_permission.AccessGrantPermission"
        ] = None,
        next_token: Optional["capo_cloudwatchomni.types.next_token.NextToken"] = None,
        max_results: Optional[int] = None,
    ) -> "AsyncIterator[capo_cloudwatchomni.types.access_grant_summary.AccessGrantSummary]":
        _token = next_token
        while True:
            _response = await self.list_access_grants(
                config_overrides=config_overrides,
                domain_id=domain_id,
                space_id=space_id,
                principal_id=principal_id,
                principal_type=principal_type,
                permission=permission,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_access_profiles(
        self,
        *,
        space_id: "capo_cloudwatchomni.types.space_id.SpaceId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        next_token: Optional["capo_cloudwatchomni.types.next_token.NextToken"] = None,
        max_results: Optional[int] = None,
    ) -> (
        "capo_cloudwatchomni.types.list_access_profiles_output.ListAccessProfilesOutput"
    ):
        """Returns the access profiles in a space.

        Args:
            space_id (str): The unique ID of the space.
            next_token (str, optional): A token to retrieve the next page of results.
            max_results (int, optional): The maximum number of access profiles to return per page. Defaults to 100.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List access profiles in a space
            The following example lists the first page of access profiles in a space and returns a nextToken to retrieve the next page. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.list_access_profiles(space_id='a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d', max_results=50)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.list_access_profiles_input.ListAccessProfilesInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.list_access_profiles_output.ListAccessProfilesOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.list_access_profiles

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.list_access_profiles.async_list_access_profiles(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAccessProfiles")
        )
        input_: capo_cloudwatchomni.types.list_access_profiles_input.ListAccessProfilesInput = {
            "space_id": space_id
        }
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_access_profiles(
        self,
        *,
        space_id: "capo_cloudwatchomni.types.space_id.SpaceId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        next_token: Optional["capo_cloudwatchomni.types.next_token.NextToken"] = None,
        max_results: Optional[int] = None,
    ) -> "AsyncIterator[capo_cloudwatchomni.types.access_profile_summary.AccessProfileSummary]":
        _token = next_token
        while True:
            _response = await self.list_access_profiles(
                config_overrides=config_overrides,
                space_id=space_id,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_alerts(
        self,
        *,
        space_id: "capo_cloudwatchomni.types.space_id.SpaceId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        filter_criteria: Optional[
            "capo_cloudwatchomni.types.alert_filter_criteria.AlertFilterCriteria"
        ] = None,
        sort_by: Optional[
            "capo_cloudwatchomni.types.alert_sort_field.AlertSortField"
        ] = None,
        sort_order: Optional[
            "capo_cloudwatchomni.types.alert_sort_order.AlertSortOrder"
        ] = None,
        next_token: Optional["capo_cloudwatchomni.types.next_token.NextToken"] = None,
        max_results: Optional[int] = None,
    ) -> "capo_cloudwatchomni.types.list_alerts_output.ListAlertsOutput":
        """Lists alerts within a space, optionally filtered by exact name(s), a single name prefix, or exact alertId(s), with pagination. Use GetAlert to retrieve a single alert's full detail.

        Args:
            space_id (str): The unique ID of the space.
            filter_criteria (capo_cloudwatchomni.types.alert_filter_criteria.AlertFilterCriteria, optional): Filter criteria narrowing which alerts are returned. All members are optional; the three name/id filters are mutually exclusive.
            sort_by (capo_cloudwatchomni.types.alert_sort_field.AlertSortField, optional): The field to sort results by.
            sort_order (capo_cloudwatchomni.types.alert_sort_order.AlertSortOrder, optional): The order in which to sort results.
            next_token (str, optional): A token to retrieve the next page of results.
            max_results (int, optional): The maximum number of alerts to return per page.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List alerts in a space
            The following example lists the first page of alerts in a space, sorted by state, and returns a nextToken to retrieve the next page. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.list_alerts(space_id='a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d', filter_criteria={'namePrefix': 'service-', 'stateValue': ['WARNING', 'CRITICAL']}, sort_by='STATE', sort_order='DESC', max_results=50)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.list_alerts_input.ListAlertsInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.list_alerts_output.ListAlertsOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.list_alerts

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.list_alerts.async_list_alerts(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAlerts")
        )
        input_: capo_cloudwatchomni.types.list_alerts_input.ListAlertsInput = {
            "space_id": space_id
        }
        if filter_criteria is not None:
            input_["filter_criteria"] = filter_criteria
        if sort_by is not None:
            input_["sort_by"] = sort_by
        if sort_order is not None:
            input_["sort_order"] = sort_order
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_alerts(
        self,
        *,
        space_id: "capo_cloudwatchomni.types.space_id.SpaceId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        filter_criteria: Optional[
            "capo_cloudwatchomni.types.alert_filter_criteria.AlertFilterCriteria"
        ] = None,
        sort_by: Optional[
            "capo_cloudwatchomni.types.alert_sort_field.AlertSortField"
        ] = None,
        sort_order: Optional[
            "capo_cloudwatchomni.types.alert_sort_order.AlertSortOrder"
        ] = None,
        next_token: Optional["capo_cloudwatchomni.types.next_token.NextToken"] = None,
        max_results: Optional[int] = None,
    ) -> "AsyncIterator[capo_cloudwatchomni.types.alert_summary.AlertSummary]":
        _token = next_token
        while True:
            _response = await self.list_alerts(
                config_overrides=config_overrides,
                space_id=space_id,
                filter_criteria=filter_criteria,
                sort_by=sort_by,
                sort_order=sort_order,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_anomalies(
        self,
        *,
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        time_range: Optional[
            "capo_cloudwatchomni.types.intelligence_time_range.IntelligenceTimeRange"
        ] = None,
        services: Optional[
            "capo_cloudwatchomni.types.intelligence_service_name_list.IntelligenceServiceNameList"
        ] = None,
        signal_types: Optional[
            "capo_cloudwatchomni.types.anomaly_signal_type_list.AnomalySignalTypeList"
        ] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_cloudwatchomni.types.pagination_token.PaginationToken"
        ] = None,
        severity: Optional["capo_cloudwatchomni.types.severity.Severity"] = None,
        source_account_id: Optional[
            "capo_cloudwatchomni.types.source_account_id_list.SourceAccountIdList"
        ] = None,
        anomaly_ids: Optional[
            "capo_cloudwatchomni.types.anomaly_id_list.AnomalyIdList"
        ] = None,
    ) -> "capo_cloudwatchomni.types.list_anomalies_output.ListAnomaliesOutput":
        """This operation is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change. Retrieves the anomalies matching the given filters.

        Args:
            time_range (capo_cloudwatchomni.types.intelligence_time_range.IntelligenceTimeRange, optional): Time window to scope the anomaly search.
            services (list[str], optional): Filter by service names.
            signal_types (list[capo_cloudwatchomni.types.anomaly_signal_type.AnomalySignalType], optional): Filter by signal types (e.g. logs, metrics, traces).
            max_results (int, optional): Maximum number of anomalies to return per page.
            next_token (str, optional): Pagination token from a previous response.
            severity (capo_cloudwatchomni.types.severity.Severity, optional): Filter by severity level. Anomaly severities are lowercase, so send "high", not "HIGH". One level only; there is no severity list and no minimum-severity filter.
            source_account_id (list[str], optional): Filter by the accounts that produced the signal.
            anomaly_ids (list[str], optional): Optional batch-get filter. When set, anomalies are fetched by ID under the caller's account. Pagination still applies: maxResults bounds the returned anomalies per page; nextToken cursors through the input ID list. An ID that does not exist, or that the caller is not permitted to read, is omitted from items; compare the IDs you requested against the IDs returned across all pages to find them. anomalyIds is mutually exclusive with the other filters (timeRange, services, signalTypes, severity, sourceAccountId) — passing any of them alongside anomalyIds returns a ValidationException. Use a follow-up ListAnomalies call without anomalyIds for filtered queries.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List high-severity log anomalies for a service
            The following example lists the high-severity anomalies detected in the logs of one service over a one-hour window. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.list_anomalies(time_range={'start': '2026-09-16T00:00:00Z', 'end': '2026-09-16T01:00:00Z'}, services=['checkout-service'], signal_types=['logs'], severity='high', max_results=25)
            Retrieve anomalies by ID
            The following example retrieves two anomalies by their IDs, for example the anomalies an observation correlates. An ID that does not exist or that the caller cannot read is left out of the response. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.list_anomalies(anomaly_ids=['3f6c1a4b8e0d2f5a7c9e1b3d5f7a9c0e2b4d6f8a0c2e4a6b8d0f2a4c6e8b0d2f', '7b2e4d6f8a0c1e3a5c7e9b1d3f5a7c9e0b2d4f6a8c0e2a4c6e8b0d2f4a6c8e0b'])
            Read what accounted for a trace anomaly
            The following example lists trace anomalies for a service. Each occurrence states what it measured and what accounted for the anomalous excess. The error rate carries no statistic because nothing aggregated it in CloudWatch's sense — it is a ratio the detector derived from counts. The shares have different bases and must not be summed across dimensions: a tool share is a share of the anomalous excess, while an error-class share is a share of the total failures. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.list_anomalies(time_range={'start': '2026-09-16T00:00:00Z', 'end': '2026-09-16T01:00:00Z'}, services=['payments-service'], signal_types=['traces'], max_results=25)
            Read a metric anomaly, including one that measures no figure
            The following example lists metric anomalies. The first states the figure it compared, in the unit CloudWatch published the metric as; a metric occurrence carries no quantity, because the anomaly already names the metric. The second is a presence anomaly: it measures nothing, so it carries no measurement at all, and what it found is in signalDetails instead. Both still state the window their findings cover. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.list_anomalies(time_range={'start': '2026-09-16T00:00:00Z', 'end': '2026-09-16T01:00:00Z'}, signal_types=['metrics'], max_results=25)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.list_anomalies_input.ListAnomaliesInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.list_anomalies_output.ListAnomaliesOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.list_anomalies

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.list_anomalies.async_list_anomalies(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_cloudwatchomni.types.list_anomalies_output.ListAnomaliesOutput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.list_anomalies_output

            return capo_cloudwatchomni.types.list_anomalies_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListAnomalies", redact_output=_redact_output),
        )
        input_: capo_cloudwatchomni.types.list_anomalies_input.ListAnomaliesInput = {}
        if time_range is not None:
            input_["time_range"] = time_range
        if services is not None:
            input_["services"] = services
        if signal_types is not None:
            input_["signal_types"] = signal_types
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if severity is not None:
            input_["severity"] = severity
        if source_account_id is not None:
            input_["source_account_id"] = source_account_id
        if anomaly_ids is not None:
            input_["anomaly_ids"] = anomaly_ids

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_anomalies(
        self,
        *,
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        time_range: Optional[
            "capo_cloudwatchomni.types.intelligence_time_range.IntelligenceTimeRange"
        ] = None,
        services: Optional[
            "capo_cloudwatchomni.types.intelligence_service_name_list.IntelligenceServiceNameList"
        ] = None,
        signal_types: Optional[
            "capo_cloudwatchomni.types.anomaly_signal_type_list.AnomalySignalTypeList"
        ] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_cloudwatchomni.types.pagination_token.PaginationToken"
        ] = None,
        severity: Optional["capo_cloudwatchomni.types.severity.Severity"] = None,
        source_account_id: Optional[
            "capo_cloudwatchomni.types.source_account_id_list.SourceAccountIdList"
        ] = None,
        anomaly_ids: Optional[
            "capo_cloudwatchomni.types.anomaly_id_list.AnomalyIdList"
        ] = None,
    ) -> "AsyncIterator[capo_cloudwatchomni.types.anomaly.Anomaly]":
        _token = next_token
        while True:
            _response = await self.list_anomalies(
                config_overrides=config_overrides,
                time_range=time_range,
                services=services,
                signal_types=signal_types,
                max_results=max_results,
                next_token=_token,
                severity=severity,
                source_account_id=source_account_id,
                anomaly_ids=anomaly_ids,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_domain_access_grants_for_organization(
        self,
        *,
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        domain_id: Optional["capo_cloudwatchomni.types.domain_id.DomainId"] = None,
        principal_id: Optional[
            "capo_cloudwatchomni.types.principal_id.PrincipalId"
        ] = None,
        principal_type: Optional[
            "capo_cloudwatchomni.types.organization_grant_principal_type.OrganizationGrantPrincipalType"
        ] = None,
        permission: Optional[
            "capo_cloudwatchomni.types.organization_grant_permission.OrganizationGrantPermission"
        ] = None,
        next_token: Optional["capo_cloudwatchomni.types.next_token.NextToken"] = None,
        max_results: Optional[int] = None,
    ) -> "capo_cloudwatchomni.types.list_domain_access_grants_for_organization_output.ListDomainAccessGrantsForOrganizationOutput":
        """Returns organization-level domain access grants, with optional filtering by domain, principal, or permission. A grant is returned only when it matches every filter supplied. With no filters, returns the grants for the caller's organization.

        Args:
            domain_id (str, optional): Filter by domain ID.
            principal_id (str, optional): Filter by principal ID.
            principal_type (capo_cloudwatchomni.types.organization_grant_principal_type.OrganizationGrantPrincipalType, optional): Filter by principal type.
            permission (capo_cloudwatchomni.types.organization_grant_permission.OrganizationGrantPermission, optional): Filter by permission level.
            next_token (str, optional): A token to retrieve the next page of results. Supply the same filters used on the request that returned it. Tokens expire after 24 hours.
            max_results (int, optional): The maximum number of access grants to return per page. Defaults to 100. A page can contain fewer results than this value even when more results remain; continue while nextToken is present.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List organization domain access grants
            The following example lists the first page of organization domain access grants and returns a nextToken to retrieve the next page. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.list_domain_access_grants_for_organization(domain_id='d-1a2b3c4d5e', max_results=50)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.list_domain_access_grants_for_organization_input.ListDomainAccessGrantsForOrganizationInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.list_domain_access_grants_for_organization_output.ListDomainAccessGrantsForOrganizationOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.list_domain_access_grants_for_organization

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.list_domain_access_grants_for_organization.async_list_domain_access_grants_for_organization(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListDomainAccessGrantsForOrganization")
        )
        input_: capo_cloudwatchomni.types.list_domain_access_grants_for_organization_input.ListDomainAccessGrantsForOrganizationInput = {}
        if domain_id is not None:
            input_["domain_id"] = domain_id
        if principal_id is not None:
            input_["principal_id"] = principal_id
        if principal_type is not None:
            input_["principal_type"] = principal_type
        if permission is not None:
            input_["permission"] = permission
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_domain_access_grants_for_organization(
        self,
        *,
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        domain_id: Optional["capo_cloudwatchomni.types.domain_id.DomainId"] = None,
        principal_id: Optional[
            "capo_cloudwatchomni.types.principal_id.PrincipalId"
        ] = None,
        principal_type: Optional[
            "capo_cloudwatchomni.types.organization_grant_principal_type.OrganizationGrantPrincipalType"
        ] = None,
        permission: Optional[
            "capo_cloudwatchomni.types.organization_grant_permission.OrganizationGrantPermission"
        ] = None,
        next_token: Optional["capo_cloudwatchomni.types.next_token.NextToken"] = None,
        max_results: Optional[int] = None,
    ) -> "AsyncIterator[capo_cloudwatchomni.types.organization_access_grant_summary.OrganizationAccessGrantSummary]":
        _token = next_token
        while True:
            _response = await self.list_domain_access_grants_for_organization(
                config_overrides=config_overrides,
                domain_id=domain_id,
                principal_id=principal_id,
                principal_type=principal_type,
                permission=permission,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_domains(
        self,
        *,
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        next_token: Optional["capo_cloudwatchomni.types.next_token.NextToken"] = None,
        max_results: Optional[int] = None,
    ) -> "capo_cloudwatchomni.types.list_domains_output.ListDomainsOutput":
        """Returns the caller's domains: the account-scoped domain and the organization-scoped domain, if either exists. At most two domains are returned.

        Args:
            next_token (str, optional): A token to retrieve the next page of results. Tokens expire after 24 hours.
            max_results (int, optional): The maximum number of domains to return per page. Defaults to 100.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List domains
            The following example lists the caller's domains. At most two are returned — the account-scoped domain and the organization-scoped domain — so there is no nextToken. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.list_domains()
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.list_domains_input.ListDomainsInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.list_domains_output.ListDomainsOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.list_domains

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.list_domains.async_list_domains(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListDomains")
        )
        input_: capo_cloudwatchomni.types.list_domains_input.ListDomainsInput = {}
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_domains(
        self,
        *,
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        next_token: Optional["capo_cloudwatchomni.types.next_token.NextToken"] = None,
        max_results: Optional[int] = None,
    ) -> "AsyncIterator[capo_cloudwatchomni.types.domain_summary.DomainSummary]":
        _token = next_token
        while True:
            _response = await self.list_domains(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_integrations(
        self,
        *,
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        integration_type: Optional[
            "capo_cloudwatchomni.types.integration_type.IntegrationType"
        ] = None,
        status: Optional[
            "capo_cloudwatchomni.types.integration_status.IntegrationStatus"
        ] = None,
        name: Optional[str] = None,
        next_token: Optional[str] = None,
        max_results: Optional[int] = None,
    ) -> "capo_cloudwatchomni.types.list_integrations_output.ListIntegrationsOutput":
        """Lists the integrations in the account, optionally filtered by type, status, or name. Results are paginated.

        Args:
            integration_type (capo_cloudwatchomni.types.integration_type.IntegrationType, optional): Returns only integrations of this provider type.
            status (capo_cloudwatchomni.types.integration_status.IntegrationStatus, optional): Returns only integrations in this status.
            name (str, optional): Returns only the integration with this exact name.
            next_token (str, optional): Pagination token from a previous response; omit for the first page.
            max_results (int, optional): Maximum number of integrations to return in one page.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List integrations of a type
            The following example lists up to 20 AWS_INTEGRATION integrations in the account. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.list_integrations(integration_type='AWS_INTEGRATION', max_results=20)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.list_integrations_input.ListIntegrationsInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.list_integrations_output.ListIntegrationsOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.list_integrations

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.list_integrations.async_list_integrations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListIntegrations")
        )
        input_: capo_cloudwatchomni.types.list_integrations_input.ListIntegrationsInput = {}
        if integration_type is not None:
            input_["integration_type"] = integration_type
        if status is not None:
            input_["status"] = status
        if name is not None:
            input_["name"] = name
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_integrations(
        self,
        *,
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        integration_type: Optional[
            "capo_cloudwatchomni.types.integration_type.IntegrationType"
        ] = None,
        status: Optional[
            "capo_cloudwatchomni.types.integration_status.IntegrationStatus"
        ] = None,
        name: Optional[str] = None,
        next_token: Optional[str] = None,
        max_results: Optional[int] = None,
    ) -> "AsyncIterator[capo_cloudwatchomni.types.integration.Integration]":
        _token = next_token
        while True:
            _response = await self.list_integrations(
                config_overrides=config_overrides,
                integration_type=integration_type,
                status=status,
                name=name,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_lookups(
        self,
        *,
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[str] = None,
    ) -> "capo_cloudwatchomni.types.list_lookups_response.ListLookupsResponse":
        """Lists the lookup tables in the caller's account and Region. Returns a summary for each table. Content is not included.

        Args:
            max_results (int, optional): The maximum number of lookup tables to return per page.
            next_token (str, optional): A token to retrieve the next page of results.

        Raises:
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List the lookup tables in an account and Region
            The following example returns a page of lookup table summaries. Content is not included. A nextToken is returned when more results are available. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.list_lookups(max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.list_lookups_request.ListLookupsRequest]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.list_lookups_response.ListLookupsResponse"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.list_lookups

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.list_lookups.async_list_lookups(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListLookups")
        )
        input_: capo_cloudwatchomni.types.list_lookups_request.ListLookupsRequest = {}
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

    async def iter_list_lookups(
        self,
        *,
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[str] = None,
    ) -> "AsyncIterator[capo_cloudwatchomni.types.lookup_summary.LookupSummary]":
        _token = next_token
        while True:
            _response = await self.list_lookups(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_observations(
        self,
        *,
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        filters: Optional[
            "capo_cloudwatchomni.types.observation_filters.ObservationFilters"
        ] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_cloudwatchomni.types.pagination_token.PaginationToken"
        ] = None,
        observation_ids: Optional[
            "capo_cloudwatchomni.types.observation_id_list.ObservationIdList"
        ] = None,
    ) -> "capo_cloudwatchomni.types.list_observations_output.ListObservationsOutput":
        """This operation is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change. Lists observations matching the given filters.

        Args:
            filters (capo_cloudwatchomni.types.observation_filters.ObservationFilters, optional): Criteria restricting which observations are returned.
            max_results (int, optional): The maximum number of observations to return in a single page. Valid range is 1 to 100. When omitted, the service defaults to 50.
            next_token (str, optional): Pagination token from a previous response, to retrieve the next page.
            observation_ids (list[str], optional): Optional batch-get filter. When set, observations are fetched by ID under the caller's account. Pagination still applies: maxResults bounds the returned observations per page; nextToken cursors through the input ID list. An ID that does not exist, or that the caller is not permitted to read, is omitted from items; compare the IDs you requested against the IDs returned across all pages to find them. observationIds is mutually exclusive with filters: passing filters alongside observationIds returns a ValidationException. Use a follow-up ListObservations call without observationIds for filtered queries.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List the most severe open observations
            The following example lists observations, filtered to the HIGH severity in the ACTIVE status, most recently updated first. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.list_observations(filters={'status': ['ACTIVE'], 'severity': ['HIGH']}, max_results=50)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.list_observations_input.ListObservationsInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.list_observations_output.ListObservationsOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.list_observations

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.list_observations.async_list_observations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_cloudwatchomni.types.list_observations_output.ListObservationsOutput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.list_observations_output

            return capo_cloudwatchomni.types.list_observations_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListObservations", redact_output=_redact_output),
        )
        input_: capo_cloudwatchomni.types.list_observations_input.ListObservationsInput = {}
        if filters is not None:
            input_["filters"] = filters
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if observation_ids is not None:
            input_["observation_ids"] = observation_ids

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_observations(
        self,
        *,
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        filters: Optional[
            "capo_cloudwatchomni.types.observation_filters.ObservationFilters"
        ] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_cloudwatchomni.types.pagination_token.PaginationToken"
        ] = None,
        observation_ids: Optional[
            "capo_cloudwatchomni.types.observation_id_list.ObservationIdList"
        ] = None,
    ) -> "AsyncIterator[capo_cloudwatchomni.types.observation.Observation]":
        _token = next_token
        while True:
            _response = await self.list_observations(
                config_overrides=config_overrides,
                filters=filters,
                max_results=max_results,
                next_token=_token,
                observation_ids=observation_ids,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_omni_dashboards(
        self,
        *,
        space_id: "capo_cloudwatchomni.types.space_id.SpaceId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        name_prefix: Optional[str] = None,
        next_token: Optional["capo_cloudwatchomni.types.next_token.NextToken"] = None,
        max_results: Optional[int] = None,
    ) -> (
        "capo_cloudwatchomni.types.list_omni_dashboards_output.ListOmniDashboardsOutput"
    ):
        """Returns the dashboards in a space, optionally filtered by name prefix.

        Args:
            space_id (str): The unique ID of the space.
            name_prefix (str, optional): Filter to dashboards whose name starts with this prefix.
            next_token (str, optional): A token to retrieve the next page of results.
            max_results (int, optional): The maximum number of dashboards to return per page. Defaults to 100. A page can contain fewer results than this value even when more results remain; continue while nextToken is present.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List dashboards in a space
            The following example lists the first page of dashboards in a space and returns a nextToken to retrieve the next page. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.list_omni_dashboards(space_id='a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d', max_results=50)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.list_omni_dashboards_input.ListOmniDashboardsInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.list_omni_dashboards_output.ListOmniDashboardsOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.list_omni_dashboards

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.list_omni_dashboards.async_list_omni_dashboards(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListOmniDashboards")
        )
        input_: capo_cloudwatchomni.types.list_omni_dashboards_input.ListOmniDashboardsInput = {
            "space_id": space_id
        }
        if name_prefix is not None:
            input_["name_prefix"] = name_prefix
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_omni_dashboards(
        self,
        *,
        space_id: "capo_cloudwatchomni.types.space_id.SpaceId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        name_prefix: Optional[str] = None,
        next_token: Optional["capo_cloudwatchomni.types.next_token.NextToken"] = None,
        max_results: Optional[int] = None,
    ) -> "AsyncIterator[capo_cloudwatchomni.types.omni_dashboard_summary.OmniDashboardSummary]":
        _token = next_token
        while True:
            _response = await self.list_omni_dashboards(
                config_overrides=config_overrides,
                space_id=space_id,
                name_prefix=name_prefix,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_omni_slos(
        self,
        *,
        space_id: "capo_cloudwatchomni.types.space_id.SpaceId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        filter_criteria: Optional[
            "capo_cloudwatchomni.types.slo_filter_criteria.SloFilterCriteria"
        ] = None,
        sort_by: Optional[
            "capo_cloudwatchomni.types.slo_sort_field.SloSortField"
        ] = None,
        sort_order: Optional[
            "capo_cloudwatchomni.types.slo_sort_order.SloSortOrder"
        ] = None,
        next_token: Optional["capo_cloudwatchomni.types.next_token.NextToken"] = None,
        max_results: Optional[int] = None,
    ) -> "capo_cloudwatchomni.types.list_omni_slos_output.ListOmniSlosOutput":
        """Lists the SLOs in a space, with their current state, optionally filtered and sorted, with pagination. Each item reports the measurement taken when its state last changed.

        Args:
            space_id (str): The unique ID of the space.
            filter_criteria (capo_cloudwatchomni.types.slo_filter_criteria.SloFilterCriteria, optional): Filters that narrow which SLOs are returned. All members are optional; the names, namePrefix and ids filters are mutually exclusive.
            sort_by (capo_cloudwatchomni.types.slo_sort_field.SloSortField, optional): The field to sort results by. Defaults to NAME.
            sort_order (capo_cloudwatchomni.types.slo_sort_order.SloSortOrder, optional): The order in which to sort results.
            next_token (str, optional): A token to retrieve the next page of results.
            max_results (int, optional): The maximum number of SLOs to return per page. Defaults to 50.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List the SLOs that need attention
            The following example lists the SLOs in a space whose state is WARNING or CRITICAL, sorted by state with CRITICAL first, two to a page. The response holds a nextToken, so more SLOs match. Each item reports the measurement taken when its state last changed. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.list_omni_slos(space_id='a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d', filter_criteria={'stateValue': ['WARNING', 'CRITICAL']}, sort_by='STATE', sort_order='DESC', max_results=2)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.list_omni_slos_input.ListOmniSlosInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.list_omni_slos_output.ListOmniSlosOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.list_omni_slos

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.list_omni_slos.async_list_omni_slos(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListOmniSlos")
        )
        input_: capo_cloudwatchomni.types.list_omni_slos_input.ListOmniSlosInput = {
            "space_id": space_id
        }
        if filter_criteria is not None:
            input_["filter_criteria"] = filter_criteria
        if sort_by is not None:
            input_["sort_by"] = sort_by
        if sort_order is not None:
            input_["sort_order"] = sort_order
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_omni_slos(
        self,
        *,
        space_id: "capo_cloudwatchomni.types.space_id.SpaceId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        filter_criteria: Optional[
            "capo_cloudwatchomni.types.slo_filter_criteria.SloFilterCriteria"
        ] = None,
        sort_by: Optional[
            "capo_cloudwatchomni.types.slo_sort_field.SloSortField"
        ] = None,
        sort_order: Optional[
            "capo_cloudwatchomni.types.slo_sort_order.SloSortOrder"
        ] = None,
        next_token: Optional["capo_cloudwatchomni.types.next_token.NextToken"] = None,
        max_results: Optional[int] = None,
    ) -> "AsyncIterator[capo_cloudwatchomni.types.omni_slo_summary.OmniSloSummary]":
        _token = next_token
        while True:
            _response = await self.list_omni_slos(
                config_overrides=config_overrides,
                space_id=space_id,
                filter_criteria=filter_criteria,
                sort_by=sort_by,
                sort_order=sort_order,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_spaces(
        self,
        *,
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        domain_id: Optional["capo_cloudwatchomni.types.domain_id.DomainId"] = None,
        next_token: Optional["capo_cloudwatchomni.types.next_token.NextToken"] = None,
        max_results: Optional[int] = None,
    ) -> "capo_cloudwatchomni.types.list_spaces_output.ListSpacesOutput":
        """Returns the spaces in the account, optionally filtered by domain.

        Args:
            domain_id (str, optional): Filter by domain ID.
            next_token (str, optional): A token to retrieve the next page of results. Supply the same filters used on the request that returned it. Tokens expire after 24 hours.
            max_results (int, optional): The maximum number of spaces to return per page. Defaults to 100. A page can contain fewer results than this value even when more results remain; continue while nextToken is present.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List spaces in a domain
            The following example lists the first page of spaces in a domain and returns a nextToken to retrieve the next page. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.list_spaces(domain_id='d-1a2b3c4d5e', max_results=50)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.list_spaces_input.ListSpacesInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.list_spaces_output.ListSpacesOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.list_spaces

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.list_spaces.async_list_spaces(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListSpaces")
        )
        input_: capo_cloudwatchomni.types.list_spaces_input.ListSpacesInput = {}
        if domain_id is not None:
            input_["domain_id"] = domain_id
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_spaces(
        self,
        *,
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        domain_id: Optional["capo_cloudwatchomni.types.domain_id.DomainId"] = None,
        next_token: Optional["capo_cloudwatchomni.types.next_token.NextToken"] = None,
        max_results: Optional[int] = None,
    ) -> "AsyncIterator[capo_cloudwatchomni.types.space_summary.SpaceSummary]":
        _token = next_token
        while True:
            _response = await self.list_spaces(
                config_overrides=config_overrides,
                domain_id=domain_id,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_spaces_for_organization(
        self,
        *,
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        next_token: Optional["capo_cloudwatchomni.types.next_token.NextToken"] = None,
        max_results: Optional[int] = None,
    ) -> "capo_cloudwatchomni.types.list_spaces_for_organization_output.ListSpacesForOrganizationOutput":
        """Returns the spaces across all member accounts in the organization.

        Args:
            next_token (str, optional): A token to retrieve the next page of results. Tokens expire after 24 hours.
            max_results (int, optional): The maximum number of spaces to return per page. Defaults to 100.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List spaces across the organization
            The following example lists the first page of spaces across all member accounts in the organization. The results include spaces owned by different accounts, along with a nextToken to retrieve the next page. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.list_spaces_for_organization(max_results=50)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.list_spaces_for_organization_input.ListSpacesForOrganizationInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.list_spaces_for_organization_output.ListSpacesForOrganizationOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.list_spaces_for_organization

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.list_spaces_for_organization.async_list_spaces_for_organization(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListSpacesForOrganization")
        )
        input_: capo_cloudwatchomni.types.list_spaces_for_organization_input.ListSpacesForOrganizationInput = {}
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_spaces_for_organization(
        self,
        *,
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        next_token: Optional["capo_cloudwatchomni.types.next_token.NextToken"] = None,
        max_results: Optional[int] = None,
    ) -> "AsyncIterator[capo_cloudwatchomni.types.space_summary.SpaceSummary]":
        _token = next_token
        while True:
            _response = await self.list_spaces_for_organization(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_telemetry_fields(
        self,
        *,
        data_set_name: str,
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        telemetry_type: Optional[
            "capo_cloudwatchomni.types.telemetry_type.TelemetryType"
        ] = None,
        start_time: Optional[datetime.datetime] = None,
        end_time: Optional[datetime.datetime] = None,
        next_token: Optional[str] = None,
    ) -> "capo_cloudwatchomni.types.list_telemetry_fields_response.ListTelemetryFieldsResponse":
        """Lists fields available for telemetry queries. Returns a list of fields included in the specified dataset, granular to telemetry type. Returned field names reflect the exact stored casing and are case-sensitive when referenced in query expressions; the query engine does not normalize identifier case.

        Args:
            data_set_name (str): The name of the dataset to list fields for.
            telemetry_type (capo_cloudwatchomni.types.telemetry_type.TelemetryType, optional): The type of telemetry to filter fields by.
            start_time (datetime.datetime, optional): Inclusive start of the lookback window. When omitted, the service defaults to the configured lookback before endTime.
            end_time (datetime.datetime, optional): Inclusive end of the lookback window. When omitted, the service defaults to the current time.
            next_token (str, optional): A token to retrieve the next page of results. Reserved for future pagination; the service does not paginate at this time and returns null.

        Raises:
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List fields for a dataset
            The following example lists the log fields available in the specified dataset. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.list_telemetry_fields(data_set_name='default', telemetry_type='LOGS')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.list_telemetry_fields_request.ListTelemetryFieldsRequest]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.list_telemetry_fields_response.ListTelemetryFieldsResponse"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.list_telemetry_fields

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.list_telemetry_fields.async_list_telemetry_fields(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTelemetryFields")
        )
        input_: capo_cloudwatchomni.types.list_telemetry_fields_request.ListTelemetryFieldsRequest = {
            "data_set_name": data_set_name
        }
        if telemetry_type is not None:
            input_["telemetry_type"] = telemetry_type
        if start_time is not None:
            input_["start_time"] = start_time
        if end_time is not None:
            input_["end_time"] = end_time
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_telemetry_fields(
        self,
        *,
        data_set_name: str,
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        telemetry_type: Optional[
            "capo_cloudwatchomni.types.telemetry_type.TelemetryType"
        ] = None,
        start_time: Optional[datetime.datetime] = None,
        end_time: Optional[datetime.datetime] = None,
        next_token: Optional[str] = None,
    ) -> "AsyncIterator[capo_cloudwatchomni.types.field.Field]":
        _token = next_token
        while True:
            _response = await self.list_telemetry_fields(
                config_overrides=config_overrides,
                data_set_name=data_set_name,
                telemetry_type=telemetry_type,
                start_time=start_time,
                end_time=end_time,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("fields",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_telemetry_query_sessions(
        self,
        *,
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        next_token: Optional[str] = None,
        max_results: Optional[int] = None,
    ) -> "capo_cloudwatchomni.types.list_telemetry_query_sessions_response.ListTelemetryQuerySessionsResponse":
        """Lists telemetry query sessions. Returns a list of telemetry query sessions owned by the caller.

        Args:
            next_token (str, optional): A token to retrieve the next page of results.
            max_results (int, optional): The maximum number of sessions to return per page.

        Raises:
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List telemetry query sessions
            The following example lists the query sessions owned by the caller. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.list_telemetry_query_sessions(max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.list_telemetry_query_sessions_request.ListTelemetryQuerySessionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.list_telemetry_query_sessions_response.ListTelemetryQuerySessionsResponse"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.list_telemetry_query_sessions

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.list_telemetry_query_sessions.async_list_telemetry_query_sessions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTelemetryQuerySessions")
        )
        input_: capo_cloudwatchomni.types.list_telemetry_query_sessions_request.ListTelemetryQuerySessionsRequest = {}
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_telemetry_query_sessions(
        self,
        *,
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        next_token: Optional[str] = None,
        max_results: Optional[int] = None,
    ) -> "AsyncIterator[capo_cloudwatchomni.types.session_summary.SessionSummary]":
        _token = next_token
        while True:
            _response = await self.list_telemetry_query_sessions(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("sessions",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_views(
        self,
        *,
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        type: Optional["capo_cloudwatchomni.types.view_type.ViewType"] = None,
        max_results: Optional[int] = None,
        next_token: Optional[str] = None,
    ) -> "capo_cloudwatchomni.types.list_views_response.ListViewsResponse":
        """Lists the views in the caller's account and region. Returns a summary for each view, optionally filtered by view type. View definitions are not included — use GetView to retrieve them.

        Args:
            type (capo_cloudwatchomni.types.view_type.ViewType, optional): Return only views of this ownership category.
            max_results (int, optional): The maximum number of views to return per page.
            next_token (str, optional): A token to retrieve the next page of results.

        Raises:
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List the views in an account and Region
            The following example returns a page of view summaries, filtered to user-created views. Definitions are not included — call GetView to retrieve them. A nextToken is returned when more results are available. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.list_views(type='USER', max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.list_views_request.ListViewsRequest]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.list_views_response.ListViewsResponse"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.list_views

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.list_views.async_list_views(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListViews")
        )
        input_: capo_cloudwatchomni.types.list_views_request.ListViewsRequest = {}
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

    async def iter_list_views(
        self,
        *,
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        type: Optional["capo_cloudwatchomni.types.view_type.ViewType"] = None,
        max_results: Optional[int] = None,
        next_token: Optional[str] = None,
    ) -> "AsyncIterator[capo_cloudwatchomni.types.view_summary.ViewSummary]":
        _token = next_token
        while True:
            _response = await self.list_views(
                config_overrides=config_overrides,
                type=type,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def put_intelligence_configuration(
        self,
        *,
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        intelligence_enabled: Optional[bool] = None,
        kms_key_arn: Optional[
            "capo_cloudwatchomni.types.intelligence_kms_key_arn.IntelligenceKmsKeyArn"
        ] = None,
        remove_kms_key: Optional[bool] = None,
        client_token: Optional[
            "capo_cloudwatchomni.types.client_token.ClientToken"
        ] = None,
        notification_targets: Optional[
            "capo_cloudwatchomni.types.intelligence_notification_target_list.IntelligenceNotificationTargetList"
        ] = None,
        auto_investigations: Optional[
            "capo_cloudwatchomni.types.auto_investigation_entry_list.AutoInvestigationEntryList"
        ] = None,
    ) -> "capo_cloudwatchomni.types.put_intelligence_configuration_output.PutIntelligenceConfigurationOutput":
        """Creates or updates the intelligence configuration for the calling account in the current Region. The account is the account of the caller's credentials; the request does not name it. Set intelligenceEnabled to true to enable Observations, or to false to disable it. A request that sets no setting fails with ValidationException. Each setting that the request sends replaces the stored value, and each setting that it omits stays unchanged. An automatic-investigation entry for the stored integration sent without minimumSeverity keeps the stored minimumSeverity. The service does not check whether the configuration changed after the caller last read it. The request carries no version, so a request based on an earlier GetIntelligenceConfiguration response replaces any change saved after that read, and no error is returned. One exception is a notification target sent with a targetId that is no longer stored, for example because another save removed it, which fails with ValidationException. ConflictException means only that another update was saved while this request was being processed, after the service read the configuration for this request and before it saved the result. The service checks for such a change to the notification targets when the request carries notificationTargets, to the automatic-investigation entries when it carries autoInvestigations, and to the KMS key when it sets a new key or removes the key. A request that adds a notification target or changes its filter also fails with ConflictException if Observations is turned off while the request is being processed. Other updates saved while the request is being processed can also cause ConflictException. When the request fails with ConflictException, nothing is saved. To lower the chance of replacing another caller's change, call GetIntelligenceConfiguration right before saving, and omit each setting that you do not mean to change. The service does not use clientToken to recognize a retry, so a retried request is processed again like a new one (see clientToken).

        Args:
            intelligence_enabled (bool, optional): Whether to enable Observations, which detects anomalies and correlates them into observations, for the calling account. Set it to true to enable and to false to disable. Observations is in preview release and is subject to change.
            kms_key_arn (str, optional): Optional KMS key ARN to configure customer-managed encryption for anomaly data. The key must be in the calling account and in the current Region. A key in another account or another Region fails with ValidationException and nothing is saved.
            remove_kms_key (bool, optional): Set to true to disassociate the configured KMS key. Mutually exclusive with kmsKeyArn; the service returns ValidationException if both are provided.
            client_token (str, optional): A token that identifies the request: 1 to 64 printable ASCII characters, with no spaces. For this operation, the token does not make a retry safe: the service checks only its format, and does not store the token or compare it with earlier requests, so a request sent again with the same token is processed again as a new request, not answered with the first result. Sending the same settings again saves them again, and a notification target sent without a targetId is added again with a new targetId. A retry fails with ConflictException only if another update of the configuration is saved while the retry is being processed. To find out whether an earlier attempt was saved, call GetIntelligenceConfiguration.
            notification_targets (list[capo_cloudwatchomni.types.intelligence_notification_target_entry.IntelligenceNotificationTargetEntry], optional): The destinations Intelligence notifications are sent to. Omit it to leave the stored targets unchanged, send an empty list to remove all targets, and send any other list to replace the stored list in full. Send a new entry without a targetId; the service assigns one. For an existing entry, echo its targetId and its target, including metadata, unchanged; its filter may change. Every write that changes the list re-validates all of its targets, and if any target fails, the request fails with ValidationException and nothing is stored. A save that adds a target, or changes the filter of a stored target, needs Intelligence already enabled on the account and not turned off by the same request, permission to view observations (cloudwatch:ListObservations), and kms:Decrypt on the configuration's customer managed key when one is set. A save that adds a slack or pagerduty target, or changes its filter, also needs cloudwatch:InvokeIntegration on its integration. A save that adds an sns target also needs sns:GetTopicAttributes on its topic. Removing targets and sending an empty list need none of these. The list replaces the targets stored when the service reads the configuration for this request, so of two requests that change the targets one after the other, the later one replaces the list the earlier one saved. If the stored targets change while the request is being saved, the request fails with ConflictException and nothing is stored, so the caller reads the configuration again and retries. There is no version member to send for the targets: the service compares against the targets it read for this request. Observations is in preview release and is subject to change.
            auto_investigations (list[capo_cloudwatchomni.types.auto_investigation_entry.AutoInvestigationEntry], optional): The automatic-investigation entries for the account in this Region. Omit it to leave the stored entries unchanged, send an empty list to turn automatic investigations off, and send any other list to replace the stored entries in full. An entry for the stored integration sent without minimumSeverity keeps the stored minimumSeverity. Each entry names the ARN of an active AWS DevOps Agent integration in the account and Region. For each entry that the request adds, or whose integration or effective minimumSeverity it changes, the caller needs permission to view and to invoke that integration. At most one entry is accepted, and it covers the entire account. If any check fails, the request fails and nothing is stored. If the stored entries change while the request is being saved, the request fails with ConflictException and nothing is stored, so the caller reads the configuration again and retries. There is no version member to send for these entries: the service compares against the entries it read for this request. Observations is in preview release and is subject to change.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Configure a customer-managed KMS key
            The following example sets the customer-managed KMS key used to encrypt the account's intelligence data. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.put_intelligence_configuration(kms_key_arn='arn:aws:kms:us-east-1:123456789012:key/1a2b3c4d-5e6f-4a3b-8c9d-0e1f2a3b4c5d', client_token='b3f8c7d6-5b4a-4c3d-9e2f-1a0b2c3d4e5f')
            Add notification targets and turn on automatic investigations
            The following example, for an account that already has Observations enabled, adds a Slack target for HIGH observations of one service and an Amazon SNS target for every observation, and starts automatic investigations for HIGH observations. The service assigns each new target its targetId. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.put_intelligence_configuration(notification_targets=[{'target': {'type': 'slack', 'arn': 'arn:aws:cloudwatch:us-east-1:123456789012:integration/a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d', 'metadata': {'channel': 'checkout-oncall'}}, 'filter': {'services': ['checkout-service'], 'minimumSeverity': 'HIGH'}}, {'target': {'type': 'sns', 'arn': 'arn:aws:sns:us-east-1:123456789012:checkout-oncall'}}], auto_investigations=[{'integrationArn': 'arn:aws:cloudwatch:us-east-1:123456789012:integration/f0e1d2c3-b4a5-4968-8776-655443322110', 'minimumSeverity': 'HIGH'}], client_token='c4a9d8e7-6c5b-4d4e-8f3a-2b1c0d9e8f7a')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.put_intelligence_configuration_input.PutIntelligenceConfigurationInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.put_intelligence_configuration_output.PutIntelligenceConfigurationOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.put_intelligence_configuration

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.put_intelligence_configuration.async_put_intelligence_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutIntelligenceConfiguration")
        )
        input_: capo_cloudwatchomni.types.put_intelligence_configuration_input.PutIntelligenceConfigurationInput = {}
        if intelligence_enabled is not None:
            input_["intelligence_enabled"] = intelligence_enabled
        if kms_key_arn is not None:
            input_["kms_key_arn"] = kms_key_arn
        if remove_kms_key is not None:
            input_["remove_kms_key"] = remove_kms_key
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if notification_targets is not None:
            input_["notification_targets"] = notification_targets
        if auto_investigations is not None:
            input_["auto_investigations"] = auto_investigations

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def search_principals(
        self,
        *,
        domain_id: "capo_cloudwatchomni.types.domain_id.DomainId",
        search_query: str,
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_cloudwatchomni.types.search_principals_next_token.SearchPrincipalsNextToken"
        ] = None,
    ) -> "capo_cloudwatchomni.types.search_principals_output.SearchPrincipalsOutput":
        """Searches Identity Center for users and groups in a domain. The domain must be configured with Identity Center. To grant access to a result, pass its principalId to CreateAccessGrant with a principalType of IDC_USER for a user or IDC_GROUP for a group.

        Args:
            domain_id (str): The ID of the domain to search within.
            search_query (str): A search term to match against user names, display names, and IDs. Pass * to list all principals. Maximum 128 characters.
            max_results (int, optional): The maximum number of results to return. Defaults to 100.
            next_token (str, optional): A token to retrieve the next page of results. Supply the same searchQuery used on the request that returned it. Tokens expire after 24 hours.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Search principals by name
            The following example searches a domain for principals whose name matches a text query. No nextToken is returned, so there are no more results. To grant access to a result, pass its principalId to CreateAccessGrant with a principalType of IDC_USER for a user or IDC_GROUP for a group. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.search_principals(domain_id='d-1a2b3c4d5e', search_query='jane')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.search_principals_input.SearchPrincipalsInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.search_principals_output.SearchPrincipalsOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.search_principals

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.search_principals.async_search_principals(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("SearchPrincipals")
        )
        input_: capo_cloudwatchomni.types.search_principals_input.SearchPrincipalsInput = {
            "domain_id": domain_id,
            "search_query": search_query,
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

    async def iter_search_principals(
        self,
        *,
        domain_id: "capo_cloudwatchomni.types.domain_id.DomainId",
        search_query: str,
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_cloudwatchomni.types.search_principals_next_token.SearchPrincipalsNextToken"
        ] = None,
    ) -> "AsyncIterator[capo_cloudwatchomni.types.principal_search_result.PrincipalSearchResult]":
        _token = next_token
        while True:
            _response = await self.search_principals(
                config_overrides=config_overrides,
                domain_id=domain_id,
                search_query=search_query,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("results",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def start_telemetry_query(
        self,
        *,
        query_string: str,
        session_id: str,
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
    ) -> "capo_cloudwatchomni.types.start_telemetry_query_response.StartTelemetryQueryResponse":
        r"""Starts a telemetry query within a session. Submits the provided query string for execution in the specified session. Use GetTelemetryQueryResults to poll for results and check query status.

        Args:
            query_string (str): The query string to execute.
            session_id (str): The unique ID of the session.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Start a telemetry query
            The following example submits a SQL query within a session and returns the query ID used to poll for results. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.start_telemetry_query(session_id='9f8c7d6e-5b4a-4c3d-9e2f-1a0b2c3d4e5f', query_string='SELECT `@timestamp`, `@message` FROM "logs.default" WHERE `@timestamp` BETWEEN NOW() - INTERVAL \'1 HOUR\' AND NOW() ORDER BY `@timestamp` DESC LIMIT 100')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.start_telemetry_query_request.StartTelemetryQueryRequest]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.start_telemetry_query_response.StartTelemetryQueryResponse"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.start_telemetry_query

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.start_telemetry_query.async_start_telemetry_query(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartTelemetryQuery")
        )
        input_: capo_cloudwatchomni.types.start_telemetry_query_request.StartTelemetryQueryRequest = {
            "query_string": query_string,
            "session_id": session_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_telemetry_query_session(
        self,
        *,
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        session_name: Optional[str] = None,
    ) -> "capo_cloudwatchomni.types.start_telemetry_query_session_response.StartTelemetryQuerySessionResponse":
        """Starts a new telemetry query session. A session provides a logical grouping for one or more telemetry queries. The returned session ID is required when starting queries via StartTelemetryQuery.

        Args:
            session_name (str, optional): A human-readable name for the session. Names under `/aws/` are reserved for service integrations.

        Raises:
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: A service quota was exceeded.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Start a telemetry query session
            The following example starts a session for grouping telemetry queries and returns its session ID. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.start_telemetry_query_session(session_name='prod-latency-investigation')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.start_telemetry_query_session_request.StartTelemetryQuerySessionRequest]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.start_telemetry_query_session_response.StartTelemetryQuerySessionResponse"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.start_telemetry_query_session

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.start_telemetry_query_session.async_start_telemetry_query_session(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartTelemetryQuerySession")
        )
        input_: capo_cloudwatchomni.types.start_telemetry_query_session_request.StartTelemetryQuerySessionRequest = {}
        if session_name is not None:
            input_["session_name"] = session_name

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def stop_telemetry_query(
        self,
        *,
        query_id: str,
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
    ) -> "capo_cloudwatchomni.types.stop_telemetry_query_response.StopTelemetryQueryResponse":
        """Stops a running telemetry query.

        Args:
            query_id (str): The unique ID of the query.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Stop a running telemetry query
            The following example stops a running query by its ID. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.stop_telemetry_query(query_id='3b2a1c0d-7e6f-4a5b-8c9d-0e1f2a3b4c5d')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.stop_telemetry_query_request.StopTelemetryQueryRequest]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.stop_telemetry_query_response.StopTelemetryQueryResponse"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.stop_telemetry_query

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.stop_telemetry_query.async_stop_telemetry_query(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StopTelemetryQuery")
        )
        input_: capo_cloudwatchomni.types.stop_telemetry_query_request.StopTelemetryQueryRequest = {
            "query_id": query_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def stop_telemetry_query_session(
        self,
        *,
        session_id: str,
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
    ) -> "capo_cloudwatchomni.types.stop_telemetry_query_session_response.StopTelemetryQuerySessionResponse":
        """Stops a telemetry query session. Terminates the specified session. After a session is stopped it cannot be reused.

        Args:
            session_id (str): The unique ID of the session.

        Raises:
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Stop a telemetry query session
            The following example terminates the specified session. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.stop_telemetry_query_session(session_id='9f8c7d6e-5b4a-4c3d-9e2f-1a0b2c3d4e5f')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.stop_telemetry_query_session_request.StopTelemetryQuerySessionRequest]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.stop_telemetry_query_session_response.StopTelemetryQuerySessionResponse"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.stop_telemetry_query_session

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.stop_telemetry_query_session.async_stop_telemetry_query_session(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StopTelemetryQuerySession")
        )
        input_: capo_cloudwatchomni.types.stop_telemetry_query_session_request.StopTelemetryQuerySessionRequest = {
            "session_id": session_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def submit_feedback(
        self,
        *,
        text: "capo_cloudwatchomni.types.feedback_text.FeedbackText",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
    ) -> "capo_cloudwatchomni.types.submit_feedback_output.SubmitFeedbackOutput":
        """This operation is in preview release for Amazon CloudWatch Omni and is subject to change. Sends feedback about the CloudWatch Omni observability experience. Describe what was helpful, wrong, or missing in the `text` member. The feedback is recorded against the calling account, which is taken from the caller's identity rather than from the request.

        Args:
            text (str): The feedback to record, as free text — what was helpful, wrong, or missing. A request that omits it, or whose value is only whitespace, returns a ValidationException.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Send free-text feedback
            The following example sends a free-text comment about an observability finding. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.submit_feedback(text='The observation for the checkout service identified the wrong root cause.')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.submit_feedback_input.SubmitFeedbackInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.submit_feedback_output.SubmitFeedbackOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.submit_feedback

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.submit_feedback.async_submit_feedback(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_cloudwatchomni.types.submit_feedback_input.SubmitFeedbackInput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.submit_feedback_input

            return capo_cloudwatchomni.types.submit_feedback_input._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("SubmitFeedback", redact_input=_redact_input),
        )
        input_: capo_cloudwatchomni.types.submit_feedback_input.SubmitFeedbackInput = {
            "text": text
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_access_profile(
        self,
        *,
        space_id: "capo_cloudwatchomni.types.space_id.SpaceId",
        profile_id: "capo_cloudwatchomni.types.profile_id.ProfileId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        name: Optional[
            "capo_cloudwatchomni.types.access_profile_name.AccessProfileName"
        ] = None,
        description: Optional[str] = None,
    ) -> "capo_cloudwatchomni.types.update_access_profile_output.UpdateAccessProfileOutput":
        """Updates the name or description of an access profile. Only the provided fields are changed; omitted fields are left unchanged.

        Args:
            space_id (str): The unique ID of the space.
            profile_id (str): The unique ID of the access profile to update.
            name (str, optional): A new name for the access profile. Omit to leave unchanged.
            description (str, optional): A new description of the access profile. Omit to leave unchanged.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: A service quota was exceeded.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Update an access profile description
            The following example updates only the description of an access profile; the name is left unchanged. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.update_access_profile(space_id='a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d', profile_id='analyst-readonly', description='Read-only access for analysts and on-call responders.')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.update_access_profile_input.UpdateAccessProfileInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.update_access_profile_output.UpdateAccessProfileOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.update_access_profile

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.update_access_profile.async_update_access_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateAccessProfile")
        )
        input_: capo_cloudwatchomni.types.update_access_profile_input.UpdateAccessProfileInput = {
            "space_id": space_id,
            "profile_id": profile_id,
        }
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_alert(
        self,
        *,
        space_id: "capo_cloudwatchomni.types.space_id.SpaceId",
        alert_id: "capo_cloudwatchomni.types.alert_id.AlertId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        profile_id: Optional["capo_cloudwatchomni.types.profile_id.ProfileId"] = None,
        name: Optional[str] = None,
        description: Optional[str] = None,
        rule: Optional["capo_cloudwatchomni.types.rule.Rule"] = None,
        notifications_enabled: Optional[bool] = None,
        notification_rules: Optional[
            "capo_cloudwatchomni.types.notification_rule_list.NotificationRuleList"
        ] = None,
    ) -> "capo_cloudwatchomni.types.update_alert_output.UpdateAlertOutput":
        """Updates an existing alert. Only non-null fields overwrite existing values.

        Args:
            space_id (str): The unique ID of the space.
            alert_id (str): The alert to update.
            profile_id (str, optional): The ID of the access profile associated with the alert.
            name (str, optional): A new display name for the alert. Omit to leave the name unchanged (apply-if-present / PATCH). Same constraints as CreateAlert.name; the name is not the alert's identity, so a rename never changes the alertId.
            description (str, optional): A new description of the alert. Omit to leave unchanged.
            rule (capo_cloudwatchomni.types.rule.Rule, optional): The rule that defines how the alert is evaluated. Omit to leave unchanged. For a telemetryRule, each of {@code query}, {@code condition}, {@code evaluation} and {@code noData} is replaced whole when present. For an sloRule, each of {@code sloId}, {@code condition}, {@code evaluation} and {@code noData} is applied only when supplied; omitted members keep their stored value, and a supplied block is replaced whole. Within any supplied block, an omitted optional member is cleared to unset (null/absent), not preserved from the stored alert or defaulted. The rule kind cannot change: supplying a sloRule for a telemetry alert, or a telemetryRule for an SLO alert, is a validation error.
            notifications_enabled (bool, optional): Whether actions (notifications) are enabled for this alert. Omitted = leave existing value unchanged.
            notification_rules (list[capo_cloudwatchomni.types.notification_rule.NotificationRule], optional): Replaces the entire notification rule list when present; full-replace, not merge. Omitted = leave existing rules unchanged. An empty list clears all rules (the alert keeps evaluating; only notifications stop).

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Raise an alert's thresholds
            The following example replaces only the condition of an alert's rule; the query, the evaluation cadence and the notification rules are left unchanged. A supplied condition is replaced whole rather than merged, so every threshold to keep is sent again. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.update_alert(space_id='a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d', alert_id='c3d4e5f67a8b4c9d8e0f1a2b3c4d5e6f', rule={'telemetryRule': {'condition': {'thresholdMode': 'FIELD_VALUE', 'thresholdField': 'error_count', 'comparator': 'GT', 'warningThreshold': 100.0, 'criticalThreshold': 400.0}}})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.update_alert_input.UpdateAlertInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.update_alert_output.UpdateAlertOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.update_alert

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.update_alert.async_update_alert(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateAlert")
        )
        input_: capo_cloudwatchomni.types.update_alert_input.UpdateAlertInput = {
            "space_id": space_id,
            "alert_id": alert_id,
        }
        if profile_id is not None:
            input_["profile_id"] = profile_id
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description
        if rule is not None:
            input_["rule"] = rule
        if notifications_enabled is not None:
            input_["notifications_enabled"] = notifications_enabled
        if notification_rules is not None:
            input_["notification_rules"] = notification_rules

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_domain(
        self,
        *,
        domain_id: "capo_cloudwatchomni.types.domain_id.DomainId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        name: Optional[str] = None,
        identity_providers: Optional[
            "capo_cloudwatchomni.types.identity_provider_list.IdentityProviderList"
        ] = None,
        identity_provider_configuration: Optional[
            "capo_cloudwatchomni.types.identity_provider_configuration.IdentityProviderConfiguration"
        ] = None,
    ) -> "capo_cloudwatchomni.types.update_domain_output.UpdateDomainOutput":
        """Updates a domain's name or identity provider configuration. Only the provided fields are changed; omitted fields are left unchanged. Renaming a domain also changes the endpoint URLs derived from its name.

        Args:
            domain_id (str): The unique ID of the domain to update.
            name (str, optional): A new name for the domain. Omit to leave unchanged. Must be 3-63 characters: lowercase letters, numbers, and hyphens. It must begin and end with a letter or number and cannot contain consecutive hyphens.
            identity_providers (list[capo_cloudwatchomni.types.identity_provider.IdentityProvider], optional): The identity providers to configure for the domain.
            identity_provider_configuration (capo_cloudwatchomni.types.identity_provider_configuration.IdentityProviderConfiguration, optional): Identity provider configuration for the domain.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: A service quota was exceeded.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Rename a domain
            The following example performs a partial update that changes only the domain name; the omitted fields are left unchanged. Renaming the domain also updates the endpoint URLs derived from its name, and updatedAt advances past createdAt. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.update_domain(domain_id='d-1a2b3c4d5e', name='prod-observability-metrics')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.update_domain_input.UpdateDomainInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.update_domain_output.UpdateDomainOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.update_domain

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.update_domain.async_update_domain(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateDomain")
        )
        input_: capo_cloudwatchomni.types.update_domain_input.UpdateDomainInput = {
            "domain_id": domain_id
        }
        if name is not None:
            input_["name"] = name
        if identity_providers is not None:
            input_["identity_providers"] = identity_providers
        if identity_provider_configuration is not None:
            input_["identity_provider_configuration"] = identity_provider_configuration

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_domain_for_organization(
        self,
        *,
        domain_id: "capo_cloudwatchomni.types.domain_id.DomainId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        name: Optional[str] = None,
        identity_providers: Optional[
            "capo_cloudwatchomni.types.identity_provider_list.IdentityProviderList"
        ] = None,
        identity_provider_configuration: Optional[
            "capo_cloudwatchomni.types.identity_provider_configuration.IdentityProviderConfiguration"
        ] = None,
    ) -> "capo_cloudwatchomni.types.update_domain_for_organization_output.UpdateDomainForOrganizationOutput":
        """Updates an organization domain's name or identity provider configuration. Call this operation in the Region where the domain was created. Only the provided fields are changed; omitted fields are left unchanged. Renaming a domain also changes the endpoint URLs derived from its name.

        Args:
            domain_id (str): The ID of the organization domain to update.
            name (str, optional): A new name for the organization domain. Omit to leave unchanged. Must be 3-63 characters: lowercase letters, numbers, and hyphens. It must begin and end with a letter or number and cannot contain consecutive hyphens.
            identity_providers (list[capo_cloudwatchomni.types.identity_provider.IdentityProvider], optional): The identity providers to configure for the domain. Omit to leave unchanged.
            identity_provider_configuration (capo_cloudwatchomni.types.identity_provider_configuration.IdentityProviderConfiguration, optional): Identity provider configuration for the domain. Omit to leave unchanged.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Rename an organization domain
            The following example performs a partial update that changes only the organization domain name; the omitted fields are left unchanged. The endpoint URLs derived from the name are updated, and updatedAt advances past createdAt. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.update_domain_for_organization(domain_id='d-9z8y7x6w5v', name='prod-observability-org-metrics')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.update_domain_for_organization_input.UpdateDomainForOrganizationInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.update_domain_for_organization_output.UpdateDomainForOrganizationOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.update_domain_for_organization

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.update_domain_for_organization.async_update_domain_for_organization(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateDomainForOrganization")
        )
        input_: capo_cloudwatchomni.types.update_domain_for_organization_input.UpdateDomainForOrganizationInput = {
            "domain_id": domain_id
        }
        if name is not None:
            input_["name"] = name
        if identity_providers is not None:
            input_["identity_providers"] = identity_providers
        if identity_provider_configuration is not None:
            input_["identity_provider_configuration"] = identity_provider_configuration

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_integration(
        self,
        *,
        identifier: "capo_cloudwatchomni.types.integration_identifier.IntegrationIdentifier",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        credential: Optional[
            "capo_cloudwatchomni.types.integration_credential.IntegrationCredential"
        ] = None,
        integration_attributes: Optional[
            "capo_cloudwatchomni.types.string_map.StringMap"
        ] = None,
        role_arn: Optional[str] = None,
    ) -> "capo_cloudwatchomni.types.update_integration_output.UpdateIntegrationOutput":
        """Updates an existing integration, identified by its id, ARN, or name. Only the fields you provide are changed.

        Args:
            identifier (capo_cloudwatchomni.types.integration_identifier.IntegrationIdentifier): Identifies the integration to update — exactly one of integrationId, integrationArn, or integrationName.
            credential (capo_cloudwatchomni.types.integration_credential.IntegrationCredential, optional): The replacement credential used to authenticate with the provider.
            integration_attributes (dict[str, str], optional): The provider-specific attributes to associate with the integration.
            role_arn (str, optional): The Amazon Resource Name of the IAM role assumed to access the integration.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Update an integration's attributes
            The following example replaces the provider-specific attributes of the integration identified by its id. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.update_integration(identifier={'integrationId': 'a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d'}, integration_attributes={'notificationChannel': 'ops-oncall'})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.update_integration_input.UpdateIntegrationInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.update_integration_output.UpdateIntegrationOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.update_integration

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.update_integration.async_update_integration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_cloudwatchomni.types.update_integration_input.UpdateIntegrationInput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.update_integration_input

            return capo_cloudwatchomni.types.update_integration_input._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("UpdateIntegration", redact_input=_redact_input),
        )
        input_: capo_cloudwatchomni.types.update_integration_input.UpdateIntegrationInput = {
            "identifier": identifier
        }
        if credential is not None:
            input_["credential"] = credential
        if integration_attributes is not None:
            input_["integration_attributes"] = integration_attributes
        if role_arn is not None:
            input_["role_arn"] = role_arn

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_lookup(
        self,
        *,
        identifier: "capo_cloudwatchomni.types.lookup_identifier.LookupIdentifier",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        description: Optional[
            "capo_cloudwatchomni.types.lookup_description.LookupDescription"
        ] = None,
        body: Optional["capo_cloudwatchomni.types.lookup_body.LookupBody"] = None,
        query_id: Optional[
            "capo_cloudwatchomni.types.lookup_query_id.LookupQueryId"
        ] = None,
        kms_key_arn: Optional["capo_cloudwatchomni.types.kms_key_arn.KmsKeyArn"] = None,
    ) -> "capo_cloudwatchomni.types.update_lookup_response.UpdateLookupResponse":
        r"""Replaces a lookup table's content, its description, or both. Only the fields you provide are changed. Replacing the content replaces every row: there is no partial row update.

        Args:
            identifier (str): The id of the lookup table to update.
            description (str, optional): The new description of the lookup table. Omit to leave the description unchanged, or supply an empty string to remove it, leaving the table with no description.
            body (str, optional): The replacement CSV content of the lookup table. Omit to leave the content unchanged. At most one of body and queryId may be specified.
            query_id (str, optional): The identifier of a query whose results become the lookup table's content.
            kms_key_arn (str, optional): The ARN of a customer managed KMS key used to encrypt the lookup table's content.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Replace a lookup table's content
            The following example replaces every row of a lookup table. The omitted description is left unchanged. Call GetLookup to read the table's metadata after the update. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.update_lookup(identifier='3k7f2m9qx4pd8w1n6v0b5j2tz', body='service,team\ncheckout,payments\nsearch,discovery\ncatalog,retail\n')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.update_lookup_request.UpdateLookupRequest]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.update_lookup_response.UpdateLookupResponse"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.update_lookup

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.update_lookup.async_update_lookup(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_cloudwatchomni.types.update_lookup_request.UpdateLookupRequest",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.update_lookup_request

            return capo_cloudwatchomni.types.update_lookup_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("UpdateLookup", redact_input=_redact_input),
        )
        input_: capo_cloudwatchomni.types.update_lookup_request.UpdateLookupRequest = {
            "identifier": identifier
        }
        if description is not None:
            input_["description"] = description
        if body is not None:
            input_["body"] = body
        if query_id is not None:
            input_["query_id"] = query_id
        if kms_key_arn is not None:
            input_["kms_key_arn"] = kms_key_arn

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_omni_dashboard(
        self,
        *,
        space_id: "capo_cloudwatchomni.types.space_id.SpaceId",
        dashboard_id: "capo_cloudwatchomni.types.dashboard_id.DashboardId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        body: Optional[str] = None,
        name: Optional[str] = None,
        description: Optional[str] = None,
    ) -> "capo_cloudwatchomni.types.update_omni_dashboard_output.UpdateOmniDashboardOutput":
        r"""Updates an existing dashboard within a space. Only the provided fields are changed; omitted fields are left unchanged.

        Args:
            space_id (str): The unique ID of the space.
            dashboard_id (str): The unique ID of the dashboard.
            body (str, optional): The new dashboard definition, as a JSON document. Maximum 1 MiB. Omit to leave unchanged.
            name (str, optional): A new name for the dashboard. Omit to leave unchanged.
            description (str, optional): A new description of the dashboard. Omit to leave unchanged.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: A service quota was exceeded.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Update a dashboard body
            The following example updates only the body of a dashboard; the name and description are left unchanged. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.update_omni_dashboard(space_id='a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d', dashboard_id='c3d4e5f6-7a8b-4c9d-8e0f-1a2b3c4d5e6f', body='{"panels":[{"type":"markdown","title":"Overview","layout":{"x":0,"y":0,"w":60,"h":120},"config":{"content":"Service health for OrderProcessor."}},{"type":"divider","title":"Errors","layout":{"x":0,"y":120,"w":60,"h":40}},{"type":"explore","title":"Lambda errors (5-minute rate)","layout":{"x":0,"y":160,"w":60,"h":400},"config":{"queries":[{"queryId":"A","queryLanguage":"promql","queryString":"sum(rate(aws_lambda_errors_sum{function_name=\\"OrderProcessor\\"}[5m]))"}],"visualization":"line"}}]}')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.update_omni_dashboard_input.UpdateOmniDashboardInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.update_omni_dashboard_output.UpdateOmniDashboardOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.update_omni_dashboard

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.update_omni_dashboard.async_update_omni_dashboard(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateOmniDashboard")
        )
        input_: capo_cloudwatchomni.types.update_omni_dashboard_input.UpdateOmniDashboardInput = {
            "space_id": space_id,
            "dashboard_id": dashboard_id,
        }
        if body is not None:
            input_["body"] = body
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_omni_slo(
        self,
        *,
        space_id: "capo_cloudwatchomni.types.space_id.SpaceId",
        slo_id: "capo_cloudwatchomni.types.slo_id.SloId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        name: Optional["capo_cloudwatchomni.types.slo_name.SloName"] = None,
        description: Optional[
            "capo_cloudwatchomni.types.slo_description.SloDescription"
        ] = None,
        service_attributes: Optional[
            "capo_cloudwatchomni.types.slo_service_attributes.SloServiceAttributes"
        ] = None,
        sli: Optional["capo_cloudwatchomni.types.sli.Sli"] = None,
        objective: Optional[
            "capo_cloudwatchomni.types.slo_objective.SloObjective"
        ] = None,
    ) -> "capo_cloudwatchomni.types.update_omni_slo_output.UpdateOmniSloOutput":
        """Updates an existing SLO. Omitted members are left unchanged, and a member that is present replaces that block whole, so read the SLO, change it, and write it back. Changing the SLI starts a new revision, which restarts the window totals.

        Args:
            space_id (str): The unique ID of the space that owns the SLO.
            slo_id (str): The SLO to update.
            name (str, optional): A new display name. Renaming never changes the sloId or the ARN.
            description (str, optional): A new description.
            service_attributes (capo_cloudwatchomni.types.slo_service_attributes.SloServiceAttributes, optional): Replaces the whole service attributes block, so resend every member to keep. Omit it to leave the stored attributes unchanged.
            sli (capo_cloudwatchomni.types.sli.Sli, optional): Replaces the whole SLI. Starts a new revision.
            objective (capo_cloudwatchomni.types.slo_objective.SloObjective, optional): Replaces the whole objective, including the time window, so resend every member to keep. The error budget is recomputed from the stored window totals; no new revision starts.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Lower the target of an SLO
            The following example lowers the target of an SLO from 99.9 to 99.5 percent. A supplied objective is replaced whole, so the warning ratio and the time window to keep are sent again. The SLI is not changed, so no new revision starts and the error budget is recomputed from the stored window totals. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.update_omni_slo(space_id='a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d', slo_id='9f8e7d6c5b4a49382716051a2b3c4d5e', objective={'target': 99.5, 'warningBudgetConsumedRatio': 0.75, 'timeWindow': {'rolling': {'days': 30}}})
            Change the SLI of an SLO
            The following example changes the good condition of a time-slice SLI to a p99 latency of at most 250 milliseconds. A supplied SLI is replaced whole, so the period length and the query are sent again. Changing the SLI starts a new revision, and the window totals restart. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.update_omni_slo(space_id='a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d', slo_id='7a6b5c4d3e2f41a0b9c8d7e6f5a4b3c2', sli={'periods': {'periodMinutes': 1, 'query': {'language': 'PROMQL', 'expression': 'histogram_quantile(0.99, sum by (le) (rate({"http.server.request.duration_bucket", "service.name"="checkout-api"}[$__interval])))'}, 'good': {'comparator': 'LTE', 'threshold': 0.25}}})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.update_omni_slo_input.UpdateOmniSloInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.update_omni_slo_output.UpdateOmniSloOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.update_omni_slo

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.update_omni_slo.async_update_omni_slo(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateOmniSlo")
        )
        input_: capo_cloudwatchomni.types.update_omni_slo_input.UpdateOmniSloInput = {
            "space_id": space_id,
            "slo_id": slo_id,
        }
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description
        if service_attributes is not None:
            input_["service_attributes"] = service_attributes
        if sli is not None:
            input_["sli"] = sli
        if objective is not None:
            input_["objective"] = objective

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_space(
        self,
        *,
        space_id: "capo_cloudwatchomni.types.space_id.SpaceId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        identity_center_configuration: Optional[
            "capo_cloudwatchomni.types.space_identity_center_configuration.SpaceIdentityCenterConfiguration"
        ] = None,
        name: Optional[str] = None,
        agent_core_evaluation_role_arn: Optional[
            "capo_cloudwatchomni.types.arn.Arn"
        ] = None,
        encryption_configuration: Optional[
            "capo_cloudwatchomni.types.encryption_configuration.EncryptionConfiguration"
        ] = None,
    ) -> "capo_cloudwatchomni.types.update_space_output.UpdateSpaceOutput":
        """Updates a space. Only the provided fields are changed; omitted fields are left unchanged.

        Args:
            space_id (str): The unique ID of the space to update.
            identity_center_configuration (capo_cloudwatchomni.types.space_identity_center_configuration.SpaceIdentityCenterConfiguration, optional): Identity Center settings for this space. Omit to leave the configuration unchanged.
            name (str, optional): A new name for the space. Omit to leave unchanged. Must be 3-64 characters: lowercase letters, numbers, and hyphens. It must begin and end with a letter or number and cannot contain consecutive hyphens.
            agent_core_evaluation_role_arn (str, optional): The ARN of the IAM role used by AgentCore online evaluation. Must be in the caller's account. Omit if the space does not use AgentCore online evaluation.
            encryption_configuration (capo_cloudwatchomni.types.encryption_configuration.EncryptionConfiguration, optional): How to encrypt the space's data at rest. Omit to leave encryption unchanged. Pass `encryptionStrategy` AWS_OWNED to stop using a customer managed key and revert to service owned encryption.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: A service quota was exceeded.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Rename a space
            The following example updates only the name of a space; omitted fields are left unchanged. The response returns the full space with a later updatedAt timestamp. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.update_space(space_id='a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d', name='prod-observability-team')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.update_space_input.UpdateSpaceInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.update_space_output.UpdateSpaceOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.update_space

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.update_space.async_update_space(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateSpace")
        )
        input_: capo_cloudwatchomni.types.update_space_input.UpdateSpaceInput = {
            "space_id": space_id
        }
        if identity_center_configuration is not None:
            input_["identity_center_configuration"] = identity_center_configuration
        if name is not None:
            input_["name"] = name
        if agent_core_evaluation_role_arn is not None:
            input_["agent_core_evaluation_role_arn"] = agent_core_evaluation_role_arn
        if encryption_configuration is not None:
            input_["encryption_configuration"] = encryption_configuration

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_view(
        self,
        *,
        name: "capo_cloudwatchomni.types.view_name.ViewName",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        definition: Optional[
            "capo_cloudwatchomni.types.view_definition.ViewDefinition"
        ] = None,
        description: Optional[
            "capo_cloudwatchomni.types.view_description.ViewDescription"
        ] = None,
    ) -> "capo_cloudwatchomni.types.update_view_response.UpdateViewResponse":
        r"""Updates an existing view's definition and/or description. Only the fields you provide are changed. Managed views cannot be updated.

        Args:
            name (str): The name of the view to update.
            definition (str, optional): The new SQL query that defines the view. Omit to leave unchanged.
            description (str, optional): The new description of the view. Omit to leave unchanged.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Update a view's definition
            The following example changes only the definition; the omitted description is left unchanged. Managed views cannot be updated. The response carries the view's effective configuration. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.update_view(name='view.service_errors', definition='SELECT resource[\'attributes\'][\'service.name\'] AS service, COUNT(*) AS error_count FROM "logs.default" WHERE status[\'code\'] IN (\'2\', \'ERROR\') GROUP BY service')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.update_view_request.UpdateViewRequest]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.update_view_response.UpdateViewResponse"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.update_view

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.update_view.async_update_view(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateView")
        )
        input_: capo_cloudwatchomni.types.update_view_request.UpdateViewRequest = {
            "name": name
        }
        if definition is not None:
            input_["definition"] = definition
        if description is not None:
            input_["description"] = description

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_experiment(
        self,
        *,
        target: "capo_cloudwatchomni.types.experiment_target.ExperimentTarget",
        experiment_type: "capo_cloudwatchomni.types.experiment_type.ExperimentType",
        experiment_config: "capo_cloudwatchomni.types.experiment_config.ExperimentConfig",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        client_token: Optional[
            "capo_cloudwatchomni.types.client_token.ClientToken"
        ] = None,
        name: Optional[
            "capo_cloudwatchomni.types.experiment_name.ExperimentName"
        ] = None,
        description: Optional[
            "capo_cloudwatchomni.types.description.Description"
        ] = None,
        tags: Optional["capo_cloudwatchomni.types.tag_map.TagMap"] = None,
    ) -> "capo_cloudwatchomni.types.create_experiment_output.CreateExperimentOutput":
        """Creates an experiment. An experiment defines the target its runs are tested against and the configuration for its type; each run specifies the dataset it tests and the evaluators it is scored with. The name, description, and configuration can be changed later, but the target and type cannot. Use GetExperiment to retrieve the experiment, ListExperiments to enumerate experiments, UpdateExperiment to modify it, and DeleteExperiment to remove it.

        Args:
            client_token (str, optional): Idempotency token for safe retries. Repeated requests with the same token return the original result instead of creating a second experiment.
            name (str, optional): The name of the experiment.
            description (str, optional): An optional description of the experiment. Up to 1,024 characters, with no control characters.
            target (capo_cloudwatchomni.types.experiment_target.ExperimentTarget): The target that the experiment tests, including its service name, environment, and definition. Cannot be changed after the experiment is created.
            experiment_type (capo_cloudwatchomni.types.experiment_type.ExperimentType): The type of the experiment. Cannot be changed after the experiment is created.
            experiment_config (capo_cloudwatchomni.types.experiment_config.ExperimentConfig): The configuration for the experiment's type. Its member must match experimentType: a DATASET experiment takes experimentConfig.dataset. The caller must have iam:PassRole on the execution role, the role must be assumable, and the results log group must exist and use the Standard log class.
            tags (dict[str, str], optional): The tags to associate with the experiment. Tag keys that begin with the reserved `aws:` prefix are rejected with a ValidationException.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: A service quota was exceeded.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create a DATASET experiment for an AgentCore Runtime agent
            The following example creates a DATASET experiment that tests an AgentCore Runtime agent. Its runs write their records to the results log group using the execution role. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.create_experiment(client_token='3f1b2c4d-5e6f-4a7b-8c9d-0e1f2a3b4c5d', name='Travel agent regression suite', description='Checks booking accuracy before each release.', target={'name': 'Travel agent', 'serviceName': 'travel-agent', 'environment': 'staging', 'definition': {'agentCoreRuntime': {'runtimeArn': 'arn:aws:bedrock-agentcore:us-east-1:123456789012:runtime/travel_agent-a1B2c3D4e5'}}}, experiment_type='DATASET', experiment_config={'dataset': {'executionRoleArn': 'arn:aws:iam::123456789012:role/ExperimentExecutionRole', 'resultsLogGroup': '/experiments/travel-agent/results'}}, tags={'team': 'travel'})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.create_experiment_input.CreateExperimentInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.create_experiment_output.CreateExperimentOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.create_experiment

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.create_experiment.async_create_experiment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_cloudwatchomni.types.create_experiment_input.CreateExperimentInput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.create_experiment_input

            return capo_cloudwatchomni.types.create_experiment_input._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_cloudwatchomni.types.create_experiment_output.CreateExperimentOutput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.create_experiment_output

            return capo_cloudwatchomni.types.create_experiment_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreateExperiment",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_cloudwatchomni.types.create_experiment_input.CreateExperimentInput = {
            "target": target,
            "experiment_type": experiment_type,
            "experiment_config": experiment_config,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_experiment(
        self,
        *,
        experiment_id: "capo_cloudwatchomni.types.experiment_id.ExperimentId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
    ) -> "capo_cloudwatchomni.types.get_experiment_output.GetExperimentOutput":
        """Retrieves the details of an experiment by ID. The response includes the experiment's target, type, configuration, run count, latest run, and baseline run. To read the experiment's tags, call ListTagsForResource with its ARN. Use ListExperiments to enumerate experiments.

        Args:
            experiment_id (str): The ID of the experiment.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get an experiment
            The following example retrieves an experiment that has three runs. The latest run was reported from a CI build and passed its rule. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.get_experiment(experiment_id='exp-01JC8Z5V7Q3M9K2T4R6W8Y0ABC')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.get_experiment_input.GetExperimentInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.get_experiment_output.GetExperimentOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_experiment

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_experiment.async_get_experiment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_cloudwatchomni.types.get_experiment_output.GetExperimentOutput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.get_experiment_output

            return capo_cloudwatchomni.types.get_experiment_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetExperiment", redact_output=_redact_output),
        )
        input_: capo_cloudwatchomni.types.get_experiment_input.GetExperimentInput = {
            "experiment_id": experiment_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_experiment(
        self,
        *,
        experiment_id: "capo_cloudwatchomni.types.experiment_id.ExperimentId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        name: Optional[
            "capo_cloudwatchomni.types.experiment_name.ExperimentName"
        ] = None,
        description: Optional[
            "capo_cloudwatchomni.types.description.Description"
        ] = None,
        experiment_config: Optional[
            "capo_cloudwatchomni.types.experiment_config.ExperimentConfig"
        ] = None,
        baseline_run_id: Optional[
            "capo_cloudwatchomni.types.experiment_run_id_or_empty.ExperimentRunIdOrEmpty"
        ] = None,
    ) -> "capo_cloudwatchomni.types.update_experiment_output.UpdateExperimentOutput":
        """Updates an experiment. Only the provided fields are changed; omitted fields are left unchanged. A request must set at least one of name, description, experimentConfig, or baselineRunId, and the target and type cannot be changed. Fails with a ConflictException if experimentConfig is changed while a run is RUNNING or STOPPING. Changes to the name, description, or baseline run are always allowed.

        Args:
            experiment_id (str): The ID of the experiment to update.
            name (str, optional): A new name for the experiment. Omit to leave unchanged.
            description (str, optional): A new description of the experiment. Omit to leave unchanged; an empty string clears it.
            experiment_config (capo_cloudwatchomni.types.experiment_config.ExperimentConfig, optional): A new configuration for the experiment. Omit to leave unchanged. Replaces the configuration in full, and its member must match the experiment's type: a DATASET experiment takes only experimentConfig.dataset. The configuration is validated as in CreateExperiment: a new execution role requires iam:PassRole, the role must be assumable, and the results log group must exist and use the Standard log class. Applies to runs started after the update.
            baseline_run_id (str, optional): The ID of the run to make the experiment's baseline. Omit to leave unchanged; an empty string clears it. The run must be a COMPLETED target run of this experiment. A live control's run is rejected whether or not it has ended, but a run used as another run's historical control is a target run and is accepted. Otherwise fails with a ValidationException. Deleting the baseline run clears the baseline.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Set an experiment's baseline run and description
            The following example makes a completed run the experiment's baseline and changes its description; omitted fields, including the configuration, are left unchanged. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.update_experiment(experiment_id='exp-01JC8Z5V7Q3M9K2T4R6W8Y0ABC', description='Checks booking accuracy before each release. Baseline is the November release.', baseline_run_id='ci-build-4790')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.update_experiment_input.UpdateExperimentInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.update_experiment_output.UpdateExperimentOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.update_experiment

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.update_experiment.async_update_experiment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_cloudwatchomni.types.update_experiment_input.UpdateExperimentInput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.update_experiment_input

            return capo_cloudwatchomni.types.update_experiment_input._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_cloudwatchomni.types.update_experiment_output.UpdateExperimentOutput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.update_experiment_output

            return capo_cloudwatchomni.types.update_experiment_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "UpdateExperiment",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_cloudwatchomni.types.update_experiment_input.UpdateExperimentInput = {
            "experiment_id": experiment_id
        }
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description
        if experiment_config is not None:
            input_["experiment_config"] = experiment_config
        if baseline_run_id is not None:
            input_["baseline_run_id"] = baseline_run_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_experiment(
        self,
        *,
        experiment_id: "capo_cloudwatchomni.types.experiment_id.ExperimentId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
    ) -> "capo_cloudwatchomni.types.delete_experiment_output.DeleteExperimentOutput":
        """Deletes an experiment and its runs. The runs' stored results and cases are also deleted; records in the caller's log group are kept. Fails with a ConflictException while a run is RUNNING or STOPPING; stop the runs first. Deleting an experiment that does not exist or was already deleted succeeds. A large experiment can take more than one call: while the delete is still in progress, the call fails with a ConflictException (DELETE_IN_PROGRESS), and repeating the call continues it.

        Args:
            experiment_id (str): The ID of the experiment to delete.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete an experiment
            The following example deletes an experiment that has no RUNNING or STOPPING runs. The response is empty. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.delete_experiment(experiment_id='exp-01JC8Z5V7Q3M9K2T4R6W8Y0ABC')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.delete_experiment_input.DeleteExperimentInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.delete_experiment_output.DeleteExperimentOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.delete_experiment

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.delete_experiment.async_delete_experiment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteExperiment")
        )
        input_: capo_cloudwatchomni.types.delete_experiment_input.DeleteExperimentInput = {
            "experiment_id": experiment_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_experiments(
        self,
        *,
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_cloudwatchomni.types.next_token.NextToken"] = None,
        experiment_type: Optional[
            "capo_cloudwatchomni.types.experiment_type.ExperimentType"
        ] = None,
        target_service_name: Optional[str] = None,
        created_after: Optional[datetime.datetime] = None,
        created_before: Optional[datetime.datetime] = None,
    ) -> "capo_cloudwatchomni.types.list_experiments_output.ListExperimentsOutput":
        """Lists the experiments in the caller's account. Returns a summary for each experiment, newest first. Results can be filtered by experiment type, target service name, and creation time. An experiment is returned only when it matches every specified filter. Use GetExperiment to retrieve a single experiment's full detail. To find experiments by tag, use the Resource Groups Tagging API.

        Args:
            max_results (int, optional): The maximum number of experiments to return in one page, from 1 to 100. Defaults to 50.
            next_token (str, optional): A token to retrieve the next page of results.
            experiment_type (capo_cloudwatchomni.types.experiment_type.ExperimentType, optional): Filter by experiment type.
            target_service_name (str, optional): Filter by target service name.
            created_after (datetime.datetime, optional): Returns only experiments created after this time.
            created_before (datetime.datetime, optional): Returns only experiments created before this time.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List DATASET experiments
            The following example lists the DATASET experiments. One experiment matches, and there are no more pages. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.list_experiments(max_results=10, experiment_type='DATASET')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.list_experiments_input.ListExperimentsInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.list_experiments_output.ListExperimentsOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.list_experiments

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.list_experiments.async_list_experiments(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_cloudwatchomni.types.list_experiments_output.ListExperimentsOutput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.list_experiments_output

            return capo_cloudwatchomni.types.list_experiments_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListExperiments", redact_output=_redact_output),
        )
        input_: capo_cloudwatchomni.types.list_experiments_input.ListExperimentsInput = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if experiment_type is not None:
            input_["experiment_type"] = experiment_type
        if target_service_name is not None:
            input_["target_service_name"] = target_service_name
        if created_after is not None:
            input_["created_after"] = created_after
        if created_before is not None:
            input_["created_before"] = created_before

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_experiments(
        self,
        *,
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_cloudwatchomni.types.next_token.NextToken"] = None,
        experiment_type: Optional[
            "capo_cloudwatchomni.types.experiment_type.ExperimentType"
        ] = None,
        target_service_name: Optional[str] = None,
        created_after: Optional[datetime.datetime] = None,
        created_before: Optional[datetime.datetime] = None,
    ) -> (
        "AsyncIterator[capo_cloudwatchomni.types.experiment_summary.ExperimentSummary]"
    ):
        _token = next_token
        while True:
            _response = await self.list_experiments(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
                experiment_type=experiment_type,
                target_service_name=target_service_name,
                created_after=created_after,
                created_before=created_before,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def complete_experiment_run(
        self,
        *,
        experiment_id: "capo_cloudwatchomni.types.experiment_id.ExperimentId",
        run_id: "capo_cloudwatchomni.types.experiment_run_id.ExperimentRunId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
    ) -> "capo_cloudwatchomni.types.complete_experiment_run_output.CompleteExperimentRunOutput":
        """Completes a run that is reported from the caller's code. Call this after reporting the run's cases with PutExperimentRunResults. The run's status becomes COMPLETED, and the service computes its summary and, when it has a rule, its verdict. Cases that were never reported count as not run. The run record is written to the run's log stream in the experiment's results log group. After the run ends, PutExperimentRunResults calls for it fail with a ConflictException (RUN_TERMINAL).

        Args:
            experiment_id (str): The ID of the experiment the run belongs to.
            run_id (str): The ID of the run to complete.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Complete a reported run
            The following example completes a run reported from the caller's code whose 50 cases were all reported. The run has a rule, so it gets a verdict. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.complete_experiment_run(experiment_id='exp-01JD8K3M5N7P9Q2R4S6T8V0W1X', run_id='ci-build-4821')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.complete_experiment_run_input.CompleteExperimentRunInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.complete_experiment_run_output.CompleteExperimentRunOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.complete_experiment_run

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.complete_experiment_run.async_complete_experiment_run(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_cloudwatchomni.types.complete_experiment_run_output.CompleteExperimentRunOutput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.complete_experiment_run_output

            return capo_cloudwatchomni.types.complete_experiment_run_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CompleteExperimentRun", redact_output=_redact_output),
        )
        input_: capo_cloudwatchomni.types.complete_experiment_run_input.CompleteExperimentRunInput = {
            "experiment_id": experiment_id,
            "run_id": run_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_experiment_run(
        self,
        *,
        experiment_id: "capo_cloudwatchomni.types.experiment_id.ExperimentId",
        run_id: "capo_cloudwatchomni.types.experiment_run_id.ExperimentRunId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
    ) -> "capo_cloudwatchomni.types.delete_experiment_run_output.DeleteExperimentRunOutput":
        """Deletes a run that has ended. Also deletes the run's stored results and cases, and the live control run of a target run. Records in the experiment's results log group, in the log stream {experimentId}/{runId}, are kept, so a deleted run's ID cannot be reused: PutExperimentRunResults fails with a ConflictException (RUN_ID_DELETED). Deleting a run that does not exist or was already deleted succeeds, but the experiment must exist. Fails with a ConflictException (RUN_ACTIVE) while the run is RUNNING or STOPPING; stop or complete it first. Also fails with RUN_REFERENCED for a live control run while its target run exists, and for the control of a RUNNING or STOPPING run. A run with many cases can need more than one call: DELETE_IN_PROGRESS means the delete is still in progress, and repeating the call continues it.

        Args:
            experiment_id (str): The ID of the experiment the run belongs to. The experiment must exist.
            run_id (str): The ID of the run to delete.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete a run
            The following example deletes a reported run that has ended. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.delete_experiment_run(experiment_id='exp-01JD8K3M5N7P9Q2R4S6T8V0W1X', run_id='ci-build-4821')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.delete_experiment_run_input.DeleteExperimentRunInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.delete_experiment_run_output.DeleteExperimentRunOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.delete_experiment_run

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.delete_experiment_run.async_delete_experiment_run(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteExperimentRun")
        )
        input_: capo_cloudwatchomni.types.delete_experiment_run_input.DeleteExperimentRunInput = {
            "experiment_id": experiment_id,
            "run_id": run_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_experiment_run(
        self,
        *,
        experiment_id: "capo_cloudwatchomni.types.experiment_id.ExperimentId",
        run_id: "capo_cloudwatchomni.types.experiment_run_id.ExperimentRunId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
    ) -> "capo_cloudwatchomni.types.get_experiment_run_output.GetExperimentRunOutput":
        """Retrieves the details of a run. The response includes the run's status, progress, case summary, evaluator metrics and, when it has a rule, its verdict and the checks behind it. For a hosted run, it also includes the batch evaluation's progress.

        Args:
            experiment_id (str): The ID of the experiment the run belongs to.
            run_id (str): The ID of the run to retrieve.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get a completed hosted run
            The following example returns a hosted run that has completed and passed its rule. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.get_experiment_run(experiment_id='exp-01JD8K3M5N7P9Q2R4S6T8V0W1X', run_id='run-01JD8M2A4C6E8G0J2K4M6P8R0T')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.get_experiment_run_input.GetExperimentRunInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.get_experiment_run_output.GetExperimentRunOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_experiment_run

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_experiment_run.async_get_experiment_run(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_cloudwatchomni.types.get_experiment_run_output.GetExperimentRunOutput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.get_experiment_run_output

            return (
                capo_cloudwatchomni.types.get_experiment_run_output._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetExperimentRun", redact_output=_redact_output),
        )
        input_: capo_cloudwatchomni.types.get_experiment_run_input.GetExperimentRunInput = {
            "experiment_id": experiment_id,
            "run_id": run_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_experiment_runs(
        self,
        *,
        experiment_id: "capo_cloudwatchomni.types.experiment_id.ExperimentId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_cloudwatchomni.types.next_token.NextToken"] = None,
    ) -> (
        "capo_cloudwatchomni.types.list_experiment_runs_output.ListExperimentRunsOutput"
    ):
        """Lists the runs of an experiment. Returns a summary for each run, newest first. Use GetExperimentRun to retrieve a single run's full details.

        Args:
            experiment_id (str): The ID of the experiment to list runs for.
            max_results (int, optional): The maximum number of runs to return in one page, from 1 to 100. Defaults to 50.
            next_token (str, optional): A token to retrieve the next page of results.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List an experiment's runs
            The following example lists the runs of an experiment: a run reported from the caller's code and a hosted run, newest first. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.list_experiment_runs(experiment_id='exp-01JD8K3M5N7P9Q2R4S6T8V0W1X', max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.list_experiment_runs_input.ListExperimentRunsInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.list_experiment_runs_output.ListExperimentRunsOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.list_experiment_runs

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.list_experiment_runs.async_list_experiment_runs(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_cloudwatchomni.types.list_experiment_runs_output.ListExperimentRunsOutput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.list_experiment_runs_output

            return (
                capo_cloudwatchomni.types.list_experiment_runs_output._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListExperimentRuns", redact_output=_redact_output),
        )
        input_: capo_cloudwatchomni.types.list_experiment_runs_input.ListExperimentRunsInput = {
            "experiment_id": experiment_id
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

    async def iter_list_experiment_runs(
        self,
        *,
        experiment_id: "capo_cloudwatchomni.types.experiment_id.ExperimentId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_cloudwatchomni.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_cloudwatchomni.types.experiment_run_summary.ExperimentRunSummary]":
        _token = next_token
        while True:
            _response = await self.list_experiment_runs(
                config_overrides=config_overrides,
                experiment_id=experiment_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def put_experiment_run_results(
        self,
        *,
        experiment_id: "capo_cloudwatchomni.types.experiment_id.ExperimentId",
        run_id: "capo_cloudwatchomni.types.experiment_run_id.ExperimentRunId",
        results: "capo_cloudwatchomni.types.experiment_case_result_list.ExperimentCaseResultList",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        client_token: Optional[
            "capo_cloudwatchomni.types.client_token.ClientToken"
        ] = None,
        run: Optional[
            "capo_cloudwatchomni.types.reported_run_info.ReportedRunInfo"
        ] = None,
    ) -> "capo_cloudwatchomni.types.put_experiment_run_results_output.PutExperimentRunResultsOutput":
        """Reports a batch of scored cases for a run. Applies to runs reported from the caller's code (REPORTED runs). Each call reports up to 25 cases. The first call with a new runId creates the run and must include the run block. Repeat the call to report more cases, then call CompleteExperimentRun to end the run. Fails with a ConflictException (RUN_TERMINAL) for a run that has ended, and (RUN_ID_DELETED) for the runId of a deleted run. The batch is atomic: an invalid item fails the whole request with a ValidationException that names the item and field (for example, results[3].caseId), and nothing is written. A request is at most 1 MB, and each results item at most 256 KB as canonical JSON. A larger item fails with a ValidationException, and a larger request is rejected before it reaches the API.

        Args:
            experiment_id (str): The ID of the experiment the run belongs to.
            run_id (str): The ID of the run, chosen by the caller. A runId that is new to the experiment creates a run. A call that fails validation does not create the run.
            client_token (str, optional): Idempotency token for safe retries. Repeated requests with the same token and identical input return the recorded response. A call that fails validation frees the token, so the corrected batch can be resent with the same token.
            run (capo_cloudwatchomni.types.reported_run_info.ReportedRunInfo, optional): The details of the run. Required on the call that creates the run; optional afterwards, and must match the run when present.
            results (list[capo_cloudwatchomni.types.experiment_case_result.ExperimentCaseResult]): The cases to report: up to 25 distinct cases, written atomically so that all are accepted or none are. Each item is at most 256 KB as canonical JSON.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: A service quota was exceeded.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create a reported run and report its first cases
            The following example creates a run reported from the caller's code and reports two cases: one the agent answered, and one where the agent could not be invoked. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.put_experiment_run_results(experiment_id='exp-01JD8K3M5N7P9Q2R4S6T8V0W1X', run_id='ci-build-4821', client_token='ci-build-4821-batch-1', run={'producer': {'kind': 'CUSTOM', 'name': 'release-eval-harness', 'version': '1.4.0', 'externalId': '4821'}, 'evaluators': [{'evaluatorId': 'Builtin.Helpfulness', 'ratingScale': 'NUMERIC'}], 'rule': {'source': 'FILE', 'name': 'release-gate', 'caseCriteria': [{'evaluator': {'evaluatorId': 'Builtin.Helpfulness', 'threshold': {'minScore': 0.7}}}], 'gates': [{'metric': {'passRate': {}}, 'bound': {'min': 0.9}}]}, 'target': {'agentCoreRuntime': {'endpointArn': 'arn:aws:bedrock-agentcore:us-east-1:123456789012:runtime/support_agent-a1B2c3D4e5/runtime-endpoint/production', 'version': '7'}}, 'dataset': {'source': 'FILE', 'name': 'support-faq.jsonl', 'caseCount': 50}, 'metadata': {'gitCommit': '4f9c2e1'}, 'startedAt': '2026-11-10T15:01:58Z'}, results=[{'caseId': 'faq-001', 'sessionId': 'ci-build-4821-faq-001', 'executionStatus': 'COMPLETED', 'turns': [{'traceId': '6f1c2a9e4b7d3f08a5c1e9b2d4f6a8c0', 'input': 'How do I reset my password?', 'output': 'Choose Forgot password on the sign-in page and follow the link that we email you.'}], 'evaluators': [{'evaluatorId': 'Builtin.Helpfulness', 'score': 0.86}]}, {'caseId': 'faq-002', 'executionStatus': 'TARGET_ERROR', 'statusReason': 'TARGET_INVOKE_ERROR', 'turns': [{'input': 'Can I change the email on my account?'}]}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.put_experiment_run_results_input.PutExperimentRunResultsInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.put_experiment_run_results_output.PutExperimentRunResultsOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.put_experiment_run_results

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.put_experiment_run_results.async_put_experiment_run_results(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_cloudwatchomni.types.put_experiment_run_results_input.PutExperimentRunResultsInput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.put_experiment_run_results_input

            return capo_cloudwatchomni.types.put_experiment_run_results_input._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("PutExperimentRunResults", redact_input=_redact_input),
        )
        input_: capo_cloudwatchomni.types.put_experiment_run_results_input.PutExperimentRunResultsInput = {
            "experiment_id": experiment_id,
            "run_id": run_id,
            "results": results,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if run is not None:
            input_["run"] = run

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_experiment_run(
        self,
        *,
        experiment_id: "capo_cloudwatchomni.types.experiment_id.ExperimentId",
        evaluators: "capo_cloudwatchomni.types.experiment_evaluator_list.ExperimentEvaluatorList",
        target: "capo_cloudwatchomni.types.target_config.TargetConfig",
        dataset: "capo_cloudwatchomni.types.experiment_run_dataset.ExperimentRunDataset",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        client_token: Optional[
            "capo_cloudwatchomni.types.client_token.ClientToken"
        ] = None,
        rule: Optional[
            "capo_cloudwatchomni.types.experiment_rule.ExperimentRule"
        ] = None,
        control: Optional[
            "capo_cloudwatchomni.types.control_source.ControlSource"
        ] = None,
        metadata: Optional[
            "capo_cloudwatchomni.types.run_metadata_map.RunMetadataMap"
        ] = None,
        description: Optional[
            "capo_cloudwatchomni.types.description.Description"
        ] = None,
    ) -> (
        "capo_cloudwatchomni.types.start_experiment_run_output.StartExperimentRunOutput"
    ):
        """Starts a hosted run of an experiment. The service runs the dataset's cases against the given version of the experiment's target with an Amazon Bedrock AgentCore batch evaluation and scores them with the given evaluators. The run starts as RUNNING and ends as COMPLETED, or as DID_NOT_FINISH when it is stopped or fails. Use GetExperimentRun to check the run's progress. When the run has a rule, it gets a verdict when it ends. A target control starts a second, live control run alongside this one.

        Args:
            experiment_id (str): The ID of the experiment to start the run in.
            client_token (str, optional): Idempotency token for safe retries. Repeated requests with the same token return the original run instead of starting another.
            rule (capo_cloudwatchomni.types.experiment_rule.ExperimentRule, optional): An optional rule. When present, the run gets a verdict when it ends.
            evaluators (list[capo_cloudwatchomni.types.experiment_evaluator.ExperimentEvaluator]): The evaluators to score the run with, from 1 to 10 for a hosted run. The run's rule can reference only these evaluators.
            target (capo_cloudwatchomni.types.target_config.TargetConfig): The version of the experiment's target to run. Hosted runs support only agentCoreRuntime.
            dataset (capo_cloudwatchomni.types.experiment_run_dataset.ExperimentRunDataset): The dataset to run, with source AGENTCORE, an id and a published version. Fails with FIELD_REQUIRED without a version, and the version cannot be DRAFT. Omit caseCount and contentHash.
            control (capo_cloudwatchomni.types.control_source.ControlSource, optional): An optional control to compare the run with. A target control starts a second run on the same dataset alongside this one, which uses a second AgentCore batch evaluation and counts toward the experiment's run quota. Required by rules that use vsControl or paired metrics (RULE_CONTROL_REQUIRED).
            metadata (dict[str, str], optional): Additional details about what the run tested, beyond the target and dataset versions.
            description (str, optional): An optional description of the run, up to 1024 characters with no control characters. Cannot be changed after the run starts.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: A service quota was exceeded.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Start a hosted run
            The following example starts a hosted run of an experiment against version 3 of an AgentCore dataset, scored with one evaluator and gated on a 90% pass rate. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.start_experiment_run(experiment_id='exp-01JD8K3M5N7P9Q2R4S6T8V0W1X', client_token='release-2026-11-10-hosted', evaluators=[{'evaluatorId': 'Builtin.Helpfulness', 'ratingScale': 'NUMERIC'}], rule={'source': 'INLINE', 'name': 'release-gate', 'caseCriteria': [{'evaluator': {'evaluatorId': 'Builtin.Helpfulness', 'threshold': {'minScore': 0.7}}}], 'gates': [{'metric': {'passRate': {}}, 'bound': {'min': 0.9}}]}, target={'agentCoreRuntime': {'endpointArn': 'arn:aws:bedrock-agentcore:us-east-1:123456789012:runtime/support_agent-a1B2c3D4e5/runtime-endpoint/production'}}, dataset={'source': 'AGENTCORE', 'id': 'support-faq-dataset', 'version': '3'}, metadata={'modelId': 'anthropic.claude-sonnet', 'promptVersion': 'v3'}, description='Release candidate with the v3 support prompt')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.start_experiment_run_input.StartExperimentRunInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.start_experiment_run_output.StartExperimentRunOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.start_experiment_run

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.start_experiment_run.async_start_experiment_run(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_cloudwatchomni.types.start_experiment_run_input.StartExperimentRunInput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.start_experiment_run_input

            return (
                capo_cloudwatchomni.types.start_experiment_run_input._redact_sensitive(
                    input_
                )
            )

        def _redact_output(
            output: "capo_cloudwatchomni.types.start_experiment_run_output.StartExperimentRunOutput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.start_experiment_run_output

            return (
                capo_cloudwatchomni.types.start_experiment_run_output._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "StartExperimentRun",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_cloudwatchomni.types.start_experiment_run_input.StartExperimentRunInput = {
            "experiment_id": experiment_id,
            "evaluators": evaluators,
            "target": target,
            "dataset": dataset,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if rule is not None:
            input_["rule"] = rule
        if control is not None:
            input_["control"] = control
        if metadata is not None:
            input_["metadata"] = metadata
        if description is not None:
            input_["description"] = description

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def stop_experiment_run(
        self,
        *,
        experiment_id: "capo_cloudwatchomni.types.experiment_id.ExperimentId",
        run_id: "capo_cloudwatchomni.types.experiment_run_id.ExperimentRunId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        detail: Optional["capo_cloudwatchomni.types.detail_text.DetailText"] = None,
    ) -> "capo_cloudwatchomni.types.stop_experiment_run_output.StopExperimentRunOutput":
        """Stops a run. Applies to runs reported from the caller's code and to hosted runs. The run ends as DID_NOT_FINISH with statusReason STOPPED; a hosted run is STOPPING until its batch evaluation has stopped. Stopping a run that is STOPPING or has ended returns its current state. Fails with a ConflictException (RUN_TERMINAL) while a CompleteExperimentRun call is finishing the run; retry CompleteExperimentRun instead.

        Args:
            experiment_id (str): The ID of the experiment the run belongs to.
            run_id (str): The ID of the run to stop.
            detail (str, optional): An optional reason for stopping the run, stored as the run's statusDetail. For example, "agent unreachable after 5 consecutive errors".

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Stop a reported run
            The following example stops a run reported from the caller's code after the agent under test became unreachable. The run ends as DID_NOT_FINISH, and cases that were never reported count as not run. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.stop_experiment_run(experiment_id='exp-01JD8K3M5N7P9Q2R4S6T8V0W1X', run_id='ci-build-4821', detail='agent unreachable after 5 consecutive errors')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.stop_experiment_run_input.StopExperimentRunInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.stop_experiment_run_output.StopExperimentRunOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.stop_experiment_run

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.stop_experiment_run.async_stop_experiment_run(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_cloudwatchomni.types.stop_experiment_run_input.StopExperimentRunInput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.stop_experiment_run_input

            return (
                capo_cloudwatchomni.types.stop_experiment_run_input._redact_sensitive(
                    input_
                )
            )

        def _redact_output(
            output: "capo_cloudwatchomni.types.stop_experiment_run_output.StopExperimentRunOutput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.stop_experiment_run_output

            return (
                capo_cloudwatchomni.types.stop_experiment_run_output._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "StopExperimentRun",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_cloudwatchomni.types.stop_experiment_run_input.StopExperimentRunInput = {
            "experiment_id": experiment_id,
            "run_id": run_id,
        }
        if detail is not None:
            input_["detail"] = detail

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
