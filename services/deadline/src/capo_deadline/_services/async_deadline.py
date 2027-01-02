"""Generated from Smithy shape ``com.amazonaws.deadline#Deadline``."""

import random
import time
import uuid
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

import jmespath
from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_deadline._auth._signers
import capo_deadline._auth._sigv4
from capo_deadline._async import anysleep
from capo_deadline._auth._identity import Credentials
from capo_deadline._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_deadline._auth._zapros_handler import AuthMiddleware
from capo_deadline._pagination import resolve_path as _resolve_path
from capo_deadline._resources.deadline.farm_resource import AsyncFarmResource
from capo_deadline._resources.deadline.license_endpoint_resource import (
    AsyncLicenseEndpointResource,
)
from capo_deadline._resources.deadline.monitor_resource import AsyncMonitorResource
from capo_deadline._services._aws_config import aaws_config
from capo_deadline._services._pipeline import (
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
from capo_deadline._waiters import path_matches
from capo_deadline.errors import ServiceError, WaiterFailedError, WaiterTimeoutError

if TYPE_CHECKING:
    import capo_deadline.types.aggregation_id
    import capo_deadline.types.allowed_storage_profile_ids
    import capo_deadline.types.amount_requirement_name
    import capo_deadline.types.associate_member_to_farm_request
    import capo_deadline.types.associate_member_to_farm_response
    import capo_deadline.types.associate_member_to_fleet_request
    import capo_deadline.types.associate_member_to_fleet_response
    import capo_deadline.types.associate_member_to_job_request
    import capo_deadline.types.associate_member_to_job_response
    import capo_deadline.types.associate_member_to_queue_request
    import capo_deadline.types.associate_member_to_queue_response
    import capo_deadline.types.assume_fleet_role_for_read_request
    import capo_deadline.types.assume_fleet_role_for_read_response
    import capo_deadline.types.assume_fleet_role_for_worker_request
    import capo_deadline.types.assume_fleet_role_for_worker_response
    import capo_deadline.types.assume_queue_role_for_read_request
    import capo_deadline.types.assume_queue_role_for_read_response
    import capo_deadline.types.assume_queue_role_for_user_request
    import capo_deadline.types.assume_queue_role_for_user_response
    import capo_deadline.types.assume_queue_role_for_worker_request
    import capo_deadline.types.assume_queue_role_for_worker_response
    import capo_deadline.types.attachments
    import capo_deadline.types.batch_get_job_entity_request
    import capo_deadline.types.batch_get_job_entity_response
    import capo_deadline.types.batch_get_job_identifiers
    import capo_deadline.types.batch_get_job_request
    import capo_deadline.types.batch_get_job_response
    import capo_deadline.types.batch_get_session_action_identifiers
    import capo_deadline.types.batch_get_session_action_request
    import capo_deadline.types.batch_get_session_action_response
    import capo_deadline.types.batch_get_session_identifiers
    import capo_deadline.types.batch_get_session_request
    import capo_deadline.types.batch_get_session_response
    import capo_deadline.types.batch_get_step_identifiers
    import capo_deadline.types.batch_get_step_request
    import capo_deadline.types.batch_get_step_response
    import capo_deadline.types.batch_get_task_identifiers
    import capo_deadline.types.batch_get_task_request
    import capo_deadline.types.batch_get_task_response
    import capo_deadline.types.batch_get_worker_identifiers
    import capo_deadline.types.batch_get_worker_request
    import capo_deadline.types.batch_get_worker_response
    import capo_deadline.types.batch_update_job_items
    import capo_deadline.types.batch_update_job_request
    import capo_deadline.types.batch_update_job_response
    import capo_deadline.types.batch_update_task_items
    import capo_deadline.types.batch_update_task_request
    import capo_deadline.types.batch_update_task_response
    import capo_deadline.types.budget_actions_to_add
    import capo_deadline.types.budget_actions_to_remove
    import capo_deadline.types.budget_id
    import capo_deadline.types.budget_schedule
    import capo_deadline.types.budget_status
    import capo_deadline.types.budget_summary
    import capo_deadline.types.client_token
    import capo_deadline.types.consumed_usage_limit
    import capo_deadline.types.copy_job_template_request
    import capo_deadline.types.copy_job_template_response
    import capo_deadline.types.cost_scale_factor
    import capo_deadline.types.create_budget_request
    import capo_deadline.types.create_budget_response
    import capo_deadline.types.create_farm_request
    import capo_deadline.types.create_farm_response
    import capo_deadline.types.create_fleet_request
    import capo_deadline.types.create_fleet_response
    import capo_deadline.types.create_job_request
    import capo_deadline.types.create_job_response
    import capo_deadline.types.create_job_target_task_run_status
    import capo_deadline.types.create_license_endpoint_request
    import capo_deadline.types.create_license_endpoint_response
    import capo_deadline.types.create_limit_request
    import capo_deadline.types.create_limit_response
    import capo_deadline.types.create_monitor_request
    import capo_deadline.types.create_monitor_response
    import capo_deadline.types.create_queue_environment_request
    import capo_deadline.types.create_queue_environment_response
    import capo_deadline.types.create_queue_fleet_association_request
    import capo_deadline.types.create_queue_fleet_association_response
    import capo_deadline.types.create_queue_limit_association_request
    import capo_deadline.types.create_queue_limit_association_response
    import capo_deadline.types.create_queue_request
    import capo_deadline.types.create_queue_response
    import capo_deadline.types.create_storage_profile_request
    import capo_deadline.types.create_storage_profile_response
    import capo_deadline.types.create_worker_request
    import capo_deadline.types.create_worker_response
    import capo_deadline.types.deadline_principal_type
    import capo_deadline.types.default_queue_budget_action
    import capo_deadline.types.delete_budget_request
    import capo_deadline.types.delete_budget_response
    import capo_deadline.types.delete_farm_request
    import capo_deadline.types.delete_farm_response
    import capo_deadline.types.delete_fleet_request
    import capo_deadline.types.delete_fleet_response
    import capo_deadline.types.delete_license_endpoint_request
    import capo_deadline.types.delete_license_endpoint_response
    import capo_deadline.types.delete_limit_request
    import capo_deadline.types.delete_limit_response
    import capo_deadline.types.delete_metered_product_request
    import capo_deadline.types.delete_metered_product_response
    import capo_deadline.types.delete_monitor_request
    import capo_deadline.types.delete_monitor_response
    import capo_deadline.types.delete_queue_environment_request
    import capo_deadline.types.delete_queue_environment_response
    import capo_deadline.types.delete_queue_fleet_association_request
    import capo_deadline.types.delete_queue_fleet_association_response
    import capo_deadline.types.delete_queue_limit_association_request
    import capo_deadline.types.delete_queue_limit_association_response
    import capo_deadline.types.delete_queue_request
    import capo_deadline.types.delete_queue_response
    import capo_deadline.types.delete_storage_profile_request
    import capo_deadline.types.delete_storage_profile_response
    import capo_deadline.types.delete_volume_request
    import capo_deadline.types.delete_volume_response
    import capo_deadline.types.delete_worker_request
    import capo_deadline.types.delete_worker_response
    import capo_deadline.types.description
    import capo_deadline.types.disassociate_member_from_farm_request
    import capo_deadline.types.disassociate_member_from_farm_response
    import capo_deadline.types.disassociate_member_from_fleet_request
    import capo_deadline.types.disassociate_member_from_fleet_response
    import capo_deadline.types.disassociate_member_from_job_request
    import capo_deadline.types.disassociate_member_from_job_response
    import capo_deadline.types.disassociate_member_from_queue_request
    import capo_deadline.types.disassociate_member_from_queue_response
    import capo_deadline.types.environment_template
    import capo_deadline.types.environment_template_type
    import capo_deadline.types.farm_id
    import capo_deadline.types.farm_member
    import capo_deadline.types.farm_summary
    import capo_deadline.types.file_system_locations_list
    import capo_deadline.types.fleet_configuration
    import capo_deadline.types.fleet_id
    import capo_deadline.types.fleet_ids
    import capo_deadline.types.fleet_member
    import capo_deadline.types.fleet_status
    import capo_deadline.types.fleet_summary
    import capo_deadline.types.get_budget_request
    import capo_deadline.types.get_budget_response
    import capo_deadline.types.get_farm_request
    import capo_deadline.types.get_farm_response
    import capo_deadline.types.get_fleet_request
    import capo_deadline.types.get_fleet_response
    import capo_deadline.types.get_job_request
    import capo_deadline.types.get_job_response
    import capo_deadline.types.get_license_endpoint_request
    import capo_deadline.types.get_license_endpoint_response
    import capo_deadline.types.get_limit_request
    import capo_deadline.types.get_limit_response
    import capo_deadline.types.get_monitor_request
    import capo_deadline.types.get_monitor_response
    import capo_deadline.types.get_monitor_settings_request
    import capo_deadline.types.get_monitor_settings_response
    import capo_deadline.types.get_queue_environment_request
    import capo_deadline.types.get_queue_environment_response
    import capo_deadline.types.get_queue_fleet_association_request
    import capo_deadline.types.get_queue_fleet_association_response
    import capo_deadline.types.get_queue_limit_association_request
    import capo_deadline.types.get_queue_limit_association_response
    import capo_deadline.types.get_queue_request
    import capo_deadline.types.get_queue_response
    import capo_deadline.types.get_session_action_request
    import capo_deadline.types.get_session_action_response
    import capo_deadline.types.get_session_request
    import capo_deadline.types.get_session_response
    import capo_deadline.types.get_sessions_statistics_aggregation_request
    import capo_deadline.types.get_sessions_statistics_aggregation_response
    import capo_deadline.types.get_step_request
    import capo_deadline.types.get_step_response
    import capo_deadline.types.get_storage_profile_for_queue_request
    import capo_deadline.types.get_storage_profile_for_queue_response
    import capo_deadline.types.get_storage_profile_request
    import capo_deadline.types.get_storage_profile_response
    import capo_deadline.types.get_task_request
    import capo_deadline.types.get_task_response
    import capo_deadline.types.get_volume_request
    import capo_deadline.types.get_volume_response
    import capo_deadline.types.get_worker_request
    import capo_deadline.types.get_worker_response
    import capo_deadline.types.host_configuration
    import capo_deadline.types.host_properties_request
    import capo_deadline.types.iam_role_arn
    import capo_deadline.types.identity_center_instance_arn
    import capo_deadline.types.identity_center_principal_id
    import capo_deadline.types.identity_store_id
    import capo_deadline.types.integer
    import capo_deadline.types.job_attachment_settings
    import capo_deadline.types.job_description_override
    import capo_deadline.types.job_entity_identifiers
    import capo_deadline.types.job_id
    import capo_deadline.types.job_member
    import capo_deadline.types.job_name
    import capo_deadline.types.job_parameter_definition
    import capo_deadline.types.job_parameters
    import capo_deadline.types.job_priority
    import capo_deadline.types.job_run_as_user
    import capo_deadline.types.job_summary
    import capo_deadline.types.job_target_task_run_status
    import capo_deadline.types.job_template
    import capo_deadline.types.job_template_type
    import capo_deadline.types.kms_key_arn
    import capo_deadline.types.license_endpoint_id
    import capo_deadline.types.license_endpoint_summary
    import capo_deadline.types.limit_id
    import capo_deadline.types.limit_summary
    import capo_deadline.types.list_available_metered_products_request
    import capo_deadline.types.list_available_metered_products_response
    import capo_deadline.types.list_budgets_request
    import capo_deadline.types.list_budgets_response
    import capo_deadline.types.list_farm_members_request
    import capo_deadline.types.list_farm_members_response
    import capo_deadline.types.list_farms_request
    import capo_deadline.types.list_farms_response
    import capo_deadline.types.list_fleet_members_request
    import capo_deadline.types.list_fleet_members_response
    import capo_deadline.types.list_fleets_request
    import capo_deadline.types.list_fleets_response
    import capo_deadline.types.list_job_members_request
    import capo_deadline.types.list_job_members_response
    import capo_deadline.types.list_job_parameter_definitions_request
    import capo_deadline.types.list_job_parameter_definitions_response
    import capo_deadline.types.list_jobs_request
    import capo_deadline.types.list_jobs_response
    import capo_deadline.types.list_license_endpoints_request
    import capo_deadline.types.list_license_endpoints_response
    import capo_deadline.types.list_limits_request
    import capo_deadline.types.list_limits_response
    import capo_deadline.types.list_memberships_request
    import capo_deadline.types.list_memberships_response
    import capo_deadline.types.list_metered_products_request
    import capo_deadline.types.list_metered_products_response
    import capo_deadline.types.list_monitors_request
    import capo_deadline.types.list_monitors_response
    import capo_deadline.types.list_queue_environments_request
    import capo_deadline.types.list_queue_environments_response
    import capo_deadline.types.list_queue_fleet_associations_request
    import capo_deadline.types.list_queue_fleet_associations_response
    import capo_deadline.types.list_queue_limit_associations_request
    import capo_deadline.types.list_queue_limit_associations_response
    import capo_deadline.types.list_queue_members_request
    import capo_deadline.types.list_queue_members_response
    import capo_deadline.types.list_queues_request
    import capo_deadline.types.list_queues_response
    import capo_deadline.types.list_session_actions_request
    import capo_deadline.types.list_session_actions_response
    import capo_deadline.types.list_sessions_for_worker_request
    import capo_deadline.types.list_sessions_for_worker_response
    import capo_deadline.types.list_sessions_request
    import capo_deadline.types.list_sessions_response
    import capo_deadline.types.list_step_consumers_request
    import capo_deadline.types.list_step_consumers_response
    import capo_deadline.types.list_step_dependencies_request
    import capo_deadline.types.list_step_dependencies_response
    import capo_deadline.types.list_steps_request
    import capo_deadline.types.list_steps_response
    import capo_deadline.types.list_storage_profiles_for_queue_request
    import capo_deadline.types.list_storage_profiles_for_queue_response
    import capo_deadline.types.list_storage_profiles_request
    import capo_deadline.types.list_storage_profiles_response
    import capo_deadline.types.list_tags_for_resource_request
    import capo_deadline.types.list_tags_for_resource_response
    import capo_deadline.types.list_tasks_request
    import capo_deadline.types.list_tasks_response
    import capo_deadline.types.list_volumes_request
    import capo_deadline.types.list_volumes_response
    import capo_deadline.types.list_workers_request
    import capo_deadline.types.list_workers_response
    import capo_deadline.types.max_count
    import capo_deadline.types.max_failed_tasks_count
    import capo_deadline.types.max_results
    import capo_deadline.types.max_retries_per_task
    import capo_deadline.types.max_worker_count
    import capo_deadline.types.membership_level
    import capo_deadline.types.membership_resource_types
    import capo_deadline.types.membership_summary
    import capo_deadline.types.metered_product_id
    import capo_deadline.types.metered_product_summary
    import capo_deadline.types.min_zero_max_integer
    import capo_deadline.types.monitor_id
    import capo_deadline.types.monitor_summary
    import capo_deadline.types.next_token
    import capo_deadline.types.period
    import capo_deadline.types.priority
    import capo_deadline.types.put_metered_product_request
    import capo_deadline.types.put_metered_product_response
    import capo_deadline.types.queue_environment_id
    import capo_deadline.types.queue_environment_summary
    import capo_deadline.types.queue_fleet_association_summary
    import capo_deadline.types.queue_id
    import capo_deadline.types.queue_ids
    import capo_deadline.types.queue_limit_association_summary
    import capo_deadline.types.queue_member
    import capo_deadline.types.queue_status
    import capo_deadline.types.queue_summary
    import capo_deadline.types.region
    import capo_deadline.types.required_file_system_location_names
    import capo_deadline.types.resource_name
    import capo_deadline.types.s3_location
    import capo_deadline.types.scheduling_configuration
    import capo_deadline.types.search_grouped_filter_expressions
    import capo_deadline.types.search_jobs_request
    import capo_deadline.types.search_jobs_response
    import capo_deadline.types.search_sort_expressions
    import capo_deadline.types.search_steps_request
    import capo_deadline.types.search_steps_response
    import capo_deadline.types.search_tasks_request
    import capo_deadline.types.search_tasks_response
    import capo_deadline.types.search_workers_request
    import capo_deadline.types.search_workers_response
    import capo_deadline.types.security_group_id_list
    import capo_deadline.types.session_action_id
    import capo_deadline.types.session_action_summary
    import capo_deadline.types.session_id
    import capo_deadline.types.session_lifecycle_target_status
    import capo_deadline.types.session_summary
    import capo_deadline.types.sessions_statistics_resources
    import capo_deadline.types.settings_map
    import capo_deadline.types.start_sessions_statistics_aggregation_request
    import capo_deadline.types.start_sessions_statistics_aggregation_response
    import capo_deadline.types.statistics
    import capo_deadline.types.step_consumer
    import capo_deadline.types.step_dependency
    import capo_deadline.types.step_id
    import capo_deadline.types.step_summary
    import capo_deadline.types.step_target_task_run_status
    import capo_deadline.types.storage_profile_id
    import capo_deadline.types.storage_profile_operating_system_family
    import capo_deadline.types.storage_profile_summary
    import capo_deadline.types.string
    import capo_deadline.types.string_list
    import capo_deadline.types.subdomain
    import capo_deadline.types.subnet_id_list
    import capo_deadline.types.tag_resource_request
    import capo_deadline.types.tag_resource_response
    import capo_deadline.types.tags
    import capo_deadline.types.task_id
    import capo_deadline.types.task_summary
    import capo_deadline.types.task_target_run_status
    import capo_deadline.types.timestamp
    import capo_deadline.types.timezone
    import capo_deadline.types.untag_resource_request
    import capo_deadline.types.untag_resource_response
    import capo_deadline.types.update_budget_request
    import capo_deadline.types.update_budget_response
    import capo_deadline.types.update_farm_request
    import capo_deadline.types.update_farm_response
    import capo_deadline.types.update_fleet_request
    import capo_deadline.types.update_fleet_response
    import capo_deadline.types.update_job_lifecycle_status
    import capo_deadline.types.update_job_request
    import capo_deadline.types.update_job_response
    import capo_deadline.types.update_limit_request
    import capo_deadline.types.update_limit_response
    import capo_deadline.types.update_monitor_request
    import capo_deadline.types.update_monitor_response
    import capo_deadline.types.update_monitor_settings_request
    import capo_deadline.types.update_monitor_settings_response
    import capo_deadline.types.update_queue_environment_request
    import capo_deadline.types.update_queue_environment_response
    import capo_deadline.types.update_queue_fleet_association_request
    import capo_deadline.types.update_queue_fleet_association_response
    import capo_deadline.types.update_queue_fleet_association_status
    import capo_deadline.types.update_queue_limit_association_request
    import capo_deadline.types.update_queue_limit_association_response
    import capo_deadline.types.update_queue_limit_association_status
    import capo_deadline.types.update_queue_request
    import capo_deadline.types.update_queue_response
    import capo_deadline.types.update_session_request
    import capo_deadline.types.update_session_response
    import capo_deadline.types.update_step_request
    import capo_deadline.types.update_step_response
    import capo_deadline.types.update_storage_profile_request
    import capo_deadline.types.update_storage_profile_response
    import capo_deadline.types.update_task_request
    import capo_deadline.types.update_task_response
    import capo_deadline.types.update_worker_request
    import capo_deadline.types.update_worker_response
    import capo_deadline.types.update_worker_schedule_request
    import capo_deadline.types.update_worker_schedule_response
    import capo_deadline.types.updated_session_actions
    import capo_deadline.types.updated_worker_status
    import capo_deadline.types.usage_group_by
    import capo_deadline.types.usage_statistics
    import capo_deadline.types.usage_tracking_resource
    import capo_deadline.types.volume_id
    import capo_deadline.types.volume_summary
    import capo_deadline.types.vpc_id
    import capo_deadline.types.worker_capabilities
    import capo_deadline.types.worker_id
    import capo_deadline.types.worker_session_summary
    import capo_deadline.types.worker_summary


class AsyncdeadlineClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    region: str | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncdeadlineClient:
    """A client for the ``deadline`` service.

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
        self._config = AsyncdeadlineClientConfig(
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
        self.farm_resource = AsyncFarmResource(self)
        self.license_endpoint_resource = AsyncLicenseEndpointResource(self)
        self.monitor_resource = AsyncMonitorResource(self)

    def _operation_options(
        self,
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncdeadlineClientConfig = config_overrides or {}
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

    async def batch_get_job(
        self,
        *,
        identifiers: "capo_deadline.types.batch_get_job_identifiers.BatchGetJobIdentifiers",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.batch_get_job_response.BatchGetJobResponse":
        """Retrieves multiple jobs in a single request. This is a batch version of the <code>GetJob</code> API. The result of getting each job is reported individually in the response. Because the batch request can result in a combination of successful and unsuccessful actions, you should check for batch errors even when the call returns an HTTP status code of 200.

        Args:
            identifiers (list[capo_deadline.types.batch_get_job_identifier.BatchGetJobIdentifier]): The list of job identifiers to retrieve. You can specify up to 100 identifiers per request.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get multiple jobs in a single request

            >>> await client.batch_get_job(identifiers=[{'farmId': 'farm-1234567890abcdef1234567890abcdef', 'queueId': 'queue-1234567890abcdef1234567890abcdef', 'jobId': 'job-1234567890abcdef1234567890abcdef'}, {'farmId': 'farm-1234567890abcdef1234567890abcdef', 'queueId': 'queue-1234567890abcdef1234567890abcdef', 'jobId': 'job-234567890abcdef1234567890abcdef1'}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.batch_get_job_request.BatchGetJobRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.batch_get_job_response.BatchGetJobResponse"
        ]:
            import capo_deadline._operations.deadline.batch_get_job

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.batch_get_job.async_batch_get_job(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_deadline.types.batch_get_job_response.BatchGetJobResponse",
        ) -> dict[str, Any]:
            import capo_deadline.types.batch_get_job_response

            return capo_deadline.types.batch_get_job_response._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("BatchGetJob", redact_output=_redact_output),
        )
        input_: capo_deadline.types.batch_get_job_request.BatchGetJobRequest = {
            "identifiers": identifiers
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def batch_get_session(
        self,
        *,
        identifiers: "capo_deadline.types.batch_get_session_identifiers.BatchGetSessionIdentifiers",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.batch_get_session_response.BatchGetSessionResponse":
        """Retrieves multiple sessions in a single request. This is a batch version of the <code>GetSession</code> API. The result of getting each session is reported individually in the response. Because the batch request can result in a combination of successful and unsuccessful actions, you should check for batch errors even when the call returns an HTTP status code of 200.

        Args:
            identifiers (list[capo_deadline.types.batch_get_session_identifier.BatchGetSessionIdentifier]): The list of session identifiers to retrieve. You can specify up to 100 identifiers per request.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get multiple sessions in a single request

            >>> await client.batch_get_session(identifiers=[{'farmId': 'farm-1234567890abcdef1234567890abcdef', 'queueId': 'queue-1234567890abcdef1234567890abcdef', 'jobId': 'job-1234567890abcdef1234567890abcdef', 'sessionId': 'session-1234567890abcdef1234567890abcdef'}, {'farmId': 'farm-1234567890abcdef1234567890abcdef', 'queueId': 'queue-1234567890abcdef1234567890abcdef', 'jobId': 'job-1234567890abcdef1234567890abcdef', 'sessionId': 'session-234567890abcdef1234567890abcdef1'}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.batch_get_session_request.BatchGetSessionRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.batch_get_session_response.BatchGetSessionResponse"
        ]:
            import capo_deadline._operations.deadline.batch_get_session

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.batch_get_session.async_batch_get_session(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("BatchGetSession")
        )
        input_: capo_deadline.types.batch_get_session_request.BatchGetSessionRequest = {
            "identifiers": identifiers
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def batch_get_session_action(
        self,
        *,
        identifiers: "capo_deadline.types.batch_get_session_action_identifiers.BatchGetSessionActionIdentifiers",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.batch_get_session_action_response.BatchGetSessionActionResponse":
        """Retrieves multiple session actions in a single request. This is a batch version of the <code>GetSessionAction</code> API. The result of getting each session action is reported individually in the response. Because the batch request can result in a combination of successful and unsuccessful actions, you should check for batch errors even when the call returns an HTTP status code of 200.

        Args:
            identifiers (list[capo_deadline.types.batch_get_session_action_identifier.BatchGetSessionActionIdentifier]): The list of session action identifiers to retrieve. You can specify up to 100 identifiers per request.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get multiple session actions in a single request

            >>> await client.batch_get_session_action(identifiers=[{'farmId': 'farm-1234567890abcdef1234567890abcdef', 'queueId': 'queue-1234567890abcdef1234567890abcdef', 'jobId': 'job-1234567890abcdef1234567890abcdef', 'sessionActionId': 'sessionaction-1234567890abcdef1234567890abcdef-0'}, {'farmId': 'farm-1234567890abcdef1234567890abcdef', 'queueId': 'queue-1234567890abcdef1234567890abcdef', 'jobId': 'job-1234567890abcdef1234567890abcdef', 'sessionActionId': 'sessionaction-1234567890abcdef1234567890abcdef-1'}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.batch_get_session_action_request.BatchGetSessionActionRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.batch_get_session_action_response.BatchGetSessionActionResponse"
        ]:
            import capo_deadline._operations.deadline.batch_get_session_action

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.batch_get_session_action.async_batch_get_session_action(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_deadline.types.batch_get_session_action_response.BatchGetSessionActionResponse",
        ) -> dict[str, Any]:
            import capo_deadline.types.batch_get_session_action_response

            return (
                capo_deadline.types.batch_get_session_action_response._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("BatchGetSessionAction", redact_output=_redact_output),
        )
        input_: capo_deadline.types.batch_get_session_action_request.BatchGetSessionActionRequest = {
            "identifiers": identifiers
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def batch_get_step(
        self,
        *,
        identifiers: "capo_deadline.types.batch_get_step_identifiers.BatchGetStepIdentifiers",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.batch_get_step_response.BatchGetStepResponse":
        """Retrieves multiple steps in a single request. This is a batch version of the <code>GetStep</code> API. The result of getting each step is reported individually in the response. Because the batch request can result in a combination of successful and unsuccessful actions, you should check for batch errors even when the call returns an HTTP status code of 200.

        Args:
            identifiers (list[capo_deadline.types.batch_get_step_identifier.BatchGetStepIdentifier]): The list of step identifiers to retrieve. You can specify up to 100 identifiers per request.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get multiple steps in a single request

            >>> await client.batch_get_step(identifiers=[{'farmId': 'farm-1234567890abcdef1234567890abcdef', 'queueId': 'queue-1234567890abcdef1234567890abcdef', 'jobId': 'job-1234567890abcdef1234567890abcdef', 'stepId': 'step-1234567890abcdef1234567890abcdef'}, {'farmId': 'farm-1234567890abcdef1234567890abcdef', 'queueId': 'queue-1234567890abcdef1234567890abcdef', 'jobId': 'job-1234567890abcdef1234567890abcdef', 'stepId': 'step-234567890abcdef1234567890abcdef1'}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.batch_get_step_request.BatchGetStepRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.batch_get_step_response.BatchGetStepResponse"
        ]:
            import capo_deadline._operations.deadline.batch_get_step

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.batch_get_step.async_batch_get_step(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_deadline.types.batch_get_step_response.BatchGetStepResponse",
        ) -> dict[str, Any]:
            import capo_deadline.types.batch_get_step_response

            return capo_deadline.types.batch_get_step_response._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("BatchGetStep", redact_output=_redact_output),
        )
        input_: capo_deadline.types.batch_get_step_request.BatchGetStepRequest = {
            "identifiers": identifiers
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def batch_get_task(
        self,
        *,
        identifiers: "capo_deadline.types.batch_get_task_identifiers.BatchGetTaskIdentifiers",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.batch_get_task_response.BatchGetTaskResponse":
        """Retrieves multiple tasks in a single request. This is a batch version of the <code>GetTask</code> API. The result of getting each task is reported individually in the response. Because the batch request can result in a combination of successful and unsuccessful actions, you should check for batch errors even when the call returns an HTTP status code of 200.

        Args:
            identifiers (list[capo_deadline.types.batch_get_task_identifier.BatchGetTaskIdentifier]): The list of task identifiers to retrieve. You can specify up to 100 identifiers per request.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get multiple tasks in a single request

            >>> await client.batch_get_task(identifiers=[{'farmId': 'farm-1234567890abcdef1234567890abcdef', 'queueId': 'queue-1234567890abcdef1234567890abcdef', 'jobId': 'job-1234567890abcdef1234567890abcdef', 'stepId': 'step-1234567890abcdef1234567890abcdef', 'taskId': 'task-1234567890abcdef1234567890abcdef-0'}, {'farmId': 'farm-1234567890abcdef1234567890abcdef', 'queueId': 'queue-1234567890abcdef1234567890abcdef', 'jobId': 'job-1234567890abcdef1234567890abcdef', 'stepId': 'step-1234567890abcdef1234567890abcdef', 'taskId': 'task-1234567890abcdef1234567890abcdef-1'}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.batch_get_task_request.BatchGetTaskRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.batch_get_task_response.BatchGetTaskResponse"
        ]:
            import capo_deadline._operations.deadline.batch_get_task

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.batch_get_task.async_batch_get_task(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_deadline.types.batch_get_task_response.BatchGetTaskResponse",
        ) -> dict[str, Any]:
            import capo_deadline.types.batch_get_task_response

            return capo_deadline.types.batch_get_task_response._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("BatchGetTask", redact_output=_redact_output),
        )
        input_: capo_deadline.types.batch_get_task_request.BatchGetTaskRequest = {
            "identifiers": identifiers
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def batch_get_worker(
        self,
        *,
        identifiers: "capo_deadline.types.batch_get_worker_identifiers.BatchGetWorkerIdentifiers",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.batch_get_worker_response.BatchGetWorkerResponse":
        """Retrieves multiple workers in a single request. This is a batch version of the <code>GetWorker</code> API. The result of getting each worker is reported individually in the response. Because the batch request can result in a combination of successful and unsuccessful actions, you should check for batch errors even when the call returns an HTTP status code of 200.

        Args:
            identifiers (list[capo_deadline.types.batch_get_worker_identifier.BatchGetWorkerIdentifier]): The list of worker identifiers to retrieve. You can specify up to 100 identifiers per request.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get multiple workers in a single request

            >>> await client.batch_get_worker(identifiers=[{'farmId': 'farm-1234567890abcdef1234567890abcdef', 'fleetId': 'fleet-1234567890abcdef1234567890abcdef', 'workerId': 'worker-1234567890abcdef1234567890abcdef'}, {'farmId': 'farm-1234567890abcdef1234567890abcdef', 'fleetId': 'fleet-1234567890abcdef1234567890abcdef', 'workerId': 'worker-234567890abcdef1234567890abcdef1'}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.batch_get_worker_request.BatchGetWorkerRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.batch_get_worker_response.BatchGetWorkerResponse"
        ]:
            import capo_deadline._operations.deadline.batch_get_worker

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.batch_get_worker.async_batch_get_worker(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("BatchGetWorker")
        )
        input_: capo_deadline.types.batch_get_worker_request.BatchGetWorkerRequest = {
            "identifiers": identifiers
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def batch_update_job(
        self,
        *,
        jobs: "capo_deadline.types.batch_update_job_items.BatchUpdateJobItems",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        client_token: Optional["capo_deadline.types.client_token.ClientToken"] = None,
    ) -> "capo_deadline.types.batch_update_job_response.BatchUpdateJobResponse":
        """<p>Updates multiple jobs in a single request. This is a batch version of the <code>UpdateJob</code> API.</p> <p>The result of updating each job is reported individually in the response. Because the batch request can result in a combination of successful and unsuccessful actions, you should check for batch errors even when the call returns an HTTP status code of 200.</p> <p>When you change the status of a job to <code>ARCHIVED</code>, the job can't be scheduled or archived.</p> <important> <p>An archived job and its steps and tasks are deleted after 120 days. The job can't be recovered.</p> </important>

        Args:
            client_token (str, optional): The unique token which the server uses to recognize retries of the same request.
            jobs (list[capo_deadline.types.batch_update_job_item.BatchUpdateJobItem]): The list of jobs to update. You can specify up to 100 jobs per request.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Update multiple jobs in a single request

            >>> await client.batch_update_job(jobs=[{'farmId': 'farm-1234567890abcdef1234567890abcdef', 'queueId': 'queue-1234567890abcdef1234567890abcdef', 'jobId': 'job-1234567890abcdef1234567890abcdef', 'targetTaskRunStatus': 'FAILED'}, {'farmId': 'farm-1234567890abcdef1234567890abcdef', 'queueId': 'queue-1234567890abcdef1234567890abcdef', 'jobId': 'job-234567890abcdef1234567890abcdef1', 'targetTaskRunStatus': 'FAILED'}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.batch_update_job_request.BatchUpdateJobRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.batch_update_job_response.BatchUpdateJobResponse"
        ]:
            import capo_deadline._operations.deadline.batch_update_job

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.batch_update_job.async_batch_update_job(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_deadline.types.batch_update_job_request.BatchUpdateJobRequest",
        ) -> dict[str, Any]:
            import capo_deadline.types.batch_update_job_request

            return capo_deadline.types.batch_update_job_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("BatchUpdateJob", redact_input=_redact_input),
        )
        input_: capo_deadline.types.batch_update_job_request.BatchUpdateJobRequest = {
            "jobs": jobs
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

    async def batch_update_task(
        self,
        *,
        tasks: "capo_deadline.types.batch_update_task_items.BatchUpdateTaskItems",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        client_token: Optional["capo_deadline.types.client_token.ClientToken"] = None,
    ) -> "capo_deadline.types.batch_update_task_response.BatchUpdateTaskResponse":
        """Updates multiple tasks in a single request. This is a batch version of the <code>UpdateTask</code> API. The result of updating each task is reported individually in the response. Because the batch request can result in a combination of successful and unsuccessful actions, you should check for batch errors even when the call returns an HTTP status code of 200.

        Args:
            client_token (str, optional): The unique token which the server uses to recognize retries of the same request.
            tasks (list[capo_deadline.types.batch_update_task_item.BatchUpdateTaskItem]): The list of tasks to update. You can specify up to 100 tasks per request.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Update multiple tasks in a single request

            >>> await client.batch_update_task(tasks=[{'farmId': 'farm-1234567890abcdef1234567890abcdef', 'queueId': 'queue-1234567890abcdef1234567890abcdef', 'jobId': 'job-1234567890abcdef1234567890abcdef', 'stepId': 'step-1234567890abcdef1234567890abcdef', 'taskId': 'task-1234567890abcdef1234567890abcdef-0', 'targetRunStatus': 'FAILED'}, {'farmId': 'farm-1234567890abcdef1234567890abcdef', 'queueId': 'queue-1234567890abcdef1234567890abcdef', 'jobId': 'job-1234567890abcdef1234567890abcdef', 'stepId': 'step-1234567890abcdef1234567890abcdef', 'taskId': 'task-1234567890abcdef1234567890abcdef-1', 'targetRunStatus': 'FAILED'}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.batch_update_task_request.BatchUpdateTaskRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.batch_update_task_response.BatchUpdateTaskResponse"
        ]:
            import capo_deadline._operations.deadline.batch_update_task

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.batch_update_task.async_batch_update_task(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("BatchUpdateTask")
        )
        input_: capo_deadline.types.batch_update_task_request.BatchUpdateTaskRequest = {
            "tasks": tasks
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

    async def create_queue_fleet_association(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        fleet_id: "capo_deadline.types.fleet_id.FleetId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.create_queue_fleet_association_response.CreateQueueFleetAssociationResponse":
        """Creates an association between a queue and a fleet.

        Args:
            farm_id (str): The ID of the farm that the queue and fleet belong to.
            queue_id (str): The queue ID.
            fleet_id (str): The fleet ID.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.create_queue_fleet_association_request.CreateQueueFleetAssociationRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.create_queue_fleet_association_response.CreateQueueFleetAssociationResponse"
        ]:
            import capo_deadline._operations.deadline.create_queue_fleet_association

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.create_queue_fleet_association.async_create_queue_fleet_association(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateQueueFleetAssociation")
        )
        input_: capo_deadline.types.create_queue_fleet_association_request.CreateQueueFleetAssociationRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
            "fleet_id": fleet_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_queue_limit_association(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        limit_id: "capo_deadline.types.limit_id.LimitId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.create_queue_limit_association_response.CreateQueueLimitAssociationResponse":
        """Associates a limit with a particular queue. After the limit is associated, all workers for jobs that specify the limit associated with the queue are subject to the limit. You can't associate two limits with the same <code>amountRequirementName</code> to the same queue.

        Args:
            farm_id (str): The unique identifier of the farm that contains the queue and limit to associate.
            queue_id (str): The unique identifier of the queue to associate with the limit.
            limit_id (str): The unique identifier of the limit to associate with the queue.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.create_queue_limit_association_request.CreateQueueLimitAssociationRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.create_queue_limit_association_response.CreateQueueLimitAssociationResponse"
        ]:
            import capo_deadline._operations.deadline.create_queue_limit_association

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.create_queue_limit_association.async_create_queue_limit_association(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateQueueLimitAssociation")
        )
        input_: capo_deadline.types.create_queue_limit_association_request.CreateQueueLimitAssociationRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
            "limit_id": limit_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_queue_fleet_association(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        fleet_id: "capo_deadline.types.fleet_id.FleetId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.delete_queue_fleet_association_response.DeleteQueueFleetAssociationResponse":
        """Deletes a queue-fleet association.

        Args:
            farm_id (str): The farm ID of the farm that holds the queue-fleet association.
            queue_id (str): The queue ID of the queue-fleet association.
            fleet_id (str): The fleet ID of the queue-fleet association.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.conflict_exception.ConflictException: Your request has conflicting operations. This can occur if you're trying to perform more than one operation on the same resource at the same time.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.delete_queue_fleet_association_request.DeleteQueueFleetAssociationRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.delete_queue_fleet_association_response.DeleteQueueFleetAssociationResponse"
        ]:
            import capo_deadline._operations.deadline.delete_queue_fleet_association

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.delete_queue_fleet_association.async_delete_queue_fleet_association(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteQueueFleetAssociation")
        )
        input_: capo_deadline.types.delete_queue_fleet_association_request.DeleteQueueFleetAssociationRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
            "fleet_id": fleet_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_queue_limit_association(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        limit_id: "capo_deadline.types.limit_id.LimitId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.delete_queue_limit_association_response.DeleteQueueLimitAssociationResponse":
        """Removes the association between a queue and a limit. You must use the <code>UpdateQueueLimitAssociation</code> operation to set the status to <code>STOP_LIMIT_USAGE_AND_COMPLETE_TASKS</code> or <code>STOP_LIMIT_USAGE_AND_CANCEL_TASKS</code>. The status does not change immediately. Use the <code>GetQueueLimitAssociation</code> operation to see if the status changed to <code>STOPPED</code> before deleting the association.

        Args:
            farm_id (str): The unique identifier of the farm that contains the queue and limit to disassociate.
            queue_id (str): The unique identifier of the queue to disassociate.
            limit_id (str): The unique identifier of the limit to disassociate.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.conflict_exception.ConflictException: Your request has conflicting operations. This can occur if you're trying to perform more than one operation on the same resource at the same time.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.delete_queue_limit_association_request.DeleteQueueLimitAssociationRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.delete_queue_limit_association_response.DeleteQueueLimitAssociationResponse"
        ]:
            import capo_deadline._operations.deadline.delete_queue_limit_association

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.delete_queue_limit_association.async_delete_queue_limit_association(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteQueueLimitAssociation")
        )
        input_: capo_deadline.types.delete_queue_limit_association_request.DeleteQueueLimitAssociationRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
            "limit_id": limit_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_queue_fleet_association(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        fleet_id: "capo_deadline.types.fleet_id.FleetId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.get_queue_fleet_association_response.GetQueueFleetAssociationResponse":
        """Gets a queue-fleet association.

        Args:
            farm_id (str): The farm ID of the farm that contains the queue-fleet association.
            queue_id (str): The queue ID for the queue-fleet association.
            fleet_id (str): The fleet ID for the queue-fleet association.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.get_queue_fleet_association_request.GetQueueFleetAssociationRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.get_queue_fleet_association_response.GetQueueFleetAssociationResponse"
        ]:
            import capo_deadline._operations.deadline.get_queue_fleet_association

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.get_queue_fleet_association.async_get_queue_fleet_association(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetQueueFleetAssociation")
        )
        input_: capo_deadline.types.get_queue_fleet_association_request.GetQueueFleetAssociationRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
            "fleet_id": fleet_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def wait_until_queue_fleet_association_stopped(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        fleet_id: "capo_deadline.types.fleet_id.FleetId",
        max_wait_time: float,
        min_delay: float = 10,
        max_delay: float = 600,
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.get_queue_fleet_association_response.GetQueueFleetAssociationResponse":
        """Wait until a QueueFleetAssociation is stopped. Use this after setting the status to STOP_SCHEDULING_AND_COMPLETE_TASKS or STOP_SCHEDULING_AND_CANCEL_TASKS to wait for a QueueFleetAssociation to reach STOPPED

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            farm_id (str): The farm ID of the farm that contains the queue-fleet association.
            queue_id (str): The queue ID for the queue-fleet association.
            fleet_id (str): The fleet ID for the queue-fleet association.
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_deadline.types.get_queue_fleet_association_response.GetQueueFleetAssociationResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_queue_fleet_association(  # noqa: F841
                    config_overrides=config_overrides,
                    farm_id=farm_id,
                    queue_id=queue_id,
                    fleet_id=fleet_id,
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "STOPPED"
            ):
                return op_output
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError(
                    "queue_fleet_association_stopped", max_wait_time
                )
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def get_queue_limit_association(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        limit_id: "capo_deadline.types.limit_id.LimitId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.get_queue_limit_association_response.GetQueueLimitAssociationResponse":
        """Gets information about a specific association between a queue and a limit.

        Args:
            farm_id (str): The unique identifier of the farm that contains the associated queue and limit.
            queue_id (str): The unique identifier of the queue associated with the limit.
            limit_id (str): The unique identifier of the limit associated with the queue.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.get_queue_limit_association_request.GetQueueLimitAssociationRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.get_queue_limit_association_response.GetQueueLimitAssociationResponse"
        ]:
            import capo_deadline._operations.deadline.get_queue_limit_association

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.get_queue_limit_association.async_get_queue_limit_association(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetQueueLimitAssociation")
        )
        input_: capo_deadline.types.get_queue_limit_association_request.GetQueueLimitAssociationRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
            "limit_id": limit_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def wait_until_queue_limit_association_stopped(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        limit_id: "capo_deadline.types.limit_id.LimitId",
        max_wait_time: float,
        min_delay: float = 10,
        max_delay: float = 600,
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.get_queue_limit_association_response.GetQueueLimitAssociationResponse":
        """Wait until a QueueLimitAssociation is stopped. Use this after setting the status to STOP_LIMIT_USAGE_AND_COMPLETE_TASKS or STOP_LIMIT_USAGE_AND_CANCEL_TASKS to wait for a QueueLimitAssociation to reach STOPPED

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            farm_id (str): The unique identifier of the farm that contains the associated queue and limit.
            queue_id (str): The unique identifier of the queue associated with the limit.
            limit_id (str): The unique identifier of the limit associated with the queue.
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_deadline.types.get_queue_limit_association_response.GetQueueLimitAssociationResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_queue_limit_association(  # noqa: F841
                    config_overrides=config_overrides,
                    farm_id=farm_id,
                    queue_id=queue_id,
                    limit_id=limit_id,
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "STOPPED"
            ):
                return op_output
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError(
                    "queue_limit_association_stopped", max_wait_time
                )
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def get_sessions_statistics_aggregation(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        aggregation_id: "capo_deadline.types.aggregation_id.AggregationId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
    ) -> "capo_deadline.types.get_sessions_statistics_aggregation_response.GetSessionsStatisticsAggregationResponse":
        """Gets a set of statistics for queues or farms. Before you can call the <code>GetSessionStatisticsAggregation</code> operation, you must first call the <code>StartSessionsStatisticsAggregation</code> operation. Statistics are available for 1 hour after you call the <code>StartSessionsStatisticsAggregation</code> operation.

        Args:
            farm_id (str): The identifier of the farm to include in the statistics. This should be the same as the farm ID used in the call to the <code>StartSessionsStatisticsAggregation</code> operation.
            next_token (str, optional): The token for the next set of results, or <code>null</code> to start from the beginning.
            max_results (int, optional): The maximum number of results to return. Use this parameter with <code>NextToken</code> to get results as a set of sequential pages.
            aggregation_id (str): The identifier returned by the <code>StartSessionsStatisticsAggregation</code> operation that identifies the aggregated statistics.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.get_sessions_statistics_aggregation_request.GetSessionsStatisticsAggregationRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.get_sessions_statistics_aggregation_response.GetSessionsStatisticsAggregationResponse"
        ]:
            import capo_deadline._operations.deadline.get_sessions_statistics_aggregation

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.get_sessions_statistics_aggregation.async_get_sessions_statistics_aggregation(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetSessionsStatisticsAggregation")
        )
        input_: capo_deadline.types.get_sessions_statistics_aggregation_request.GetSessionsStatisticsAggregationRequest = {
            "farm_id": farm_id,
            "aggregation_id": aggregation_id,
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

    async def iter_get_sessions_statistics_aggregation(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        aggregation_id: "capo_deadline.types.aggregation_id.AggregationId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_deadline.types.statistics.Statistics]":
        _token = next_token
        while True:
            _response = await self.get_sessions_statistics_aggregation(
                config_overrides=config_overrides,
                farm_id=farm_id,
                next_token=_token,
                max_results=max_results,
                aggregation_id=aggregation_id,
            )
            _page = _resolve_path(_response, ("statistics",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_available_metered_products(
        self,
        *,
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
    ) -> "capo_deadline.types.list_available_metered_products_response.ListAvailableMeteredProductsResponse":
        """A list of the available metered products.

        Args:
            next_token (str, optional): The token for the next set of results, or <code>null</code> to start from the beginning.
            max_results (int, optional): The maximum number of results to return. Use this parameter with <code>NextToken</code> to get results as a set of sequential pages.

        Raises:
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.list_available_metered_products_request.ListAvailableMeteredProductsRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.list_available_metered_products_response.ListAvailableMeteredProductsResponse"
        ]:
            import capo_deadline._operations.deadline.list_available_metered_products

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.list_available_metered_products.async_list_available_metered_products(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAvailableMeteredProducts")
        )
        input_: capo_deadline.types.list_available_metered_products_request.ListAvailableMeteredProductsRequest = {}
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

    async def iter_list_available_metered_products(
        self,
        *,
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_deadline.types.metered_product_summary.MeteredProductSummary]":
        _token = next_token
        while True:
            _response = await self.list_available_metered_products(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("metered_products",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_memberships(
        self,
        *,
        principal_id: "capo_deadline.types.identity_center_principal_id.IdentityCenterPrincipalId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
        identity_store_id: Optional[
            "capo_deadline.types.identity_store_id.IdentityStoreId"
        ] = None,
        identity_center_region: Optional["capo_deadline.types.region.Region"] = None,
        resource_types: Optional[
            "capo_deadline.types.membership_resource_types.MembershipResourceTypes"
        ] = None,
    ) -> "capo_deadline.types.list_memberships_response.ListMembershipsResponse":
        """Lists the Deadline Cloud resource memberships associated with a specified IAM Identity Center principal, optionally filtered by the requested resource types.

        Args:
            next_token (str, optional): The token for the next set of results, or <code>null</code> to start from the beginning.
            max_results (int, optional): The maximum number of results to return. Use this parameter with <code>NextToken</code> to get results as a set of sequential pages.
            principal_id (str): The ID of the IAM Identity Center principal whose Deadline Cloud resource memberships you want to list.
            identity_store_id (str, optional): The identity store ID that contains the principal. This parameter is required for callers that do not use a monitor session.
            identity_center_region (str, optional): The Region of the IAM Identity Center instance. If not provided, the service defaults to the Amazon Web Services Region in which you make the request.
            resource_types (list[capo_deadline.types.membership_resource_type.MembershipResourceType], optional): The resource types to include when listing the principal's memberships. If not specified, memberships for all supported resource types are returned.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List memberships using a cross-region identity store

            >>> await client.list_memberships(principal_id='12345678-1234-1234-1234-123456789abc', identity_store_id='d-1234567890', identity_center_region='us-east-1', resource_types=['QUEUE', 'JOB'])
            List a Monitor user's memberships of every resource type

            >>> await client.list_memberships(principal_id='12345678-1234-1234-1234-123456789abc')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.list_memberships_request.ListMembershipsRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.list_memberships_response.ListMembershipsResponse"
        ]:
            import capo_deadline._operations.deadline.list_memberships

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.list_memberships.async_list_memberships(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListMemberships")
        )
        input_: capo_deadline.types.list_memberships_request.ListMembershipsRequest = {
            "principal_id": principal_id
        }
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results
        if identity_store_id is not None:
            input_["identity_store_id"] = identity_store_id
        if identity_center_region is not None:
            input_["identity_center_region"] = identity_center_region
        if resource_types is not None:
            input_["resource_types"] = resource_types

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_memberships(
        self,
        *,
        principal_id: "capo_deadline.types.identity_center_principal_id.IdentityCenterPrincipalId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
        identity_store_id: Optional[
            "capo_deadline.types.identity_store_id.IdentityStoreId"
        ] = None,
        identity_center_region: Optional["capo_deadline.types.region.Region"] = None,
        resource_types: Optional[
            "capo_deadline.types.membership_resource_types.MembershipResourceTypes"
        ] = None,
    ) -> "AsyncIterator[capo_deadline.types.membership_summary.MembershipSummary]":
        _token = next_token
        while True:
            _response = await self.list_memberships(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
                principal_id=principal_id,
                identity_store_id=identity_store_id,
                identity_center_region=identity_center_region,
                resource_types=resource_types,
            )
            _page = _resolve_path(_response, ("memberships",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_queue_fleet_associations(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
        queue_id: Optional["capo_deadline.types.queue_id.QueueId"] = None,
        fleet_id: Optional["capo_deadline.types.fleet_id.FleetId"] = None,
    ) -> "capo_deadline.types.list_queue_fleet_associations_response.ListQueueFleetAssociationsResponse":
        """Lists queue-fleet associations.

        Args:
            farm_id (str): The farm ID for the queue-fleet association list.
            next_token (str, optional): The token for the next set of results, or <code>null</code> to start from the beginning.
            max_results (int, optional): The maximum number of results to return. Use this parameter with <code>NextToken</code> to get results as a set of sequential pages.
            queue_id (str, optional): The queue ID for the queue-fleet association list.
            fleet_id (str, optional): The fleet ID for the queue-fleet association list.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.list_queue_fleet_associations_request.ListQueueFleetAssociationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.list_queue_fleet_associations_response.ListQueueFleetAssociationsResponse"
        ]:
            import capo_deadline._operations.deadline.list_queue_fleet_associations

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.list_queue_fleet_associations.async_list_queue_fleet_associations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListQueueFleetAssociations")
        )
        input_: capo_deadline.types.list_queue_fleet_associations_request.ListQueueFleetAssociationsRequest = {
            "farm_id": farm_id
        }
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results
        if queue_id is not None:
            input_["queue_id"] = queue_id
        if fleet_id is not None:
            input_["fleet_id"] = fleet_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_queue_fleet_associations(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
        queue_id: Optional["capo_deadline.types.queue_id.QueueId"] = None,
        fleet_id: Optional["capo_deadline.types.fleet_id.FleetId"] = None,
    ) -> "AsyncIterator[capo_deadline.types.queue_fleet_association_summary.QueueFleetAssociationSummary]":
        _token = next_token
        while True:
            _response = await self.list_queue_fleet_associations(
                config_overrides=config_overrides,
                farm_id=farm_id,
                next_token=_token,
                max_results=max_results,
                queue_id=queue_id,
                fleet_id=fleet_id,
            )
            _page = _resolve_path(_response, ("queue_fleet_associations",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_queue_limit_associations(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
        queue_id: Optional["capo_deadline.types.queue_id.QueueId"] = None,
        limit_id: Optional["capo_deadline.types.limit_id.LimitId"] = None,
    ) -> "capo_deadline.types.list_queue_limit_associations_response.ListQueueLimitAssociationsResponse":
        """Gets a list of the associations between queues and limits defined in a farm.

        Args:
            farm_id (str): The unique identifier of the farm that contains the limits and associations.
            next_token (str, optional): The token for the next set of results, or <code>null</code> to start from the beginning.
            max_results (int, optional): The maximum number of associations to return in each page of results.
            queue_id (str, optional): Specifies that the operation should return only the queue limit associations for the specified queue. If you specify both the <code>queueId</code> and the <code>limitId</code>, only the specified limit is returned if it exists.
            limit_id (str, optional): Specifies that the operation should return only the queue limit associations for the specified limit. If you specify both the <code>queueId</code> and the <code>limitId</code>, only the specified limit is returned if it exists.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.list_queue_limit_associations_request.ListQueueLimitAssociationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.list_queue_limit_associations_response.ListQueueLimitAssociationsResponse"
        ]:
            import capo_deadline._operations.deadline.list_queue_limit_associations

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.list_queue_limit_associations.async_list_queue_limit_associations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListQueueLimitAssociations")
        )
        input_: capo_deadline.types.list_queue_limit_associations_request.ListQueueLimitAssociationsRequest = {
            "farm_id": farm_id
        }
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results
        if queue_id is not None:
            input_["queue_id"] = queue_id
        if limit_id is not None:
            input_["limit_id"] = limit_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_queue_limit_associations(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
        queue_id: Optional["capo_deadline.types.queue_id.QueueId"] = None,
        limit_id: Optional["capo_deadline.types.limit_id.LimitId"] = None,
    ) -> "AsyncIterator[capo_deadline.types.queue_limit_association_summary.QueueLimitAssociationSummary]":
        _token = next_token
        while True:
            _response = await self.list_queue_limit_associations(
                config_overrides=config_overrides,
                farm_id=farm_id,
                next_token=_token,
                max_results=max_results,
                queue_id=queue_id,
                limit_id=limit_id,
            )
            _page = _resolve_path(_response, ("queue_limit_associations",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_tags_for_resource(
        self,
        *,
        resource_arn: "capo_deadline.types.string.String",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.list_tags_for_resource_response.ListTagsForResourceResponse":
        """Lists tags for a resource.

        Args:
            resource_arn (str): The resource ARN to list tags for.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            import capo_deadline._operations.deadline.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_deadline.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
            "resource_arn": resource_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def search_jobs(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        item_offset: "capo_deadline.types.integer.Integer",
        queue_ids: "capo_deadline.types.queue_ids.QueueIds",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        filter_expressions: Optional[
            "capo_deadline.types.search_grouped_filter_expressions.SearchGroupedFilterExpressions"
        ] = None,
        sort_expressions: Optional[
            "capo_deadline.types.search_sort_expressions.SearchSortExpressions"
        ] = None,
        page_size: Optional["capo_deadline.types.integer.Integer"] = None,
    ) -> "capo_deadline.types.search_jobs_response.SearchJobsResponse":
        """Searches for jobs.

        Args:
            farm_id (str): The farm ID of the job.
            filter_expressions (capo_deadline.types.search_grouped_filter_expressions.SearchGroupedFilterExpressions, optional): The search terms for a resource.
            sort_expressions (list[capo_deadline.types.search_sort_expression.SearchSortExpression], optional): The search terms for a resource.
            item_offset (int): The offset for the search results.
            page_size (int, optional): Specifies the number of results to return.
            queue_ids (list[str]): The queue ID to use in the job search.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.search_jobs_request.SearchJobsRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.search_jobs_response.SearchJobsResponse"
        ]:
            import capo_deadline._operations.deadline.search_jobs

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.search_jobs.async_search_jobs(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_deadline.types.search_jobs_response.SearchJobsResponse",
        ) -> dict[str, Any]:
            import capo_deadline.types.search_jobs_response

            return capo_deadline.types.search_jobs_response._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("SearchJobs", redact_output=_redact_output),
        )
        input_: capo_deadline.types.search_jobs_request.SearchJobsRequest = {
            "farm_id": farm_id,
            "item_offset": item_offset,
            "queue_ids": queue_ids,
        }
        if filter_expressions is not None:
            input_["filter_expressions"] = filter_expressions
        if sort_expressions is not None:
            input_["sort_expressions"] = sort_expressions
        if page_size is not None:
            input_["page_size"] = page_size

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def search_steps(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        item_offset: "capo_deadline.types.integer.Integer",
        queue_ids: "capo_deadline.types.queue_ids.QueueIds",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        filter_expressions: Optional[
            "capo_deadline.types.search_grouped_filter_expressions.SearchGroupedFilterExpressions"
        ] = None,
        sort_expressions: Optional[
            "capo_deadline.types.search_sort_expressions.SearchSortExpressions"
        ] = None,
        page_size: Optional["capo_deadline.types.integer.Integer"] = None,
        job_id: Optional["capo_deadline.types.job_id.JobId"] = None,
    ) -> "capo_deadline.types.search_steps_response.SearchStepsResponse":
        """Searches for steps.

        Args:
            farm_id (str): The farm ID to use for the step search.
            filter_expressions (capo_deadline.types.search_grouped_filter_expressions.SearchGroupedFilterExpressions, optional): The search terms for a resource.
            sort_expressions (list[capo_deadline.types.search_sort_expression.SearchSortExpression], optional): The search terms for a resource.
            item_offset (int): The offset for the search results.
            page_size (int, optional): Specifies the number of results to return.
            queue_ids (list[str]): The queue IDs in the step search.
            job_id (str, optional): The job ID to use in the step search.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.search_steps_request.SearchStepsRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.search_steps_response.SearchStepsResponse"
        ]:
            import capo_deadline._operations.deadline.search_steps

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.search_steps.async_search_steps(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("SearchSteps")
        )
        input_: capo_deadline.types.search_steps_request.SearchStepsRequest = {
            "farm_id": farm_id,
            "item_offset": item_offset,
            "queue_ids": queue_ids,
        }
        if filter_expressions is not None:
            input_["filter_expressions"] = filter_expressions
        if sort_expressions is not None:
            input_["sort_expressions"] = sort_expressions
        if page_size is not None:
            input_["page_size"] = page_size
        if job_id is not None:
            input_["job_id"] = job_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def search_tasks(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        item_offset: "capo_deadline.types.integer.Integer",
        queue_ids: "capo_deadline.types.queue_ids.QueueIds",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        filter_expressions: Optional[
            "capo_deadline.types.search_grouped_filter_expressions.SearchGroupedFilterExpressions"
        ] = None,
        sort_expressions: Optional[
            "capo_deadline.types.search_sort_expressions.SearchSortExpressions"
        ] = None,
        page_size: Optional["capo_deadline.types.integer.Integer"] = None,
        job_id: Optional["capo_deadline.types.job_id.JobId"] = None,
    ) -> "capo_deadline.types.search_tasks_response.SearchTasksResponse":
        """Searches for tasks.

        Args:
            farm_id (str): The farm ID of the task.
            filter_expressions (capo_deadline.types.search_grouped_filter_expressions.SearchGroupedFilterExpressions, optional): The search terms for a resource.
            sort_expressions (list[capo_deadline.types.search_sort_expression.SearchSortExpression], optional): The search terms for a resource.
            item_offset (int): The offset for the search results.
            page_size (int, optional): Specifies the number of results to return.
            queue_ids (list[str]): The queue IDs to include in the search.
            job_id (str, optional): The job ID for the task search.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.search_tasks_request.SearchTasksRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.search_tasks_response.SearchTasksResponse"
        ]:
            import capo_deadline._operations.deadline.search_tasks

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.search_tasks.async_search_tasks(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_deadline.types.search_tasks_response.SearchTasksResponse",
        ) -> dict[str, Any]:
            import capo_deadline.types.search_tasks_response

            return capo_deadline.types.search_tasks_response._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("SearchTasks", redact_output=_redact_output),
        )
        input_: capo_deadline.types.search_tasks_request.SearchTasksRequest = {
            "farm_id": farm_id,
            "item_offset": item_offset,
            "queue_ids": queue_ids,
        }
        if filter_expressions is not None:
            input_["filter_expressions"] = filter_expressions
        if sort_expressions is not None:
            input_["sort_expressions"] = sort_expressions
        if page_size is not None:
            input_["page_size"] = page_size
        if job_id is not None:
            input_["job_id"] = job_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def search_workers(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        item_offset: "capo_deadline.types.integer.Integer",
        fleet_ids: "capo_deadline.types.fleet_ids.FleetIds",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        filter_expressions: Optional[
            "capo_deadline.types.search_grouped_filter_expressions.SearchGroupedFilterExpressions"
        ] = None,
        sort_expressions: Optional[
            "capo_deadline.types.search_sort_expressions.SearchSortExpressions"
        ] = None,
        page_size: Optional["capo_deadline.types.integer.Integer"] = None,
    ) -> "capo_deadline.types.search_workers_response.SearchWorkersResponse":
        """Searches for workers.

        Args:
            farm_id (str): The farm ID in the workers search.
            filter_expressions (capo_deadline.types.search_grouped_filter_expressions.SearchGroupedFilterExpressions, optional): The search terms for a resource.
            sort_expressions (list[capo_deadline.types.search_sort_expression.SearchSortExpression], optional): The search terms for a resource.
            item_offset (int): The offset for the search results.
            page_size (int, optional): Specifies the number of results to return.
            fleet_ids (list[str]): The fleet ID of the workers to search for.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.search_workers_request.SearchWorkersRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.search_workers_response.SearchWorkersResponse"
        ]:
            import capo_deadline._operations.deadline.search_workers

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.search_workers.async_search_workers(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("SearchWorkers")
        )
        input_: capo_deadline.types.search_workers_request.SearchWorkersRequest = {
            "farm_id": farm_id,
            "item_offset": item_offset,
            "fleet_ids": fleet_ids,
        }
        if filter_expressions is not None:
            input_["filter_expressions"] = filter_expressions
        if sort_expressions is not None:
            input_["sort_expressions"] = sort_expressions
        if page_size is not None:
            input_["page_size"] = page_size

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_sessions_statistics_aggregation(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        resource_ids: "capo_deadline.types.sessions_statistics_resources.SessionsStatisticsResources",
        start_time: "capo_deadline.types.timestamp.Timestamp",
        end_time: "capo_deadline.types.timestamp.Timestamp",
        group_by: "capo_deadline.types.usage_group_by.UsageGroupBy",
        statistics: "capo_deadline.types.usage_statistics.UsageStatistics",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        timezone: Optional["capo_deadline.types.timezone.Timezone"] = None,
        period: Optional["capo_deadline.types.period.Period"] = None,
    ) -> "capo_deadline.types.start_sessions_statistics_aggregation_response.StartSessionsStatisticsAggregationResponse":
        """Starts an asynchronous request for getting aggregated statistics about queues and farms. Get the statistics using the <code>GetSessionsStatisticsAggregation</code> operation. You can only have one running aggregation for your Deadline Cloud farm. Call the <code>GetSessionsStatisticsAggregation</code> operation and check the <code>status</code> field to see if an aggregation is running. Statistics are available for 1 hour after you call the <code>StartSessionsStatisticsAggregation</code> operation.

        Args:
            farm_id (str): The identifier of the farm that contains queues or fleets to return statistics for.
            resource_ids (capo_deadline.types.sessions_statistics_resources.SessionsStatisticsResources): A list of fleet IDs or queue IDs to gather statistics for.
            start_time (datetime.datetime): The Linux timestamp of the date and time that the statistics start.
            end_time (datetime.datetime): The Linux timestamp of the date and time that the statistics end.
            timezone (str, optional): <p>The time zone to use for the statistics. Use UTC notation such as "UTC+8."</p>
            period (capo_deadline.types.period.Period, optional): The period to aggregate the statistics.
            group_by (list[capo_deadline.types.usage_group_by_field.UsageGroupByField]): The field to use to group the statistics.
            statistics (list[capo_deadline.types.usage_statistic.UsageStatistic]): One to four statistics to return.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.start_sessions_statistics_aggregation_request.StartSessionsStatisticsAggregationRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.start_sessions_statistics_aggregation_response.StartSessionsStatisticsAggregationResponse"
        ]:
            import capo_deadline._operations.deadline.start_sessions_statistics_aggregation

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.start_sessions_statistics_aggregation.async_start_sessions_statistics_aggregation(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartSessionsStatisticsAggregation")
        )
        input_: capo_deadline.types.start_sessions_statistics_aggregation_request.StartSessionsStatisticsAggregationRequest = {
            "farm_id": farm_id,
            "resource_ids": resource_ids,
            "start_time": start_time,
            "end_time": end_time,
            "group_by": group_by,
            "statistics": statistics,
        }
        if timezone is not None:
            input_["timezone"] = timezone
        if period is not None:
            input_["period"] = period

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
        resource_arn: "capo_deadline.types.string.String",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        tags: Optional["capo_deadline.types.tags.Tags"] = None,
    ) -> "capo_deadline.types.tag_resource_response.TagResourceResponse":
        """Tags a resource using the resource's ARN and desired tags.

        Args:
            resource_arn (str): The ARN of the resource to apply tags to.
            tags (dict[str, str], optional): Each tag consists of a tag key and a tag value. Tag keys and values are both required, but tag values can be empty strings.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.conflict_exception.ConflictException: Your request has conflicting operations. This can occur if you're trying to perform more than one operation on the same resource at the same time.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.tag_resource_request.TagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.tag_resource_response.TagResourceResponse"
        ]:
            import capo_deadline._operations.deadline.tag_resource

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_deadline.types.tag_resource_request.TagResourceRequest = {
            "resource_arn": resource_arn
        }
        if tags is not None:
            input_["tags"] = tags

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
        resource_arn: "capo_deadline.types.string.String",
        tag_keys: "capo_deadline.types.string_list.StringList",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.untag_resource_response.UntagResourceResponse":
        """Removes a tag from a resource using the resource's ARN and tag to remove.

        Args:
            resource_arn (str): The ARN of the resource to remove the tag from.
            tag_keys (list[str]): They keys of the tag.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.conflict_exception.ConflictException: Your request has conflicting operations. This can occur if you're trying to perform more than one operation on the same resource at the same time.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.untag_resource_request.UntagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.untag_resource_response.UntagResourceResponse"
        ]:
            import capo_deadline._operations.deadline.untag_resource

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_deadline.types.untag_resource_request.UntagResourceRequest = {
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

    async def update_queue_fleet_association(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        fleet_id: "capo_deadline.types.fleet_id.FleetId",
        status: "capo_deadline.types.update_queue_fleet_association_status.UpdateQueueFleetAssociationStatus",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.update_queue_fleet_association_response.UpdateQueueFleetAssociationResponse":
        """Updates a queue-fleet association.

        Args:
            farm_id (str): The farm ID to update.
            queue_id (str): The queue ID to update.
            fleet_id (str): The fleet ID to update.
            status (capo_deadline.types.update_queue_fleet_association_status.UpdateQueueFleetAssociationStatus): The status to update.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.update_queue_fleet_association_request.UpdateQueueFleetAssociationRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.update_queue_fleet_association_response.UpdateQueueFleetAssociationResponse"
        ]:
            import capo_deadline._operations.deadline.update_queue_fleet_association

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.update_queue_fleet_association.async_update_queue_fleet_association(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateQueueFleetAssociation")
        )
        input_: capo_deadline.types.update_queue_fleet_association_request.UpdateQueueFleetAssociationRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
            "fleet_id": fleet_id,
            "status": status,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_queue_limit_association(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        limit_id: "capo_deadline.types.limit_id.LimitId",
        status: "capo_deadline.types.update_queue_limit_association_status.UpdateQueueLimitAssociationStatus",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.update_queue_limit_association_response.UpdateQueueLimitAssociationResponse":
        """<p>Updates the status of the queue. If you set the status to one of the <code>STOP_LIMIT_USAGE*</code> values, there will be a delay before the status transitions to the <code>STOPPED</code> state. </p>

        Args:
            farm_id (str): The unique identifier of the farm that contains the associated queues and limits.
            queue_id (str): The unique identifier of the queue associated to the limit.
            limit_id (str): The unique identifier of the limit associated to the queue.
            status (capo_deadline.types.update_queue_limit_association_status.UpdateQueueLimitAssociationStatus): <p>Sets the status of the limit. You can mark the limit active, or you can stop usage of the limit and either complete existing tasks or cancel any existing tasks immediately. </p>

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.update_queue_limit_association_request.UpdateQueueLimitAssociationRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.update_queue_limit_association_response.UpdateQueueLimitAssociationResponse"
        ]:
            import capo_deadline._operations.deadline.update_queue_limit_association

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.update_queue_limit_association.async_update_queue_limit_association(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateQueueLimitAssociation")
        )
        input_: capo_deadline.types.update_queue_limit_association_request.UpdateQueueLimitAssociationRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
            "limit_id": limit_id,
            "status": status,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_farm(
        self,
        *,
        display_name: "capo_deadline.types.resource_name.ResourceName",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        client_token: Optional["capo_deadline.types.client_token.ClientToken"] = None,
        description: Optional["capo_deadline.types.description.Description"] = None,
        kms_key_arn: Optional["capo_deadline.types.kms_key_arn.KmsKeyArn"] = None,
        cost_scale_factor: Optional[
            "capo_deadline.types.cost_scale_factor.CostScaleFactor"
        ] = None,
        tags: Optional["capo_deadline.types.tags.Tags"] = None,
    ) -> "capo_deadline.types.create_farm_response.CreateFarmResponse":
        """Creates a farm to allow space for queues and fleets. Farms are the space where the components of your renders gather and are pieced together in the cloud. Farms contain budgets and allow you to enforce permissions. Deadline Cloud farms are a useful container for large projects.

        Args:
            client_token (str, optional): The unique token which the server uses to recognize retries of the same request.
            display_name (str): <p>The display name of the farm.</p> <important> <p>This field can store any content. Escape or encode this content before displaying it on a webpage or any other system that might interpret the content of this field.</p> </important>
            description (str, optional): <p>The description of the farm.</p> <important> <p>This field can store any content. Escape or encode this content before displaying it on a webpage or any other system that might interpret the content of this field.</p> </important>
            kms_key_arn (str, optional): The ARN of the KMS key to use on the farm.
            cost_scale_factor (float, optional): A multiplier applied to the farm's calculated costs for usage data and budget tracking. A value less than 1 represents a discount, a value greater than 1 represents a premium, and a value of 1 represents no adjustment. The default value is 1.
            tags (dict[str, str], optional): The tags to add to your farm. Each tag consists of a tag key and a tag value. Tag keys and values are both required, but tag values can be empty strings.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: You exceeded your service quota. Service quotas, also referred to as limits, are the maximum number of service resources or operations for your Amazon Web Services account.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.create_farm_request.CreateFarmRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.create_farm_response.CreateFarmResponse"
        ]:
            import capo_deadline._operations.deadline.create_farm

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.create_farm.async_create_farm(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_deadline.types.create_farm_request.CreateFarmRequest",
        ) -> dict[str, Any]:
            import capo_deadline.types.create_farm_request

            return capo_deadline.types.create_farm_request._redact_sensitive(input_)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateFarm", redact_input=_redact_input)
        )
        input_: capo_deadline.types.create_farm_request.CreateFarmRequest = {
            "display_name": display_name
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if description is not None:
            input_["description"] = description
        if kms_key_arn is not None:
            input_["kms_key_arn"] = kms_key_arn
        if cost_scale_factor is not None:
            input_["cost_scale_factor"] = cost_scale_factor
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_farm(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.get_farm_response.GetFarmResponse":
        """Get a farm.

        Args:
            farm_id (str): The farm ID of the farm.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.get_farm_request.GetFarmRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.get_farm_response.GetFarmResponse"
        ]:
            import capo_deadline._operations.deadline.get_farm

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.get_farm.async_get_farm(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_deadline.types.get_farm_response.GetFarmResponse",
        ) -> dict[str, Any]:
            import capo_deadline.types.get_farm_response

            return capo_deadline.types.get_farm_response._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetFarm", redact_output=_redact_output)
        )
        input_: capo_deadline.types.get_farm_request.GetFarmRequest = {
            "farm_id": farm_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_farm(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        display_name: Optional["capo_deadline.types.resource_name.ResourceName"] = None,
        description: Optional["capo_deadline.types.description.Description"] = None,
        cost_scale_factor: Optional[
            "capo_deadline.types.cost_scale_factor.CostScaleFactor"
        ] = None,
    ) -> "capo_deadline.types.update_farm_response.UpdateFarmResponse":
        """Updates a farm.

        Args:
            farm_id (str): The farm ID to update.
            display_name (str, optional): <p>The display name of the farm to update.</p> <important> <p>This field can store any content. Escape or encode this content before displaying it on a webpage or any other system that might interpret the content of this field.</p> </important>
            description (str, optional): <p>The description of the farm to update.</p> <important> <p>This field can store any content. Escape or encode this content before displaying it on a webpage or any other system that might interpret the content of this field.</p> </important>
            cost_scale_factor (float, optional): A multiplier applied to the farm's calculated costs for usage data and budget tracking. A value less than 1 represents a discount, a value greater than 1 represents a premium, and a value of 1 represents no adjustment.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.update_farm_request.UpdateFarmRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.update_farm_response.UpdateFarmResponse"
        ]:
            import capo_deadline._operations.deadline.update_farm

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.update_farm.async_update_farm(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_deadline.types.update_farm_request.UpdateFarmRequest",
        ) -> dict[str, Any]:
            import capo_deadline.types.update_farm_request

            return capo_deadline.types.update_farm_request._redact_sensitive(input_)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateFarm", redact_input=_redact_input)
        )
        input_: capo_deadline.types.update_farm_request.UpdateFarmRequest = {
            "farm_id": farm_id
        }
        if display_name is not None:
            input_["display_name"] = display_name
        if description is not None:
            input_["description"] = description
        if cost_scale_factor is not None:
            input_["cost_scale_factor"] = cost_scale_factor

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_farm(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.delete_farm_response.DeleteFarmResponse":
        """Deletes a farm.

        Args:
            farm_id (str): The farm ID of the farm to delete.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.delete_farm_request.DeleteFarmRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.delete_farm_response.DeleteFarmResponse"
        ]:
            import capo_deadline._operations.deadline.delete_farm

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.delete_farm.async_delete_farm(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteFarm")
        )
        input_: capo_deadline.types.delete_farm_request.DeleteFarmRequest = {
            "farm_id": farm_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_farms(
        self,
        *,
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
        principal_id: Optional[
            "capo_deadline.types.identity_center_principal_id.IdentityCenterPrincipalId"
        ] = None,
    ) -> "capo_deadline.types.list_farms_response.ListFarmsResponse":
        """Lists farms.

        Args:
            next_token (str, optional): The token for the next set of results, or <code>null</code> to start from the beginning.
            max_results (int, optional): The maximum number of results to return. Use this parameter with <code>NextToken</code> to get results as a set of sequential pages.
            principal_id (str, optional): The principal ID of the member to list on the farm.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.list_farms_request.ListFarmsRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.list_farms_response.ListFarmsResponse"
        ]:
            import capo_deadline._operations.deadline.list_farms

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.list_farms.async_list_farms(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListFarms")
        )
        input_: capo_deadline.types.list_farms_request.ListFarmsRequest = {}
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results
        if principal_id is not None:
            input_["principal_id"] = principal_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_farms(
        self,
        *,
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
        principal_id: Optional[
            "capo_deadline.types.identity_center_principal_id.IdentityCenterPrincipalId"
        ] = None,
    ) -> "AsyncIterator[capo_deadline.types.farm_summary.FarmSummary]":
        _token = next_token
        while True:
            _response = await self.list_farms(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
                principal_id=principal_id,
            )
            _page = _resolve_path(_response, ("farms",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def associate_member_to_farm(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        principal_type: "capo_deadline.types.deadline_principal_type.DeadlinePrincipalType",
        identity_store_id: "capo_deadline.types.identity_store_id.IdentityStoreId",
        membership_level: "capo_deadline.types.membership_level.MembershipLevel",
        principal_id: "capo_deadline.types.identity_center_principal_id.IdentityCenterPrincipalId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        identity_center_region: Optional["capo_deadline.types.region.Region"] = None,
    ) -> "capo_deadline.types.associate_member_to_farm_response.AssociateMemberToFarmResponse":
        """Assigns a farm membership level to a member.

        Args:
            farm_id (str): The ID of the farm to associate with the member.
            principal_type (capo_deadline.types.deadline_principal_type.DeadlinePrincipalType): The principal type of the member to associate with the farm.
            identity_store_id (str): The identity store ID of the member to associate with the farm.
            membership_level (capo_deadline.types.membership_level.MembershipLevel): The principal's membership level for the associated farm.
            principal_id (str): The member's principal ID to associate with the farm.
            identity_center_region (str, optional): The Region of the IAM Identity Center instance. If not provided, the service defaults to the Region of the farm.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: You exceeded your service quota. Service quotas, also referred to as limits, are the maximum number of service resources or operations for your Amazon Web Services account.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.associate_member_to_farm_request.AssociateMemberToFarmRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.associate_member_to_farm_response.AssociateMemberToFarmResponse"
        ]:
            import capo_deadline._operations.deadline.associate_member_to_farm

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.associate_member_to_farm.async_associate_member_to_farm(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateMemberToFarm")
        )
        input_: capo_deadline.types.associate_member_to_farm_request.AssociateMemberToFarmRequest = {
            "farm_id": farm_id,
            "principal_type": principal_type,
            "identity_store_id": identity_store_id,
            "membership_level": membership_level,
            "principal_id": principal_id,
        }
        if identity_center_region is not None:
            input_["identity_center_region"] = identity_center_region

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_limit(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        display_name: "capo_deadline.types.resource_name.ResourceName",
        amount_requirement_name: "capo_deadline.types.amount_requirement_name.AmountRequirementName",
        max_count: "capo_deadline.types.max_count.MaxCount",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        client_token: Optional["capo_deadline.types.client_token.ClientToken"] = None,
        description: Optional["capo_deadline.types.description.Description"] = None,
    ) -> "capo_deadline.types.create_limit_response.CreateLimitResponse":
        """<p>Creates a limit that manages the distribution of shared resources, such as floating licenses. A limit can throttle work assignments, help manage workloads, and track current usage. Before you use a limit, you must associate the limit with one or more queues. </p> <p>You must add the <code>amountRequirementName</code> to a step in a job template to declare the limit requirement.</p>

        Args:
            farm_id (str): The farm ID of the farm that contains the limit.
            client_token (str, optional): The unique token which the server uses to recognize retries of the same request.
            display_name (str): <p>The display name of the limit.</p> <important> <p>This field can store any content. Escape or encode this content before displaying it on a webpage or any other system that might interpret the content of this field.</p> </important>
            amount_requirement_name (str): The value that you specify as the <code>name</code> in the <code>amounts</code> field of the <code>hostRequirements</code> in a step of a job template to declare the limit requirement.
            max_count (int): <p>The maximum number of resources constrained by this limit. When all of the resources are in use, steps that require the limit won't be scheduled until the resource is available.</p> <p>The <code>maxCount</code> must not be 0. If the value is -1, there is no restriction on the number of resources that can be acquired for this limit.</p>
            description (str, optional): <p>A description of the limit. A description helps you identify the purpose of the limit.</p> <important> <p>This field can store any content. Escape or encode this content before displaying it on a webpage or any other system that might interpret the content of this field.</p> </important>

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: You exceeded your service quota. Service quotas, also referred to as limits, are the maximum number of service resources or operations for your Amazon Web Services account.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.create_limit_request.CreateLimitRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.create_limit_response.CreateLimitResponse"
        ]:
            import capo_deadline._operations.deadline.create_limit

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.create_limit.async_create_limit(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_deadline.types.create_limit_request.CreateLimitRequest",
        ) -> dict[str, Any]:
            import capo_deadline.types.create_limit_request

            return capo_deadline.types.create_limit_request._redact_sensitive(input_)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateLimit", redact_input=_redact_input),
        )
        input_: capo_deadline.types.create_limit_request.CreateLimitRequest = {
            "farm_id": farm_id,
            "display_name": display_name,
            "amount_requirement_name": amount_requirement_name,
            "max_count": max_count,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if description is not None:
            input_["description"] = description

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_storage_profile(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        display_name: "capo_deadline.types.resource_name.ResourceName",
        os_family: "capo_deadline.types.storage_profile_operating_system_family.StorageProfileOperatingSystemFamily",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        client_token: Optional["capo_deadline.types.client_token.ClientToken"] = None,
        file_system_locations: Optional[
            "capo_deadline.types.file_system_locations_list.FileSystemLocationsList"
        ] = None,
    ) -> "capo_deadline.types.create_storage_profile_response.CreateStorageProfileResponse":
        """Creates a storage profile that specifies the operating system, file type, and file location of resources used on a farm.

        Args:
            farm_id (str): The farm ID of the farm to connect to the storage profile.
            client_token (str, optional): The unique token which the server uses to recognize retries of the same request.
            display_name (str): <p>The display name of the storage profile.</p> <important> <p>This field can store any content. Escape or encode this content before displaying it on a webpage or any other system that might interpret the content of this field.</p> </important>
            os_family (capo_deadline.types.storage_profile_operating_system_family.StorageProfileOperatingSystemFamily): The type of operating system (OS) for the storage profile.
            file_system_locations (list[capo_deadline.types.file_system_location.FileSystemLocation], optional): File system paths to include in the storage profile.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: You exceeded your service quota. Service quotas, also referred to as limits, are the maximum number of service resources or operations for your Amazon Web Services account.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.create_storage_profile_request.CreateStorageProfileRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.create_storage_profile_response.CreateStorageProfileResponse"
        ]:
            import capo_deadline._operations.deadline.create_storage_profile

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.create_storage_profile.async_create_storage_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_deadline.types.create_storage_profile_request.CreateStorageProfileRequest",
        ) -> dict[str, Any]:
            import capo_deadline.types.create_storage_profile_request

            return capo_deadline.types.create_storage_profile_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateStorageProfile", redact_input=_redact_input),
        )
        input_: capo_deadline.types.create_storage_profile_request.CreateStorageProfileRequest = {
            "farm_id": farm_id,
            "display_name": display_name,
            "os_family": os_family,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if file_system_locations is not None:
            input_["file_system_locations"] = file_system_locations

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_limit(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        limit_id: "capo_deadline.types.limit_id.LimitId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.delete_limit_response.DeleteLimitResponse":
        """<p>Removes a limit from the specified farm. Before you delete a limit you must use the <code>DeleteQueueLimitAssociation</code> operation to remove the association with any queues. </p>

        Args:
            farm_id (str): The unique identifier of the farm that contains the limit to delete.
            limit_id (str): The unique identifier of the limit to delete.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.delete_limit_request.DeleteLimitRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.delete_limit_response.DeleteLimitResponse"
        ]:
            import capo_deadline._operations.deadline.delete_limit

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.delete_limit.async_delete_limit(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteLimit")
        )
        input_: capo_deadline.types.delete_limit_request.DeleteLimitRequest = {
            "farm_id": farm_id,
            "limit_id": limit_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_storage_profile(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        storage_profile_id: "capo_deadline.types.storage_profile_id.StorageProfileId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.delete_storage_profile_response.DeleteStorageProfileResponse":
        """Deletes a storage profile.

        Args:
            farm_id (str): The farm ID of the farm from which to remove the storage profile.
            storage_profile_id (str): The storage profile ID of the storage profile to delete.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.delete_storage_profile_request.DeleteStorageProfileRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.delete_storage_profile_response.DeleteStorageProfileResponse"
        ]:
            import capo_deadline._operations.deadline.delete_storage_profile

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.delete_storage_profile.async_delete_storage_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteStorageProfile")
        )
        input_: capo_deadline.types.delete_storage_profile_request.DeleteStorageProfileRequest = {
            "farm_id": farm_id,
            "storage_profile_id": storage_profile_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disassociate_member_from_farm(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        principal_id: "capo_deadline.types.identity_center_principal_id.IdentityCenterPrincipalId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.disassociate_member_from_farm_response.DisassociateMemberFromFarmResponse":
        """Disassociates a member from a farm.

        Args:
            farm_id (str): The farm ID of the farm to disassociate from the member.
            principal_id (str): A member's principal ID to disassociate from a farm.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.disassociate_member_from_farm_request.DisassociateMemberFromFarmRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.disassociate_member_from_farm_response.DisassociateMemberFromFarmResponse"
        ]:
            import capo_deadline._operations.deadline.disassociate_member_from_farm

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.disassociate_member_from_farm.async_disassociate_member_from_farm(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateMemberFromFarm")
        )
        input_: capo_deadline.types.disassociate_member_from_farm_request.DisassociateMemberFromFarmRequest = {
            "farm_id": farm_id,
            "principal_id": principal_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_limit(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        limit_id: "capo_deadline.types.limit_id.LimitId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.get_limit_response.GetLimitResponse":
        """Gets information about a specific limit.

        Args:
            farm_id (str): The unique identifier of the farm that contains the limit.
            limit_id (str): The unique identifier of the limit to return.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.get_limit_request.GetLimitRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.get_limit_response.GetLimitResponse"
        ]:
            import capo_deadline._operations.deadline.get_limit

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.get_limit.async_get_limit(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_deadline.types.get_limit_response.GetLimitResponse",
        ) -> dict[str, Any]:
            import capo_deadline.types.get_limit_response

            return capo_deadline.types.get_limit_response._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetLimit", redact_output=_redact_output)
        )
        input_: capo_deadline.types.get_limit_request.GetLimitRequest = {
            "farm_id": farm_id,
            "limit_id": limit_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_storage_profile(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        storage_profile_id: "capo_deadline.types.storage_profile_id.StorageProfileId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.get_storage_profile_response.GetStorageProfileResponse":
        """Gets a storage profile.

        Args:
            farm_id (str): The farm ID for the storage profile.
            storage_profile_id (str): The storage profile ID.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.get_storage_profile_request.GetStorageProfileRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.get_storage_profile_response.GetStorageProfileResponse"
        ]:
            import capo_deadline._operations.deadline.get_storage_profile

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.get_storage_profile.async_get_storage_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_deadline.types.get_storage_profile_response.GetStorageProfileResponse",
        ) -> dict[str, Any]:
            import capo_deadline.types.get_storage_profile_response

            return capo_deadline.types.get_storage_profile_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetStorageProfile", redact_output=_redact_output),
        )
        input_: capo_deadline.types.get_storage_profile_request.GetStorageProfileRequest = {
            "farm_id": farm_id,
            "storage_profile_id": storage_profile_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_farm_members(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
    ) -> "capo_deadline.types.list_farm_members_response.ListFarmMembersResponse":
        """Lists the members of a farm.

        Args:
            farm_id (str): The farm ID.
            next_token (str, optional): The token for the next set of results, or <code>null</code> to start from the beginning.
            max_results (int, optional): The maximum number of results to return. Use this parameter with <code>NextToken</code> to get results as a set of sequential pages.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.list_farm_members_request.ListFarmMembersRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.list_farm_members_response.ListFarmMembersResponse"
        ]:
            import capo_deadline._operations.deadline.list_farm_members

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.list_farm_members.async_list_farm_members(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListFarmMembers")
        )
        input_: capo_deadline.types.list_farm_members_request.ListFarmMembersRequest = {
            "farm_id": farm_id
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

    async def iter_list_farm_members(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_deadline.types.farm_member.FarmMember]":
        _token = next_token
        while True:
            _response = await self.list_farm_members(
                config_overrides=config_overrides,
                farm_id=farm_id,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("members",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_limits(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
    ) -> "capo_deadline.types.list_limits_response.ListLimitsResponse":
        """Gets a list of limits defined in the specified farm.

        Args:
            farm_id (str): The unique identifier of the farm that contains the limits.
            next_token (str, optional): The token for the next set of results, or <code>null</code> to start from the beginning.
            max_results (int, optional): The maximum number of limits to return in each page of results.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.list_limits_request.ListLimitsRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.list_limits_response.ListLimitsResponse"
        ]:
            import capo_deadline._operations.deadline.list_limits

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.list_limits.async_list_limits(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListLimits")
        )
        input_: capo_deadline.types.list_limits_request.ListLimitsRequest = {
            "farm_id": farm_id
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

    async def iter_list_limits(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_deadline.types.limit_summary.LimitSummary]":
        _token = next_token
        while True:
            _response = await self.list_limits(
                config_overrides=config_overrides,
                farm_id=farm_id,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("limits",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_storage_profiles(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
    ) -> (
        "capo_deadline.types.list_storage_profiles_response.ListStorageProfilesResponse"
    ):
        """Lists storage profiles.

        Args:
            farm_id (str): The farm ID of the storage profile.
            next_token (str, optional): The token for the next set of results, or <code>null</code> to start from the beginning.
            max_results (int, optional): The maximum number of results to return. Use this parameter with <code>NextToken</code> to get results as a set of sequential pages.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.list_storage_profiles_request.ListStorageProfilesRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.list_storage_profiles_response.ListStorageProfilesResponse"
        ]:
            import capo_deadline._operations.deadline.list_storage_profiles

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.list_storage_profiles.async_list_storage_profiles(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListStorageProfiles")
        )
        input_: capo_deadline.types.list_storage_profiles_request.ListStorageProfilesRequest = {
            "farm_id": farm_id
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

    async def iter_list_storage_profiles(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_deadline.types.storage_profile_summary.StorageProfileSummary]":
        _token = next_token
        while True:
            _response = await self.list_storage_profiles(
                config_overrides=config_overrides,
                farm_id=farm_id,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("storage_profiles",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def update_limit(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        limit_id: "capo_deadline.types.limit_id.LimitId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        display_name: Optional["capo_deadline.types.resource_name.ResourceName"] = None,
        description: Optional["capo_deadline.types.description.Description"] = None,
        max_count: Optional["capo_deadline.types.max_count.MaxCount"] = None,
    ) -> "capo_deadline.types.update_limit_response.UpdateLimitResponse":
        """<p>Updates the properties of the specified limit. </p>

        Args:
            farm_id (str): The unique identifier of the farm that contains the limit.
            limit_id (str): The unique identifier of the limit to update.
            display_name (str, optional): <p>The new display name of the limit.</p> <important> <p>This field can store any content. Escape or encode this content before displaying it on a webpage or any other system that might interpret the content of this field.</p> </important>
            description (str, optional): <p>The new description of the limit.</p> <important> <p>This field can store any content. Escape or encode this content before displaying it on a webpage or any other system that might interpret the content of this field.</p> </important>
            max_count (int, optional): The maximum number of resources constrained by this limit. When all of the resources are in use, steps that require the limit won't be scheduled until the resource is available. If more than the new maximum number is currently in use, running jobs finish but no new jobs are started until the number of resources in use is below the new maximum number. The <code>maxCount</code> must not be 0. If the value is -1, there is no restriction on the number of resources that can be acquired for this limit.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.update_limit_request.UpdateLimitRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.update_limit_response.UpdateLimitResponse"
        ]:
            import capo_deadline._operations.deadline.update_limit

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.update_limit.async_update_limit(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_deadline.types.update_limit_request.UpdateLimitRequest",
        ) -> dict[str, Any]:
            import capo_deadline.types.update_limit_request

            return capo_deadline.types.update_limit_request._redact_sensitive(input_)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("UpdateLimit", redact_input=_redact_input),
        )
        input_: capo_deadline.types.update_limit_request.UpdateLimitRequest = {
            "farm_id": farm_id,
            "limit_id": limit_id,
        }
        if display_name is not None:
            input_["display_name"] = display_name
        if description is not None:
            input_["description"] = description
        if max_count is not None:
            input_["max_count"] = max_count

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_storage_profile(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        storage_profile_id: "capo_deadline.types.storage_profile_id.StorageProfileId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        client_token: Optional["capo_deadline.types.client_token.ClientToken"] = None,
        display_name: Optional["capo_deadline.types.resource_name.ResourceName"] = None,
        os_family: Optional[
            "capo_deadline.types.storage_profile_operating_system_family.StorageProfileOperatingSystemFamily"
        ] = None,
        file_system_locations_to_add: Optional[
            "capo_deadline.types.file_system_locations_list.FileSystemLocationsList"
        ] = None,
        file_system_locations_to_remove: Optional[
            "capo_deadline.types.file_system_locations_list.FileSystemLocationsList"
        ] = None,
    ) -> "capo_deadline.types.update_storage_profile_response.UpdateStorageProfileResponse":
        """Updates a storage profile.

        Args:
            farm_id (str): The farm ID to update.
            storage_profile_id (str): The storage profile ID to update.
            client_token (str, optional): The unique token which the server uses to recognize retries of the same request.
            display_name (str, optional): <p>The display name of the storage profile to update.</p> <important> <p>This field can store any content. Escape or encode this content before displaying it on a webpage or any other system that might interpret the content of this field.</p> </important>
            os_family (capo_deadline.types.storage_profile_operating_system_family.StorageProfileOperatingSystemFamily, optional): The OS system to update.
            file_system_locations_to_add (list[capo_deadline.types.file_system_location.FileSystemLocation], optional): The file system location names to add.
            file_system_locations_to_remove (list[capo_deadline.types.file_system_location.FileSystemLocation], optional): The file system location names to remove.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.update_storage_profile_request.UpdateStorageProfileRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.update_storage_profile_response.UpdateStorageProfileResponse"
        ]:
            import capo_deadline._operations.deadline.update_storage_profile

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.update_storage_profile.async_update_storage_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_deadline.types.update_storage_profile_request.UpdateStorageProfileRequest",
        ) -> dict[str, Any]:
            import capo_deadline.types.update_storage_profile_request

            return capo_deadline.types.update_storage_profile_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("UpdateStorageProfile", redact_input=_redact_input),
        )
        input_: capo_deadline.types.update_storage_profile_request.UpdateStorageProfileRequest = {
            "farm_id": farm_id,
            "storage_profile_id": storage_profile_id,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if display_name is not None:
            input_["display_name"] = display_name
        if os_family is not None:
            input_["os_family"] = os_family
        if file_system_locations_to_add is not None:
            input_["file_system_locations_to_add"] = file_system_locations_to_add
        if file_system_locations_to_remove is not None:
            input_["file_system_locations_to_remove"] = file_system_locations_to_remove

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_budget(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        display_name: "capo_deadline.types.resource_name.ResourceName",
        usage_tracking_resource: "capo_deadline.types.usage_tracking_resource.UsageTrackingResource",
        approximate_dollar_limit: "capo_deadline.types.consumed_usage_limit.ConsumedUsageLimit",
        actions: "capo_deadline.types.budget_actions_to_add.BudgetActionsToAdd",
        schedule: "capo_deadline.types.budget_schedule.BudgetSchedule",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        description: Optional["capo_deadline.types.description.Description"] = None,
        client_token: Optional["capo_deadline.types.client_token.ClientToken"] = None,
        tags: Optional["capo_deadline.types.tags.Tags"] = None,
    ) -> "capo_deadline.types.create_budget_response.CreateBudgetResponse":
        """Creates a budget to set spending thresholds for your rendering activity.

        Args:
            farm_id (str): The farm ID to include in this budget.
            display_name (str): <p>The display name of the budget.</p> <important> <p>This field can store any content. Escape or encode this content before displaying it on a webpage or any other system that might interpret the content of this field.</p> </important>
            description (str, optional): <p>The description of the budget.</p> <important> <p>This field can store any content. Escape or encode this content before displaying it on a webpage or any other system that might interpret the content of this field.</p> </important>
            client_token (str, optional): The unique token which the server uses to recognize retries of the same request.
            usage_tracking_resource (capo_deadline.types.usage_tracking_resource.UsageTrackingResource): The queue ID provided to this budget to track usage.
            approximate_dollar_limit (float): The dollar limit based on consumed usage.
            actions (list[capo_deadline.types.budget_action_to_add.BudgetActionToAdd]): The budget actions to specify what happens when the budget runs out.
            schedule (capo_deadline.types.budget_schedule.BudgetSchedule): The schedule to associate with this budget.
            tags (dict[str, str], optional): Each tag consists of a tag key and a tag value. Tag keys and values are both required, but tag values can be empty strings.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: You exceeded your service quota. Service quotas, also referred to as limits, are the maximum number of service resources or operations for your Amazon Web Services account.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.create_budget_request.CreateBudgetRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.create_budget_response.CreateBudgetResponse"
        ]:
            import capo_deadline._operations.deadline.create_budget

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.create_budget.async_create_budget(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_deadline.types.create_budget_request.CreateBudgetRequest",
        ) -> dict[str, Any]:
            import capo_deadline.types.create_budget_request

            return capo_deadline.types.create_budget_request._redact_sensitive(input_)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateBudget", redact_input=_redact_input),
        )
        input_: capo_deadline.types.create_budget_request.CreateBudgetRequest = {
            "farm_id": farm_id,
            "display_name": display_name,
            "usage_tracking_resource": usage_tracking_resource,
            "approximate_dollar_limit": approximate_dollar_limit,
            "actions": actions,
            "schedule": schedule,
        }
        if description is not None:
            input_["description"] = description
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_budget(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        budget_id: "capo_deadline.types.budget_id.BudgetId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.get_budget_response.GetBudgetResponse":
        """Get a budget.

        Args:
            farm_id (str): The farm ID of the farm connected to the budget.
            budget_id (str): The budget ID.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.get_budget_request.GetBudgetRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.get_budget_response.GetBudgetResponse"
        ]:
            import capo_deadline._operations.deadline.get_budget

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.get_budget.async_get_budget(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_deadline.types.get_budget_response.GetBudgetResponse",
        ) -> dict[str, Any]:
            import capo_deadline.types.get_budget_response

            return capo_deadline.types.get_budget_response._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetBudget", redact_output=_redact_output),
        )
        input_: capo_deadline.types.get_budget_request.GetBudgetRequest = {
            "farm_id": farm_id,
            "budget_id": budget_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_budget(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        budget_id: "capo_deadline.types.budget_id.BudgetId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        client_token: Optional["capo_deadline.types.client_token.ClientToken"] = None,
        display_name: Optional["capo_deadline.types.resource_name.ResourceName"] = None,
        description: Optional["capo_deadline.types.description.Description"] = None,
        status: Optional["capo_deadline.types.budget_status.BudgetStatus"] = None,
        approximate_dollar_limit: Optional[
            "capo_deadline.types.consumed_usage_limit.ConsumedUsageLimit"
        ] = None,
        actions_to_add: Optional[
            "capo_deadline.types.budget_actions_to_add.BudgetActionsToAdd"
        ] = None,
        actions_to_remove: Optional[
            "capo_deadline.types.budget_actions_to_remove.BudgetActionsToRemove"
        ] = None,
        schedule: Optional["capo_deadline.types.budget_schedule.BudgetSchedule"] = None,
    ) -> "capo_deadline.types.update_budget_response.UpdateBudgetResponse":
        """Updates a budget that sets spending thresholds for rendering activity.

        Args:
            farm_id (str): The farm ID of the budget to update.
            budget_id (str): The budget ID to update.
            client_token (str, optional): The unique token which the server uses to recognize retries of the same request.
            display_name (str, optional): <p>The display name of the budget to update.</p> <important> <p>This field can store any content. Escape or encode this content before displaying it on a webpage or any other system that might interpret the content of this field.</p> </important>
            description (str, optional): <p>The description of the budget to update.</p> <important> <p>This field can store any content. Escape or encode this content before displaying it on a webpage or any other system that might interpret the content of this field.</p> </important>
            status (capo_deadline.types.budget_status.BudgetStatus, optional): <p>Updates the status of the budget.</p> <ul> <li> <p> <code>ACTIVE</code> - The budget is being evaluated.</p> </li> <li> <p> <code>INACTIVE</code> - The budget is inactive. This can include Expired, Canceled, or deleted Deleted statuses.</p> </li> </ul>
            approximate_dollar_limit (float, optional): The dollar limit to update on the budget. Based on consumed usage.
            actions_to_add (list[capo_deadline.types.budget_action_to_add.BudgetActionToAdd], optional): The budget actions to add. Budget actions specify what happens when the budget runs out.
            actions_to_remove (list[capo_deadline.types.budget_action_to_remove.BudgetActionToRemove], optional): The budget actions to remove from the budget.
            schedule (capo_deadline.types.budget_schedule.BudgetSchedule, optional): The schedule to update.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.update_budget_request.UpdateBudgetRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.update_budget_response.UpdateBudgetResponse"
        ]:
            import capo_deadline._operations.deadline.update_budget

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.update_budget.async_update_budget(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_deadline.types.update_budget_request.UpdateBudgetRequest",
        ) -> dict[str, Any]:
            import capo_deadline.types.update_budget_request

            return capo_deadline.types.update_budget_request._redact_sensitive(input_)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("UpdateBudget", redact_input=_redact_input),
        )
        input_: capo_deadline.types.update_budget_request.UpdateBudgetRequest = {
            "farm_id": farm_id,
            "budget_id": budget_id,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if display_name is not None:
            input_["display_name"] = display_name
        if description is not None:
            input_["description"] = description
        if status is not None:
            input_["status"] = status
        if approximate_dollar_limit is not None:
            input_["approximate_dollar_limit"] = approximate_dollar_limit
        if actions_to_add is not None:
            input_["actions_to_add"] = actions_to_add
        if actions_to_remove is not None:
            input_["actions_to_remove"] = actions_to_remove
        if schedule is not None:
            input_["schedule"] = schedule

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_budget(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        budget_id: "capo_deadline.types.budget_id.BudgetId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.delete_budget_response.DeleteBudgetResponse":
        """Deletes a budget.

        Args:
            farm_id (str): The farm ID of the farm to remove from the budget.
            budget_id (str): The budget ID of the budget to delete.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.delete_budget_request.DeleteBudgetRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.delete_budget_response.DeleteBudgetResponse"
        ]:
            import capo_deadline._operations.deadline.delete_budget

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.delete_budget.async_delete_budget(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteBudget")
        )
        input_: capo_deadline.types.delete_budget_request.DeleteBudgetRequest = {
            "farm_id": farm_id,
            "budget_id": budget_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_budgets(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
        status: Optional["capo_deadline.types.budget_status.BudgetStatus"] = None,
    ) -> "capo_deadline.types.list_budgets_response.ListBudgetsResponse":
        """A list of budgets in a farm.

        Args:
            farm_id (str): The farm ID associated with the budgets.
            next_token (str, optional): The token for the next set of results, or <code>null</code> to start from the beginning.
            max_results (int, optional): The maximum number of results to return. Use this parameter with <code>NextToken</code> to get results as a set of sequential pages.
            status (capo_deadline.types.budget_status.BudgetStatus, optional): The status to list for the budgets.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.list_budgets_request.ListBudgetsRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.list_budgets_response.ListBudgetsResponse"
        ]:
            import capo_deadline._operations.deadline.list_budgets

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.list_budgets.async_list_budgets(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_deadline.types.list_budgets_response.ListBudgetsResponse",
        ) -> dict[str, Any]:
            import capo_deadline.types.list_budgets_response

            return capo_deadline.types.list_budgets_response._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListBudgets", redact_output=_redact_output),
        )
        input_: capo_deadline.types.list_budgets_request.ListBudgetsRequest = {
            "farm_id": farm_id
        }
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results
        if status is not None:
            input_["status"] = status

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_budgets(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
        status: Optional["capo_deadline.types.budget_status.BudgetStatus"] = None,
    ) -> "AsyncIterator[capo_deadline.types.budget_summary.BudgetSummary]":
        _token = next_token
        while True:
            _response = await self.list_budgets(
                config_overrides=config_overrides,
                farm_id=farm_id,
                next_token=_token,
                max_results=max_results,
                status=status,
            )
            _page = _resolve_path(_response, ("budgets",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def create_fleet(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        display_name: "capo_deadline.types.resource_name.ResourceName",
        role_arn: "capo_deadline.types.iam_role_arn.IamRoleArn",
        max_worker_count: "capo_deadline.types.min_zero_max_integer.MinZeroMaxInteger",
        configuration: "capo_deadline.types.fleet_configuration.FleetConfiguration",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        client_token: Optional["capo_deadline.types.client_token.ClientToken"] = None,
        description: Optional["capo_deadline.types.description.Description"] = None,
        min_worker_count: Optional[
            "capo_deadline.types.min_zero_max_integer.MinZeroMaxInteger"
        ] = None,
        tags: Optional["capo_deadline.types.tags.Tags"] = None,
        host_configuration: Optional[
            "capo_deadline.types.host_configuration.HostConfiguration"
        ] = None,
    ) -> "capo_deadline.types.create_fleet_response.CreateFleetResponse":
        """Creates a fleet. Fleets gather information relating to compute, or capacity, for renders within your farms. You can choose to manage your own capacity or opt to have fleets fully managed by Deadline Cloud.

        Args:
            farm_id (str): The farm ID of the farm to connect to the fleet.
            client_token (str, optional): The unique token which the server uses to recognize retries of the same request.
            display_name (str): <p>The display name of the fleet.</p> <important> <p>This field can store any content. Escape or encode this content before displaying it on a webpage or any other system that might interpret the content of this field.</p> </important>
            description (str, optional): <p>The description of the fleet.</p> <important> <p>This field can store any content. Escape or encode this content before displaying it on a webpage or any other system that might interpret the content of this field.</p> </important>
            role_arn (str): The IAM role ARN for the role that the fleet's workers will use.
            min_worker_count (int, optional): The minimum number of workers for the fleet.
            max_worker_count (int): The maximum number of workers for the fleet. Deadline Cloud limits the number of workers to less than or equal to the fleet's maximum worker count. The service maintains eventual consistency for the worker count. If you make multiple rapid calls to <code>CreateWorker</code> before the field updates, you might exceed your fleet's maximum worker count. For example, if your <code>maxWorkerCount</code> is 10 and you currently have 9 workers, making two quick <code>CreateWorker</code> calls might successfully create 2 workers instead of 1, resulting in 11 total workers.
            configuration (capo_deadline.types.fleet_configuration.FleetConfiguration): The configuration settings for the fleet. Customer managed fleets are self-managed. Service managed Amazon EC2 fleets are managed by Deadline Cloud.
            tags (dict[str, str], optional): Each tag consists of a tag key and a tag value. Tag keys and values are both required, but tag values can be empty strings.
            host_configuration (capo_deadline.types.host_configuration.HostConfiguration, optional): Provides a script that runs as a worker is starting up that you can use to provide additional configuration for workers in your fleet.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: You exceeded your service quota. Service quotas, also referred to as limits, are the maximum number of service resources or operations for your Amazon Web Services account.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.create_fleet_request.CreateFleetRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.create_fleet_response.CreateFleetResponse"
        ]:
            import capo_deadline._operations.deadline.create_fleet

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.create_fleet.async_create_fleet(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_deadline.types.create_fleet_request.CreateFleetRequest",
        ) -> dict[str, Any]:
            import capo_deadline.types.create_fleet_request

            return capo_deadline.types.create_fleet_request._redact_sensitive(input_)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateFleet", redact_input=_redact_input),
        )
        input_: capo_deadline.types.create_fleet_request.CreateFleetRequest = {
            "farm_id": farm_id,
            "display_name": display_name,
            "role_arn": role_arn,
            "max_worker_count": max_worker_count,
            "configuration": configuration,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if description is not None:
            input_["description"] = description
        if min_worker_count is not None:
            input_["min_worker_count"] = min_worker_count
        if tags is not None:
            input_["tags"] = tags
        if host_configuration is not None:
            input_["host_configuration"] = host_configuration

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_fleet(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        fleet_id: "capo_deadline.types.fleet_id.FleetId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.get_fleet_response.GetFleetResponse":
        """Get a fleet.

        Args:
            farm_id (str): The farm ID of the farm in the fleet.
            fleet_id (str): The fleet ID of the fleet to get.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.get_fleet_request.GetFleetRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.get_fleet_response.GetFleetResponse"
        ]:
            import capo_deadline._operations.deadline.get_fleet

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.get_fleet.async_get_fleet(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_deadline.types.get_fleet_response.GetFleetResponse",
        ) -> dict[str, Any]:
            import capo_deadline.types.get_fleet_response

            return capo_deadline.types.get_fleet_response._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetFleet", redact_output=_redact_output)
        )
        input_: capo_deadline.types.get_fleet_request.GetFleetRequest = {
            "farm_id": farm_id,
            "fleet_id": fleet_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def wait_until_fleet_active(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        fleet_id: "capo_deadline.types.fleet_id.FleetId",
        max_wait_time: float,
        min_delay: float = 5,
        max_delay: float = 900,
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.get_fleet_response.GetFleetResponse":
        """Wait until a Fleet is activated. Use this after invoking CreateFleet or UpdateFleet.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            farm_id (str): The farm ID of the farm in the fleet.
            fleet_id (str): The fleet ID of the fleet to get.
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_deadline.types.get_fleet_response.GetFleetResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_fleet(  # noqa: F841
                    config_overrides=config_overrides,
                    farm_id=farm_id,
                    fleet_id=fleet_id,
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "ACTIVE"
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "CREATE_FAILED"
            ):
                raise WaiterFailedError(
                    "fleet_active",
                    "output status stringEquals CREATE_FAILED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "UPDATE_FAILED"
            ):
                raise WaiterFailedError(
                    "fleet_active",
                    "output status stringEquals UPDATE_FAILED (state=failure)",
                )
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("fleet_active", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def update_fleet(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        fleet_id: "capo_deadline.types.fleet_id.FleetId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        client_token: Optional["capo_deadline.types.client_token.ClientToken"] = None,
        display_name: Optional["capo_deadline.types.resource_name.ResourceName"] = None,
        description: Optional["capo_deadline.types.description.Description"] = None,
        role_arn: Optional["capo_deadline.types.iam_role_arn.IamRoleArn"] = None,
        min_worker_count: Optional[
            "capo_deadline.types.min_zero_max_integer.MinZeroMaxInteger"
        ] = None,
        max_worker_count: Optional[
            "capo_deadline.types.min_zero_max_integer.MinZeroMaxInteger"
        ] = None,
        configuration: Optional[
            "capo_deadline.types.fleet_configuration.FleetConfiguration"
        ] = None,
        host_configuration: Optional[
            "capo_deadline.types.host_configuration.HostConfiguration"
        ] = None,
    ) -> "capo_deadline.types.update_fleet_response.UpdateFleetResponse":
        """<p>Updates a fleet.</p> <note> <p>Workers that are running when you call <code>UpdateFleet</code> keep the instance type and capabilities that they launched with until they scale in. Deadline Cloud can schedule jobs that you submit after the update on these existing workers, so the new configuration might not take effect immediately. To make sure that all workers use the new configuration, set <code>maxWorkerCount</code> to 0, use the <code>ListWorkers</code> operation to confirm that the fleet has no workers, and then restore <code>maxWorkerCount</code>.</p> </note>

        Args:
            farm_id (str): The farm ID to update.
            fleet_id (str): The fleet ID to update.
            client_token (str, optional): The unique token which the server uses to recognize retries of the same request.
            display_name (str, optional): <p>The display name of the fleet to update.</p> <important> <p>This field can store any content. Escape or encode this content before displaying it on a webpage or any other system that might interpret the content of this field.</p> </important>
            description (str, optional): <p>The description of the fleet to update.</p> <important> <p>This field can store any content. Escape or encode this content before displaying it on a webpage or any other system that might interpret the content of this field.</p> </important>
            role_arn (str, optional): The IAM role ARN that the fleet's workers assume while running jobs.
            min_worker_count (int, optional): The minimum number of workers in the fleet.
            max_worker_count (int, optional): The maximum number of workers in the fleet. Deadline Cloud limits the number of workers to less than or equal to the fleet's maximum worker count. The service maintains eventual consistency for the worker count. If you make multiple rapid calls to <code>CreateWorker</code> before the field updates, you might exceed your fleet's maximum worker count. For example, if your <code>maxWorkerCount</code> is 10 and you currently have 9 workers, making two quick <code>CreateWorker</code> calls might successfully create 2 workers instead of 1, resulting in 11 total workers.
            configuration (capo_deadline.types.fleet_configuration.FleetConfiguration, optional): The fleet configuration to update. The new configuration replaces the existing one, so include every setting you want to keep. Settings that you omit revert to their defaults.
            host_configuration (capo_deadline.types.host_configuration.HostConfiguration, optional): Provides a script that runs as a worker is starting up that you can use to provide additional configuration for workers in your fleet.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: You exceeded your service quota. Service quotas, also referred to as limits, are the maximum number of service resources or operations for your Amazon Web Services account.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.update_fleet_request.UpdateFleetRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.update_fleet_response.UpdateFleetResponse"
        ]:
            import capo_deadline._operations.deadline.update_fleet

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.update_fleet.async_update_fleet(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_deadline.types.update_fleet_request.UpdateFleetRequest",
        ) -> dict[str, Any]:
            import capo_deadline.types.update_fleet_request

            return capo_deadline.types.update_fleet_request._redact_sensitive(input_)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("UpdateFleet", redact_input=_redact_input),
        )
        input_: capo_deadline.types.update_fleet_request.UpdateFleetRequest = {
            "farm_id": farm_id,
            "fleet_id": fleet_id,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if display_name is not None:
            input_["display_name"] = display_name
        if description is not None:
            input_["description"] = description
        if role_arn is not None:
            input_["role_arn"] = role_arn
        if min_worker_count is not None:
            input_["min_worker_count"] = min_worker_count
        if max_worker_count is not None:
            input_["max_worker_count"] = max_worker_count
        if configuration is not None:
            input_["configuration"] = configuration
        if host_configuration is not None:
            input_["host_configuration"] = host_configuration

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_fleet(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        fleet_id: "capo_deadline.types.fleet_id.FleetId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        client_token: Optional["capo_deadline.types.client_token.ClientToken"] = None,
    ) -> "capo_deadline.types.delete_fleet_response.DeleteFleetResponse":
        """Deletes a fleet.

        Args:
            farm_id (str): The farm ID of the farm to remove from the fleet.
            fleet_id (str): The fleet ID of the fleet to delete.
            client_token (str, optional): The unique token which the server uses to recognize retries of the same request.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.conflict_exception.ConflictException: Your request has conflicting operations. This can occur if you're trying to perform more than one operation on the same resource at the same time.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.delete_fleet_request.DeleteFleetRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.delete_fleet_response.DeleteFleetResponse"
        ]:
            import capo_deadline._operations.deadline.delete_fleet

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.delete_fleet.async_delete_fleet(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteFleet")
        )
        input_: capo_deadline.types.delete_fleet_request.DeleteFleetRequest = {
            "farm_id": farm_id,
            "fleet_id": fleet_id,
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

    async def list_fleets(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
        principal_id: Optional[
            "capo_deadline.types.identity_center_principal_id.IdentityCenterPrincipalId"
        ] = None,
        display_name: Optional["capo_deadline.types.resource_name.ResourceName"] = None,
        status: Optional["capo_deadline.types.fleet_status.FleetStatus"] = None,
    ) -> "capo_deadline.types.list_fleets_response.ListFleetsResponse":
        """Lists fleets.

        Args:
            farm_id (str): The farm ID of the fleets.
            next_token (str, optional): The token for the next set of results, or <code>null</code> to start from the beginning.
            max_results (int, optional): The maximum number of results to return. Use this parameter with <code>NextToken</code> to get results as a set of sequential pages.
            principal_id (str, optional): The principal ID of the members to include in the fleet.
            display_name (str, optional): <p>The display names of a list of fleets.</p> <important> <p>This field can store any content. Escape or encode this content before displaying it on a webpage or any other system that might interpret the content of this field.</p> </important>
            status (capo_deadline.types.fleet_status.FleetStatus, optional): The status of the fleet.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.list_fleets_request.ListFleetsRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.list_fleets_response.ListFleetsResponse"
        ]:
            import capo_deadline._operations.deadline.list_fleets

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.list_fleets.async_list_fleets(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListFleets")
        )
        input_: capo_deadline.types.list_fleets_request.ListFleetsRequest = {
            "farm_id": farm_id
        }
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results
        if principal_id is not None:
            input_["principal_id"] = principal_id
        if display_name is not None:
            input_["display_name"] = display_name
        if status is not None:
            input_["status"] = status

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_fleets(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
        principal_id: Optional[
            "capo_deadline.types.identity_center_principal_id.IdentityCenterPrincipalId"
        ] = None,
        display_name: Optional["capo_deadline.types.resource_name.ResourceName"] = None,
        status: Optional["capo_deadline.types.fleet_status.FleetStatus"] = None,
    ) -> "AsyncIterator[capo_deadline.types.fleet_summary.FleetSummary]":
        _token = next_token
        while True:
            _response = await self.list_fleets(
                config_overrides=config_overrides,
                farm_id=farm_id,
                next_token=_token,
                max_results=max_results,
                principal_id=principal_id,
                display_name=display_name,
                status=status,
            )
            _page = _resolve_path(_response, ("fleets",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def associate_member_to_fleet(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        fleet_id: "capo_deadline.types.fleet_id.FleetId",
        principal_type: "capo_deadline.types.deadline_principal_type.DeadlinePrincipalType",
        identity_store_id: "capo_deadline.types.identity_store_id.IdentityStoreId",
        membership_level: "capo_deadline.types.membership_level.MembershipLevel",
        principal_id: "capo_deadline.types.identity_center_principal_id.IdentityCenterPrincipalId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        identity_center_region: Optional["capo_deadline.types.region.Region"] = None,
    ) -> "capo_deadline.types.associate_member_to_fleet_response.AssociateMemberToFleetResponse":
        """Assigns a fleet membership level to a member.

        Args:
            farm_id (str): The farm ID of the fleet to associate with the member.
            fleet_id (str): The ID of the fleet to associate with a member.
            principal_type (capo_deadline.types.deadline_principal_type.DeadlinePrincipalType): The member's principal type to associate with the fleet.
            identity_store_id (str): The member's identity store ID to associate with the fleet.
            membership_level (capo_deadline.types.membership_level.MembershipLevel): The principal's membership level for the associated fleet.
            principal_id (str): The member's principal ID to associate with a fleet.
            identity_center_region (str, optional): The Region of the IAM Identity Center instance. If not provided, the service defaults to the Region of the farm.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: You exceeded your service quota. Service quotas, also referred to as limits, are the maximum number of service resources or operations for your Amazon Web Services account.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.associate_member_to_fleet_request.AssociateMemberToFleetRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.associate_member_to_fleet_response.AssociateMemberToFleetResponse"
        ]:
            import capo_deadline._operations.deadline.associate_member_to_fleet

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.associate_member_to_fleet.async_associate_member_to_fleet(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateMemberToFleet")
        )
        input_: capo_deadline.types.associate_member_to_fleet_request.AssociateMemberToFleetRequest = {
            "farm_id": farm_id,
            "fleet_id": fleet_id,
            "principal_type": principal_type,
            "identity_store_id": identity_store_id,
            "membership_level": membership_level,
            "principal_id": principal_id,
        }
        if identity_center_region is not None:
            input_["identity_center_region"] = identity_center_region

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def assume_fleet_role_for_read(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        fleet_id: "capo_deadline.types.fleet_id.FleetId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.assume_fleet_role_for_read_response.AssumeFleetRoleForReadResponse":
        """Get Amazon Web Services credentials from the fleet role. The IAM permissions of the credentials are scoped down to have read-only access.

        Args:
            farm_id (str): The farm ID for the fleet's farm.
            fleet_id (str): The fleet ID.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.assume_fleet_role_for_read_request.AssumeFleetRoleForReadRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.assume_fleet_role_for_read_response.AssumeFleetRoleForReadResponse"
        ]:
            import capo_deadline._operations.deadline.assume_fleet_role_for_read

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.assume_fleet_role_for_read.async_assume_fleet_role_for_read(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssumeFleetRoleForRead")
        )
        input_: capo_deadline.types.assume_fleet_role_for_read_request.AssumeFleetRoleForReadRequest = {
            "farm_id": farm_id,
            "fleet_id": fleet_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disassociate_member_from_fleet(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        fleet_id: "capo_deadline.types.fleet_id.FleetId",
        principal_id: "capo_deadline.types.identity_center_principal_id.IdentityCenterPrincipalId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.disassociate_member_from_fleet_response.DisassociateMemberFromFleetResponse":
        """Disassociates a member from a fleet.

        Args:
            farm_id (str): The farm ID of the fleet to disassociate a member from.
            fleet_id (str): The fleet ID of the fleet to from which to disassociate a member.
            principal_id (str): A member's principal ID to disassociate from a fleet.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.conflict_exception.ConflictException: Your request has conflicting operations. This can occur if you're trying to perform more than one operation on the same resource at the same time.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.disassociate_member_from_fleet_request.DisassociateMemberFromFleetRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.disassociate_member_from_fleet_response.DisassociateMemberFromFleetResponse"
        ]:
            import capo_deadline._operations.deadline.disassociate_member_from_fleet

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.disassociate_member_from_fleet.async_disassociate_member_from_fleet(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateMemberFromFleet")
        )
        input_: capo_deadline.types.disassociate_member_from_fleet_request.DisassociateMemberFromFleetRequest = {
            "farm_id": farm_id,
            "fleet_id": fleet_id,
            "principal_id": principal_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_fleet_members(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        fleet_id: "capo_deadline.types.fleet_id.FleetId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
    ) -> "capo_deadline.types.list_fleet_members_response.ListFleetMembersResponse":
        """Lists fleet members.

        Args:
            farm_id (str): The farm ID of the fleet.
            fleet_id (str): The fleet ID to include on the list.
            next_token (str, optional): The token for the next set of results, or <code>null</code> to start from the beginning.
            max_results (int, optional): The maximum number of results to return. Use this parameter with <code>NextToken</code> to get results as a set of sequential pages.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.list_fleet_members_request.ListFleetMembersRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.list_fleet_members_response.ListFleetMembersResponse"
        ]:
            import capo_deadline._operations.deadline.list_fleet_members

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.list_fleet_members.async_list_fleet_members(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListFleetMembers")
        )
        input_: capo_deadline.types.list_fleet_members_request.ListFleetMembersRequest = {
            "farm_id": farm_id,
            "fleet_id": fleet_id,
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

    async def iter_list_fleet_members(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        fleet_id: "capo_deadline.types.fleet_id.FleetId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_deadline.types.fleet_member.FleetMember]":
        _token = next_token
        while True:
            _response = await self.list_fleet_members(
                config_overrides=config_overrides,
                farm_id=farm_id,
                fleet_id=fleet_id,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("members",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_volume(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        fleet_id: "capo_deadline.types.fleet_id.FleetId",
        volume_id: "capo_deadline.types.volume_id.VolumeId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.get_volume_response.GetVolumeResponse":
        """Gets a persistent volume.

        Args:
            farm_id (str): The farm ID of the farm that contains the fleet.
            fleet_id (str): The fleet ID of the fleet that contains the volume.
            volume_id (str): The volume ID of the volume to retrieve.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get a volume

            >>> await client.get_volume(farm_id='farm-1234567890abcdef1234567890abcdef', fleet_id='fleet-1234567890abcdef1234567890abcdef', volume_id='volume-1234567890abcdef1234567890abcdef')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.get_volume_request.GetVolumeRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.get_volume_response.GetVolumeResponse"
        ]:
            import capo_deadline._operations.deadline.get_volume

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.get_volume.async_get_volume(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetVolume")
        )
        input_: capo_deadline.types.get_volume_request.GetVolumeRequest = {
            "farm_id": farm_id,
            "fleet_id": fleet_id,
            "volume_id": volume_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_volume(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        fleet_id: "capo_deadline.types.fleet_id.FleetId",
        volume_id: "capo_deadline.types.volume_id.VolumeId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.delete_volume_response.DeleteVolumeResponse":
        """Deletes a persistent volume.

        Args:
            farm_id (str): The farm ID of the farm that contains the fleet.
            fleet_id (str): The fleet ID of the fleet that contains the volume.
            volume_id (str): The volume ID of the volume to delete.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.conflict_exception.ConflictException: Your request has conflicting operations. This can occur if you're trying to perform more than one operation on the same resource at the same time.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete a volume

            >>> await client.delete_volume(farm_id='farm-1234567890abcdef1234567890abcdef', fleet_id='fleet-1234567890abcdef1234567890abcdef', volume_id='volume-1234567890abcdef1234567890abcdef')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.delete_volume_request.DeleteVolumeRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.delete_volume_response.DeleteVolumeResponse"
        ]:
            import capo_deadline._operations.deadline.delete_volume

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.delete_volume.async_delete_volume(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteVolume")
        )
        input_: capo_deadline.types.delete_volume_request.DeleteVolumeRequest = {
            "farm_id": farm_id,
            "fleet_id": fleet_id,
            "volume_id": volume_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_volumes(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        fleet_id: "capo_deadline.types.fleet_id.FleetId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
    ) -> "capo_deadline.types.list_volumes_response.ListVolumesResponse":
        """Lists the persistent volumes in a fleet.

        Args:
            farm_id (str): The farm ID of the farm that contains the fleet.
            fleet_id (str): The fleet ID of the fleet that contains the volumes.
            next_token (str, optional): The token for the next set of results, or <code>null</code> to start from the beginning.
            max_results (int, optional): The maximum number of results to return. Use this parameter with <code>NextToken</code> to get results as a set of sequential pages.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List volumes for a fleet

            >>> await client.list_volumes(farm_id='farm-1234567890abcdef1234567890abcdef', fleet_id='fleet-1234567890abcdef1234567890abcdef')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.list_volumes_request.ListVolumesRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.list_volumes_response.ListVolumesResponse"
        ]:
            import capo_deadline._operations.deadline.list_volumes

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.list_volumes.async_list_volumes(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListVolumes")
        )
        input_: capo_deadline.types.list_volumes_request.ListVolumesRequest = {
            "farm_id": farm_id,
            "fleet_id": fleet_id,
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

    async def iter_list_volumes(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        fleet_id: "capo_deadline.types.fleet_id.FleetId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_deadline.types.volume_summary.VolumeSummary]":
        _token = next_token
        while True:
            _response = await self.list_volumes(
                config_overrides=config_overrides,
                farm_id=farm_id,
                fleet_id=fleet_id,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("volumes",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def create_worker(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        fleet_id: "capo_deadline.types.fleet_id.FleetId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        host_properties: Optional[
            "capo_deadline.types.host_properties_request.HostPropertiesRequest"
        ] = None,
        client_token: Optional["capo_deadline.types.client_token.ClientToken"] = None,
        tags: Optional["capo_deadline.types.tags.Tags"] = None,
    ) -> "capo_deadline.types.create_worker_response.CreateWorkerResponse":
        """<p>Creates a worker. A worker tells your instance how much processing power (vCPU), and memory (GiB) you'll need to assemble the digital assets held within a particular instance. You can specify certain instance types to use, or let the worker know which instances types to exclude.</p> <p>Deadline Cloud limits the number of workers to less than or equal to the fleet's maximum worker count. The service maintains eventual consistency for the worker count. If you make multiple rapid calls to <code>CreateWorker</code> before the field updates, you might exceed your fleet's maximum worker count. For example, if your <code>maxWorkerCount</code> is 10 and you currently have 9 workers, making two quick <code>CreateWorker</code> calls might successfully create 2 workers instead of 1, resulting in 11 total workers.</p>

        Args:
            farm_id (str): The farm ID of the farm to connect to the worker.
            fleet_id (str): The fleet ID to connect to the worker.
            host_properties (capo_deadline.types.host_properties_request.HostPropertiesRequest, optional): The IP address and host name of the worker.
            client_token (str, optional): The unique token which the server uses to recognize retries of the same request.
            tags (dict[str, str], optional): Each tag consists of a tag key and a tag value. Tag keys and values are both required, but tag values can be empty strings.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.conflict_exception.ConflictException: Your request has conflicting operations. This can occur if you're trying to perform more than one operation on the same resource at the same time.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.create_worker_request.CreateWorkerRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.create_worker_response.CreateWorkerResponse"
        ]:
            import capo_deadline._operations.deadline.create_worker

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.create_worker.async_create_worker(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateWorker")
        )
        input_: capo_deadline.types.create_worker_request.CreateWorkerRequest = {
            "farm_id": farm_id,
            "fleet_id": fleet_id,
        }
        if host_properties is not None:
            input_["host_properties"] = host_properties
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_worker(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        fleet_id: "capo_deadline.types.fleet_id.FleetId",
        worker_id: "capo_deadline.types.worker_id.WorkerId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.get_worker_response.GetWorkerResponse":
        """Gets a worker.

        Args:
            farm_id (str): The farm ID for the worker.
            fleet_id (str): The fleet ID of the worker.
            worker_id (str): The worker ID.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.get_worker_request.GetWorkerRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.get_worker_response.GetWorkerResponse"
        ]:
            import capo_deadline._operations.deadline.get_worker

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.get_worker.async_get_worker(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetWorker")
        )
        input_: capo_deadline.types.get_worker_request.GetWorkerRequest = {
            "farm_id": farm_id,
            "fleet_id": fleet_id,
            "worker_id": worker_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_worker(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        fleet_id: "capo_deadline.types.fleet_id.FleetId",
        worker_id: "capo_deadline.types.worker_id.WorkerId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        status: Optional[
            "capo_deadline.types.updated_worker_status.UpdatedWorkerStatus"
        ] = None,
        capabilities: Optional[
            "capo_deadline.types.worker_capabilities.WorkerCapabilities"
        ] = None,
        host_properties: Optional[
            "capo_deadline.types.host_properties_request.HostPropertiesRequest"
        ] = None,
    ) -> "capo_deadline.types.update_worker_response.UpdateWorkerResponse":
        """Updates a worker.

        Args:
            farm_id (str): The farm ID to update.
            fleet_id (str): The fleet ID to update.
            worker_id (str): The worker ID to update.
            status (capo_deadline.types.updated_worker_status.UpdatedWorkerStatus, optional): The worker status to update.
            capabilities (capo_deadline.types.worker_capabilities.WorkerCapabilities, optional): The worker capabilities to update.
            host_properties (capo_deadline.types.host_properties_request.HostPropertiesRequest, optional): The host properties to update.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.conflict_exception.ConflictException: Your request has conflicting operations. This can occur if you're trying to perform more than one operation on the same resource at the same time.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.update_worker_request.UpdateWorkerRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.update_worker_response.UpdateWorkerResponse"
        ]:
            import capo_deadline._operations.deadline.update_worker

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.update_worker.async_update_worker(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_deadline.types.update_worker_response.UpdateWorkerResponse",
        ) -> dict[str, Any]:
            import capo_deadline.types.update_worker_response

            return capo_deadline.types.update_worker_response._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("UpdateWorker", redact_output=_redact_output),
        )
        input_: capo_deadline.types.update_worker_request.UpdateWorkerRequest = {
            "farm_id": farm_id,
            "fleet_id": fleet_id,
            "worker_id": worker_id,
        }
        if status is not None:
            input_["status"] = status
        if capabilities is not None:
            input_["capabilities"] = capabilities
        if host_properties is not None:
            input_["host_properties"] = host_properties

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_worker(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        fleet_id: "capo_deadline.types.fleet_id.FleetId",
        worker_id: "capo_deadline.types.worker_id.WorkerId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.delete_worker_response.DeleteWorkerResponse":
        """Deletes a worker.

        Args:
            farm_id (str): The farm ID of the worker to delete.
            fleet_id (str): The fleet ID of the worker to delete.
            worker_id (str): The worker ID of the worker to delete.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.conflict_exception.ConflictException: Your request has conflicting operations. This can occur if you're trying to perform more than one operation on the same resource at the same time.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.delete_worker_request.DeleteWorkerRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.delete_worker_response.DeleteWorkerResponse"
        ]:
            import capo_deadline._operations.deadline.delete_worker

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.delete_worker.async_delete_worker(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteWorker")
        )
        input_: capo_deadline.types.delete_worker_request.DeleteWorkerRequest = {
            "farm_id": farm_id,
            "fleet_id": fleet_id,
            "worker_id": worker_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_workers(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        fleet_id: "capo_deadline.types.fleet_id.FleetId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
    ) -> "capo_deadline.types.list_workers_response.ListWorkersResponse":
        """Lists workers.

        Args:
            farm_id (str): The farm ID connected to the workers.
            fleet_id (str): The fleet ID of the workers.
            next_token (str, optional): The token for the next set of results, or <code>null</code> to start from the beginning.
            max_results (int, optional): The maximum number of results to return. Use this parameter with <code>NextToken</code> to get results as a set of sequential pages.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.list_workers_request.ListWorkersRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.list_workers_response.ListWorkersResponse"
        ]:
            import capo_deadline._operations.deadline.list_workers

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.list_workers.async_list_workers(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListWorkers")
        )
        input_: capo_deadline.types.list_workers_request.ListWorkersRequest = {
            "farm_id": farm_id,
            "fleet_id": fleet_id,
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

    async def iter_list_workers(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        fleet_id: "capo_deadline.types.fleet_id.FleetId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_deadline.types.worker_summary.WorkerSummary]":
        _token = next_token
        while True:
            _response = await self.list_workers(
                config_overrides=config_overrides,
                farm_id=farm_id,
                fleet_id=fleet_id,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("workers",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def assume_fleet_role_for_worker(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        fleet_id: "capo_deadline.types.fleet_id.FleetId",
        worker_id: "capo_deadline.types.worker_id.WorkerId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.assume_fleet_role_for_worker_response.AssumeFleetRoleForWorkerResponse":
        """Get credentials from the fleet role for a worker.

        Args:
            farm_id (str): The farm ID for the fleet's farm.
            fleet_id (str): The fleet ID that contains the worker.
            worker_id (str): The ID of the worker assuming the fleet role.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.conflict_exception.ConflictException: Your request has conflicting operations. This can occur if you're trying to perform more than one operation on the same resource at the same time.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.assume_fleet_role_for_worker_request.AssumeFleetRoleForWorkerRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.assume_fleet_role_for_worker_response.AssumeFleetRoleForWorkerResponse"
        ]:
            import capo_deadline._operations.deadline.assume_fleet_role_for_worker

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.assume_fleet_role_for_worker.async_assume_fleet_role_for_worker(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssumeFleetRoleForWorker")
        )
        input_: capo_deadline.types.assume_fleet_role_for_worker_request.AssumeFleetRoleForWorkerRequest = {
            "farm_id": farm_id,
            "fleet_id": fleet_id,
            "worker_id": worker_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def assume_queue_role_for_worker(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        fleet_id: "capo_deadline.types.fleet_id.FleetId",
        worker_id: "capo_deadline.types.worker_id.WorkerId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.assume_queue_role_for_worker_response.AssumeQueueRoleForWorkerResponse":
        """Allows a worker to assume a queue role.

        Args:
            farm_id (str): The farm ID of the worker assuming the queue role.
            fleet_id (str): The fleet ID of the worker assuming the queue role.
            worker_id (str): The worker ID of the worker assuming the queue role.
            queue_id (str): The queue ID of the worker assuming the queue role.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.conflict_exception.ConflictException: Your request has conflicting operations. This can occur if you're trying to perform more than one operation on the same resource at the same time.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.assume_queue_role_for_worker_request.AssumeQueueRoleForWorkerRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.assume_queue_role_for_worker_response.AssumeQueueRoleForWorkerResponse"
        ]:
            import capo_deadline._operations.deadline.assume_queue_role_for_worker

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.assume_queue_role_for_worker.async_assume_queue_role_for_worker(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssumeQueueRoleForWorker")
        )
        input_: capo_deadline.types.assume_queue_role_for_worker_request.AssumeQueueRoleForWorkerRequest = {
            "farm_id": farm_id,
            "fleet_id": fleet_id,
            "worker_id": worker_id,
            "queue_id": queue_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def batch_get_job_entity(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        fleet_id: "capo_deadline.types.fleet_id.FleetId",
        worker_id: "capo_deadline.types.worker_id.WorkerId",
        identifiers: "capo_deadline.types.job_entity_identifiers.JobEntityIdentifiers",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.batch_get_job_entity_response.BatchGetJobEntityResponse":
        """Get batched job details for a worker.

        Args:
            farm_id (str): The farm ID of the worker that's fetching job details. The worker must have an assignment on a job to fetch job details.
            fleet_id (str): The fleet ID of the worker that's fetching job details. The worker must have an assignment on a job to fetch job details.
            worker_id (str): The worker ID of the worker containing the job details to get.
            identifiers (list[capo_deadline.types.job_entity_identifiers_union.JobEntityIdentifiersUnion]): The job identifiers to include within the job entity batch details.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.batch_get_job_entity_request.BatchGetJobEntityRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.batch_get_job_entity_response.BatchGetJobEntityResponse"
        ]:
            import capo_deadline._operations.deadline.batch_get_job_entity

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.batch_get_job_entity.async_batch_get_job_entity(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_deadline.types.batch_get_job_entity_response.BatchGetJobEntityResponse",
        ) -> dict[str, Any]:
            import capo_deadline.types.batch_get_job_entity_response

            return capo_deadline.types.batch_get_job_entity_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("BatchGetJobEntity", redact_output=_redact_output),
        )
        input_: capo_deadline.types.batch_get_job_entity_request.BatchGetJobEntityRequest = {
            "farm_id": farm_id,
            "fleet_id": fleet_id,
            "worker_id": worker_id,
            "identifiers": identifiers,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_sessions_for_worker(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        fleet_id: "capo_deadline.types.fleet_id.FleetId",
        worker_id: "capo_deadline.types.worker_id.WorkerId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
    ) -> "capo_deadline.types.list_sessions_for_worker_response.ListSessionsForWorkerResponse":
        """Lists sessions for a worker.

        Args:
            farm_id (str): The farm ID for the session.
            fleet_id (str): The fleet ID for the session.
            worker_id (str): The worker ID for the session.
            next_token (str, optional): The token for the next set of results, or <code>null</code> to start from the beginning.
            max_results (int, optional): The maximum number of results to return. Use this parameter with <code>NextToken</code> to get results as a set of sequential pages.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.list_sessions_for_worker_request.ListSessionsForWorkerRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.list_sessions_for_worker_response.ListSessionsForWorkerResponse"
        ]:
            import capo_deadline._operations.deadline.list_sessions_for_worker

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.list_sessions_for_worker.async_list_sessions_for_worker(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListSessionsForWorker")
        )
        input_: capo_deadline.types.list_sessions_for_worker_request.ListSessionsForWorkerRequest = {
            "farm_id": farm_id,
            "fleet_id": fleet_id,
            "worker_id": worker_id,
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

    async def iter_list_sessions_for_worker(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        fleet_id: "capo_deadline.types.fleet_id.FleetId",
        worker_id: "capo_deadline.types.worker_id.WorkerId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
    ) -> (
        "AsyncIterator[capo_deadline.types.worker_session_summary.WorkerSessionSummary]"
    ):
        _token = next_token
        while True:
            _response = await self.list_sessions_for_worker(
                config_overrides=config_overrides,
                farm_id=farm_id,
                fleet_id=fleet_id,
                worker_id=worker_id,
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

    async def update_worker_schedule(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        fleet_id: "capo_deadline.types.fleet_id.FleetId",
        worker_id: "capo_deadline.types.worker_id.WorkerId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        updated_session_actions: Optional[
            "capo_deadline.types.updated_session_actions.UpdatedSessionActions"
        ] = None,
    ) -> "capo_deadline.types.update_worker_schedule_response.UpdateWorkerScheduleResponse":
        """Updates the schedule for a worker.

        Args:
            farm_id (str): The farm ID to update.
            fleet_id (str): The fleet ID to update.
            worker_id (str): The worker ID to update.
            updated_session_actions (dict[str, capo_deadline.types.updated_session_action_info.UpdatedSessionActionInfo], optional): The session actions associated with the worker schedule to update.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.conflict_exception.ConflictException: Your request has conflicting operations. This can occur if you're trying to perform more than one operation on the same resource at the same time.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.update_worker_schedule_request.UpdateWorkerScheduleRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.update_worker_schedule_response.UpdateWorkerScheduleResponse"
        ]:
            import capo_deadline._operations.deadline.update_worker_schedule

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.update_worker_schedule.async_update_worker_schedule(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_deadline.types.update_worker_schedule_request.UpdateWorkerScheduleRequest",
        ) -> dict[str, Any]:
            import capo_deadline.types.update_worker_schedule_request

            return capo_deadline.types.update_worker_schedule_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_deadline.types.update_worker_schedule_response.UpdateWorkerScheduleResponse",
        ) -> dict[str, Any]:
            import capo_deadline.types.update_worker_schedule_response

            return (
                capo_deadline.types.update_worker_schedule_response._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "UpdateWorkerSchedule",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_deadline.types.update_worker_schedule_request.UpdateWorkerScheduleRequest = {
            "farm_id": farm_id,
            "fleet_id": fleet_id,
            "worker_id": worker_id,
        }
        if updated_session_actions is not None:
            input_["updated_session_actions"] = updated_session_actions

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_queue(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        display_name: "capo_deadline.types.resource_name.ResourceName",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        client_token: Optional["capo_deadline.types.client_token.ClientToken"] = None,
        description: Optional["capo_deadline.types.description.Description"] = None,
        default_budget_action: Optional[
            "capo_deadline.types.default_queue_budget_action.DefaultQueueBudgetAction"
        ] = None,
        job_attachment_settings: Optional[
            "capo_deadline.types.job_attachment_settings.JobAttachmentSettings"
        ] = None,
        role_arn: Optional["capo_deadline.types.iam_role_arn.IamRoleArn"] = None,
        job_run_as_user: Optional[
            "capo_deadline.types.job_run_as_user.JobRunAsUser"
        ] = None,
        required_file_system_location_names: Optional[
            "capo_deadline.types.required_file_system_location_names.RequiredFileSystemLocationNames"
        ] = None,
        allowed_storage_profile_ids: Optional[
            "capo_deadline.types.allowed_storage_profile_ids.AllowedStorageProfileIds"
        ] = None,
        tags: Optional["capo_deadline.types.tags.Tags"] = None,
        scheduling_configuration: Optional[
            "capo_deadline.types.scheduling_configuration.SchedulingConfiguration"
        ] = None,
    ) -> "capo_deadline.types.create_queue_response.CreateQueueResponse":
        """Creates a queue to coordinate the order in which jobs run on a farm. A queue can also specify where to pull resources and indicate where to output completed jobs.

        Args:
            farm_id (str): The farm ID of the farm to connect to the queue.
            client_token (str, optional): The unique token which the server uses to recognize retries of the same request.
            display_name (str): <p>The display name of the queue.</p> <important> <p>This field can store any content. Escape or encode this content before displaying it on a webpage or any other system that might interpret the content of this field.</p> </important>
            description (str, optional): <p>The description of the queue.</p> <important> <p>This field can store any content. Escape or encode this content before displaying it on a webpage or any other system that might interpret the content of this field.</p> </important>
            default_budget_action (capo_deadline.types.default_queue_budget_action.DefaultQueueBudgetAction, optional): The default action to take on a queue if a budget isn't configured.
            job_attachment_settings (capo_deadline.types.job_attachment_settings.JobAttachmentSettings, optional): The job attachment settings for the queue. These are the Amazon S3 bucket name and the Amazon S3 prefix.
            role_arn (str, optional): The IAM role ARN that workers will use while running jobs for this queue.
            job_run_as_user (capo_deadline.types.job_run_as_user.JobRunAsUser, optional): The jobs in the queue run as the specified POSIX user.
            required_file_system_location_names (list[str], optional): The file system location name to include in the queue.
            allowed_storage_profile_ids (list[str], optional): The storage profile IDs to include in the queue.
            tags (dict[str, str], optional): Each tag consists of a tag key and a tag value. Tag keys and values are both required, but tag values can be empty strings.
            scheduling_configuration (capo_deadline.types.scheduling_configuration.SchedulingConfiguration, optional): The scheduling configuration for the queue. This configuration determines how workers are assigned to jobs in the queue. If not specified, the queue defaults to the <code>priorityFifo</code> scheduling configuration.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: You exceeded your service quota. Service quotas, also referred to as limits, are the maximum number of service resources or operations for your Amazon Web Services account.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.create_queue_request.CreateQueueRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.create_queue_response.CreateQueueResponse"
        ]:
            import capo_deadline._operations.deadline.create_queue

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.create_queue.async_create_queue(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_deadline.types.create_queue_request.CreateQueueRequest",
        ) -> dict[str, Any]:
            import capo_deadline.types.create_queue_request

            return capo_deadline.types.create_queue_request._redact_sensitive(input_)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateQueue", redact_input=_redact_input),
        )
        input_: capo_deadline.types.create_queue_request.CreateQueueRequest = {
            "farm_id": farm_id,
            "display_name": display_name,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if description is not None:
            input_["description"] = description
        if default_budget_action is not None:
            input_["default_budget_action"] = default_budget_action
        if job_attachment_settings is not None:
            input_["job_attachment_settings"] = job_attachment_settings
        if role_arn is not None:
            input_["role_arn"] = role_arn
        if job_run_as_user is not None:
            input_["job_run_as_user"] = job_run_as_user
        if required_file_system_location_names is not None:
            input_["required_file_system_location_names"] = (
                required_file_system_location_names
            )
        if allowed_storage_profile_ids is not None:
            input_["allowed_storage_profile_ids"] = allowed_storage_profile_ids
        if tags is not None:
            input_["tags"] = tags
        if scheduling_configuration is not None:
            input_["scheduling_configuration"] = scheduling_configuration

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_queue(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.get_queue_response.GetQueueResponse":
        """Gets a queue.

        Args:
            farm_id (str): The farm ID of the farm in the queue.
            queue_id (str): The queue ID for the queue to retrieve.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.get_queue_request.GetQueueRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.get_queue_response.GetQueueResponse"
        ]:
            import capo_deadline._operations.deadline.get_queue

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.get_queue.async_get_queue(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_deadline.types.get_queue_response.GetQueueResponse",
        ) -> dict[str, Any]:
            import capo_deadline.types.get_queue_response

            return capo_deadline.types.get_queue_response._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetQueue", redact_output=_redact_output)
        )
        input_: capo_deadline.types.get_queue_request.GetQueueRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def wait_until_queue_scheduling_blocked(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        max_wait_time: float,
        min_delay: float = 10,
        max_delay: float = 300,
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.get_queue_response.GetQueueResponse":
        """Wait for queue_scheduling_blocked.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            farm_id (str): The farm ID of the farm in the queue.
            queue_id (str): The queue ID for the queue to retrieve.
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_deadline.types.get_queue_response.GetQueueResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_queue(  # noqa: F841
                    config_overrides=config_overrides,
                    farm_id=farm_id,
                    queue_id=queue_id,
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("status", op_output),
                "stringEquals",
                "SCHEDULING_BLOCKED",
            ):
                return op_output
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("queue_scheduling_blocked", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def wait_until_queue_scheduling(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        max_wait_time: float,
        min_delay: float = 10,
        max_delay: float = 700,
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.get_queue_response.GetQueueResponse":
        """Wait for queue_scheduling.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            farm_id (str): The farm ID of the farm in the queue.
            queue_id (str): The queue ID for the queue to retrieve.
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_deadline.types.get_queue_response.GetQueueResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_queue(  # noqa: F841
                    config_overrides=config_overrides,
                    farm_id=farm_id,
                    queue_id=queue_id,
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "SCHEDULING"
            ):
                return op_output
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("queue_scheduling", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def update_queue(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        client_token: Optional["capo_deadline.types.client_token.ClientToken"] = None,
        display_name: Optional["capo_deadline.types.resource_name.ResourceName"] = None,
        description: Optional["capo_deadline.types.description.Description"] = None,
        default_budget_action: Optional[
            "capo_deadline.types.default_queue_budget_action.DefaultQueueBudgetAction"
        ] = None,
        job_attachment_settings: Optional[
            "capo_deadline.types.job_attachment_settings.JobAttachmentSettings"
        ] = None,
        role_arn: Optional["capo_deadline.types.iam_role_arn.IamRoleArn"] = None,
        job_run_as_user: Optional[
            "capo_deadline.types.job_run_as_user.JobRunAsUser"
        ] = None,
        required_file_system_location_names_to_add: Optional[
            "capo_deadline.types.required_file_system_location_names.RequiredFileSystemLocationNames"
        ] = None,
        required_file_system_location_names_to_remove: Optional[
            "capo_deadline.types.required_file_system_location_names.RequiredFileSystemLocationNames"
        ] = None,
        allowed_storage_profile_ids_to_add: Optional[
            "capo_deadline.types.allowed_storage_profile_ids.AllowedStorageProfileIds"
        ] = None,
        allowed_storage_profile_ids_to_remove: Optional[
            "capo_deadline.types.allowed_storage_profile_ids.AllowedStorageProfileIds"
        ] = None,
        scheduling_configuration: Optional[
            "capo_deadline.types.scheduling_configuration.SchedulingConfiguration"
        ] = None,
    ) -> "capo_deadline.types.update_queue_response.UpdateQueueResponse":
        """Updates a queue.

        Args:
            farm_id (str): The farm ID to update in the queue.
            queue_id (str): The queue ID to update.
            client_token (str, optional): The idempotency token to update in the queue.
            display_name (str, optional): <p>The display name of the queue to update.</p> <important> <p>This field can store any content. Escape or encode this content before displaying it on a webpage or any other system that might interpret the content of this field.</p> </important>
            description (str, optional): <p>The description of the queue to update.</p> <important> <p>This field can store any content. Escape or encode this content before displaying it on a webpage or any other system that might interpret the content of this field.</p> </important>
            default_budget_action (capo_deadline.types.default_queue_budget_action.DefaultQueueBudgetAction, optional): The default action to take for a queue update if a budget isn't configured.
            job_attachment_settings (capo_deadline.types.job_attachment_settings.JobAttachmentSettings, optional): The job attachment settings to update for the queue.
            role_arn (str, optional): The IAM role ARN that's used to run jobs from this queue.
            job_run_as_user (capo_deadline.types.job_run_as_user.JobRunAsUser, optional): Update the jobs in the queue to run as a specified POSIX user.
            required_file_system_location_names_to_add (list[str], optional): The required file system location names to add to the queue.
            required_file_system_location_names_to_remove (list[str], optional): The required file system location names to remove from the queue.
            allowed_storage_profile_ids_to_add (list[str], optional): The storage profile IDs to add.
            allowed_storage_profile_ids_to_remove (list[str], optional): The storage profile ID to remove.
            scheduling_configuration (capo_deadline.types.scheduling_configuration.SchedulingConfiguration, optional): The scheduling configuration for the queue. This configuration determines how workers are assigned to jobs in the queue. When updating the scheduling configuration, the entire configuration is replaced. In-progress tasks run to completion before the new scheduling configuration takes effect.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.update_queue_request.UpdateQueueRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.update_queue_response.UpdateQueueResponse"
        ]:
            import capo_deadline._operations.deadline.update_queue

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.update_queue.async_update_queue(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_deadline.types.update_queue_request.UpdateQueueRequest",
        ) -> dict[str, Any]:
            import capo_deadline.types.update_queue_request

            return capo_deadline.types.update_queue_request._redact_sensitive(input_)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("UpdateQueue", redact_input=_redact_input),
        )
        input_: capo_deadline.types.update_queue_request.UpdateQueueRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if display_name is not None:
            input_["display_name"] = display_name
        if description is not None:
            input_["description"] = description
        if default_budget_action is not None:
            input_["default_budget_action"] = default_budget_action
        if job_attachment_settings is not None:
            input_["job_attachment_settings"] = job_attachment_settings
        if role_arn is not None:
            input_["role_arn"] = role_arn
        if job_run_as_user is not None:
            input_["job_run_as_user"] = job_run_as_user
        if required_file_system_location_names_to_add is not None:
            input_["required_file_system_location_names_to_add"] = (
                required_file_system_location_names_to_add
            )
        if required_file_system_location_names_to_remove is not None:
            input_["required_file_system_location_names_to_remove"] = (
                required_file_system_location_names_to_remove
            )
        if allowed_storage_profile_ids_to_add is not None:
            input_["allowed_storage_profile_ids_to_add"] = (
                allowed_storage_profile_ids_to_add
            )
        if allowed_storage_profile_ids_to_remove is not None:
            input_["allowed_storage_profile_ids_to_remove"] = (
                allowed_storage_profile_ids_to_remove
            )
        if scheduling_configuration is not None:
            input_["scheduling_configuration"] = scheduling_configuration

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_queue(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.delete_queue_response.DeleteQueueResponse":
        """<p>Deletes a queue.</p> <important> <p>You can't recover the jobs in a queue if you delete the queue. Deleting the queue also deletes the jobs in that queue.</p> </important>

        Args:
            farm_id (str): The ID of the farm from which to remove the queue.
            queue_id (str): The queue ID of the queue to delete.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.conflict_exception.ConflictException: Your request has conflicting operations. This can occur if you're trying to perform more than one operation on the same resource at the same time.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.delete_queue_request.DeleteQueueRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.delete_queue_response.DeleteQueueResponse"
        ]:
            import capo_deadline._operations.deadline.delete_queue

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.delete_queue.async_delete_queue(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteQueue")
        )
        input_: capo_deadline.types.delete_queue_request.DeleteQueueRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_queues(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
        principal_id: Optional[
            "capo_deadline.types.identity_center_principal_id.IdentityCenterPrincipalId"
        ] = None,
        status: Optional["capo_deadline.types.queue_status.QueueStatus"] = None,
    ) -> "capo_deadline.types.list_queues_response.ListQueuesResponse":
        """Lists queues.

        Args:
            farm_id (str): The farm ID of the queue.
            next_token (str, optional): The token for the next set of results, or <code>null</code> to start from the beginning.
            max_results (int, optional): The maximum number of results to return. Use this parameter with <code>NextToken</code> to get results as a set of sequential pages.
            principal_id (str, optional): The principal IDs to include in the list of queues.
            status (capo_deadline.types.queue_status.QueueStatus, optional): <p>The status of the queues listed.</p> <ul> <li> <p> <code>ACTIVE</code> - The queues are active.</p> </li> <li> <p> <code>SCHEDULING</code> - The queues are scheduling.</p> </li> <li> <p> <code>SCHEDULING_BLOCKED</code> - The queue scheduling is blocked for these queues.</p> </li> </ul>

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.list_queues_request.ListQueuesRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.list_queues_response.ListQueuesResponse"
        ]:
            import capo_deadline._operations.deadline.list_queues

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.list_queues.async_list_queues(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListQueues")
        )
        input_: capo_deadline.types.list_queues_request.ListQueuesRequest = {
            "farm_id": farm_id
        }
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results
        if principal_id is not None:
            input_["principal_id"] = principal_id
        if status is not None:
            input_["status"] = status

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_queues(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
        principal_id: Optional[
            "capo_deadline.types.identity_center_principal_id.IdentityCenterPrincipalId"
        ] = None,
        status: Optional["capo_deadline.types.queue_status.QueueStatus"] = None,
    ) -> "AsyncIterator[capo_deadline.types.queue_summary.QueueSummary]":
        _token = next_token
        while True:
            _response = await self.list_queues(
                config_overrides=config_overrides,
                farm_id=farm_id,
                next_token=_token,
                max_results=max_results,
                principal_id=principal_id,
                status=status,
            )
            _page = _resolve_path(_response, ("queues",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def associate_member_to_queue(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        principal_type: "capo_deadline.types.deadline_principal_type.DeadlinePrincipalType",
        identity_store_id: "capo_deadline.types.identity_store_id.IdentityStoreId",
        membership_level: "capo_deadline.types.membership_level.MembershipLevel",
        principal_id: "capo_deadline.types.identity_center_principal_id.IdentityCenterPrincipalId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        identity_center_region: Optional["capo_deadline.types.region.Region"] = None,
    ) -> "capo_deadline.types.associate_member_to_queue_response.AssociateMemberToQueueResponse":
        """Assigns a queue membership level to a member

        Args:
            farm_id (str): The farm ID of the queue to associate with the member.
            queue_id (str): The ID of the queue to associate to the member.
            principal_type (capo_deadline.types.deadline_principal_type.DeadlinePrincipalType): The member's principal type to associate with the queue.
            identity_store_id (str): The member's identity store ID to associate with the queue.
            membership_level (capo_deadline.types.membership_level.MembershipLevel): The principal's membership level for the associated queue.
            principal_id (str): The member's principal ID to associate with the queue.
            identity_center_region (str, optional): The Region of the IAM Identity Center instance. If not provided, the service defaults to the Region of the farm.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: You exceeded your service quota. Service quotas, also referred to as limits, are the maximum number of service resources or operations for your Amazon Web Services account.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.associate_member_to_queue_request.AssociateMemberToQueueRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.associate_member_to_queue_response.AssociateMemberToQueueResponse"
        ]:
            import capo_deadline._operations.deadline.associate_member_to_queue

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.associate_member_to_queue.async_associate_member_to_queue(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateMemberToQueue")
        )
        input_: capo_deadline.types.associate_member_to_queue_request.AssociateMemberToQueueRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
            "principal_type": principal_type,
            "identity_store_id": identity_store_id,
            "membership_level": membership_level,
            "principal_id": principal_id,
        }
        if identity_center_region is not None:
            input_["identity_center_region"] = identity_center_region

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def assume_queue_role_for_read(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.assume_queue_role_for_read_response.AssumeQueueRoleForReadResponse":
        """Gets Amazon Web Services credentials from the queue role. The IAM permissions of the credentials are scoped down to have read-only access.

        Args:
            farm_id (str): The farm ID of the farm containing the queue.
            queue_id (str): The queue ID.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.assume_queue_role_for_read_request.AssumeQueueRoleForReadRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.assume_queue_role_for_read_response.AssumeQueueRoleForReadResponse"
        ]:
            import capo_deadline._operations.deadline.assume_queue_role_for_read

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.assume_queue_role_for_read.async_assume_queue_role_for_read(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssumeQueueRoleForRead")
        )
        input_: capo_deadline.types.assume_queue_role_for_read_request.AssumeQueueRoleForReadRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def assume_queue_role_for_user(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.assume_queue_role_for_user_response.AssumeQueueRoleForUserResponse":
        """Allows a user to assume a role for a queue.

        Args:
            farm_id (str): The farm ID of the queue that the user assumes the role for.
            queue_id (str): The queue ID of the queue that the user assumes the role for.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.assume_queue_role_for_user_request.AssumeQueueRoleForUserRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.assume_queue_role_for_user_response.AssumeQueueRoleForUserResponse"
        ]:
            import capo_deadline._operations.deadline.assume_queue_role_for_user

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.assume_queue_role_for_user.async_assume_queue_role_for_user(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssumeQueueRoleForUser")
        )
        input_: capo_deadline.types.assume_queue_role_for_user_request.AssumeQueueRoleForUserRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_queue_environment(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        priority: "capo_deadline.types.priority.Priority",
        template_type: "capo_deadline.types.environment_template_type.EnvironmentTemplateType",
        template: "capo_deadline.types.environment_template.EnvironmentTemplate",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        client_token: Optional["capo_deadline.types.client_token.ClientToken"] = None,
    ) -> "capo_deadline.types.create_queue_environment_response.CreateQueueEnvironmentResponse":
        """Creates an environment for a queue that defines how jobs in the queue run.

        Args:
            farm_id (str): The farm ID of the farm to connect to the environment.
            queue_id (str): The queue ID to connect the queue and environment.
            client_token (str, optional): The unique token which the server uses to recognize retries of the same request.
            priority (int): Sets the priority of the environments in the queue from 0 to 10,000, where 0 is the highest priority (activated first and deactivated last). If two environments share the same priority value, the environment created first takes higher priority.
            template_type (capo_deadline.types.environment_template_type.EnvironmentTemplateType): The template's file type, <code>JSON</code> or <code>YAML</code>.
            template (str): The environment template to use in the queue.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: You exceeded your service quota. Service quotas, also referred to as limits, are the maximum number of service resources or operations for your Amazon Web Services account.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.create_queue_environment_request.CreateQueueEnvironmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.create_queue_environment_response.CreateQueueEnvironmentResponse"
        ]:
            import capo_deadline._operations.deadline.create_queue_environment

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.create_queue_environment.async_create_queue_environment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_deadline.types.create_queue_environment_request.CreateQueueEnvironmentRequest",
        ) -> dict[str, Any]:
            import capo_deadline.types.create_queue_environment_request

            return (
                capo_deadline.types.create_queue_environment_request._redact_sensitive(
                    input_
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateQueueEnvironment", redact_input=_redact_input),
        )
        input_: capo_deadline.types.create_queue_environment_request.CreateQueueEnvironmentRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
            "priority": priority,
            "template_type": template_type,
            "template": template,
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

    async def delete_queue_environment(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        queue_environment_id: "capo_deadline.types.queue_environment_id.QueueEnvironmentId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.delete_queue_environment_response.DeleteQueueEnvironmentResponse":
        """Deletes a queue environment.

        Args:
            farm_id (str): The farm ID of the farm from which to remove the queue environment.
            queue_id (str): The queue ID of the queue environment to delete.
            queue_environment_id (str): The queue environment ID of the queue environment to delete.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.delete_queue_environment_request.DeleteQueueEnvironmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.delete_queue_environment_response.DeleteQueueEnvironmentResponse"
        ]:
            import capo_deadline._operations.deadline.delete_queue_environment

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.delete_queue_environment.async_delete_queue_environment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteQueueEnvironment")
        )
        input_: capo_deadline.types.delete_queue_environment_request.DeleteQueueEnvironmentRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
            "queue_environment_id": queue_environment_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disassociate_member_from_queue(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        principal_id: "capo_deadline.types.identity_center_principal_id.IdentityCenterPrincipalId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.disassociate_member_from_queue_response.DisassociateMemberFromQueueResponse":
        """Disassociates a member from a queue.

        Args:
            farm_id (str): The farm ID for the queue to disassociate from a member.
            queue_id (str): The queue ID of the queue in which you're disassociating from a member.
            principal_id (str): A member's principal ID to disassociate from a queue.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.conflict_exception.ConflictException: Your request has conflicting operations. This can occur if you're trying to perform more than one operation on the same resource at the same time.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.disassociate_member_from_queue_request.DisassociateMemberFromQueueRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.disassociate_member_from_queue_response.DisassociateMemberFromQueueResponse"
        ]:
            import capo_deadline._operations.deadline.disassociate_member_from_queue

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.disassociate_member_from_queue.async_disassociate_member_from_queue(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateMemberFromQueue")
        )
        input_: capo_deadline.types.disassociate_member_from_queue_request.DisassociateMemberFromQueueRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
            "principal_id": principal_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_queue_environment(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        queue_environment_id: "capo_deadline.types.queue_environment_id.QueueEnvironmentId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> (
        "capo_deadline.types.get_queue_environment_response.GetQueueEnvironmentResponse"
    ):
        """Gets a queue environment.

        Args:
            farm_id (str): The farm ID for the queue environment.
            queue_id (str): The queue ID for the queue environment.
            queue_environment_id (str): The queue environment ID.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.get_queue_environment_request.GetQueueEnvironmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.get_queue_environment_response.GetQueueEnvironmentResponse"
        ]:
            import capo_deadline._operations.deadline.get_queue_environment

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.get_queue_environment.async_get_queue_environment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_deadline.types.get_queue_environment_response.GetQueueEnvironmentResponse",
        ) -> dict[str, Any]:
            import capo_deadline.types.get_queue_environment_response

            return capo_deadline.types.get_queue_environment_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetQueueEnvironment", redact_output=_redact_output),
        )
        input_: capo_deadline.types.get_queue_environment_request.GetQueueEnvironmentRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
            "queue_environment_id": queue_environment_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_storage_profile_for_queue(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        storage_profile_id: "capo_deadline.types.storage_profile_id.StorageProfileId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.get_storage_profile_for_queue_response.GetStorageProfileForQueueResponse":
        """Gets a storage profile for a queue.

        Args:
            farm_id (str): The farm ID for the queue in storage profile.
            queue_id (str): The queue ID the queue in the storage profile.
            storage_profile_id (str): The storage profile ID for the storage profile in the queue.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.get_storage_profile_for_queue_request.GetStorageProfileForQueueRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.get_storage_profile_for_queue_response.GetStorageProfileForQueueResponse"
        ]:
            import capo_deadline._operations.deadline.get_storage_profile_for_queue

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.get_storage_profile_for_queue.async_get_storage_profile_for_queue(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_deadline.types.get_storage_profile_for_queue_response.GetStorageProfileForQueueResponse",
        ) -> dict[str, Any]:
            import capo_deadline.types.get_storage_profile_for_queue_response

            return capo_deadline.types.get_storage_profile_for_queue_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetStorageProfileForQueue", redact_output=_redact_output),
        )
        input_: capo_deadline.types.get_storage_profile_for_queue_request.GetStorageProfileForQueueRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
            "storage_profile_id": storage_profile_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_queue_environments(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
    ) -> "capo_deadline.types.list_queue_environments_response.ListQueueEnvironmentsResponse":
        """Lists queue environments.

        Args:
            farm_id (str): The farm ID for the queue environment list.
            queue_id (str): The queue ID for the queue environment list.
            next_token (str, optional): The token for the next set of results, or <code>null</code> to start from the beginning.
            max_results (int, optional): The maximum number of results to return. Use this parameter with <code>NextToken</code> to get results as a set of sequential pages.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.list_queue_environments_request.ListQueueEnvironmentsRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.list_queue_environments_response.ListQueueEnvironmentsResponse"
        ]:
            import capo_deadline._operations.deadline.list_queue_environments

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.list_queue_environments.async_list_queue_environments(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListQueueEnvironments")
        )
        input_: capo_deadline.types.list_queue_environments_request.ListQueueEnvironmentsRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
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

    async def iter_list_queue_environments(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_deadline.types.queue_environment_summary.QueueEnvironmentSummary]":
        _token = next_token
        while True:
            _response = await self.list_queue_environments(
                config_overrides=config_overrides,
                farm_id=farm_id,
                queue_id=queue_id,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("environments",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_queue_members(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
    ) -> "capo_deadline.types.list_queue_members_response.ListQueueMembersResponse":
        """Lists the members in a queue.

        Args:
            farm_id (str): The farm ID for the queue.
            queue_id (str): The queue ID to include on the list.
            next_token (str, optional): The token for the next set of results, or <code>null</code> to start from the beginning.
            max_results (int, optional): The maximum number of results to return. Use this parameter with <code>NextToken</code> to get results as a set of sequential pages.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.list_queue_members_request.ListQueueMembersRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.list_queue_members_response.ListQueueMembersResponse"
        ]:
            import capo_deadline._operations.deadline.list_queue_members

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.list_queue_members.async_list_queue_members(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListQueueMembers")
        )
        input_: capo_deadline.types.list_queue_members_request.ListQueueMembersRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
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

    async def iter_list_queue_members(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_deadline.types.queue_member.QueueMember]":
        _token = next_token
        while True:
            _response = await self.list_queue_members(
                config_overrides=config_overrides,
                farm_id=farm_id,
                queue_id=queue_id,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("members",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_storage_profiles_for_queue(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
    ) -> "capo_deadline.types.list_storage_profiles_for_queue_response.ListStorageProfilesForQueueResponse":
        """Lists storage profiles for a queue.

        Args:
            farm_id (str): The farm ID of the queue's storage profile.
            queue_id (str): The queue ID for the storage profile.
            next_token (str, optional): The token for the next set of results, or <code>null</code> to start from the beginning.
            max_results (int, optional): The maximum number of results to return. Use this parameter with <code>NextToken</code> to get results as a set of sequential pages.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.list_storage_profiles_for_queue_request.ListStorageProfilesForQueueRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.list_storage_profiles_for_queue_response.ListStorageProfilesForQueueResponse"
        ]:
            import capo_deadline._operations.deadline.list_storage_profiles_for_queue

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.list_storage_profiles_for_queue.async_list_storage_profiles_for_queue(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListStorageProfilesForQueue")
        )
        input_: capo_deadline.types.list_storage_profiles_for_queue_request.ListStorageProfilesForQueueRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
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

    async def iter_list_storage_profiles_for_queue(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_deadline.types.storage_profile_summary.StorageProfileSummary]":
        _token = next_token
        while True:
            _response = await self.list_storage_profiles_for_queue(
                config_overrides=config_overrides,
                farm_id=farm_id,
                queue_id=queue_id,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("storage_profiles",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def update_queue_environment(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        queue_environment_id: "capo_deadline.types.queue_environment_id.QueueEnvironmentId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        client_token: Optional["capo_deadline.types.client_token.ClientToken"] = None,
        priority: Optional["capo_deadline.types.priority.Priority"] = None,
        template_type: Optional[
            "capo_deadline.types.environment_template_type.EnvironmentTemplateType"
        ] = None,
        template: Optional[
            "capo_deadline.types.environment_template.EnvironmentTemplate"
        ] = None,
    ) -> "capo_deadline.types.update_queue_environment_response.UpdateQueueEnvironmentResponse":
        """Updates the queue environment.

        Args:
            farm_id (str): The farm ID of the queue environment to update.
            queue_id (str): The queue ID of the queue environment to update.
            queue_environment_id (str): The queue environment ID to update.
            client_token (str, optional): The unique token which the server uses to recognize retries of the same request.
            priority (int, optional): The priority to update.
            template_type (capo_deadline.types.environment_template_type.EnvironmentTemplateType, optional): The template type to update.
            template (str, optional): The template to update.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.update_queue_environment_request.UpdateQueueEnvironmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.update_queue_environment_response.UpdateQueueEnvironmentResponse"
        ]:
            import capo_deadline._operations.deadline.update_queue_environment

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.update_queue_environment.async_update_queue_environment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_deadline.types.update_queue_environment_request.UpdateQueueEnvironmentRequest",
        ) -> dict[str, Any]:
            import capo_deadline.types.update_queue_environment_request

            return (
                capo_deadline.types.update_queue_environment_request._redact_sensitive(
                    input_
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("UpdateQueueEnvironment", redact_input=_redact_input),
        )
        input_: capo_deadline.types.update_queue_environment_request.UpdateQueueEnvironmentRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
            "queue_environment_id": queue_environment_id,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if priority is not None:
            input_["priority"] = priority
        if template_type is not None:
            input_["template_type"] = template_type
        if template is not None:
            input_["template"] = template

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_job(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        priority: "capo_deadline.types.job_priority.JobPriority",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        client_token: Optional["capo_deadline.types.client_token.ClientToken"] = None,
        template: Optional["capo_deadline.types.job_template.JobTemplate"] = None,
        template_type: Optional[
            "capo_deadline.types.job_template_type.JobTemplateType"
        ] = None,
        parameters: Optional["capo_deadline.types.job_parameters.JobParameters"] = None,
        attachments: Optional["capo_deadline.types.attachments.Attachments"] = None,
        storage_profile_id: Optional[
            "capo_deadline.types.storage_profile_id.StorageProfileId"
        ] = None,
        target_task_run_status: Optional[
            "capo_deadline.types.create_job_target_task_run_status.CreateJobTargetTaskRunStatus"
        ] = None,
        max_failed_tasks_count: Optional[
            "capo_deadline.types.max_failed_tasks_count.MaxFailedTasksCount"
        ] = None,
        max_retries_per_task: Optional[
            "capo_deadline.types.max_retries_per_task.MaxRetriesPerTask"
        ] = None,
        max_worker_count: Optional[
            "capo_deadline.types.max_worker_count.MaxWorkerCount"
        ] = None,
        source_job_id: Optional["capo_deadline.types.job_id.JobId"] = None,
        name_override: Optional["capo_deadline.types.job_name.JobName"] = None,
        description_override: Optional[
            "capo_deadline.types.job_description_override.JobDescriptionOverride"
        ] = None,
        tags: Optional["capo_deadline.types.tags.Tags"] = None,
    ) -> "capo_deadline.types.create_job_response.CreateJobResponse":
        """Creates a job. A job is a set of instructions that Deadline Cloud uses to schedule and run work on available workers. For more information, see <a href="https://docs.aws.amazon.com/deadline-cloud/latest/userguide/deadline-cloud-jobs.html">Deadline Cloud jobs</a>.

        Args:
            farm_id (str): The farm ID of the farm to connect to the job.
            queue_id (str): The ID of the queue that the job is submitted to.
            client_token (str, optional): The unique token which the server uses to recognize retries of the same request.
            template (str, optional): The job template to use for this job.
            template_type (capo_deadline.types.job_template_type.JobTemplateType, optional): The file type for the job template.
            priority (int): The priority of the job. The highest priority (first scheduled) is 100. When two jobs have the same priority, the oldest job is scheduled first.
            parameters (dict[str, capo_deadline.types.job_parameter.JobParameter], optional): The parameters for the job.
            attachments (capo_deadline.types.attachments.Attachments, optional): The attachments for the job. Attach files required for the job to run to a render job.
            storage_profile_id (str, optional): The storage profile ID for the storage profile to connect to the job.
            target_task_run_status (capo_deadline.types.create_job_target_task_run_status.CreateJobTargetTaskRunStatus, optional): The initial job status when it is created. Jobs that are created with a <code>SUSPENDED</code> status will not run until manually requeued.
            max_failed_tasks_count (int, optional): The number of task failures before the job stops running and is marked as <code>FAILED</code>.
            max_retries_per_task (int, optional): The maximum number of retries for each task.
            max_worker_count (int, optional): The maximum number of worker hosts that can concurrently process a job. When the <code>maxWorkerCount</code> is reached, no more workers will be assigned to process the job, even if the fleets assigned to the job's queue has available workers. You can't set the <code>maxWorkerCount</code> to 0. If you set it to -1, there is no maximum number of workers. If you don't specify the <code>maxWorkerCount</code>, Deadline Cloud won't throttle the number of workers used to process the job.
            source_job_id (str, optional): The job ID for the source job.
            name_override (str, optional): A custom name to override the job name derived from the job template.
            description_override (str, optional): A custom description to override the job description derived from the job template.
            tags (dict[str, str], optional): The tags to add to your job. Each tag consists of a tag key and a tag value. Tag keys and values are both required, but tag values can be empty strings.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: You exceeded your service quota. Service quotas, also referred to as limits, are the maximum number of service resources or operations for your Amazon Web Services account.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.create_job_request.CreateJobRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.create_job_response.CreateJobResponse"
        ]:
            import capo_deadline._operations.deadline.create_job

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.create_job.async_create_job(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_deadline.types.create_job_request.CreateJobRequest",
        ) -> dict[str, Any]:
            import capo_deadline.types.create_job_request

            return capo_deadline.types.create_job_request._redact_sensitive(input_)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateJob", redact_input=_redact_input)
        )
        input_: capo_deadline.types.create_job_request.CreateJobRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
            "priority": priority,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if template is not None:
            input_["template"] = template
        if template_type is not None:
            input_["template_type"] = template_type
        if parameters is not None:
            input_["parameters"] = parameters
        if attachments is not None:
            input_["attachments"] = attachments
        if storage_profile_id is not None:
            input_["storage_profile_id"] = storage_profile_id
        if target_task_run_status is not None:
            input_["target_task_run_status"] = target_task_run_status
        if max_failed_tasks_count is not None:
            input_["max_failed_tasks_count"] = max_failed_tasks_count
        if max_retries_per_task is not None:
            input_["max_retries_per_task"] = max_retries_per_task
        if max_worker_count is not None:
            input_["max_worker_count"] = max_worker_count
        if source_job_id is not None:
            input_["source_job_id"] = source_job_id
        if name_override is not None:
            input_["name_override"] = name_override
        if description_override is not None:
            input_["description_override"] = description_override
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_job(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        job_id: "capo_deadline.types.job_id.JobId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.get_job_response.GetJobResponse":
        """Gets a Deadline Cloud job.

        Args:
            farm_id (str): The farm ID of the farm in the job.
            queue_id (str): The queue ID associated with the job.
            job_id (str): The job ID.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.get_job_request.GetJobRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.get_job_response.GetJobResponse"
        ]:
            import capo_deadline._operations.deadline.get_job

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.get_job.async_get_job(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_deadline.types.get_job_response.GetJobResponse",
        ) -> dict[str, Any]:
            import capo_deadline.types.get_job_response

            return capo_deadline.types.get_job_response._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetJob", redact_output=_redact_output)
        )
        input_: capo_deadline.types.get_job_request.GetJobRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
            "job_id": job_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def wait_until_job_create_complete(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        job_id: "capo_deadline.types.job_id.JobId",
        max_wait_time: float,
        min_delay: float = 1,
        max_delay: float = 120,
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.get_job_response.GetJobResponse":
        """Wait until a job is created. Use this after invoking CreateJob.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            farm_id (str): The farm ID of the farm in the job.
            queue_id (str): The queue ID associated with the job.
            job_id (str): The job ID.
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_deadline.types.get_job_response.GetJobResponse | None" = (
                None
            )
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_job(  # noqa: F841
                    config_overrides=config_overrides,
                    farm_id=farm_id,
                    queue_id=queue_id,
                    job_id=job_id,
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("lifecycle_status", op_output),
                "stringEquals",
                "CREATE_COMPLETE",
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("lifecycle_status", op_output),
                "stringEquals",
                "UPDATE_IN_PROGRESS",
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("lifecycle_status", op_output),
                "stringEquals",
                "UPDATE_FAILED",
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("lifecycle_status", op_output),
                "stringEquals",
                "UPDATE_SUCCEEDED",
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("lifecycle_status", op_output),
                "stringEquals",
                "UPLOAD_FAILED",
            ):
                raise WaiterFailedError(
                    "job_create_complete",
                    "output lifecycleStatus stringEquals UPLOAD_FAILED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("lifecycle_status", op_output),
                "stringEquals",
                "CREATE_FAILED",
            ):
                raise WaiterFailedError(
                    "job_create_complete",
                    "output lifecycleStatus stringEquals CREATE_FAILED (state=failure)",
                )
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("job_create_complete", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def wait_until_job_complete(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        job_id: "capo_deadline.types.job_id.JobId",
        max_wait_time: float,
        min_delay: float = 15,
        max_delay: float = 3600,
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.get_job_response.GetJobResponse":
        """Wait until a job reaches any terminal status. Waits up to 1 hour by default.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            farm_id (str): The farm ID of the farm in the job.
            queue_id (str): The queue ID associated with the job.
            job_id (str): The job ID.
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_deadline.types.get_job_response.GetJobResponse | None" = (
                None
            )
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_job(  # noqa: F841
                    config_overrides=config_overrides,
                    farm_id=farm_id,
                    queue_id=queue_id,
                    job_id=job_id,
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("task_run_status", op_output),
                "stringEquals",
                "SUCCEEDED",
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("task_run_status", op_output), "stringEquals", "FAILED"
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("task_run_status", op_output),
                "stringEquals",
                "CANCELED",
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("task_run_status", op_output),
                "stringEquals",
                "SUSPENDED",
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("task_run_status", op_output),
                "stringEquals",
                "NOT_COMPATIBLE",
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("lifecycle_status", op_output),
                "stringEquals",
                "ARCHIVED",
            ):
                return op_output
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("job_complete", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def wait_until_job_succeeded(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        job_id: "capo_deadline.types.job_id.JobId",
        max_wait_time: float,
        min_delay: float = 15,
        max_delay: float = 3600,
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.get_job_response.GetJobResponse":
        """Wait until a job has succeeded. Fails if the job reaches a non-successful terminal status. Waits up to 1 hour by default.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            farm_id (str): The farm ID of the farm in the job.
            queue_id (str): The queue ID associated with the job.
            job_id (str): The job ID.
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_deadline.types.get_job_response.GetJobResponse | None" = (
                None
            )
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_job(  # noqa: F841
                    config_overrides=config_overrides,
                    farm_id=farm_id,
                    queue_id=queue_id,
                    job_id=job_id,
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("task_run_status", op_output),
                "stringEquals",
                "SUCCEEDED",
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("task_run_status", op_output), "stringEquals", "FAILED"
            ):
                raise WaiterFailedError(
                    "job_succeeded",
                    "output taskRunStatus stringEquals FAILED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("task_run_status", op_output),
                "stringEquals",
                "CANCELED",
            ):
                raise WaiterFailedError(
                    "job_succeeded",
                    "output taskRunStatus stringEquals CANCELED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("task_run_status", op_output),
                "stringEquals",
                "SUSPENDED",
            ):
                raise WaiterFailedError(
                    "job_succeeded",
                    "output taskRunStatus stringEquals SUSPENDED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("task_run_status", op_output),
                "stringEquals",
                "NOT_COMPATIBLE",
            ):
                raise WaiterFailedError(
                    "job_succeeded",
                    "output taskRunStatus stringEquals NOT_COMPATIBLE (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("lifecycle_status", op_output),
                "stringEquals",
                "ARCHIVED",
            ):
                raise WaiterFailedError(
                    "job_succeeded",
                    "output lifecycleStatus stringEquals ARCHIVED (state=failure)",
                )
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("job_succeeded", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def update_job(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        job_id: "capo_deadline.types.job_id.JobId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        client_token: Optional["capo_deadline.types.client_token.ClientToken"] = None,
        target_task_run_status: Optional[
            "capo_deadline.types.job_target_task_run_status.JobTargetTaskRunStatus"
        ] = None,
        priority: Optional["capo_deadline.types.job_priority.JobPriority"] = None,
        max_failed_tasks_count: Optional[
            "capo_deadline.types.max_failed_tasks_count.MaxFailedTasksCount"
        ] = None,
        max_retries_per_task: Optional[
            "capo_deadline.types.max_retries_per_task.MaxRetriesPerTask"
        ] = None,
        lifecycle_status: Optional[
            "capo_deadline.types.update_job_lifecycle_status.UpdateJobLifecycleStatus"
        ] = None,
        max_worker_count: Optional[
            "capo_deadline.types.max_worker_count.MaxWorkerCount"
        ] = None,
        name: Optional["capo_deadline.types.job_name.JobName"] = None,
        description: Optional[
            "capo_deadline.types.job_description_override.JobDescriptionOverride"
        ] = None,
    ) -> "capo_deadline.types.update_job_response.UpdateJobResponse":
        """<p>Updates a job. </p> <p>When you change the status of the job to <code>ARCHIVED</code>, the job can't be scheduled or archived.</p> <important> <p>An archived jobs and its steps and tasks are deleted after 120 days. The job can't be recovered.</p> </important>

        Args:
            farm_id (str): The farm ID of the job to update.
            queue_id (str): The queue ID of the job to update.
            job_id (str): The job ID to update.
            client_token (str, optional): The unique token which the server uses to recognize retries of the same request.
            target_task_run_status (capo_deadline.types.job_target_task_run_status.JobTargetTaskRunStatus, optional): The task status to update the job's tasks to.
            priority (int, optional): The updated job priority.
            max_failed_tasks_count (int, optional): The number of task failures before the job stops running and is marked as <code>FAILED</code>.
            max_retries_per_task (int, optional): The maximum number of retries for a job.
            lifecycle_status (capo_deadline.types.update_job_lifecycle_status.UpdateJobLifecycleStatus, optional): <p>The status of a job in its lifecycle. When you change the status of the job to <code>ARCHIVED</code>, the job can't be scheduled or archived.</p> <important> <p>An archived jobs and its steps and tasks are deleted after 120 days. The job can't be recovered.</p> </important>
            max_worker_count (int, optional): The maximum number of worker hosts that can concurrently process a job. When the <code>maxWorkerCount</code> is reached, no more workers will be assigned to process the job, even if the fleets assigned to the job's queue has available workers. You can't set the <code>maxWorkerCount</code> to 0. If you set it to -1, there is no maximum number of workers. If you don't specify the <code>maxWorkerCount</code>, the default is -1. The maximum number of workers that can process tasks in the job.
            name (str, optional): The updated job name.
            description (str, optional): The updated job description.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.conflict_exception.ConflictException: Your request has conflicting operations. This can occur if you're trying to perform more than one operation on the same resource at the same time.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.update_job_request.UpdateJobRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.update_job_response.UpdateJobResponse"
        ]:
            import capo_deadline._operations.deadline.update_job

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.update_job.async_update_job(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_deadline.types.update_job_request.UpdateJobRequest",
        ) -> dict[str, Any]:
            import capo_deadline.types.update_job_request

            return capo_deadline.types.update_job_request._redact_sensitive(input_)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateJob", redact_input=_redact_input)
        )
        input_: capo_deadline.types.update_job_request.UpdateJobRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
            "job_id": job_id,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if target_task_run_status is not None:
            input_["target_task_run_status"] = target_task_run_status
        if priority is not None:
            input_["priority"] = priority
        if max_failed_tasks_count is not None:
            input_["max_failed_tasks_count"] = max_failed_tasks_count
        if max_retries_per_task is not None:
            input_["max_retries_per_task"] = max_retries_per_task
        if lifecycle_status is not None:
            input_["lifecycle_status"] = lifecycle_status
        if max_worker_count is not None:
            input_["max_worker_count"] = max_worker_count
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

    async def list_jobs(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
        principal_id: Optional[
            "capo_deadline.types.identity_center_principal_id.IdentityCenterPrincipalId"
        ] = None,
    ) -> "capo_deadline.types.list_jobs_response.ListJobsResponse":
        """Lists jobs.

        Args:
            farm_id (str): The farm ID for the jobs.
            queue_id (str): The queue ID for the job.
            next_token (str, optional): The token for the next set of results, or <code>null</code> to start from the beginning.
            max_results (int, optional): The maximum number of results to return. Use this parameter with <code>NextToken</code> to get results as a set of sequential pages.
            principal_id (str, optional): The principal ID of the members on the jobs.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.list_jobs_request.ListJobsRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.list_jobs_response.ListJobsResponse"
        ]:
            import capo_deadline._operations.deadline.list_jobs

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.list_jobs.async_list_jobs(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListJobs")
        )
        input_: capo_deadline.types.list_jobs_request.ListJobsRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
        }
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results
        if principal_id is not None:
            input_["principal_id"] = principal_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_jobs(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
        principal_id: Optional[
            "capo_deadline.types.identity_center_principal_id.IdentityCenterPrincipalId"
        ] = None,
    ) -> "AsyncIterator[capo_deadline.types.job_summary.JobSummary]":
        _token = next_token
        while True:
            _response = await self.list_jobs(
                config_overrides=config_overrides,
                farm_id=farm_id,
                queue_id=queue_id,
                next_token=_token,
                max_results=max_results,
                principal_id=principal_id,
            )
            _page = _resolve_path(_response, ("jobs",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def associate_member_to_job(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        job_id: "capo_deadline.types.job_id.JobId",
        principal_type: "capo_deadline.types.deadline_principal_type.DeadlinePrincipalType",
        identity_store_id: "capo_deadline.types.identity_store_id.IdentityStoreId",
        membership_level: "capo_deadline.types.membership_level.MembershipLevel",
        principal_id: "capo_deadline.types.identity_center_principal_id.IdentityCenterPrincipalId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        identity_center_region: Optional["capo_deadline.types.region.Region"] = None,
    ) -> "capo_deadline.types.associate_member_to_job_response.AssociateMemberToJobResponse":
        """Assigns a job membership level to a member

        Args:
            farm_id (str): The farm ID of the job to associate with the member.
            queue_id (str): The queue ID to associate to the member.
            job_id (str): The job ID to associate with the member.
            principal_type (capo_deadline.types.deadline_principal_type.DeadlinePrincipalType): The member's principal type to associate with the job.
            identity_store_id (str): The member's identity store ID to associate with the job.
            membership_level (capo_deadline.types.membership_level.MembershipLevel): The principal's membership level for the associated job.
            principal_id (str): The member's principal ID to associate with the job.
            identity_center_region (str, optional): The Region of the IAM Identity Center instance. If not provided, the service defaults to the Region of the farm.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: You exceeded your service quota. Service quotas, also referred to as limits, are the maximum number of service resources or operations for your Amazon Web Services account.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.associate_member_to_job_request.AssociateMemberToJobRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.associate_member_to_job_response.AssociateMemberToJobResponse"
        ]:
            import capo_deadline._operations.deadline.associate_member_to_job

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.associate_member_to_job.async_associate_member_to_job(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateMemberToJob")
        )
        input_: capo_deadline.types.associate_member_to_job_request.AssociateMemberToJobRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
            "job_id": job_id,
            "principal_type": principal_type,
            "identity_store_id": identity_store_id,
            "membership_level": membership_level,
            "principal_id": principal_id,
        }
        if identity_center_region is not None:
            input_["identity_center_region"] = identity_center_region

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def copy_job_template(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        job_id: "capo_deadline.types.job_id.JobId",
        target_s3_location: "capo_deadline.types.s3_location.S3Location",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.copy_job_template_response.CopyJobTemplateResponse":
        """Copies a job template to an Amazon S3 bucket.

        Args:
            farm_id (str): The farm ID to copy.
            queue_id (str): The queue ID to copy.
            job_id (str): The job ID to copy.
            target_s3_location (capo_deadline.types.s3_location.S3Location): The Amazon S3 bucket name and key where you would like to add a copy of the job template.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.copy_job_template_request.CopyJobTemplateRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.copy_job_template_response.CopyJobTemplateResponse"
        ]:
            import capo_deadline._operations.deadline.copy_job_template

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.copy_job_template.async_copy_job_template(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CopyJobTemplate")
        )
        input_: capo_deadline.types.copy_job_template_request.CopyJobTemplateRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
            "job_id": job_id,
            "target_s3_location": target_s3_location,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disassociate_member_from_job(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        job_id: "capo_deadline.types.job_id.JobId",
        principal_id: "capo_deadline.types.identity_center_principal_id.IdentityCenterPrincipalId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.disassociate_member_from_job_response.DisassociateMemberFromJobResponse":
        """Disassociates a member from a job.

        Args:
            farm_id (str): The farm ID for the job to disassociate from the member.
            queue_id (str): The queue ID connected to a job for which you're disassociating a member.
            job_id (str): The job ID to disassociate from a member in a job.
            principal_id (str): A member's principal ID to disassociate from a job.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.disassociate_member_from_job_request.DisassociateMemberFromJobRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.disassociate_member_from_job_response.DisassociateMemberFromJobResponse"
        ]:
            import capo_deadline._operations.deadline.disassociate_member_from_job

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.disassociate_member_from_job.async_disassociate_member_from_job(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateMemberFromJob")
        )
        input_: capo_deadline.types.disassociate_member_from_job_request.DisassociateMemberFromJobRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
            "job_id": job_id,
            "principal_id": principal_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_session(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        job_id: "capo_deadline.types.job_id.JobId",
        session_id: "capo_deadline.types.session_id.SessionId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.get_session_response.GetSessionResponse":
        """Gets a session.

        Args:
            farm_id (str): The farm ID for the session.
            queue_id (str): The queue ID for the session.
            job_id (str): The job ID for the session.
            session_id (str): The session ID.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.get_session_request.GetSessionRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.get_session_response.GetSessionResponse"
        ]:
            import capo_deadline._operations.deadline.get_session

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.get_session.async_get_session(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetSession")
        )
        input_: capo_deadline.types.get_session_request.GetSessionRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
            "job_id": job_id,
            "session_id": session_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_session_action(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        job_id: "capo_deadline.types.job_id.JobId",
        session_action_id: "capo_deadline.types.session_action_id.SessionActionId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.get_session_action_response.GetSessionActionResponse":
        """Gets a session action for the job.

        Args:
            farm_id (str): The farm ID for the session action.
            queue_id (str): The queue ID for the session action.
            job_id (str): The job ID for the session.
            session_action_id (str): The session action ID for the session.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.get_session_action_request.GetSessionActionRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.get_session_action_response.GetSessionActionResponse"
        ]:
            import capo_deadline._operations.deadline.get_session_action

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.get_session_action.async_get_session_action(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_deadline.types.get_session_action_response.GetSessionActionResponse",
        ) -> dict[str, Any]:
            import capo_deadline.types.get_session_action_response

            return capo_deadline.types.get_session_action_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetSessionAction", redact_output=_redact_output),
        )
        input_: capo_deadline.types.get_session_action_request.GetSessionActionRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
            "job_id": job_id,
            "session_action_id": session_action_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_step(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        job_id: "capo_deadline.types.job_id.JobId",
        step_id: "capo_deadline.types.step_id.StepId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.get_step_response.GetStepResponse":
        """Gets a step.

        Args:
            farm_id (str): The farm ID for the step.
            queue_id (str): The queue ID for the step.
            job_id (str): The job ID for the step.
            step_id (str): The step ID.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.get_step_request.GetStepRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.get_step_response.GetStepResponse"
        ]:
            import capo_deadline._operations.deadline.get_step

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.get_step.async_get_step(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_deadline.types.get_step_response.GetStepResponse",
        ) -> dict[str, Any]:
            import capo_deadline.types.get_step_response

            return capo_deadline.types.get_step_response._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetStep", redact_output=_redact_output)
        )
        input_: capo_deadline.types.get_step_request.GetStepRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
            "job_id": job_id,
            "step_id": step_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_task(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        job_id: "capo_deadline.types.job_id.JobId",
        step_id: "capo_deadline.types.step_id.StepId",
        task_id: "capo_deadline.types.task_id.TaskId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.get_task_response.GetTaskResponse":
        """Gets a task.

        Args:
            farm_id (str): The farm ID of the farm connected to the task.
            queue_id (str): The queue ID for the queue connected to the task.
            job_id (str): The job ID of the job connected to the task.
            step_id (str): The step ID for the step connected to the task.
            task_id (str): The task ID.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.get_task_request.GetTaskRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.get_task_response.GetTaskResponse"
        ]:
            import capo_deadline._operations.deadline.get_task

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.get_task.async_get_task(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_deadline.types.get_task_response.GetTaskResponse",
        ) -> dict[str, Any]:
            import capo_deadline.types.get_task_response

            return capo_deadline.types.get_task_response._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTask", redact_output=_redact_output)
        )
        input_: capo_deadline.types.get_task_request.GetTaskRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
            "job_id": job_id,
            "step_id": step_id,
            "task_id": task_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_job_members(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        job_id: "capo_deadline.types.job_id.JobId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
    ) -> "capo_deadline.types.list_job_members_response.ListJobMembersResponse":
        """Lists members on a job.

        Args:
            farm_id (str): The farm ID of the job to list.
            queue_id (str): The queue ID to include on the list.
            job_id (str): The job ID to include on the list.
            next_token (str, optional): The token for the next set of results, or <code>null</code> to start from the beginning.
            max_results (int, optional): The maximum number of results to return. Use this parameter with <code>NextToken</code> to get results as a set of sequential pages.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.list_job_members_request.ListJobMembersRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.list_job_members_response.ListJobMembersResponse"
        ]:
            import capo_deadline._operations.deadline.list_job_members

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.list_job_members.async_list_job_members(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListJobMembers")
        )
        input_: capo_deadline.types.list_job_members_request.ListJobMembersRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
            "job_id": job_id,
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

    async def iter_list_job_members(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        job_id: "capo_deadline.types.job_id.JobId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_deadline.types.job_member.JobMember]":
        _token = next_token
        while True:
            _response = await self.list_job_members(
                config_overrides=config_overrides,
                farm_id=farm_id,
                queue_id=queue_id,
                job_id=job_id,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("members",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_job_parameter_definitions(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        job_id: "capo_deadline.types.job_id.JobId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
    ) -> "capo_deadline.types.list_job_parameter_definitions_response.ListJobParameterDefinitionsResponse":
        """Lists parameter definitions of a job.

        Args:
            farm_id (str): The farm ID of the job to list.
            queue_id (str): The queue ID to include on the list.
            job_id (str): The job ID to include on the list.
            next_token (str, optional): The token for the next set of results, or <code>null</code> to start from the beginning.
            max_results (int, optional): The maximum number of results to return. Use this parameter with <code>NextToken</code> to get results as a set of sequential pages.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.list_job_parameter_definitions_request.ListJobParameterDefinitionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.list_job_parameter_definitions_response.ListJobParameterDefinitionsResponse"
        ]:
            import capo_deadline._operations.deadline.list_job_parameter_definitions

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.list_job_parameter_definitions.async_list_job_parameter_definitions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListJobParameterDefinitions")
        )
        input_: capo_deadline.types.list_job_parameter_definitions_request.ListJobParameterDefinitionsRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
            "job_id": job_id,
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

    async def iter_list_job_parameter_definitions(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        job_id: "capo_deadline.types.job_id.JobId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_deadline.types.job_parameter_definition.JobParameterDefinition]":
        _token = next_token
        while True:
            _response = await self.list_job_parameter_definitions(
                config_overrides=config_overrides,
                farm_id=farm_id,
                queue_id=queue_id,
                job_id=job_id,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("job_parameter_definitions",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_session_actions(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        job_id: "capo_deadline.types.job_id.JobId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
        session_id: Optional["capo_deadline.types.session_id.SessionId"] = None,
        task_id: Optional["capo_deadline.types.task_id.TaskId"] = None,
    ) -> "capo_deadline.types.list_session_actions_response.ListSessionActionsResponse":
        """Lists session actions.

        Args:
            farm_id (str): The farm ID for the session actions list.
            queue_id (str): The queue ID for the session actions list.
            job_id (str): The job ID for the session actions list.
            next_token (str, optional): The token for the next set of results, or <code>null</code> to start from the beginning.
            max_results (int, optional): The maximum number of results to return. Use this parameter with <code>NextToken</code> to get results as a set of sequential pages.
            session_id (str, optional): The session ID to include on the sessions action list.
            task_id (str, optional): The task ID for the session actions list.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.list_session_actions_request.ListSessionActionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.list_session_actions_response.ListSessionActionsResponse"
        ]:
            import capo_deadline._operations.deadline.list_session_actions

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.list_session_actions.async_list_session_actions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_deadline.types.list_session_actions_response.ListSessionActionsResponse",
        ) -> dict[str, Any]:
            import capo_deadline.types.list_session_actions_response

            return capo_deadline.types.list_session_actions_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListSessionActions", redact_output=_redact_output),
        )
        input_: capo_deadline.types.list_session_actions_request.ListSessionActionsRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
            "job_id": job_id,
        }
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results
        if session_id is not None:
            input_["session_id"] = session_id
        if task_id is not None:
            input_["task_id"] = task_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_session_actions(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        job_id: "capo_deadline.types.job_id.JobId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
        session_id: Optional["capo_deadline.types.session_id.SessionId"] = None,
        task_id: Optional["capo_deadline.types.task_id.TaskId"] = None,
    ) -> (
        "AsyncIterator[capo_deadline.types.session_action_summary.SessionActionSummary]"
    ):
        _token = next_token
        while True:
            _response = await self.list_session_actions(
                config_overrides=config_overrides,
                farm_id=farm_id,
                queue_id=queue_id,
                job_id=job_id,
                next_token=_token,
                max_results=max_results,
                session_id=session_id,
                task_id=task_id,
            )
            _page = _resolve_path(_response, ("session_actions",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_sessions(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        job_id: "capo_deadline.types.job_id.JobId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
    ) -> "capo_deadline.types.list_sessions_response.ListSessionsResponse":
        """Lists sessions.

        Args:
            farm_id (str): The farm ID for the list of sessions.
            queue_id (str): The queue ID for the list of sessions
            job_id (str): The job ID for the list of sessions.
            next_token (str, optional): The token for the next set of results, or <code>null</code> to start from the beginning.
            max_results (int, optional): The maximum number of results to return. Use this parameter with <code>NextToken</code> to get results as a set of sequential pages.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.list_sessions_request.ListSessionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.list_sessions_response.ListSessionsResponse"
        ]:
            import capo_deadline._operations.deadline.list_sessions

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.list_sessions.async_list_sessions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListSessions")
        )
        input_: capo_deadline.types.list_sessions_request.ListSessionsRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
            "job_id": job_id,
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

    async def iter_list_sessions(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        job_id: "capo_deadline.types.job_id.JobId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_deadline.types.session_summary.SessionSummary]":
        _token = next_token
        while True:
            _response = await self.list_sessions(
                config_overrides=config_overrides,
                farm_id=farm_id,
                queue_id=queue_id,
                job_id=job_id,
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

    async def list_step_consumers(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        job_id: "capo_deadline.types.job_id.JobId",
        step_id: "capo_deadline.types.step_id.StepId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.integer.Integer"] = None,
    ) -> "capo_deadline.types.list_step_consumers_response.ListStepConsumersResponse":
        """Lists step consumers.

        Args:
            farm_id (str): The farm ID for the list of step consumers.
            queue_id (str): The queue ID for the step consumer.
            job_id (str): The job ID for the step consumer.
            step_id (str): The step ID to include on the list.
            next_token (str, optional): The token for the next set of results, or <code>null</code> to start from the beginning.
            max_results (int, optional): The maximum number of results to return. Use this parameter with <code>NextToken</code> to get results as a set of sequential pages.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.list_step_consumers_request.ListStepConsumersRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.list_step_consumers_response.ListStepConsumersResponse"
        ]:
            import capo_deadline._operations.deadline.list_step_consumers

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.list_step_consumers.async_list_step_consumers(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListStepConsumers")
        )
        input_: capo_deadline.types.list_step_consumers_request.ListStepConsumersRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
            "job_id": job_id,
            "step_id": step_id,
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

    async def iter_list_step_consumers(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        job_id: "capo_deadline.types.job_id.JobId",
        step_id: "capo_deadline.types.step_id.StepId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.integer.Integer"] = None,
    ) -> "AsyncIterator[capo_deadline.types.step_consumer.StepConsumer]":
        _token = next_token
        while True:
            _response = await self.list_step_consumers(
                config_overrides=config_overrides,
                farm_id=farm_id,
                queue_id=queue_id,
                job_id=job_id,
                step_id=step_id,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("consumers",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_step_dependencies(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        job_id: "capo_deadline.types.job_id.JobId",
        step_id: "capo_deadline.types.step_id.StepId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.integer.Integer"] = None,
    ) -> "capo_deadline.types.list_step_dependencies_response.ListStepDependenciesResponse":
        """Lists the dependencies for a step.

        Args:
            farm_id (str): The farm ID for the step dependencies list.
            queue_id (str): The queue ID for the step dependencies list.
            job_id (str): The job ID for the step dependencies list.
            step_id (str): The step ID to include on the list.
            next_token (str, optional): The token for the next set of results, or <code>null</code> to start from the beginning.
            max_results (int, optional): The maximum number of results to return. Use this parameter with <code>NextToken</code> to get results as a set of sequential pages.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.list_step_dependencies_request.ListStepDependenciesRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.list_step_dependencies_response.ListStepDependenciesResponse"
        ]:
            import capo_deadline._operations.deadline.list_step_dependencies

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.list_step_dependencies.async_list_step_dependencies(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListStepDependencies")
        )
        input_: capo_deadline.types.list_step_dependencies_request.ListStepDependenciesRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
            "job_id": job_id,
            "step_id": step_id,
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

    async def iter_list_step_dependencies(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        job_id: "capo_deadline.types.job_id.JobId",
        step_id: "capo_deadline.types.step_id.StepId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.integer.Integer"] = None,
    ) -> "AsyncIterator[capo_deadline.types.step_dependency.StepDependency]":
        _token = next_token
        while True:
            _response = await self.list_step_dependencies(
                config_overrides=config_overrides,
                farm_id=farm_id,
                queue_id=queue_id,
                job_id=job_id,
                step_id=step_id,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("dependencies",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_steps(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        job_id: "capo_deadline.types.job_id.JobId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
    ) -> "capo_deadline.types.list_steps_response.ListStepsResponse":
        """Lists steps for a job.

        Args:
            farm_id (str): The farm ID to include on the list of steps.
            queue_id (str): The queue ID to include on the list of steps.
            job_id (str): The job ID to include on the list of steps.
            next_token (str, optional): The token for the next set of results, or <code>null</code> to start from the beginning.
            max_results (int, optional): The maximum number of results to return. Use this parameter with <code>NextToken</code> to get results as a set of sequential pages.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.list_steps_request.ListStepsRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.list_steps_response.ListStepsResponse"
        ]:
            import capo_deadline._operations.deadline.list_steps

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.list_steps.async_list_steps(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListSteps")
        )
        input_: capo_deadline.types.list_steps_request.ListStepsRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
            "job_id": job_id,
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

    async def iter_list_steps(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        job_id: "capo_deadline.types.job_id.JobId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_deadline.types.step_summary.StepSummary]":
        _token = next_token
        while True:
            _response = await self.list_steps(
                config_overrides=config_overrides,
                farm_id=farm_id,
                queue_id=queue_id,
                job_id=job_id,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("steps",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_tasks(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        job_id: "capo_deadline.types.job_id.JobId",
        step_id: "capo_deadline.types.step_id.StepId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
    ) -> "capo_deadline.types.list_tasks_response.ListTasksResponse":
        """Lists tasks for a job.

        Args:
            farm_id (str): The farm ID connected to the tasks.
            queue_id (str): The queue ID connected to the tasks.
            job_id (str): The job ID for the tasks.
            step_id (str): The step ID for the tasks.
            next_token (str, optional): The token for the next set of results, or <code>null</code> to start from the beginning.
            max_results (int, optional): The maximum number of results to return. Use this parameter with <code>NextToken</code> to get results as a set of sequential pages.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.list_tasks_request.ListTasksRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.list_tasks_response.ListTasksResponse"
        ]:
            import capo_deadline._operations.deadline.list_tasks

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.list_tasks.async_list_tasks(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_deadline.types.list_tasks_response.ListTasksResponse",
        ) -> dict[str, Any]:
            import capo_deadline.types.list_tasks_response

            return capo_deadline.types.list_tasks_response._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListTasks", redact_output=_redact_output),
        )
        input_: capo_deadline.types.list_tasks_request.ListTasksRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
            "job_id": job_id,
            "step_id": step_id,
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

    async def iter_list_tasks(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        job_id: "capo_deadline.types.job_id.JobId",
        step_id: "capo_deadline.types.step_id.StepId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_deadline.types.task_summary.TaskSummary]":
        _token = next_token
        while True:
            _response = await self.list_tasks(
                config_overrides=config_overrides,
                farm_id=farm_id,
                queue_id=queue_id,
                job_id=job_id,
                step_id=step_id,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("tasks",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def update_session(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        job_id: "capo_deadline.types.job_id.JobId",
        session_id: "capo_deadline.types.session_id.SessionId",
        target_lifecycle_status: "capo_deadline.types.session_lifecycle_target_status.SessionLifecycleTargetStatus",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        client_token: Optional["capo_deadline.types.client_token.ClientToken"] = None,
    ) -> "capo_deadline.types.update_session_response.UpdateSessionResponse":
        """Updates a session.

        Args:
            farm_id (str): The farm ID to update in the session.
            queue_id (str): The queue ID to update in the session.
            job_id (str): The job ID to update in the session.
            session_id (str): The session ID to update.
            client_token (str, optional): The unique token which the server uses to recognize retries of the same request.
            target_lifecycle_status (capo_deadline.types.session_lifecycle_target_status.SessionLifecycleTargetStatus): The life cycle status to update in the session.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.conflict_exception.ConflictException: Your request has conflicting operations. This can occur if you're trying to perform more than one operation on the same resource at the same time.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.update_session_request.UpdateSessionRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.update_session_response.UpdateSessionResponse"
        ]:
            import capo_deadline._operations.deadline.update_session

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.update_session.async_update_session(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateSession")
        )
        input_: capo_deadline.types.update_session_request.UpdateSessionRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
            "job_id": job_id,
            "session_id": session_id,
            "target_lifecycle_status": target_lifecycle_status,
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

    async def update_step(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        job_id: "capo_deadline.types.job_id.JobId",
        step_id: "capo_deadline.types.step_id.StepId",
        target_task_run_status: "capo_deadline.types.step_target_task_run_status.StepTargetTaskRunStatus",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        client_token: Optional["capo_deadline.types.client_token.ClientToken"] = None,
    ) -> "capo_deadline.types.update_step_response.UpdateStepResponse":
        """Updates a step.

        Args:
            farm_id (str): The farm ID to update.
            queue_id (str): The queue ID to update.
            job_id (str): The job ID to update.
            step_id (str): The step ID to update.
            client_token (str, optional): The unique token which the server uses to recognize retries of the same request.
            target_task_run_status (capo_deadline.types.step_target_task_run_status.StepTargetTaskRunStatus): The task status to update the step's tasks to.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.conflict_exception.ConflictException: Your request has conflicting operations. This can occur if you're trying to perform more than one operation on the same resource at the same time.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.update_step_request.UpdateStepRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.update_step_response.UpdateStepResponse"
        ]:
            import capo_deadline._operations.deadline.update_step

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.update_step.async_update_step(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateStep")
        )
        input_: capo_deadline.types.update_step_request.UpdateStepRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
            "job_id": job_id,
            "step_id": step_id,
            "target_task_run_status": target_task_run_status,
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

    async def update_task(
        self,
        *,
        farm_id: "capo_deadline.types.farm_id.FarmId",
        queue_id: "capo_deadline.types.queue_id.QueueId",
        job_id: "capo_deadline.types.job_id.JobId",
        step_id: "capo_deadline.types.step_id.StepId",
        task_id: "capo_deadline.types.task_id.TaskId",
        target_run_status: "capo_deadline.types.task_target_run_status.TaskTargetRunStatus",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        client_token: Optional["capo_deadline.types.client_token.ClientToken"] = None,
    ) -> "capo_deadline.types.update_task_response.UpdateTaskResponse":
        """Updates a task.

        Args:
            farm_id (str): The farm ID to update.
            queue_id (str): The queue ID to update.
            job_id (str): The job ID to update.
            step_id (str): The step ID to update.
            task_id (str): The task ID to update.
            client_token (str, optional): The unique token which the server uses to recognize retries of the same request.
            target_run_status (capo_deadline.types.task_target_run_status.TaskTargetRunStatus): The run status with which to start the task.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.conflict_exception.ConflictException: Your request has conflicting operations. This can occur if you're trying to perform more than one operation on the same resource at the same time.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.update_task_request.UpdateTaskRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.update_task_response.UpdateTaskResponse"
        ]:
            import capo_deadline._operations.deadline.update_task

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.update_task.async_update_task(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateTask")
        )
        input_: capo_deadline.types.update_task_request.UpdateTaskRequest = {
            "farm_id": farm_id,
            "queue_id": queue_id,
            "job_id": job_id,
            "step_id": step_id,
            "task_id": task_id,
            "target_run_status": target_run_status,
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

    async def create_license_endpoint(
        self,
        *,
        vpc_id: "capo_deadline.types.vpc_id.VpcId",
        subnet_ids: "capo_deadline.types.subnet_id_list.SubnetIdList",
        security_group_ids: "capo_deadline.types.security_group_id_list.SecurityGroupIdList",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        client_token: Optional["capo_deadline.types.client_token.ClientToken"] = None,
        tags: Optional["capo_deadline.types.tags.Tags"] = None,
    ) -> "capo_deadline.types.create_license_endpoint_response.CreateLicenseEndpointResponse":
        """Creates a license endpoint to integrate your various licensed software used for rendering on Deadline Cloud.

        Args:
            client_token (str, optional): The unique token which the server uses to recognize retries of the same request.
            vpc_id (str): The VPC (virtual private cloud) ID to use with the license endpoint.
            subnet_ids (list[str]): The subnet IDs.
            security_group_ids (list[str]): The security group IDs.
            tags (dict[str, str], optional): Each tag consists of a tag key and a tag value. Tag keys and values are both required, but tag values can be empty strings.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.conflict_exception.ConflictException: Your request has conflicting operations. This can occur if you're trying to perform more than one operation on the same resource at the same time.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: You exceeded your service quota. Service quotas, also referred to as limits, are the maximum number of service resources or operations for your Amazon Web Services account.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.create_license_endpoint_request.CreateLicenseEndpointRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.create_license_endpoint_response.CreateLicenseEndpointResponse"
        ]:
            import capo_deadline._operations.deadline.create_license_endpoint

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.create_license_endpoint.async_create_license_endpoint(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateLicenseEndpoint")
        )
        input_: capo_deadline.types.create_license_endpoint_request.CreateLicenseEndpointRequest = {
            "vpc_id": vpc_id,
            "subnet_ids": subnet_ids,
            "security_group_ids": security_group_ids,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_license_endpoint(
        self,
        *,
        license_endpoint_id: "capo_deadline.types.license_endpoint_id.LicenseEndpointId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.get_license_endpoint_response.GetLicenseEndpointResponse":
        """Gets a licence endpoint.

        Args:
            license_endpoint_id (str): The license endpoint ID.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.get_license_endpoint_request.GetLicenseEndpointRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.get_license_endpoint_response.GetLicenseEndpointResponse"
        ]:
            import capo_deadline._operations.deadline.get_license_endpoint

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.get_license_endpoint.async_get_license_endpoint(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetLicenseEndpoint")
        )
        input_: capo_deadline.types.get_license_endpoint_request.GetLicenseEndpointRequest = {
            "license_endpoint_id": license_endpoint_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def wait_until_license_endpoint_valid(
        self,
        *,
        license_endpoint_id: "capo_deadline.types.license_endpoint_id.LicenseEndpointId",
        max_wait_time: float,
        min_delay: float = 10,
        max_delay: float = 1140,
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.get_license_endpoint_response.GetLicenseEndpointResponse":
        """Wait until a LicenseEndpoint is Ready. Use this after invoking CreateLicenseEndpoint.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            license_endpoint_id (str): The license endpoint ID.
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_deadline.types.get_license_endpoint_response.GetLicenseEndpointResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_license_endpoint(  # noqa: F841
                    config_overrides=config_overrides,
                    license_endpoint_id=license_endpoint_id,
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "READY"
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "NOT_READY"
            ):
                raise WaiterFailedError(
                    "license_endpoint_valid",
                    "output status stringEquals NOT_READY (state=failure)",
                )
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("license_endpoint_valid", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def wait_until_license_endpoint_deleted(
        self,
        *,
        license_endpoint_id: "capo_deadline.types.license_endpoint_id.LicenseEndpointId",
        max_wait_time: float,
        min_delay: float = 10,
        max_delay: float = 2340,
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> ServiceError:
        """Wait until a LicenseEndpoint is Deleted. Use this after invoking DeleteLicenseEndpoint.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            license_endpoint_id (str): The license endpoint ID.
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_deadline.types.get_license_endpoint_response.GetLicenseEndpointResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_license_endpoint(  # noqa: F841
                    config_overrides=config_overrides,
                    license_endpoint_id=license_endpoint_id,
                )
            except ServiceError as e:
                op_error = e
            if op_error is not None and op_error.code == "ResourceNotFoundException":
                return op_error
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "NOT_READY"
            ):
                raise WaiterFailedError(
                    "license_endpoint_deleted",
                    "output status stringEquals NOT_READY (state=failure)",
                )
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("license_endpoint_deleted", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def delete_license_endpoint(
        self,
        *,
        license_endpoint_id: "capo_deadline.types.license_endpoint_id.LicenseEndpointId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.delete_license_endpoint_response.DeleteLicenseEndpointResponse":
        """Deletes a license endpoint.

        Args:
            license_endpoint_id (str): The license endpoint ID of the license endpoint to delete.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.conflict_exception.ConflictException: Your request has conflicting operations. This can occur if you're trying to perform more than one operation on the same resource at the same time.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.delete_license_endpoint_request.DeleteLicenseEndpointRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.delete_license_endpoint_response.DeleteLicenseEndpointResponse"
        ]:
            import capo_deadline._operations.deadline.delete_license_endpoint

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.delete_license_endpoint.async_delete_license_endpoint(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteLicenseEndpoint")
        )
        input_: capo_deadline.types.delete_license_endpoint_request.DeleteLicenseEndpointRequest = {
            "license_endpoint_id": license_endpoint_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_license_endpoints(
        self,
        *,
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
    ) -> "capo_deadline.types.list_license_endpoints_response.ListLicenseEndpointsResponse":
        """Lists license endpoints.

        Args:
            next_token (str, optional): The token for the next set of results, or <code>null</code> to start from the beginning.
            max_results (int, optional): The maximum number of results to return. Use this parameter with <code>NextToken</code> to get results as a set of sequential pages.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.list_license_endpoints_request.ListLicenseEndpointsRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.list_license_endpoints_response.ListLicenseEndpointsResponse"
        ]:
            import capo_deadline._operations.deadline.list_license_endpoints

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.list_license_endpoints.async_list_license_endpoints(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListLicenseEndpoints")
        )
        input_: capo_deadline.types.list_license_endpoints_request.ListLicenseEndpointsRequest = {}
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

    async def iter_list_license_endpoints(
        self,
        *,
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_deadline.types.license_endpoint_summary.LicenseEndpointSummary]":
        _token = next_token
        while True:
            _response = await self.list_license_endpoints(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("license_endpoints",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def delete_metered_product(
        self,
        *,
        license_endpoint_id: "capo_deadline.types.license_endpoint_id.LicenseEndpointId",
        product_id: "capo_deadline.types.metered_product_id.MeteredProductId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.delete_metered_product_response.DeleteMeteredProductResponse":
        """Deletes a metered product.

        Args:
            license_endpoint_id (str): The ID of the license endpoint from which to remove the metered product.
            product_id (str): The product ID to remove from the license endpoint.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.delete_metered_product_request.DeleteMeteredProductRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.delete_metered_product_response.DeleteMeteredProductResponse"
        ]:
            import capo_deadline._operations.deadline.delete_metered_product

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.delete_metered_product.async_delete_metered_product(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteMeteredProduct")
        )
        input_: capo_deadline.types.delete_metered_product_request.DeleteMeteredProductRequest = {
            "license_endpoint_id": license_endpoint_id,
            "product_id": product_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_metered_products(
        self,
        *,
        license_endpoint_id: "capo_deadline.types.license_endpoint_id.LicenseEndpointId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
    ) -> (
        "capo_deadline.types.list_metered_products_response.ListMeteredProductsResponse"
    ):
        """Lists metered products.

        Args:
            license_endpoint_id (str): The license endpoint ID to include on the list of metered products.
            next_token (str, optional): The token for the next set of results, or <code>null</code> to start from the beginning.
            max_results (int, optional): The maximum number of results to return. Use this parameter with <code>NextToken</code> to get results as a set of sequential pages.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.list_metered_products_request.ListMeteredProductsRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.list_metered_products_response.ListMeteredProductsResponse"
        ]:
            import capo_deadline._operations.deadline.list_metered_products

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.list_metered_products.async_list_metered_products(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListMeteredProducts")
        )
        input_: capo_deadline.types.list_metered_products_request.ListMeteredProductsRequest = {
            "license_endpoint_id": license_endpoint_id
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

    async def iter_list_metered_products(
        self,
        *,
        license_endpoint_id: "capo_deadline.types.license_endpoint_id.LicenseEndpointId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_deadline.types.metered_product_summary.MeteredProductSummary]":
        _token = next_token
        while True:
            _response = await self.list_metered_products(
                config_overrides=config_overrides,
                license_endpoint_id=license_endpoint_id,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("metered_products",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def put_metered_product(
        self,
        *,
        license_endpoint_id: "capo_deadline.types.license_endpoint_id.LicenseEndpointId",
        product_id: "capo_deadline.types.metered_product_id.MeteredProductId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.put_metered_product_response.PutMeteredProductResponse":
        """Adds a metered product.

        Args:
            license_endpoint_id (str): The license endpoint ID to add to the metered product.
            product_id (str): The product ID to add to the metered product.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.put_metered_product_request.PutMeteredProductRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.put_metered_product_response.PutMeteredProductResponse"
        ]:
            import capo_deadline._operations.deadline.put_metered_product

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.put_metered_product.async_put_metered_product(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutMeteredProduct")
        )
        input_: capo_deadline.types.put_metered_product_request.PutMeteredProductRequest = {
            "license_endpoint_id": license_endpoint_id,
            "product_id": product_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_monitor(
        self,
        *,
        display_name: "capo_deadline.types.resource_name.ResourceName",
        identity_center_instance_arn: "capo_deadline.types.identity_center_instance_arn.IdentityCenterInstanceArn",
        subdomain: "capo_deadline.types.subdomain.Subdomain",
        role_arn: "capo_deadline.types.iam_role_arn.IamRoleArn",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        client_token: Optional["capo_deadline.types.client_token.ClientToken"] = None,
        identity_center_region: Optional["capo_deadline.types.region.Region"] = None,
        tags: Optional["capo_deadline.types.tags.Tags"] = None,
    ) -> "capo_deadline.types.create_monitor_response.CreateMonitorResponse":
        """<p>Creates an Amazon Web Services Deadline Cloud monitor that you can use to view your farms, queues, and fleets. After you submit a job, you can track the progress of the tasks and steps that make up the job, and then download the job's results. </p>

        Args:
            client_token (str, optional): The unique token which the server uses to recognize retries of the same request.
            display_name (str): <p>The name that you give the monitor that is displayed in the Deadline Cloud console.</p> <important> <p>This field can store any content. Escape or encode this content before displaying it on a webpage or any other system that might interpret the content of this field.</p> </important>
            identity_center_instance_arn (str): The Amazon Resource Name of the IAM Identity Center instance that authenticates monitor users.
            identity_center_region (str, optional): The Region where IAM Identity Center is enabled. Required when IAM Identity Center is in a different Region than the monitor.
            subdomain (str): The subdomain to use when creating the monitor URL. The full URL of the monitor is subdomain.Region.deadlinecloud.amazonaws.com.
            role_arn (str): The Amazon Resource Name of the IAM role that the monitor uses to connect to Deadline Cloud. Every user that signs in to the monitor using IAM Identity Center uses this role to access Deadline Cloud resources.
            tags (dict[str, str], optional): The tags to add to your monitor. Each tag consists of a tag key and a tag value. Tag keys and values are both required, but tag values can be empty strings.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: You exceeded your service quota. Service quotas, also referred to as limits, are the maximum number of service resources or operations for your Amazon Web Services account.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.create_monitor_request.CreateMonitorRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.create_monitor_response.CreateMonitorResponse"
        ]:
            import capo_deadline._operations.deadline.create_monitor

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.create_monitor.async_create_monitor(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateMonitor")
        )
        input_: capo_deadline.types.create_monitor_request.CreateMonitorRequest = {
            "display_name": display_name,
            "identity_center_instance_arn": identity_center_instance_arn,
            "subdomain": subdomain,
            "role_arn": role_arn,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if identity_center_region is not None:
            input_["identity_center_region"] = identity_center_region
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_monitor(
        self,
        *,
        monitor_id: "capo_deadline.types.monitor_id.MonitorId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.get_monitor_response.GetMonitorResponse":
        """Gets information about the specified monitor.

        Args:
            monitor_id (str): The unique identifier for the monitor. This ID is returned by the <code>CreateMonitor</code> operation.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.get_monitor_request.GetMonitorRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.get_monitor_response.GetMonitorResponse"
        ]:
            import capo_deadline._operations.deadline.get_monitor

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.get_monitor.async_get_monitor(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetMonitor")
        )
        input_: capo_deadline.types.get_monitor_request.GetMonitorRequest = {
            "monitor_id": monitor_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_monitor(
        self,
        *,
        monitor_id: "capo_deadline.types.monitor_id.MonitorId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        subdomain: Optional["capo_deadline.types.subdomain.Subdomain"] = None,
        display_name: Optional["capo_deadline.types.resource_name.ResourceName"] = None,
        role_arn: Optional["capo_deadline.types.iam_role_arn.IamRoleArn"] = None,
    ) -> "capo_deadline.types.update_monitor_response.UpdateMonitorResponse":
        """Modifies the settings for a Deadline Cloud monitor. You can modify one or all of the settings when you call <code>UpdateMonitor</code>.

        Args:
            monitor_id (str): The unique identifier of the monitor to update.
            subdomain (str, optional): The new value of the subdomain to use when forming the monitor URL.
            display_name (str, optional): <p>The new value to use for the monitor's display name.</p> <important> <p>This field can store any content. Escape or encode this content before displaying it on a webpage or any other system that might interpret the content of this field.</p> </important>
            role_arn (str, optional): The Amazon Resource Name of the new IAM role to use with the monitor.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.update_monitor_request.UpdateMonitorRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.update_monitor_response.UpdateMonitorResponse"
        ]:
            import capo_deadline._operations.deadline.update_monitor

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.update_monitor.async_update_monitor(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateMonitor")
        )
        input_: capo_deadline.types.update_monitor_request.UpdateMonitorRequest = {
            "monitor_id": monitor_id
        }
        if subdomain is not None:
            input_["subdomain"] = subdomain
        if display_name is not None:
            input_["display_name"] = display_name
        if role_arn is not None:
            input_["role_arn"] = role_arn

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_monitor(
        self,
        *,
        monitor_id: "capo_deadline.types.monitor_id.MonitorId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.delete_monitor_response.DeleteMonitorResponse":
        """Removes a Deadline Cloud monitor. After you delete a monitor, you can create a new one and attach farms to the monitor.

        Args:
            monitor_id (str): The unique identifier of the monitor to delete. This ID is returned by the <code>CreateMonitor</code> operation, and is included in the response to the <code>GetMonitor</code> operation.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.delete_monitor_request.DeleteMonitorRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.delete_monitor_response.DeleteMonitorResponse"
        ]:
            import capo_deadline._operations.deadline.delete_monitor

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.delete_monitor.async_delete_monitor(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteMonitor")
        )
        input_: capo_deadline.types.delete_monitor_request.DeleteMonitorRequest = {
            "monitor_id": monitor_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_monitors(
        self,
        *,
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
    ) -> "capo_deadline.types.list_monitors_response.ListMonitorsResponse":
        """Gets a list of your monitors in Deadline Cloud.

        Args:
            next_token (str, optional): The token for the next set of results, or <code>null</code> to start from the beginning.
            max_results (int, optional): The maximum number of results to return. Use this parameter with <code>NextToken</code> to get results as a set of sequential pages.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.list_monitors_request.ListMonitorsRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.list_monitors_response.ListMonitorsResponse"
        ]:
            import capo_deadline._operations.deadline.list_monitors

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.list_monitors.async_list_monitors(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListMonitors")
        )
        input_: capo_deadline.types.list_monitors_request.ListMonitorsRequest = {}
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

    async def iter_list_monitors(
        self,
        *,
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
        next_token: Optional["capo_deadline.types.next_token.NextToken"] = None,
        max_results: Optional["capo_deadline.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_deadline.types.monitor_summary.MonitorSummary]":
        _token = next_token
        while True:
            _response = await self.list_monitors(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("monitors",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_monitor_settings(
        self,
        *,
        monitor_id: "capo_deadline.types.monitor_id.MonitorId",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.get_monitor_settings_response.GetMonitorSettingsResponse":
        """Gets the settings for a Deadline Cloud monitor.

        Args:
            monitor_id (str): The unique identifier of the monitor. This ID is returned by the <code>CreateMonitor</code> operation, and is included in the response to the <code>ListMonitors</code> operation.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get monitor settings

            >>> await client.get_monitor_settings(monitor_id='monitor-1234567890abcdef1234567890abcdef')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.get_monitor_settings_request.GetMonitorSettingsRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.get_monitor_settings_response.GetMonitorSettingsResponse"
        ]:
            import capo_deadline._operations.deadline.get_monitor_settings

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.get_monitor_settings.async_get_monitor_settings(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetMonitorSettings")
        )
        input_: capo_deadline.types.get_monitor_settings_request.GetMonitorSettingsRequest = {
            "monitor_id": monitor_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_monitor_settings(
        self,
        *,
        monitor_id: "capo_deadline.types.monitor_id.MonitorId",
        settings: "capo_deadline.types.settings_map.SettingsMap",
        config_overrides: Optional[AsyncdeadlineClientConfig] = None,
    ) -> "capo_deadline.types.update_monitor_settings_response.UpdateMonitorSettingsResponse":
        """Updates the settings for a Deadline Cloud monitor. Keys present in the request are upserted; keys absent are left unchanged. Send an empty string value to delete a key.

        Args:
            monitor_id (str): The unique identifier of the monitor to update settings for.
            settings (dict[str, str]): The monitor settings to update as key-value pairs. Keys present in the request are upserted; keys absent are left unchanged. Send an empty string value to delete a key.

        Raises:
            capo_deadline.errors.access_denied_exception.AccessDeniedException: You don't have permission to perform the action.
            capo_deadline.errors.internal_server_error_exception.InternalServerErrorException: Deadline Cloud can't process your request right now. Try again later.
            capo_deadline.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource can't be found.
            capo_deadline.errors.throttling_exception.ThrottlingException: Your request exceeded a request rate quota.
            capo_deadline.errors.validation_exception.ValidationException: The request isn't valid. This can occur if your request contains malformed JSON or unsupported characters.
            capo_deadline.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Update monitor settings

            >>> await client.update_monitor_settings(monitor_id='monitor-1234567890abcdef1234567890abcdef', settings={'idcApplicationArn': 'arn:aws:sso::123456789012:application/ins-1234567890abcdef/apl-1234567890abcdef'})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_deadline.types.update_monitor_settings_request.UpdateMonitorSettingsRequest]",
        ) -> AsyncOperationResponse[
            "capo_deadline.types.update_monitor_settings_response.UpdateMonitorSettingsResponse"
        ]:
            import capo_deadline._operations.deadline.update_monitor_settings

            (
                output,
                http_response,
            ) = await capo_deadline._operations.deadline.update_monitor_settings.async_update_monitor_settings(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateMonitorSettings")
        )
        input_: capo_deadline.types.update_monitor_settings_request.UpdateMonitorSettingsRequest = {
            "monitor_id": monitor_id,
            "settings": settings,
        }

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
