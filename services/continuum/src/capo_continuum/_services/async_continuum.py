"""Generated from Smithy shape ``com.amazonaws.continuum#Continuum``."""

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

import capo_continuum._auth._signers
import capo_continuum._auth._sigv4
from capo_continuum._async import anysleep
from capo_continuum._auth._identity import Credentials
from capo_continuum._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_continuum._auth._zapros_handler import AuthMiddleware
from capo_continuum._pagination import resolve_path as _resolve_path
from capo_continuum._resources.continuum.collector import AsyncCollector
from capo_continuum._resources.continuum.environment import AsyncEnvironment
from capo_continuum._resources.continuum.integration import AsyncIntegration
from capo_continuum._services._aws_config import aaws_config
from capo_continuum._services._pipeline import (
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
from capo_continuum._waiters import path_matches
from capo_continuum.errors import ServiceError, WaiterFailedError, WaiterTimeoutError

if TYPE_CHECKING:
    import capo_continuum.types.associate_collector_input
    import capo_continuum.types.associate_collector_output
    import capo_continuum.types.associated_collector
    import capo_continuum.types.associated_environment
    import capo_continuum.types.association_client_token
    import capo_continuum.types.association_collector_arn
    import capo_continuum.types.aws_account_id
    import capo_continuum.types.batch_delete_pentests_input
    import capo_continuum.types.batch_delete_pentests_output
    import capo_continuum.types.batch_get_pentest_findings_input
    import capo_continuum.types.batch_get_pentest_findings_output
    import capo_continuum.types.batch_get_pentest_job_tasks_input
    import capo_continuum.types.batch_get_pentest_job_tasks_output
    import capo_continuum.types.batch_get_pentest_jobs_input
    import capo_continuum.types.batch_get_pentest_jobs_output
    import capo_continuum.types.batch_get_pentest_threat_model_runs_input
    import capo_continuum.types.batch_get_pentest_threat_model_runs_output
    import capo_continuum.types.batch_get_pentest_threats_input
    import capo_continuum.types.batch_get_pentest_threats_output
    import capo_continuum.types.batch_get_pentests_input
    import capo_continuum.types.batch_get_pentests_output
    import capo_continuum.types.batch_get_target_domains_input
    import capo_continuum.types.batch_get_target_domains_output
    import capo_continuum.types.client_token
    import capo_continuum.types.code_scan_summary
    import capo_continuum.types.collector_client_token
    import capo_continuum.types.collector_id
    import capo_continuum.types.collector_name
    import capo_continuum.types.collector_type
    import capo_continuum.types.create_code_finding_input
    import capo_continuum.types.create_code_finding_output
    import capo_continuum.types.create_code_scan_input
    import capo_continuum.types.create_code_scan_output
    import capo_continuum.types.create_collector_input
    import capo_continuum.types.create_collector_output
    import capo_continuum.types.create_environment_configuration
    import capo_continuum.types.create_environment_input
    import capo_continuum.types.create_environment_output
    import capo_continuum.types.create_integration_input
    import capo_continuum.types.create_integration_output
    import capo_continuum.types.create_package_decision_request
    import capo_continuum.types.create_package_decision_response
    import capo_continuum.types.create_pentest_input
    import capo_continuum.types.create_pentest_output
    import capo_continuum.types.create_supply_chain_policy_exception_request
    import capo_continuum.types.create_supply_chain_policy_exception_response
    import capo_continuum.types.create_supply_chain_policy_request
    import capo_continuum.types.create_supply_chain_policy_response
    import capo_continuum.types.create_target_domain_input
    import capo_continuum.types.create_target_domain_output
    import capo_continuum.types.decision_evidence
    import capo_continuum.types.decision_id
    import capo_continuum.types.delete_collector_input
    import capo_continuum.types.delete_environment_input
    import capo_continuum.types.delete_integration_input
    import capo_continuum.types.delete_supply_chain_policy_exception_request
    import capo_continuum.types.delete_supply_chain_policy_request
    import capo_continuum.types.delete_target_domain_input
    import capo_continuum.types.delete_target_domain_output
    import capo_continuum.types.disassociate_collector_input
    import capo_continuum.types.domain_verification_method
    import capo_continuum.types.environment_arn
    import capo_continuum.types.environment_id
    import capo_continuum.types.environment_list_entry
    import capo_continuum.types.environment_name
    import capo_continuum.types.environment_source_role_arn
    import capo_continuum.types.finding_client_token
    import capo_continuum.types.finding_id
    import capo_continuum.types.finding_summary
    import capo_continuum.types.get_code_finding_input
    import capo_continuum.types.get_code_finding_output
    import capo_continuum.types.get_code_issue_artifact_input
    import capo_continuum.types.get_code_issue_artifact_output
    import capo_continuum.types.get_code_issue_input
    import capo_continuum.types.get_code_issue_output
    import capo_continuum.types.get_code_scan_input
    import capo_continuum.types.get_code_scan_output
    import capo_continuum.types.get_collector_data_access_authorization_input
    import capo_continuum.types.get_collector_data_access_authorization_output
    import capo_continuum.types.get_collector_input
    import capo_continuum.types.get_collector_output
    import capo_continuum.types.get_environment_input
    import capo_continuum.types.get_environment_output
    import capo_continuum.types.get_integration_input
    import capo_continuum.types.get_integration_output
    import capo_continuum.types.get_package_decision_request
    import capo_continuum.types.get_package_decision_response
    import capo_continuum.types.get_resource_policy_input
    import capo_continuum.types.get_resource_policy_output
    import capo_continuum.types.get_supply_chain_managed_policy_request
    import capo_continuum.types.get_supply_chain_managed_policy_response
    import capo_continuum.types.get_supply_chain_policy_exception_request
    import capo_continuum.types.get_supply_chain_policy_exception_response
    import capo_continuum.types.get_supply_chain_policy_request
    import capo_continuum.types.get_supply_chain_policy_response
    import capo_continuum.types.get_vulnerability_request
    import capo_continuum.types.get_vulnerability_response
    import capo_continuum.types.integration_authorization_provider_type
    import capo_continuum.types.integration_client_token
    import capo_continuum.types.integration_id
    import capo_continuum.types.integration_name
    import capo_continuum.types.integration_summary
    import capo_continuum.types.issue_artifact_id
    import capo_continuum.types.issue_artifact_item
    import capo_continuum.types.issue_artifact_type
    import capo_continuum.types.issue_id
    import capo_continuum.types.issue_summary
    import capo_continuum.types.kms_key_id
    import capo_continuum.types.kubernetes_cluster_role_configuration
    import capo_continuum.types.kubernetes_cluster_role_update
    import capo_continuum.types.list_associated_collectors_input
    import capo_continuum.types.list_associated_collectors_output
    import capo_continuum.types.list_associated_environments_input
    import capo_continuum.types.list_associated_environments_output
    import capo_continuum.types.list_code_findings_input
    import capo_continuum.types.list_code_findings_output
    import capo_continuum.types.list_code_issue_artifacts_input
    import capo_continuum.types.list_code_issue_artifacts_output
    import capo_continuum.types.list_code_issues_input
    import capo_continuum.types.list_code_issues_output
    import capo_continuum.types.list_code_scans_input
    import capo_continuum.types.list_code_scans_output
    import capo_continuum.types.list_collectors_input
    import capo_continuum.types.list_collectors_output
    import capo_continuum.types.list_decision_evidence_request
    import capo_continuum.types.list_decision_evidence_response
    import capo_continuum.types.list_environments_input
    import capo_continuum.types.list_environments_output
    import capo_continuum.types.list_integrations_input
    import capo_continuum.types.list_integrations_output
    import capo_continuum.types.list_package_decisions_request
    import capo_continuum.types.list_package_decisions_response
    import capo_continuum.types.list_pentest_actor_messages_input
    import capo_continuum.types.list_pentest_actor_messages_output
    import capo_continuum.types.list_pentest_discovered_endpoints_input
    import capo_continuum.types.list_pentest_discovered_endpoints_output
    import capo_continuum.types.list_pentest_findings_input
    import capo_continuum.types.list_pentest_findings_output
    import capo_continuum.types.list_pentest_integrated_resources_input
    import capo_continuum.types.list_pentest_integrated_resources_output
    import capo_continuum.types.list_pentest_job_tasks_input
    import capo_continuum.types.list_pentest_job_tasks_output
    import capo_continuum.types.list_pentest_jobs_input
    import capo_continuum.types.list_pentest_jobs_output
    import capo_continuum.types.list_pentest_threat_model_runs_input
    import capo_continuum.types.list_pentest_threat_model_runs_output
    import capo_continuum.types.list_pentest_threats_input
    import capo_continuum.types.list_pentest_threats_output
    import capo_continuum.types.list_pentests_input
    import capo_continuum.types.list_pentests_output
    import capo_continuum.types.list_supply_chain_policies_request
    import capo_continuum.types.list_supply_chain_policies_response
    import capo_continuum.types.list_supply_chain_policy_exceptions_request
    import capo_continuum.types.list_supply_chain_policy_exceptions_response
    import capo_continuum.types.list_tags_for_resource_input
    import capo_continuum.types.list_tags_for_resource_output
    import capo_continuum.types.list_target_domains_input
    import capo_continuum.types.list_target_domains_output
    import capo_continuum.types.managed_policy_id
    import capo_continuum.types.max_results
    import capo_continuum.types.next_token
    import capo_continuum.types.package_decision_summary
    import capo_continuum.types.package_url
    import capo_continuum.types.pentest_actor_message
    import capo_continuum.types.pentest_assets
    import capo_continuum.types.pentest_clean_up_strategy
    import capo_continuum.types.pentest_cloud_watch_log
    import capo_continuum.types.pentest_code_remediation_strategy
    import capo_continuum.types.pentest_confidence_level
    import capo_continuum.types.pentest_discovered_endpoint
    import capo_continuum.types.pentest_finding_id_list
    import capo_continuum.types.pentest_finding_status
    import capo_continuum.types.pentest_finding_summary
    import capo_continuum.types.pentest_id_list
    import capo_continuum.types.pentest_integrated_resource_input_item_list
    import capo_continuum.types.pentest_integrated_resource_summary
    import capo_continuum.types.pentest_integration_id
    import capo_continuum.types.pentest_job_id_list
    import capo_continuum.types.pentest_job_summary
    import capo_continuum.types.pentest_job_type
    import capo_continuum.types.pentest_network_traffic_config
    import capo_continuum.types.pentest_resource_type
    import capo_continuum.types.pentest_risk_level
    import capo_continuum.types.pentest_risk_type_list
    import capo_continuum.types.pentest_service_role
    import capo_continuum.types.pentest_skill_type_list
    import capo_continuum.types.pentest_step_name
    import capo_continuum.types.pentest_summary
    import capo_continuum.types.pentest_task_id_list
    import capo_continuum.types.pentest_task_summary
    import capo_continuum.types.pentest_threat_id_list
    import capo_continuum.types.pentest_threat_model_run_id_list
    import capo_continuum.types.pentest_threat_model_run_summary
    import capo_continuum.types.pentest_threat_modeling_strategy
    import capo_continuum.types.pentest_threat_summary
    import capo_continuum.types.pentest_vpc_config
    import capo_continuum.types.policy_exception_id
    import capo_continuum.types.policy_exception_summary
    import capo_continuum.types.policy_id
    import capo_continuum.types.policy_list_entry
    import capo_continuum.types.provider_configuration
    import capo_continuum.types.put_resource_policy_input
    import capo_continuum.types.put_resource_policy_output
    import capo_continuum.types.resource_policy_input_document
    import capo_continuum.types.resource_policy_revision_id
    import capo_continuum.types.resource_policy_target_arn
    import capo_continuum.types.scan_client_token
    import capo_continuum.types.scan_run_id
    import capo_continuum.types.sensitive_customer_note
    import capo_continuum.types.sensitive_exploit_code
    import capo_continuum.types.sensitive_finding_reasoning
    import capo_continuum.types.sensitive_vulnerability_description
    import capo_continuum.types.start_integration_authorization_input
    import capo_continuum.types.start_integration_authorization_output
    import capo_continuum.types.start_pentest_code_remediation_input
    import capo_continuum.types.start_pentest_code_remediation_output
    import capo_continuum.types.start_pentest_job_input
    import capo_continuum.types.start_pentest_job_output
    import capo_continuum.types.start_pentest_threat_model_run_input
    import capo_continuum.types.start_pentest_threat_model_run_output
    import capo_continuum.types.stop_pentest_job_input
    import capo_continuum.types.stop_pentest_job_output
    import capo_continuum.types.stop_pentest_threat_model_run_input
    import capo_continuum.types.stop_pentest_threat_model_run_output
    import capo_continuum.types.string_list
    import capo_continuum.types.supply_chain_policy
    import capo_continuum.types.supply_chain_policy_exception
    import capo_continuum.types.supply_chain_policy_type
    import capo_continuum.types.tag_key_list
    import capo_continuum.types.tag_map
    import capo_continuum.types.tag_resource_input
    import capo_continuum.types.tag_resource_output
    import capo_continuum.types.taggable_resource_arn
    import capo_continuum.types.target_domain_id
    import capo_continuum.types.target_domain_id_list
    import capo_continuum.types.target_domain_summary
    import capo_continuum.types.untag_resource_input
    import capo_continuum.types.untag_resource_output
    import capo_continuum.types.update_collector_input
    import capo_continuum.types.update_collector_output
    import capo_continuum.types.update_environment_configuration
    import capo_continuum.types.update_environment_input
    import capo_continuum.types.update_environment_output
    import capo_continuum.types.update_integration_input
    import capo_continuum.types.update_integration_output
    import capo_continuum.types.update_pentest_finding_input
    import capo_continuum.types.update_pentest_finding_output
    import capo_continuum.types.update_pentest_input
    import capo_continuum.types.update_pentest_integrated_resources_input
    import capo_continuum.types.update_pentest_integrated_resources_output
    import capo_continuum.types.update_pentest_output
    import capo_continuum.types.update_provider_configuration
    import capo_continuum.types.update_supply_chain_policy_exception_request
    import capo_continuum.types.update_supply_chain_policy_exception_response
    import capo_continuum.types.update_supply_chain_policy_request
    import capo_continuum.types.update_supply_chain_policy_response
    import capo_continuum.types.update_target_domain_input
    import capo_continuum.types.update_target_domain_output
    import capo_continuum.types.verify_target_domain_input
    import capo_continuum.types.verify_target_domain_output
    import capo_continuum.types.vulnerability_id


class AsyncContinuumClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    use_fips: bool | None
    endpoint: str | None
    region: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncContinuumClient:
    """A client for the ``Continuum`` service.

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
        self._config = AsyncContinuumClientConfig(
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
        self.collector = AsyncCollector(self)
        self.environment = AsyncEnvironment(self)
        self.integration = AsyncIntegration(self)

    def _operation_options(
        self,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncContinuumClientConfig = config_overrides or {}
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

    async def batch_delete_pentests(
        self,
        *,
        pentest_ids: "capo_continuum.types.pentest_id_list.PentestIdList",
        environment_id: str,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.batch_delete_pentests_output.BatchDeletePentestsOutput":
        """<p>Deletes multiple penetration tests in a single request.</p>

        Args:
            pentest_ids (list[str]): <p>List of pentest IDs to delete.</p>
            environment_id (str): <p>ID of the Continuum Environment.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the state of the resource and try again.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota. Request a quota increase or reduce your usage, then try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.batch_delete_pentests_input.BatchDeletePentestsInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.batch_delete_pentests_output.BatchDeletePentestsOutput"
        ]:
            import capo_continuum._operations.continuum.batch_delete_pentests

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.batch_delete_pentests.async_batch_delete_pentests(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_continuum.types.batch_delete_pentests_output.BatchDeletePentestsOutput",
        ) -> dict[str, Any]:
            import capo_continuum.types.batch_delete_pentests_output

            return capo_continuum.types.batch_delete_pentests_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("BatchDeletePentests", redact_output=_redact_output),
        )
        input_: capo_continuum.types.batch_delete_pentests_input.BatchDeletePentestsInput = {
            "pentest_ids": pentest_ids,
            "environment_id": environment_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def batch_get_pentest_findings(
        self,
        *,
        environment_id: str,
        finding_ids: "capo_continuum.types.pentest_finding_id_list.PentestFindingIdList",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.batch_get_pentest_findings_output.BatchGetPentestFindingsOutput":
        """<p>Retrieves multiple security testing findings in a single request.</p>

        Args:
            environment_id (str): <p>ID of the Continuum Environment.</p>
            finding_ids (list[str]): <p>List of finding IDs to retrieve.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.batch_get_pentest_findings_input.BatchGetPentestFindingsInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.batch_get_pentest_findings_output.BatchGetPentestFindingsOutput"
        ]:
            import capo_continuum._operations.continuum.batch_get_pentest_findings

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.batch_get_pentest_findings.async_batch_get_pentest_findings(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_continuum.types.batch_get_pentest_findings_output.BatchGetPentestFindingsOutput",
        ) -> dict[str, Any]:
            import capo_continuum.types.batch_get_pentest_findings_output

            return capo_continuum.types.batch_get_pentest_findings_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("BatchGetPentestFindings", redact_output=_redact_output),
        )
        input_: capo_continuum.types.batch_get_pentest_findings_input.BatchGetPentestFindingsInput = {
            "environment_id": environment_id,
            "finding_ids": finding_ids,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def batch_get_pentest_jobs(
        self,
        *,
        pentest_job_ids: "capo_continuum.types.pentest_job_id_list.PentestJobIdList",
        environment_id: str,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.batch_get_pentest_jobs_output.BatchGetPentestJobsOutput":
        """<p>Retrieves multiple security testing jobs in a single request.</p>

        Args:
            pentest_job_ids (list[str]): <p>List of pentest job IDs to retrieve.</p>
            environment_id (str): <p>ID of the Continuum Environment.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.batch_get_pentest_jobs_input.BatchGetPentestJobsInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.batch_get_pentest_jobs_output.BatchGetPentestJobsOutput"
        ]:
            import capo_continuum._operations.continuum.batch_get_pentest_jobs

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.batch_get_pentest_jobs.async_batch_get_pentest_jobs(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_continuum.types.batch_get_pentest_jobs_output.BatchGetPentestJobsOutput",
        ) -> dict[str, Any]:
            import capo_continuum.types.batch_get_pentest_jobs_output

            return capo_continuum.types.batch_get_pentest_jobs_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("BatchGetPentestJobs", redact_output=_redact_output),
        )
        input_: capo_continuum.types.batch_get_pentest_jobs_input.BatchGetPentestJobsInput = {
            "pentest_job_ids": pentest_job_ids,
            "environment_id": environment_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def batch_get_pentest_job_tasks(
        self,
        *,
        environment_id: str,
        task_ids: "capo_continuum.types.pentest_task_id_list.PentestTaskIdList",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.batch_get_pentest_job_tasks_output.BatchGetPentestJobTasksOutput":
        """<p>Retrieves multiple security testing tasks for a pentest job in a single request.</p>

        Args:
            environment_id (str): <p>ID of the Continuum Environment.</p>
            task_ids (list[str]): <p>List of task IDs to retrieve.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.batch_get_pentest_job_tasks_input.BatchGetPentestJobTasksInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.batch_get_pentest_job_tasks_output.BatchGetPentestJobTasksOutput"
        ]:
            import capo_continuum._operations.continuum.batch_get_pentest_job_tasks

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.batch_get_pentest_job_tasks.async_batch_get_pentest_job_tasks(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_continuum.types.batch_get_pentest_job_tasks_output.BatchGetPentestJobTasksOutput",
        ) -> dict[str, Any]:
            import capo_continuum.types.batch_get_pentest_job_tasks_output

            return capo_continuum.types.batch_get_pentest_job_tasks_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("BatchGetPentestJobTasks", redact_output=_redact_output),
        )
        input_: capo_continuum.types.batch_get_pentest_job_tasks_input.BatchGetPentestJobTasksInput = {
            "environment_id": environment_id,
            "task_ids": task_ids,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def batch_get_pentests(
        self,
        *,
        pentest_ids: "capo_continuum.types.pentest_id_list.PentestIdList",
        environment_id: str,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.batch_get_pentests_output.BatchGetPentestsOutput":
        """<p>Retrieves multiple penetration tests in a single request.</p>

        Args:
            pentest_ids (list[str]): <p>List of pentest IDs to retrieve.</p>
            environment_id (str): <p>ID of the Continuum Environment.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.batch_get_pentests_input.BatchGetPentestsInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.batch_get_pentests_output.BatchGetPentestsOutput"
        ]:
            import capo_continuum._operations.continuum.batch_get_pentests

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.batch_get_pentests.async_batch_get_pentests(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_continuum.types.batch_get_pentests_output.BatchGetPentestsOutput",
        ) -> dict[str, Any]:
            import capo_continuum.types.batch_get_pentests_output

            return capo_continuum.types.batch_get_pentests_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("BatchGetPentests", redact_output=_redact_output),
        )
        input_: capo_continuum.types.batch_get_pentests_input.BatchGetPentestsInput = {
            "pentest_ids": pentest_ids,
            "environment_id": environment_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def batch_get_pentest_threat_model_runs(
        self,
        *,
        pentest_threat_model_run_ids: "capo_continuum.types.pentest_threat_model_run_id_list.PentestThreatModelRunIdList",
        environment_id: str,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.batch_get_pentest_threat_model_runs_output.BatchGetPentestThreatModelRunsOutput":
        """<p>Retrieves details for one or more pentest threat model runs.</p>

        Args:
            pentest_threat_model_run_ids (list[str]): <p>The list of pentest threat model run identifiers to retrieve.</p>
            environment_id (str): <p>ID of the Continuum Environment.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.batch_get_pentest_threat_model_runs_input.BatchGetPentestThreatModelRunsInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.batch_get_pentest_threat_model_runs_output.BatchGetPentestThreatModelRunsOutput"
        ]:
            import capo_continuum._operations.continuum.batch_get_pentest_threat_model_runs

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.batch_get_pentest_threat_model_runs.async_batch_get_pentest_threat_model_runs(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_continuum.types.batch_get_pentest_threat_model_runs_output.BatchGetPentestThreatModelRunsOutput",
        ) -> dict[str, Any]:
            import capo_continuum.types.batch_get_pentest_threat_model_runs_output

            return capo_continuum.types.batch_get_pentest_threat_model_runs_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "BatchGetPentestThreatModelRuns", redact_output=_redact_output
            ),
        )
        input_: capo_continuum.types.batch_get_pentest_threat_model_runs_input.BatchGetPentestThreatModelRunsInput = {
            "pentest_threat_model_run_ids": pentest_threat_model_run_ids,
            "environment_id": environment_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def batch_get_pentest_threats(
        self,
        *,
        threat_ids: "capo_continuum.types.pentest_threat_id_list.PentestThreatIdList",
        environment_id: str,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.batch_get_pentest_threats_output.BatchGetPentestThreatsOutput":
        """<p>Retrieves details for one or more threats.</p>

        Args:
            threat_ids (list[str]): <p>List of threat IDs to retrieve.</p>
            environment_id (str): <p>ID of the Continuum Environment.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.batch_get_pentest_threats_input.BatchGetPentestThreatsInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.batch_get_pentest_threats_output.BatchGetPentestThreatsOutput"
        ]:
            import capo_continuum._operations.continuum.batch_get_pentest_threats

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.batch_get_pentest_threats.async_batch_get_pentest_threats(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_continuum.types.batch_get_pentest_threats_output.BatchGetPentestThreatsOutput",
        ) -> dict[str, Any]:
            import capo_continuum.types.batch_get_pentest_threats_output

            return (
                capo_continuum.types.batch_get_pentest_threats_output._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("BatchGetPentestThreats", redact_output=_redact_output),
        )
        input_: capo_continuum.types.batch_get_pentest_threats_input.BatchGetPentestThreatsInput = {
            "threat_ids": threat_ids,
            "environment_id": environment_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def batch_get_target_domains(
        self,
        *,
        target_domain_ids: "capo_continuum.types.target_domain_id_list.TargetDomainIdList",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.batch_get_target_domains_output.BatchGetTargetDomainsOutput":
        """<p>Retrieves multiple target domains in a single request.</p>

        Args:
            target_domain_ids (list[str]): <p>List of target domain IDs to retrieve.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.batch_get_target_domains_input.BatchGetTargetDomainsInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.batch_get_target_domains_output.BatchGetTargetDomainsOutput"
        ]:
            import capo_continuum._operations.continuum.batch_get_target_domains

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.batch_get_target_domains.async_batch_get_target_domains(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("BatchGetTargetDomains")
        )
        input_: capo_continuum.types.batch_get_target_domains_input.BatchGetTargetDomainsInput = {
            "target_domain_ids": target_domain_ids
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_package_decision(
        self,
        *,
        purl: "capo_continuum.types.package_url.PackageUrl",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        client_token: Optional["capo_continuum.types.client_token.ClientToken"] = None,
    ) -> "capo_continuum.types.create_package_decision_response.CreatePackageDecisionResponse":
        """<p>Evaluates one package against the service-managed malicious-package baseline and the calling account's policies, and records an immutable decision. Call it before installing a package to learn whether to allow or deny it.</p>

        Args:
            purl (str): <p>The package URL (purl) of the package version to evaluate, such as <code>pkg:npm/lodash@4.17.21</code>.</p>
            client_token (str, optional): <p>Idempotency token. Generated SDKs fill it automatically. Within one hour, the same token with the same parameters returns the original decision, and the same token with different parameters returns ValidationException. Requests without a token are rejected with ValidationException.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.create_package_decision_request.CreatePackageDecisionRequest]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.create_package_decision_response.CreatePackageDecisionResponse"
        ]:
            import capo_continuum._operations.continuum.create_package_decision

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.create_package_decision.async_create_package_decision(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreatePackageDecision")
        )
        input_: capo_continuum.types.create_package_decision_request.CreatePackageDecisionRequest = {
            "purl": purl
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

    async def create_pentest(
        self,
        *,
        title: str,
        environment_id: str,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        assets: Optional["capo_continuum.types.pentest_assets.PentestAssets"] = None,
        exclude_risk_types: Optional[
            "capo_continuum.types.pentest_risk_type_list.PentestRiskTypeList"
        ] = None,
        service_role: Optional[
            "capo_continuum.types.pentest_service_role.PentestServiceRole"
        ] = None,
        log_config: Optional[
            "capo_continuum.types.pentest_cloud_watch_log.PentestCloudWatchLog"
        ] = None,
        network_traffic_config: Optional[
            "capo_continuum.types.pentest_network_traffic_config.PentestNetworkTrafficConfig"
        ] = None,
        code_remediation_strategy: Optional[
            "capo_continuum.types.pentest_code_remediation_strategy.PentestCodeRemediationStrategy"
        ] = None,
        threat_modeling_strategy: Optional[
            "capo_continuum.types.pentest_threat_modeling_strategy.PentestThreatModelingStrategy"
        ] = None,
        clean_up_strategy: Optional[
            "capo_continuum.types.pentest_clean_up_strategy.PentestCleanUpStrategy"
        ] = None,
        disable_managed_skills: Optional[
            "capo_continuum.types.pentest_skill_type_list.PentestSkillTypeList"
        ] = None,
        vpc_config: Optional[
            "capo_continuum.types.pentest_vpc_config.PentestVpcConfig"
        ] = None,
        max_task_hours: Optional[float] = None,
    ) -> "capo_continuum.types.create_pentest_output.CreatePentestOutput":
        """<p>Creates a new penetration test configuration.</p>

        Args:
            title (str): <p>Title of the penetration test.</p>
            assets (capo_continuum.types.pentest_assets.PentestAssets, optional): <p>Assets to be tested during the penetration test.</p>
            exclude_risk_types (list[capo_continuum.types.pentest_risk_type.PentestRiskType], optional): <p>A list of risk types excluded from the pentest execution.</p>
            service_role (str, optional): <p>Service role ARN for accessing customer resources.</p>
            log_config (capo_continuum.types.pentest_cloud_watch_log.PentestCloudWatchLog, optional): <p>CloudWatch log group and stream prefix where pentest execution logs are stored.</p>
            environment_id (str): <p>ID of the Continuum Environment.</p>
            network_traffic_config (capo_continuum.types.pentest_network_traffic_config.PentestNetworkTrafficConfig, optional): <p>Configuration for network traffic filtering.</p>
            code_remediation_strategy (capo_continuum.types.pentest_code_remediation_strategy.PentestCodeRemediationStrategy, optional): <p>Strategy for code remediation on findings.</p>
            threat_modeling_strategy (capo_continuum.types.pentest_threat_modeling_strategy.PentestThreatModelingStrategy, optional): <p>Strategy for threat modeling when the pentest runs.</p>
            clean_up_strategy (capo_continuum.types.pentest_clean_up_strategy.PentestCleanUpStrategy, optional): <p>Strategy for cleaning up resources after pentest job completion.</p>
            disable_managed_skills (list[capo_continuum.types.pentest_skill_type.PentestSkillType], optional): <p>List of managed skills to disable for this pentest.</p>
            vpc_config (capo_continuum.types.pentest_vpc_config.PentestVpcConfig, optional): <p>VPC configuration that the security testing environment accesses.</p>
            max_task_hours (float, optional): <p>Max billable agent-hours for jobs created from this pentest.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the state of the resource and try again.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota. Request a quota increase or reduce your usage, then try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.create_pentest_input.CreatePentestInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.create_pentest_output.CreatePentestOutput"
        ]:
            import capo_continuum._operations.continuum.create_pentest

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.create_pentest.async_create_pentest(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_continuum.types.create_pentest_input.CreatePentestInput",
        ) -> dict[str, Any]:
            import capo_continuum.types.create_pentest_input

            return capo_continuum.types.create_pentest_input._redact_sensitive(input_)

        def _redact_output(
            output: "capo_continuum.types.create_pentest_output.CreatePentestOutput",
        ) -> dict[str, Any]:
            import capo_continuum.types.create_pentest_output

            return capo_continuum.types.create_pentest_output._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreatePentest",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_continuum.types.create_pentest_input.CreatePentestInput = {
            "title": title,
            "environment_id": environment_id,
        }
        if assets is not None:
            input_["assets"] = assets
        if exclude_risk_types is not None:
            input_["exclude_risk_types"] = exclude_risk_types
        if service_role is not None:
            input_["service_role"] = service_role
        if log_config is not None:
            input_["log_config"] = log_config
        if network_traffic_config is not None:
            input_["network_traffic_config"] = network_traffic_config
        if code_remediation_strategy is not None:
            input_["code_remediation_strategy"] = code_remediation_strategy
        if threat_modeling_strategy is not None:
            input_["threat_modeling_strategy"] = threat_modeling_strategy
        if clean_up_strategy is not None:
            input_["clean_up_strategy"] = clean_up_strategy
        if disable_managed_skills is not None:
            input_["disable_managed_skills"] = disable_managed_skills
        if vpc_config is not None:
            input_["vpc_config"] = vpc_config
        if max_task_hours is not None:
            input_["max_task_hours"] = max_task_hours

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_supply_chain_policy(
        self,
        *,
        policy: "capo_continuum.types.supply_chain_policy.SupplyChainPolicy",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        tags: Optional["capo_continuum.types.tag_map.TagMap"] = None,
        client_token: Optional["capo_continuum.types.client_token.ClientToken"] = None,
    ) -> "capo_continuum.types.create_supply_chain_policy_response.CreateSupplyChainPolicyResponse":
        """<p>Creates a Supply Chain policy in the calling account and Region. A policy holds up to five deny rules, which CreatePackageDecision evaluates for every package.</p>

        Args:
            policy (capo_continuum.types.supply_chain_policy.SupplyChainPolicy): <p>The policy to create: its name, description, and rules.</p>
            tags (dict[str, str], optional): <p>Tags to add to the policy when it's created.</p>
            client_token (str, optional): <p>Idempotency token. Generated SDKs fill it automatically. Within one hour, the same token with the same policy returns the policy it created. The same token with a different policy, or after that policy was deleted, returns ConflictException. Tags are not compared, and a repeated create leaves the policy's tags unchanged.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the state of the resource and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.create_supply_chain_policy_request.CreateSupplyChainPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.create_supply_chain_policy_response.CreateSupplyChainPolicyResponse"
        ]:
            import capo_continuum._operations.continuum.create_supply_chain_policy

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.create_supply_chain_policy.async_create_supply_chain_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateSupplyChainPolicy")
        )
        input_: capo_continuum.types.create_supply_chain_policy_request.CreateSupplyChainPolicyRequest = {
            "policy": policy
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

    async def create_supply_chain_policy_exception(
        self,
        *,
        exception: "capo_continuum.types.supply_chain_policy_exception.SupplyChainPolicyException",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        tags: Optional["capo_continuum.types.tag_map.TagMap"] = None,
        client_token: Optional["capo_continuum.types.client_token.ClientToken"] = None,
    ) -> "capo_continuum.types.create_supply_chain_policy_exception_response.CreateSupplyChainPolicyExceptionResponse":
        """<p>Creates a policy exception that suppresses specific rules of one policy, customer-managed or service-managed, for packages that match a package identity, until the exception expires. An exception never produces an allow decision on its own.</p>

        Args:
            exception (capo_continuum.types.supply_chain_policy_exception.SupplyChainPolicyException): <p>The exception to create: the policy and rules it suppresses, the package it applies to, a justification, and an expiry time.</p>
            tags (dict[str, str], optional): <p>Tags to add to the policy exception when it's created.</p>
            client_token (str, optional): <p>Idempotency token. Generated SDKs fill it automatically. Within one hour, the same token with the same exception returns the exception it created. The same token with a different exception, or after that exception was deleted, returns ConflictException. Tags are not compared, and a repeated create leaves the exception's tags unchanged.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the state of the resource and try again.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.create_supply_chain_policy_exception_request.CreateSupplyChainPolicyExceptionRequest]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.create_supply_chain_policy_exception_response.CreateSupplyChainPolicyExceptionResponse"
        ]:
            import capo_continuum._operations.continuum.create_supply_chain_policy_exception

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.create_supply_chain_policy_exception.async_create_supply_chain_policy_exception(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateSupplyChainPolicyException")
        )
        input_: capo_continuum.types.create_supply_chain_policy_exception_request.CreateSupplyChainPolicyExceptionRequest = {
            "exception": exception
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

    async def create_target_domain(
        self,
        *,
        target_domain_name: str,
        verification_method: "capo_continuum.types.domain_verification_method.DomainVerificationMethod",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        tags: Optional["capo_continuum.types.tag_map.TagMap"] = None,
    ) -> "capo_continuum.types.create_target_domain_output.CreateTargetDomainOutput":
        """<p>Creates a target domain.</p>

        Args:
            target_domain_name (str): <p>Domain name of the target domain.</p>
            verification_method (capo_continuum.types.domain_verification_method.DomainVerificationMethod): <p>Verification method for the target domain.</p>
            tags (dict[str, str], optional): <p>Tags to add to the target domain when it's created.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the state of the resource and try again.</p>
            capo_continuum.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota. Request a quota increase or reduce your usage, then try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.create_target_domain_input.CreateTargetDomainInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.create_target_domain_output.CreateTargetDomainOutput"
        ]:
            import capo_continuum._operations.continuum.create_target_domain

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.create_target_domain.async_create_target_domain(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateTargetDomain")
        )
        input_: capo_continuum.types.create_target_domain_input.CreateTargetDomainInput = {
            "target_domain_name": target_domain_name,
            "verification_method": verification_method,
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

    async def delete_supply_chain_policy(
        self,
        *,
        id: "capo_continuum.types.policy_id.PolicyId",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> None:
        """<p>Deletes a policy and every policy exception that references it.</p>

        Args:
            id (str): <p>The ID of the policy to delete.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the state of the resource and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.delete_supply_chain_policy_request.DeleteSupplyChainPolicyRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_continuum._operations.continuum.delete_supply_chain_policy

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.delete_supply_chain_policy.async_delete_supply_chain_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteSupplyChainPolicy")
        )
        input_: capo_continuum.types.delete_supply_chain_policy_request.DeleteSupplyChainPolicyRequest = {
            "id": id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_supply_chain_policy_exception(
        self,
        *,
        id: "capo_continuum.types.policy_exception_id.PolicyExceptionId",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> None:
        """<p>Deletes a policy exception. Subsequent decisions no longer consider this exception.</p>

        Args:
            id (str): <p>The ID of the policy exception to delete.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the state of the resource and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.delete_supply_chain_policy_exception_request.DeleteSupplyChainPolicyExceptionRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_continuum._operations.continuum.delete_supply_chain_policy_exception

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.delete_supply_chain_policy_exception.async_delete_supply_chain_policy_exception(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteSupplyChainPolicyException")
        )
        input_: capo_continuum.types.delete_supply_chain_policy_exception_request.DeleteSupplyChainPolicyExceptionRequest = {
            "id": id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_target_domain(
        self,
        *,
        target_domain_id: "capo_continuum.types.target_domain_id.TargetDomainId",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.delete_target_domain_output.DeleteTargetDomainOutput":
        """<p>Deletes a target domain record.</p>

        Args:
            target_domain_id (str): <p>Unique identifier of the target domain to delete.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the state of the resource and try again.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.delete_target_domain_input.DeleteTargetDomainInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.delete_target_domain_output.DeleteTargetDomainOutput"
        ]:
            import capo_continuum._operations.continuum.delete_target_domain

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.delete_target_domain.async_delete_target_domain(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteTargetDomain")
        )
        input_: capo_continuum.types.delete_target_domain_input.DeleteTargetDomainInput = {
            "target_domain_id": target_domain_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_package_decision(
        self,
        *,
        decision_id: "capo_continuum.types.decision_id.DecisionId",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> (
        "capo_continuum.types.get_package_decision_response.GetPackageDecisionResponse"
    ):
        """<p>Returns one package decision owned by the calling account. Never re-evaluates. Use ListDecisionEvidence to read the evidence recorded for the decision.</p>

        Args:
            decision_id (str): <p>The ID of the decision, as returned by CreatePackageDecision.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.get_package_decision_request.GetPackageDecisionRequest]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.get_package_decision_response.GetPackageDecisionResponse"
        ]:
            import capo_continuum._operations.continuum.get_package_decision

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.get_package_decision.async_get_package_decision(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetPackageDecision")
        )
        input_: capo_continuum.types.get_package_decision_request.GetPackageDecisionRequest = {
            "decision_id": decision_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_resource_policy(
        self,
        *,
        arn: "capo_continuum.types.resource_policy_target_arn.ResourcePolicyTargetArn",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.get_resource_policy_output.GetResourcePolicyOutput":
        """<p>Retrieves the resource policy attached to a Continuum resource.</p>

        Args:
            arn (str): <p>The Amazon Resource Name (ARN) of the resource.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.get_resource_policy_input.GetResourcePolicyInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.get_resource_policy_output.GetResourcePolicyOutput"
        ]:
            import capo_continuum._operations.continuum.get_resource_policy

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.get_resource_policy.async_get_resource_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_continuum.types.get_resource_policy_output.GetResourcePolicyOutput",
        ) -> dict[str, Any]:
            import capo_continuum.types.get_resource_policy_output

            return capo_continuum.types.get_resource_policy_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetResourcePolicy", redact_output=_redact_output),
        )
        input_: capo_continuum.types.get_resource_policy_input.GetResourcePolicyInput = {
            "arn": arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_supply_chain_managed_policy(
        self,
        *,
        id: "capo_continuum.types.managed_policy_id.ManagedPolicyId",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.get_supply_chain_managed_policy_response.GetSupplyChainManagedPolicyResponse":
        """<p>Returns one read-only policy created and managed by an AWS service, such as the malicious-package baseline. You can read a service-managed policy and create policy exceptions for it, but you can't change or delete it.</p>

        Args:
            id (str): <p>The ID of the service-managed policy. ListSupplyChainPolicies returns the IDs.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.get_supply_chain_managed_policy_request.GetSupplyChainManagedPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.get_supply_chain_managed_policy_response.GetSupplyChainManagedPolicyResponse"
        ]:
            import capo_continuum._operations.continuum.get_supply_chain_managed_policy

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.get_supply_chain_managed_policy.async_get_supply_chain_managed_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetSupplyChainManagedPolicy")
        )
        input_: capo_continuum.types.get_supply_chain_managed_policy_request.GetSupplyChainManagedPolicyRequest = {
            "id": id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_supply_chain_policy(
        self,
        *,
        id: "capo_continuum.types.policy_id.PolicyId",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.get_supply_chain_policy_response.GetSupplyChainPolicyResponse":
        """<p>Returns one policy owned by the calling account. The path identifier is the opaque ID returned by CreateSupplyChainPolicy.</p>

        Args:
            id (str): <p>The ID of the policy.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.get_supply_chain_policy_request.GetSupplyChainPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.get_supply_chain_policy_response.GetSupplyChainPolicyResponse"
        ]:
            import capo_continuum._operations.continuum.get_supply_chain_policy

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.get_supply_chain_policy.async_get_supply_chain_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetSupplyChainPolicy")
        )
        input_: capo_continuum.types.get_supply_chain_policy_request.GetSupplyChainPolicyRequest = {
            "id": id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_supply_chain_policy_exception(
        self,
        *,
        id: "capo_continuum.types.policy_exception_id.PolicyExceptionId",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.get_supply_chain_policy_exception_response.GetSupplyChainPolicyExceptionResponse":
        """<p>Returns one policy exception owned by the calling account, with its status computed from expiresAt. The path identifier is the opaque ID returned by CreateSupplyChainPolicyException.</p>

        Args:
            id (str): <p>The ID of the policy exception.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.get_supply_chain_policy_exception_request.GetSupplyChainPolicyExceptionRequest]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.get_supply_chain_policy_exception_response.GetSupplyChainPolicyExceptionResponse"
        ]:
            import capo_continuum._operations.continuum.get_supply_chain_policy_exception

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.get_supply_chain_policy_exception.async_get_supply_chain_policy_exception(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetSupplyChainPolicyException")
        )
        input_: capo_continuum.types.get_supply_chain_policy_exception_request.GetSupplyChainPolicyExceptionRequest = {
            "id": id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_vulnerability(
        self,
        *,
        vulnerability_id: "capo_continuum.types.vulnerability_id.VulnerabilityId",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.get_vulnerability_response.GetVulnerabilityResponse":
        """<p>Returns metadata for one vulnerability ID, such as an ID from MandatoryBaselineEvidence.vulnerabilityIds.</p>

        Args:
            vulnerability_id (str): <p>The vulnerability ID, such as CVE-2024-1234 or an ID from MandatoryBaselineEvidence.vulnerabilityIds.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.get_vulnerability_request.GetVulnerabilityRequest]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.get_vulnerability_response.GetVulnerabilityResponse"
        ]:
            import capo_continuum._operations.continuum.get_vulnerability

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.get_vulnerability.async_get_vulnerability(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetVulnerability")
        )
        input_: capo_continuum.types.get_vulnerability_request.GetVulnerabilityRequest = {
            "vulnerability_id": vulnerability_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_decision_evidence(
        self,
        *,
        decision_id: "capo_continuum.types.decision_id.DecisionId",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "capo_continuum.types.list_decision_evidence_response.ListDecisionEvidenceResponse":
        """<p>Returns the immutable evidence recorded for one decision: which baseline, rules, and policy exceptions applied to the package. Never re-evaluates.</p>

        Args:
            decision_id (str): <p>The ID of the decision, as returned by CreatePackageDecision.</p>
            max_results (int, optional): <p>The maximum number of evidence items to return, from 1 to 100.</p>
            next_token (str, optional): <p>The token returned by a previous call, to get the next page of evidence.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.list_decision_evidence_request.ListDecisionEvidenceRequest]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.list_decision_evidence_response.ListDecisionEvidenceResponse"
        ]:
            import capo_continuum._operations.continuum.list_decision_evidence

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.list_decision_evidence.async_list_decision_evidence(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListDecisionEvidence")
        )
        input_: capo_continuum.types.list_decision_evidence_request.ListDecisionEvidenceRequest = {
            "decision_id": decision_id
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

    async def iter_list_decision_evidence(
        self,
        *,
        decision_id: "capo_continuum.types.decision_id.DecisionId",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_continuum.types.decision_evidence.DecisionEvidence]":
        _token = next_token
        while True:
            _response = await self.list_decision_evidence(
                config_overrides=config_overrides,
                decision_id=decision_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("evidence",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_package_decisions(
        self,
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        completed_after: Optional[datetime.datetime] = None,
        completed_before: Optional[datetime.datetime] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "capo_continuum.types.list_package_decisions_response.ListPackageDecisionsResponse":
        """<p>Lists the package decisions made for the calling account, newest first by completedAt. Decisions are retained for 45 days.</p>

        Args:
            completed_after (datetime.datetime, optional): <p>Only return decisions completed at or after this time.</p>
            completed_before (datetime.datetime, optional): <p>Only return decisions completed before this time.</p>
            max_results (int, optional): <p>The maximum number of decisions to return, from 1 to 100.</p>
            next_token (str, optional): <p>The token returned by a previous call, to get the next page of decisions.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.list_package_decisions_request.ListPackageDecisionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.list_package_decisions_response.ListPackageDecisionsResponse"
        ]:
            import capo_continuum._operations.continuum.list_package_decisions

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.list_package_decisions.async_list_package_decisions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListPackageDecisions")
        )
        input_: capo_continuum.types.list_package_decisions_request.ListPackageDecisionsRequest = {}
        if completed_after is not None:
            input_["completed_after"] = completed_after
        if completed_before is not None:
            input_["completed_before"] = completed_before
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

    async def iter_list_package_decisions(
        self,
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        completed_after: Optional[datetime.datetime] = None,
        completed_before: Optional[datetime.datetime] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_continuum.types.package_decision_summary.PackageDecisionSummary]":
        _token = next_token
        while True:
            _response = await self.list_package_decisions(
                config_overrides=config_overrides,
                completed_after=completed_after,
                completed_before=completed_before,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("decisions",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_pentest_actor_messages(
        self,
        *,
        environment_id: str,
        pentest_id: str,
        actor_identifier: str,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "capo_continuum.types.list_pentest_actor_messages_output.ListPentestActorMessagesOutput":
        """<p>Lists the MFA messages received for an actor at its server-generated address.</p>

        Args:
            environment_id (str): <p>ID of the Continuum Environment.</p>
            pentest_id (str): <p>ID of the pentest the actor belongs to.</p>
            actor_identifier (str): <p>Identifier of the actor whose messages to list (case-insensitive).</p>
            max_results (int, optional): <p>Maximum number of messages to return in a single request.</p>
            next_token (str, optional): <p>Token for pagination.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.list_pentest_actor_messages_input.ListPentestActorMessagesInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.list_pentest_actor_messages_output.ListPentestActorMessagesOutput"
        ]:
            import capo_continuum._operations.continuum.list_pentest_actor_messages

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.list_pentest_actor_messages.async_list_pentest_actor_messages(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_continuum.types.list_pentest_actor_messages_output.ListPentestActorMessagesOutput",
        ) -> dict[str, Any]:
            import capo_continuum.types.list_pentest_actor_messages_output

            return capo_continuum.types.list_pentest_actor_messages_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListPentestActorMessages", redact_output=_redact_output),
        )
        input_: capo_continuum.types.list_pentest_actor_messages_input.ListPentestActorMessagesInput = {
            "environment_id": environment_id,
            "pentest_id": pentest_id,
            "actor_identifier": actor_identifier,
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

    async def iter_list_pentest_actor_messages(
        self,
        *,
        environment_id: str,
        pentest_id: str,
        actor_identifier: str,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> (
        "AsyncIterator[capo_continuum.types.pentest_actor_message.PentestActorMessage]"
    ):
        _token = next_token
        while True:
            _response = await self.list_pentest_actor_messages(
                config_overrides=config_overrides,
                environment_id=environment_id,
                pentest_id=pentest_id,
                actor_identifier=actor_identifier,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("messages",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_pentest_discovered_endpoints(
        self,
        *,
        pentest_job_id: str,
        environment_id: str,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
        prefix: Optional[str] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "capo_continuum.types.list_pentest_discovered_endpoints_output.ListPentestDiscoveredEndpointsOutput":
        """<p>Lists discovered endpoints associated with a pentest job with optional URI prefix filtering.</p>

        Args:
            max_results (int, optional): <p>Maximum number of discovered endpoints to return in a single request (default: 50).</p>
            pentest_job_id (str): <p>Identifier of the pentest job ID for which to retrieve discovered endpoints.</p>
            environment_id (str): <p>ID of the Continuum Environment.</p>
            prefix (str, optional): <p>Optional URI prefix filter to narrow down results.</p>
            next_token (str, optional): <p>Token for pagination.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.list_pentest_discovered_endpoints_input.ListPentestDiscoveredEndpointsInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.list_pentest_discovered_endpoints_output.ListPentestDiscoveredEndpointsOutput"
        ]:
            import capo_continuum._operations.continuum.list_pentest_discovered_endpoints

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.list_pentest_discovered_endpoints.async_list_pentest_discovered_endpoints(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_continuum.types.list_pentest_discovered_endpoints_output.ListPentestDiscoveredEndpointsOutput",
        ) -> dict[str, Any]:
            import capo_continuum.types.list_pentest_discovered_endpoints_output

            return capo_continuum.types.list_pentest_discovered_endpoints_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "ListPentestDiscoveredEndpoints", redact_output=_redact_output
            ),
        )
        input_: capo_continuum.types.list_pentest_discovered_endpoints_input.ListPentestDiscoveredEndpointsInput = {
            "pentest_job_id": pentest_job_id,
            "environment_id": environment_id,
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if prefix is not None:
            input_["prefix"] = prefix
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_pentest_discovered_endpoints(
        self,
        *,
        pentest_job_id: str,
        environment_id: str,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
        prefix: Optional[str] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_continuum.types.pentest_discovered_endpoint.PentestDiscoveredEndpoint]":
        _token = next_token
        while True:
            _response = await self.list_pentest_discovered_endpoints(
                config_overrides=config_overrides,
                max_results=max_results,
                pentest_job_id=pentest_job_id,
                environment_id=environment_id,
                prefix=prefix,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("discovered_endpoints",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_pentest_findings(
        self,
        *,
        environment_id: str,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
        pentest_job_id: Optional[str] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
        risk_level: Optional[
            "capo_continuum.types.pentest_risk_level.PentestRiskLevel"
        ] = None,
        status: Optional[
            "capo_continuum.types.pentest_finding_status.PentestFindingStatus"
        ] = None,
        confidence: Optional[
            "capo_continuum.types.pentest_confidence_level.PentestConfidenceLevel"
        ] = None,
        name: Optional[str] = None,
        risk_type: Optional[str] = None,
    ) -> "capo_continuum.types.list_pentest_findings_output.ListPentestFindingsOutput":
        """<p>Lists findings with filtering and pagination support. When filters are applied, the actual number of results returned may be less than the specified limit.</p>

        Args:
            max_results (int, optional): <p>Maximum number of findings to return in a single request (default: 50).</p>
            pentest_job_id (str, optional): <p>Identifier of the pentest job to list findings for.</p>
            environment_id (str): <p>ID of the Continuum Environment.</p>
            next_token (str, optional): <p>Token for pagination.</p>
            risk_level (capo_continuum.types.pentest_risk_level.PentestRiskLevel, optional): <p>Filter findings by risk level.</p>
            status (capo_continuum.types.pentest_finding_status.PentestFindingStatus, optional): <p>Filter findings by status.</p>
            confidence (capo_continuum.types.pentest_confidence_level.PentestConfidenceLevel, optional): <p>Filter findings by confidence level.</p>
            name (str, optional): <p>Filter findings by name (case-insensitive substring search).</p>
            risk_type (str, optional): <p>Filter findings by risk type.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.list_pentest_findings_input.ListPentestFindingsInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.list_pentest_findings_output.ListPentestFindingsOutput"
        ]:
            import capo_continuum._operations.continuum.list_pentest_findings

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.list_pentest_findings.async_list_pentest_findings(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListPentestFindings")
        )
        input_: capo_continuum.types.list_pentest_findings_input.ListPentestFindingsInput = {
            "environment_id": environment_id
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if pentest_job_id is not None:
            input_["pentest_job_id"] = pentest_job_id
        if next_token is not None:
            input_["next_token"] = next_token
        if risk_level is not None:
            input_["risk_level"] = risk_level
        if status is not None:
            input_["status"] = status
        if confidence is not None:
            input_["confidence"] = confidence
        if name is not None:
            input_["name"] = name
        if risk_type is not None:
            input_["risk_type"] = risk_type

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_pentest_findings(
        self,
        *,
        environment_id: str,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
        pentest_job_id: Optional[str] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
        risk_level: Optional[
            "capo_continuum.types.pentest_risk_level.PentestRiskLevel"
        ] = None,
        status: Optional[
            "capo_continuum.types.pentest_finding_status.PentestFindingStatus"
        ] = None,
        confidence: Optional[
            "capo_continuum.types.pentest_confidence_level.PentestConfidenceLevel"
        ] = None,
        name: Optional[str] = None,
        risk_type: Optional[str] = None,
    ) -> "AsyncIterator[capo_continuum.types.pentest_finding_summary.PentestFindingSummary]":
        _token = next_token
        while True:
            _response = await self.list_pentest_findings(
                config_overrides=config_overrides,
                max_results=max_results,
                pentest_job_id=pentest_job_id,
                environment_id=environment_id,
                next_token=_token,
                risk_level=risk_level,
                status=status,
                confidence=confidence,
                name=name,
                risk_type=risk_type,
            )
            _page = _resolve_path(_response, ("findings_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_pentest_integrated_resources(
        self,
        *,
        environment_id: str,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        integration_id: Optional[
            "capo_continuum.types.pentest_integration_id.PentestIntegrationId"
        ] = None,
        resource_type: Optional[
            "capo_continuum.types.pentest_resource_type.PentestResourceType"
        ] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
    ) -> "capo_continuum.types.list_pentest_integrated_resources_output.ListPentestIntegratedResourcesOutput":
        """<p>Lists the integrated resources for an Environment.</p>

        Args:
            environment_id (str): <p>ID of the Continuum Environment.</p>
            integration_id (str, optional): <p>Filter integrated resources by a specific integration.</p>
            resource_type (capo_continuum.types.pentest_resource_type.PentestResourceType, optional): <p>Filter integrated resources by resource type.</p>
            next_token (str, optional): <p>A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the nextToken value returned from the previous request.</p>
            max_results (int, optional): <p>The maximum number of results to return in a single call.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.list_pentest_integrated_resources_input.ListPentestIntegratedResourcesInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.list_pentest_integrated_resources_output.ListPentestIntegratedResourcesOutput"
        ]:
            import capo_continuum._operations.continuum.list_pentest_integrated_resources

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.list_pentest_integrated_resources.async_list_pentest_integrated_resources(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListPentestIntegratedResources")
        )
        input_: capo_continuum.types.list_pentest_integrated_resources_input.ListPentestIntegratedResourcesInput = {
            "environment_id": environment_id
        }
        if integration_id is not None:
            input_["integration_id"] = integration_id
        if resource_type is not None:
            input_["resource_type"] = resource_type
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

    async def iter_list_pentest_integrated_resources(
        self,
        *,
        environment_id: str,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        integration_id: Optional[
            "capo_continuum.types.pentest_integration_id.PentestIntegrationId"
        ] = None,
        resource_type: Optional[
            "capo_continuum.types.pentest_resource_type.PentestResourceType"
        ] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_continuum.types.pentest_integrated_resource_summary.PentestIntegratedResourceSummary]":
        _token = next_token
        while True:
            _response = await self.list_pentest_integrated_resources(
                config_overrides=config_overrides,
                environment_id=environment_id,
                integration_id=integration_id,
                resource_type=resource_type,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("integrated_resource_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_pentest_jobs(
        self,
        *,
        pentest_id: str,
        environment_id: str,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
        job_type: Optional[
            "capo_continuum.types.pentest_job_type.PentestJobType"
        ] = None,
    ) -> "capo_continuum.types.list_pentest_jobs_output.ListPentestJobsOutput":
        """<p>Lists penetration test jobs associated with a penetration test.</p>

        Args:
            max_results (int, optional): <p>Maximum number of pentest jobs to return in a single request.</p>
            pentest_id (str): <p>Identifier of the pentest for which to retrieve associated jobs.</p>
            environment_id (str): <p>ID of the Continuum Environment.</p>
            next_token (str, optional): <p>Token for pagination.</p>
            job_type (capo_continuum.types.pentest_job_type.PentestJobType, optional): <p>Optional filter that returns only pentest jobs of the given type.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.list_pentest_jobs_input.ListPentestJobsInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.list_pentest_jobs_output.ListPentestJobsOutput"
        ]:
            import capo_continuum._operations.continuum.list_pentest_jobs

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.list_pentest_jobs.async_list_pentest_jobs(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListPentestJobs")
        )
        input_: capo_continuum.types.list_pentest_jobs_input.ListPentestJobsInput = {
            "pentest_id": pentest_id,
            "environment_id": environment_id,
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if job_type is not None:
            input_["job_type"] = job_type

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_pentest_jobs(
        self,
        *,
        pentest_id: str,
        environment_id: str,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
        job_type: Optional[
            "capo_continuum.types.pentest_job_type.PentestJobType"
        ] = None,
    ) -> "AsyncIterator[capo_continuum.types.pentest_job_summary.PentestJobSummary]":
        _token = next_token
        while True:
            _response = await self.list_pentest_jobs(
                config_overrides=config_overrides,
                max_results=max_results,
                pentest_id=pentest_id,
                environment_id=environment_id,
                next_token=_token,
                job_type=job_type,
            )
            _page = _resolve_path(_response, ("pentest_job_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_pentest_job_tasks(
        self,
        *,
        environment_id: str,
        pentest_job_id: str,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
        step_name: Optional[
            "capo_continuum.types.pentest_step_name.PentestStepName"
        ] = None,
        category_name: Optional[str] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "capo_continuum.types.list_pentest_job_tasks_output.ListPentestJobTasksOutput":
        """<p>Lists tasks associated with a specific pentest job.</p>

        Args:
            environment_id (str): <p>ID of the Continuum Environment.</p>
            max_results (int, optional): <p>Maximum number of tasks to return in a single request.</p>
            pentest_job_id (str): <p>Identifier of the pentest job whose tasks to list.</p>
            step_name (capo_continuum.types.pentest_step_name.PentestStepName, optional): <p>Filter tasks by step name.</p>
            category_name (str, optional): <p>Filter tasks by category name.</p>
            next_token (str, optional): <p>Token for pagination to retrieve the next set of results.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.list_pentest_job_tasks_input.ListPentestJobTasksInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.list_pentest_job_tasks_output.ListPentestJobTasksOutput"
        ]:
            import capo_continuum._operations.continuum.list_pentest_job_tasks

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.list_pentest_job_tasks.async_list_pentest_job_tasks(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListPentestJobTasks")
        )
        input_: capo_continuum.types.list_pentest_job_tasks_input.ListPentestJobTasksInput = {
            "environment_id": environment_id,
            "pentest_job_id": pentest_job_id,
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if step_name is not None:
            input_["step_name"] = step_name
        if category_name is not None:
            input_["category_name"] = category_name
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_pentest_job_tasks(
        self,
        *,
        environment_id: str,
        pentest_job_id: str,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
        step_name: Optional[
            "capo_continuum.types.pentest_step_name.PentestStepName"
        ] = None,
        category_name: Optional[str] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_continuum.types.pentest_task_summary.PentestTaskSummary]":
        _token = next_token
        while True:
            _response = await self.list_pentest_job_tasks(
                config_overrides=config_overrides,
                environment_id=environment_id,
                max_results=max_results,
                pentest_job_id=pentest_job_id,
                step_name=step_name,
                category_name=category_name,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("task_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_pentests(
        self,
        *,
        environment_id: str,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "capo_continuum.types.list_pentests_output.ListPentestsOutput":
        """<p>Lists penetration tests in an Environment.</p>

        Args:
            max_results (int, optional): <p>Maximum number of pentests to return in a single request.</p>
            next_token (str, optional): <p>Token for pagination.</p>
            environment_id (str): <p>ID of the Continuum Environment.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.list_pentests_input.ListPentestsInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.list_pentests_output.ListPentestsOutput"
        ]:
            import capo_continuum._operations.continuum.list_pentests

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.list_pentests.async_list_pentests(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListPentests")
        )
        input_: capo_continuum.types.list_pentests_input.ListPentestsInput = {
            "environment_id": environment_id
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

    async def iter_list_pentests(
        self,
        *,
        environment_id: str,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_continuum.types.pentest_summary.PentestSummary]":
        _token = next_token
        while True:
            _response = await self.list_pentests(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
                environment_id=environment_id,
            )
            _page = _resolve_path(_response, ("pentest_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_pentest_threat_model_runs(
        self,
        *,
        pentest_id: str,
        environment_id: str,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "capo_continuum.types.list_pentest_threat_model_runs_output.ListPentestThreatModelRunsOutput":
        """<p>Lists pentest threat model runs for a pentest.</p>

        Args:
            pentest_id (str): <p>Identifier of the parent pentest whose threat model runs to list.</p>
            environment_id (str): <p>ID of the Continuum Environment.</p>
            max_results (int, optional): <p>The maximum number of results to return in a single call.</p>
            next_token (str, optional): <p>A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the nextToken value returned from the previous request.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.list_pentest_threat_model_runs_input.ListPentestThreatModelRunsInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.list_pentest_threat_model_runs_output.ListPentestThreatModelRunsOutput"
        ]:
            import capo_continuum._operations.continuum.list_pentest_threat_model_runs

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.list_pentest_threat_model_runs.async_list_pentest_threat_model_runs(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListPentestThreatModelRuns")
        )
        input_: capo_continuum.types.list_pentest_threat_model_runs_input.ListPentestThreatModelRunsInput = {
            "pentest_id": pentest_id,
            "environment_id": environment_id,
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

    async def iter_list_pentest_threat_model_runs(
        self,
        *,
        pentest_id: str,
        environment_id: str,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_continuum.types.pentest_threat_model_run_summary.PentestThreatModelRunSummary]":
        _token = next_token
        while True:
            _response = await self.list_pentest_threat_model_runs(
                config_overrides=config_overrides,
                pentest_id=pentest_id,
                environment_id=environment_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("pentest_threat_model_run_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_pentest_threats(
        self,
        *,
        pentest_threat_model_run_id: str,
        environment_id: str,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
    ) -> "capo_continuum.types.list_pentest_threats_output.ListPentestThreatsOutput":
        """<p>Lists the threats from a pentest threat model run.</p>

        Args:
            pentest_threat_model_run_id (str): <p>Identifier of the pentest threat model run.</p>
            environment_id (str): <p>ID of the Continuum Environment.</p>
            next_token (str, optional): <p>Pagination token.</p>
            max_results (int, optional): <p>Maximum number of threats to return.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.list_pentest_threats_input.ListPentestThreatsInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.list_pentest_threats_output.ListPentestThreatsOutput"
        ]:
            import capo_continuum._operations.continuum.list_pentest_threats

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.list_pentest_threats.async_list_pentest_threats(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_continuum.types.list_pentest_threats_output.ListPentestThreatsOutput",
        ) -> dict[str, Any]:
            import capo_continuum.types.list_pentest_threats_output

            return capo_continuum.types.list_pentest_threats_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListPentestThreats", redact_output=_redact_output),
        )
        input_: capo_continuum.types.list_pentest_threats_input.ListPentestThreatsInput = {
            "pentest_threat_model_run_id": pentest_threat_model_run_id,
            "environment_id": environment_id,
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

    async def iter_list_pentest_threats(
        self,
        *,
        pentest_threat_model_run_id: str,
        environment_id: str,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_continuum.types.pentest_threat_summary.PentestThreatSummary]":
        _token = next_token
        while True:
            _response = await self.list_pentest_threats(
                config_overrides=config_overrides,
                pentest_threat_model_run_id=pentest_threat_model_run_id,
                environment_id=environment_id,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("threats",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_supply_chain_policies(
        self,
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        policy_type: Optional[
            "capo_continuum.types.supply_chain_policy_type.SupplyChainPolicyType"
        ] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "capo_continuum.types.list_supply_chain_policies_response.ListSupplyChainPoliciesResponse":
        """<p>Lists customer-managed and service-managed policies visible to the calling account in the current Region.</p>

        Args:
            policy_type (capo_continuum.types.supply_chain_policy_type.SupplyChainPolicyType, optional): <p>Filters the response by policy ownership. When omitted, both customer-managed and service-managed policies are returned.</p>
            max_results (int, optional): <p>The maximum number of policies to return, from 1 to 100.</p>
            next_token (str, optional): <p>The token returned by a previous call, to get the next page of policies.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.list_supply_chain_policies_request.ListSupplyChainPoliciesRequest]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.list_supply_chain_policies_response.ListSupplyChainPoliciesResponse"
        ]:
            import capo_continuum._operations.continuum.list_supply_chain_policies

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.list_supply_chain_policies.async_list_supply_chain_policies(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListSupplyChainPolicies")
        )
        input_: capo_continuum.types.list_supply_chain_policies_request.ListSupplyChainPoliciesRequest = {}
        if policy_type is not None:
            input_["policy_type"] = policy_type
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

    async def iter_list_supply_chain_policies(
        self,
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        policy_type: Optional[
            "capo_continuum.types.supply_chain_policy_type.SupplyChainPolicyType"
        ] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_continuum.types.policy_list_entry.PolicyListEntry]":
        _token = next_token
        while True:
            _response = await self.list_supply_chain_policies(
                config_overrides=config_overrides,
                policy_type=policy_type,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("policies",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_supply_chain_policy_exceptions(
        self,
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "capo_continuum.types.list_supply_chain_policy_exceptions_response.ListSupplyChainPolicyExceptionsResponse":
        """<p>Lists policy exceptions owned by the calling account in the current Region.</p>

        Args:
            max_results (int, optional): <p>The maximum number of policy exceptions to return, from 1 to 100.</p>
            next_token (str, optional): <p>The token returned by a previous call, to get the next page of policy exceptions.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.list_supply_chain_policy_exceptions_request.ListSupplyChainPolicyExceptionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.list_supply_chain_policy_exceptions_response.ListSupplyChainPolicyExceptionsResponse"
        ]:
            import capo_continuum._operations.continuum.list_supply_chain_policy_exceptions

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.list_supply_chain_policy_exceptions.async_list_supply_chain_policy_exceptions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListSupplyChainPolicyExceptions")
        )
        input_: capo_continuum.types.list_supply_chain_policy_exceptions_request.ListSupplyChainPolicyExceptionsRequest = {}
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

    async def iter_list_supply_chain_policy_exceptions(
        self,
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_continuum.types.policy_exception_summary.PolicyExceptionSummary]":
        _token = next_token
        while True:
            _response = await self.list_supply_chain_policy_exceptions(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("exceptions",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_tags_for_resource(
        self,
        *,
        resource_arn: "capo_continuum.types.taggable_resource_arn.TaggableResourceArn",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.list_tags_for_resource_output.ListTagsForResourceOutput":
        """<p>Returns the tags on a Continuum resource.</p>

        Args:
            resource_arn (str): <p>The ARN of the resource whose tags to return.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.list_tags_for_resource_input.ListTagsForResourceInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.list_tags_for_resource_output.ListTagsForResourceOutput"
        ]:
            import capo_continuum._operations.continuum.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_continuum.types.list_tags_for_resource_input.ListTagsForResourceInput = {
            "resource_arn": resource_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_target_domains(
        self,
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
    ) -> "capo_continuum.types.list_target_domains_output.ListTargetDomainsOutput":
        """<p>Lists target domains.</p>

        Args:
            next_token (str, optional): <p>Token for pagination.</p>
            max_results (int, optional): <p>Maximum number of target domains to return.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.list_target_domains_input.ListTargetDomainsInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.list_target_domains_output.ListTargetDomainsOutput"
        ]:
            import capo_continuum._operations.continuum.list_target_domains

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.list_target_domains.async_list_target_domains(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTargetDomains")
        )
        input_: capo_continuum.types.list_target_domains_input.ListTargetDomainsInput = {}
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

    async def iter_list_target_domains(
        self,
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
    ) -> (
        "AsyncIterator[capo_continuum.types.target_domain_summary.TargetDomainSummary]"
    ):
        _token = next_token
        while True:
            _response = await self.list_target_domains(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("target_domain_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def put_resource_policy(
        self,
        *,
        arn: "capo_continuum.types.resource_policy_target_arn.ResourcePolicyTargetArn",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        policy: Optional[
            "capo_continuum.types.resource_policy_input_document.ResourcePolicyInputDocument"
        ] = None,
        expected_revision_id: Optional[
            "capo_continuum.types.resource_policy_revision_id.ResourcePolicyRevisionId"
        ] = None,
    ) -> "capo_continuum.types.put_resource_policy_output.PutResourcePolicyOutput":
        """<p>Creates or replaces the resource policy attached to a Continuum resource.</p>

        Args:
            arn (str): <p>The Amazon Resource Name (ARN) of the resource.</p>
            policy (str, optional): <p>The resource policy document to attach.</p> <p>The following example policy allows the specified AWS account (the environment account) to call <code>continuum:GetCollectorDataAccessAuthorization</code> on the collector identified by the resource ARN. This authorizes cross-account collector data access.</p>
            expected_revision_id (str, optional): <p>The identifier of the expected Revision.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the state of the resource and try again.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.put_resource_policy_input.PutResourcePolicyInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.put_resource_policy_output.PutResourcePolicyOutput"
        ]:
            import capo_continuum._operations.continuum.put_resource_policy

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.put_resource_policy.async_put_resource_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_continuum.types.put_resource_policy_input.PutResourcePolicyInput",
        ) -> dict[str, Any]:
            import capo_continuum.types.put_resource_policy_input

            return capo_continuum.types.put_resource_policy_input._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_continuum.types.put_resource_policy_output.PutResourcePolicyOutput",
        ) -> dict[str, Any]:
            import capo_continuum.types.put_resource_policy_output

            return capo_continuum.types.put_resource_policy_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "PutResourcePolicy",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_continuum.types.put_resource_policy_input.PutResourcePolicyInput = {
            "arn": arn
        }
        if policy is not None:
            input_["policy"] = policy
        if expected_revision_id is not None:
            input_["expected_revision_id"] = expected_revision_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_integration_authorization(
        self,
        *,
        provider_type: "capo_continuum.types.integration_authorization_provider_type.IntegrationAuthorizationProviderType",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        name: Optional["capo_continuum.types.integration_name.IntegrationName"] = None,
    ) -> "capo_continuum.types.start_integration_authorization_output.StartIntegrationAuthorizationOutput":
        """<p>Starts an OAuth authorization for a new integration and returns the values the caller sends to the provider's authorization endpoint. The authorization belongs to the calling AWS account, can be redeemed once by CreateIntegration from that same account, and expires after ten minutes.</p>

        Args:
            provider_type (capo_continuum.types.integration_authorization_provider_type.IntegrationAuthorizationProviderType): <p>Provider to authorize.</p>
            name (str, optional): <p>The name of the resource.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the state of the resource and try again.</p>
            capo_continuum.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota. Request a quota increase or reduce your usage, then try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.start_integration_authorization_input.StartIntegrationAuthorizationInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.start_integration_authorization_output.StartIntegrationAuthorizationOutput"
        ]:
            import capo_continuum._operations.continuum.start_integration_authorization

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.start_integration_authorization.async_start_integration_authorization(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_continuum.types.start_integration_authorization_output.StartIntegrationAuthorizationOutput",
        ) -> dict[str, Any]:
            import capo_continuum.types.start_integration_authorization_output

            return capo_continuum.types.start_integration_authorization_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "StartIntegrationAuthorization", redact_output=_redact_output
            ),
        )
        input_: capo_continuum.types.start_integration_authorization_input.StartIntegrationAuthorizationInput = {
            "provider_type": provider_type
        }
        if name is not None:
            input_["name"] = name

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_pentest_code_remediation(
        self,
        *,
        environment_id: str,
        pentest_job_id: str,
        finding_ids: "capo_continuum.types.pentest_finding_id_list.PentestFindingIdList",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.start_pentest_code_remediation_output.StartPentestCodeRemediationOutput":
        """<p>Start code remediation for the findings.</p>

        Args:
            environment_id (str): <p>ID of the Continuum Environment.</p>
            pentest_job_id (str): <p>Identifier of the pentest job to start code remediation for.</p>
            finding_ids (list[str]): <p>Identifiers of the findings to start code remediation for.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the state of the resource and try again.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota. Request a quota increase or reduce your usage, then try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.start_pentest_code_remediation_input.StartPentestCodeRemediationInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.start_pentest_code_remediation_output.StartPentestCodeRemediationOutput"
        ]:
            import capo_continuum._operations.continuum.start_pentest_code_remediation

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.start_pentest_code_remediation.async_start_pentest_code_remediation(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartPentestCodeRemediation")
        )
        input_: capo_continuum.types.start_pentest_code_remediation_input.StartPentestCodeRemediationInput = {
            "environment_id": environment_id,
            "pentest_job_id": pentest_job_id,
            "finding_ids": finding_ids,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_pentest_job(
        self,
        *,
        environment_id: str,
        pentest_id: str,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        job_type: Optional[
            "capo_continuum.types.pentest_job_type.PentestJobType"
        ] = None,
        selected_finding_ids: Optional[
            "capo_continuum.types.string_list.StringList"
        ] = None,
    ) -> "capo_continuum.types.start_pentest_job_output.StartPentestJobOutput":
        """<p>Initiates the execution of a penetration test.</p>

        Args:
            environment_id (str): <p>ID of the Continuum Environment.</p>
            pentest_id (str): <p>Identifier of the pentest to execute.</p>
            job_type (capo_continuum.types.pentest_job_type.PentestJobType, optional): <p>Type of job execution. Defaults to FULL if not specified.</p>
            selected_finding_ids (list[str], optional): <p>List of finding IDs to revalidate. Required when jobType is REVALIDATION.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the state of the resource and try again.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota. Request a quota increase or reduce your usage, then try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.start_pentest_job_input.StartPentestJobInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.start_pentest_job_output.StartPentestJobOutput"
        ]:
            import capo_continuum._operations.continuum.start_pentest_job

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.start_pentest_job.async_start_pentest_job(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartPentestJob")
        )
        input_: capo_continuum.types.start_pentest_job_input.StartPentestJobInput = {
            "environment_id": environment_id,
            "pentest_id": pentest_id,
        }
        if job_type is not None:
            input_["job_type"] = job_type
        if selected_finding_ids is not None:
            input_["selected_finding_ids"] = selected_finding_ids

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_pentest_threat_model_run(
        self,
        *,
        environment_id: str,
        pentest_id: str,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.start_pentest_threat_model_run_output.StartPentestThreatModelRunOutput":
        """<p>Starts a threat model run for a pentest.</p>

        Args:
            environment_id (str): <p>ID of the Continuum Environment.</p>
            pentest_id (str): <p>Identifier of the pentest to generate a threat model run for.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the state of the resource and try again.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota. Request a quota increase or reduce your usage, then try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.start_pentest_threat_model_run_input.StartPentestThreatModelRunInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.start_pentest_threat_model_run_output.StartPentestThreatModelRunOutput"
        ]:
            import capo_continuum._operations.continuum.start_pentest_threat_model_run

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.start_pentest_threat_model_run.async_start_pentest_threat_model_run(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartPentestThreatModelRun")
        )
        input_: capo_continuum.types.start_pentest_threat_model_run_input.StartPentestThreatModelRunInput = {
            "environment_id": environment_id,
            "pentest_id": pentest_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def stop_pentest_job(
        self,
        *,
        environment_id: str,
        pentest_job_id: str,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.stop_pentest_job_output.StopPentestJobOutput":
        """<p>Stops the execution of a running penetration test.</p>

        Args:
            environment_id (str): <p>ID of the Continuum Environment.</p>
            pentest_job_id (str): <p>Identifier of the pentest job to stop.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the state of the resource and try again.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.stop_pentest_job_input.StopPentestJobInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.stop_pentest_job_output.StopPentestJobOutput"
        ]:
            import capo_continuum._operations.continuum.stop_pentest_job

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.stop_pentest_job.async_stop_pentest_job(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StopPentestJob")
        )
        input_: capo_continuum.types.stop_pentest_job_input.StopPentestJobInput = {
            "environment_id": environment_id,
            "pentest_job_id": pentest_job_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def stop_pentest_threat_model_run(
        self,
        *,
        environment_id: str,
        pentest_threat_model_run_id: str,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.stop_pentest_threat_model_run_output.StopPentestThreatModelRunOutput":
        """<p>Stops a running pentest threat model run.</p>

        Args:
            environment_id (str): <p>ID of the Continuum Environment.</p>
            pentest_threat_model_run_id (str): <p>Unique identifier of the pentest threat model run to stop.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the state of the resource and try again.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.stop_pentest_threat_model_run_input.StopPentestThreatModelRunInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.stop_pentest_threat_model_run_output.StopPentestThreatModelRunOutput"
        ]:
            import capo_continuum._operations.continuum.stop_pentest_threat_model_run

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.stop_pentest_threat_model_run.async_stop_pentest_threat_model_run(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StopPentestThreatModelRun")
        )
        input_: capo_continuum.types.stop_pentest_threat_model_run_input.StopPentestThreatModelRunInput = {
            "environment_id": environment_id,
            "pentest_threat_model_run_id": pentest_threat_model_run_id,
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
        resource_arn: "capo_continuum.types.taggable_resource_arn.TaggableResourceArn",
        tags: "capo_continuum.types.tag_map.TagMap",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.tag_resource_output.TagResourceOutput":
        """<p>Adds tags to a Continuum resource, or changes the values of tags that it already has. Tags that the request doesn't name stay as they are.</p>

        Args:
            resource_arn (str): <p>The ARN of the resource to tag.</p>
            tags (dict[str, str]): <p>The tags to add, as a map of tag keys to tag values.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.tag_resource_input.TagResourceInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.tag_resource_output.TagResourceOutput"
        ]:
            import capo_continuum._operations.continuum.tag_resource

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_continuum.types.tag_resource_input.TagResourceInput = {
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
        resource_arn: "capo_continuum.types.taggable_resource_arn.TaggableResourceArn",
        tag_keys: "capo_continuum.types.tag_key_list.TagKeyList",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.untag_resource_output.UntagResourceOutput":
        """<p>Removes tags from a Continuum resource. A key that the resource doesn't have is ignored.</p>

        Args:
            resource_arn (str): <p>The ARN of the resource to untag.</p>
            tag_keys (list[str]): <p>The keys of the tags to remove.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.untag_resource_input.UntagResourceInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.untag_resource_output.UntagResourceOutput"
        ]:
            import capo_continuum._operations.continuum.untag_resource

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_continuum.types.untag_resource_input.UntagResourceInput = {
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

    async def update_pentest(
        self,
        *,
        pentest_id: str,
        environment_id: str,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        title: Optional[str] = None,
        assets: Optional["capo_continuum.types.pentest_assets.PentestAssets"] = None,
        exclude_risk_types: Optional[
            "capo_continuum.types.pentest_risk_type_list.PentestRiskTypeList"
        ] = None,
        service_role: Optional[
            "capo_continuum.types.pentest_service_role.PentestServiceRole"
        ] = None,
        log_config: Optional[
            "capo_continuum.types.pentest_cloud_watch_log.PentestCloudWatchLog"
        ] = None,
        network_traffic_config: Optional[
            "capo_continuum.types.pentest_network_traffic_config.PentestNetworkTrafficConfig"
        ] = None,
        code_remediation_strategy: Optional[
            "capo_continuum.types.pentest_code_remediation_strategy.PentestCodeRemediationStrategy"
        ] = None,
        threat_modeling_strategy: Optional[
            "capo_continuum.types.pentest_threat_modeling_strategy.PentestThreatModelingStrategy"
        ] = None,
        clean_up_strategy: Optional[
            "capo_continuum.types.pentest_clean_up_strategy.PentestCleanUpStrategy"
        ] = None,
        disable_managed_skills: Optional[
            "capo_continuum.types.pentest_skill_type_list.PentestSkillTypeList"
        ] = None,
        vpc_config: Optional[
            "capo_continuum.types.pentest_vpc_config.PentestVpcConfig"
        ] = None,
        max_task_hours: Optional[float] = None,
    ) -> "capo_continuum.types.update_pentest_output.UpdatePentestOutput":
        """<p>Updates an existing penetration test with new configuration or settings.</p>

        Args:
            pentest_id (str): <p>Identifier of the pentest to update.</p>
            title (str, optional): <p>New title for the pentest.</p>
            assets (capo_continuum.types.pentest_assets.PentestAssets, optional): <p>Updated assets to be tested.</p>
            exclude_risk_types (list[capo_continuum.types.pentest_risk_type.PentestRiskType], optional): <p>A list of risk types excluded from the pentest execution.</p>
            service_role (str, optional): <p>Updated service role ARN for accessing customer resources.</p>
            log_config (capo_continuum.types.pentest_cloud_watch_log.PentestCloudWatchLog, optional): <p>CloudWatch log group and stream prefix where pentest execution logs are stored.</p>
            environment_id (str): <p>ID of the Continuum Environment.</p>
            network_traffic_config (capo_continuum.types.pentest_network_traffic_config.PentestNetworkTrafficConfig, optional): <p>Configuration for network traffic filtering.</p>
            code_remediation_strategy (capo_continuum.types.pentest_code_remediation_strategy.PentestCodeRemediationStrategy, optional): <p>Strategy for code remediation on findings.</p>
            threat_modeling_strategy (capo_continuum.types.pentest_threat_modeling_strategy.PentestThreatModelingStrategy, optional): <p>Strategy for threat modeling when the pentest runs.</p>
            clean_up_strategy (capo_continuum.types.pentest_clean_up_strategy.PentestCleanUpStrategy, optional): <p>Strategy for cleaning up resources after pentest job completion.</p>
            disable_managed_skills (list[capo_continuum.types.pentest_skill_type.PentestSkillType], optional): <p>List of managed skills to disable for this pentest.</p>
            vpc_config (capo_continuum.types.pentest_vpc_config.PentestVpcConfig, optional): <p>VPC configuration that the security testing environment accesses.</p>
            max_task_hours (float, optional): <p>Max billable agent-hours for jobs created from this pentest.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the state of the resource and try again.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.update_pentest_input.UpdatePentestInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.update_pentest_output.UpdatePentestOutput"
        ]:
            import capo_continuum._operations.continuum.update_pentest

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.update_pentest.async_update_pentest(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_continuum.types.update_pentest_input.UpdatePentestInput",
        ) -> dict[str, Any]:
            import capo_continuum.types.update_pentest_input

            return capo_continuum.types.update_pentest_input._redact_sensitive(input_)

        def _redact_output(
            output: "capo_continuum.types.update_pentest_output.UpdatePentestOutput",
        ) -> dict[str, Any]:
            import capo_continuum.types.update_pentest_output

            return capo_continuum.types.update_pentest_output._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "UpdatePentest",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_continuum.types.update_pentest_input.UpdatePentestInput = {
            "pentest_id": pentest_id,
            "environment_id": environment_id,
        }
        if title is not None:
            input_["title"] = title
        if assets is not None:
            input_["assets"] = assets
        if exclude_risk_types is not None:
            input_["exclude_risk_types"] = exclude_risk_types
        if service_role is not None:
            input_["service_role"] = service_role
        if log_config is not None:
            input_["log_config"] = log_config
        if network_traffic_config is not None:
            input_["network_traffic_config"] = network_traffic_config
        if code_remediation_strategy is not None:
            input_["code_remediation_strategy"] = code_remediation_strategy
        if threat_modeling_strategy is not None:
            input_["threat_modeling_strategy"] = threat_modeling_strategy
        if clean_up_strategy is not None:
            input_["clean_up_strategy"] = clean_up_strategy
        if disable_managed_skills is not None:
            input_["disable_managed_skills"] = disable_managed_skills
        if vpc_config is not None:
            input_["vpc_config"] = vpc_config
        if max_task_hours is not None:
            input_["max_task_hours"] = max_task_hours

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_pentest_finding(
        self,
        *,
        finding_id: str,
        environment_id: str,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        risk_level: Optional[
            "capo_continuum.types.pentest_risk_level.PentestRiskLevel"
        ] = None,
        status: Optional[
            "capo_continuum.types.pentest_finding_status.PentestFindingStatus"
        ] = None,
        customer_note: Optional[
            "capo_continuum.types.sensitive_customer_note.SensitiveCustomerNote"
        ] = None,
        name: Optional[str] = None,
        description: Optional[
            "capo_continuum.types.sensitive_vulnerability_description.SensitiveVulnerabilityDescription"
        ] = None,
        risk_type: Optional[str] = None,
        risk_score: Optional[str] = None,
        attack_script: Optional[
            "capo_continuum.types.sensitive_exploit_code.SensitiveExploitCode"
        ] = None,
        reasoning: Optional[
            "capo_continuum.types.sensitive_finding_reasoning.SensitiveFindingReasoning"
        ] = None,
    ) -> (
        "capo_continuum.types.update_pentest_finding_output.UpdatePentestFindingOutput"
    ):
        """<p>Updates an existing security finding with new details or status.</p>

        Args:
            finding_id (str): <p>Identifier of the finding to update.</p>
            environment_id (str): <p>ID of the Continuum Environment.</p>
            risk_level (capo_continuum.types.pentest_risk_level.PentestRiskLevel, optional): <p>Updated severity level of the identified risk.</p>
            status (capo_continuum.types.pentest_finding_status.PentestFindingStatus, optional): <p>Updated status of the finding.</p>
            customer_note (str, optional): <p>Optional customer note for the finding.</p>
            name (str, optional): <p>Updated name or title of the finding.</p>
            description (str, optional): <p>Updated description of the security vulnerability.</p>
            risk_type (str, optional): <p>Updated type of security risk identified.</p>
            risk_score (str, optional): <p>Updated risk score associated with the finding.</p>
            attack_script (str, optional): <p>Updated proof-of-concept code demonstrating the vulnerability.</p>
            reasoning (str, optional): <p>Updated justification or evidence for the assigned risk score.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the state of the resource and try again.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.update_pentest_finding_input.UpdatePentestFindingInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.update_pentest_finding_output.UpdatePentestFindingOutput"
        ]:
            import capo_continuum._operations.continuum.update_pentest_finding

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.update_pentest_finding.async_update_pentest_finding(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_continuum.types.update_pentest_finding_input.UpdatePentestFindingInput",
        ) -> dict[str, Any]:
            import capo_continuum.types.update_pentest_finding_input

            return capo_continuum.types.update_pentest_finding_input._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("UpdatePentestFinding", redact_input=_redact_input),
        )
        input_: capo_continuum.types.update_pentest_finding_input.UpdatePentestFindingInput = {
            "finding_id": finding_id,
            "environment_id": environment_id,
        }
        if risk_level is not None:
            input_["risk_level"] = risk_level
        if status is not None:
            input_["status"] = status
        if customer_note is not None:
            input_["customer_note"] = customer_note
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description
        if risk_type is not None:
            input_["risk_type"] = risk_type
        if risk_score is not None:
            input_["risk_score"] = risk_score
        if attack_script is not None:
            input_["attack_script"] = attack_script
        if reasoning is not None:
            input_["reasoning"] = reasoning

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_pentest_integrated_resources(
        self,
        *,
        environment_id: str,
        integration_id: "capo_continuum.types.pentest_integration_id.PentestIntegrationId",
        items: "capo_continuum.types.pentest_integrated_resource_input_item_list.PentestIntegratedResourceInputItemList",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.update_pentest_integrated_resources_output.UpdatePentestIntegratedResourcesOutput":
        """<p>Updates the integrated resources for an Environment.</p>

        Args:
            environment_id (str): <p>ID of the Continuum Environment.</p>
            integration_id (str): <p>ID of the integration.</p>
            items (list[capo_continuum.types.pentest_integrated_resource_input_item.PentestIntegratedResourceInputItem]): <p>List of integrated resources.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the state of the resource and try again.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.update_pentest_integrated_resources_input.UpdatePentestIntegratedResourcesInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.update_pentest_integrated_resources_output.UpdatePentestIntegratedResourcesOutput"
        ]:
            import capo_continuum._operations.continuum.update_pentest_integrated_resources

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.update_pentest_integrated_resources.async_update_pentest_integrated_resources(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdatePentestIntegratedResources")
        )
        input_: capo_continuum.types.update_pentest_integrated_resources_input.UpdatePentestIntegratedResourcesInput = {
            "environment_id": environment_id,
            "integration_id": integration_id,
            "items": items,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_supply_chain_policy(
        self,
        *,
        id: "capo_continuum.types.policy_id.PolicyId",
        policy: "capo_continuum.types.supply_chain_policy.SupplyChainPolicy",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.update_supply_chain_policy_response.UpdateSupplyChainPolicyResponse":
        """<p>Updates an existing policy. You can change the description, add rules, and change rules that have no active policy exception. The name can't be changed, existing rules can't be removed, and rules with an active policy exception can't be changed until the exception expires or is deleted. The policy's ID, ARN, and tags don't change.</p>

        Args:
            id (str): <p>The ID of the policy to update.</p>
            policy (capo_continuum.types.supply_chain_policy.SupplyChainPolicy): <p>The updated policy. The name must match the existing name, and the rules must include every existing rule ID.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the state of the resource and try again.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.update_supply_chain_policy_request.UpdateSupplyChainPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.update_supply_chain_policy_response.UpdateSupplyChainPolicyResponse"
        ]:
            import capo_continuum._operations.continuum.update_supply_chain_policy

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.update_supply_chain_policy.async_update_supply_chain_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateSupplyChainPolicy")
        )
        input_: capo_continuum.types.update_supply_chain_policy_request.UpdateSupplyChainPolicyRequest = {
            "id": id,
            "policy": policy,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_supply_chain_policy_exception(
        self,
        *,
        id: "capo_continuum.types.policy_exception_id.PolicyExceptionId",
        exception: "capo_continuum.types.supply_chain_policy_exception.SupplyChainPolicyException",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.update_supply_chain_policy_exception_response.UpdateSupplyChainPolicyExceptionResponse":
        """<p>Replaces the mutable fields of an active policy exception: the rules it suppresses, the package it applies to, the justification, and the expiry time. The name and the referenced policy can't be changed, and an expired exception can't be updated. The exception's ID, ARN, and tags don't change.</p>

        Args:
            id (str): <p>The ID of the policy exception to update.</p>
            exception (capo_continuum.types.supply_chain_policy_exception.SupplyChainPolicyException): <p>The updated policy exception. The name and policyArn must match the existing exception.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the state of the resource and try again.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.update_supply_chain_policy_exception_request.UpdateSupplyChainPolicyExceptionRequest]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.update_supply_chain_policy_exception_response.UpdateSupplyChainPolicyExceptionResponse"
        ]:
            import capo_continuum._operations.continuum.update_supply_chain_policy_exception

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.update_supply_chain_policy_exception.async_update_supply_chain_policy_exception(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateSupplyChainPolicyException")
        )
        input_: capo_continuum.types.update_supply_chain_policy_exception_request.UpdateSupplyChainPolicyExceptionRequest = {
            "id": id,
            "exception": exception,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_target_domain(
        self,
        *,
        target_domain_id: "capo_continuum.types.target_domain_id.TargetDomainId",
        verification_method: "capo_continuum.types.domain_verification_method.DomainVerificationMethod",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.update_target_domain_output.UpdateTargetDomainOutput":
        """<p>Updates a target domain record.</p>

        Args:
            target_domain_id (str): <p>Unique identifier of the created target domain.</p>
            verification_method (capo_continuum.types.domain_verification_method.DomainVerificationMethod): <p>Verification method for the target domain.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the state of the resource and try again.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.update_target_domain_input.UpdateTargetDomainInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.update_target_domain_output.UpdateTargetDomainOutput"
        ]:
            import capo_continuum._operations.continuum.update_target_domain

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.update_target_domain.async_update_target_domain(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateTargetDomain")
        )
        input_: capo_continuum.types.update_target_domain_input.UpdateTargetDomainInput = {
            "target_domain_id": target_domain_id,
            "verification_method": verification_method,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def verify_target_domain(
        self,
        *,
        target_domain_id: "capo_continuum.types.target_domain_id.TargetDomainId",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.verify_target_domain_output.VerifyTargetDomainOutput":
        """<p>Verify ownership for a registered target domain.</p>

        Args:
            target_domain_id (str): <p>Unique identifier of the target domain.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the state of the resource and try again.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.verify_target_domain_input.VerifyTargetDomainInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.verify_target_domain_output.VerifyTargetDomainOutput"
        ]:
            import capo_continuum._operations.continuum.verify_target_domain

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.verify_target_domain.async_verify_target_domain(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("VerifyTargetDomain")
        )
        input_: capo_continuum.types.verify_target_domain_input.VerifyTargetDomainInput = {
            "target_domain_id": target_domain_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_collector(
        self,
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        type: Optional["capo_continuum.types.collector_type.CollectorType"] = None,
        kubernetes_cluster_role: Optional[
            "capo_continuum.types.kubernetes_cluster_role_configuration.KubernetesClusterRoleConfiguration"
        ] = None,
        client_token: Optional[
            "capo_continuum.types.collector_client_token.CollectorClientToken"
        ] = None,
        tags: Optional["capo_continuum.types.tag_map.TagMap"] = None,
    ) -> "capo_continuum.types.create_collector_output.CreateCollectorOutput":
        """<p>Creates the Collector for the caller's account. Provisions an AWS Config service-linked recorder using the caller's federated access session and begins recording infrastructure changes.</p>

        Args:
            type (capo_continuum.types.collector_type.CollectorType, optional): <p>The type.</p>
            kubernetes_cluster_role (capo_continuum.types.kubernetes_cluster_role_configuration.KubernetesClusterRoleConfiguration, optional): <p>The kubernetes Cluster Role.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>
            tags (dict[str, str], optional): Tags to add to the Collector when it is created.

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the state of the resource and try again.</p>
            capo_continuum.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota. Request a quota increase or reduce your usage, then try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.create_collector_input.CreateCollectorInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.create_collector_output.CreateCollectorOutput"
        ]:
            import capo_continuum._operations.continuum.create_collector

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.create_collector.async_create_collector(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_continuum.types.create_collector_input.CreateCollectorInput",
        ) -> dict[str, Any]:
            import capo_continuum.types.create_collector_input

            return capo_continuum.types.create_collector_input._redact_sensitive(input_)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateCollector", redact_input=_redact_input),
        )
        input_: capo_continuum.types.create_collector_input.CreateCollectorInput = {}
        if type is not None:
            input_["type"] = type
        if kubernetes_cluster_role is not None:
            input_["kubernetes_cluster_role"] = kubernetes_cluster_role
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

    async def get_collector(
        self,
        *,
        collector_id: "capo_continuum.types.collector_id.CollectorId",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.get_collector_output.GetCollectorOutput":
        """<p>Retrieves the current state of the Collector for the caller's account.</p>

        Args:
            collector_id (str): <p>The identifier of the collector.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.get_collector_input.GetCollectorInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.get_collector_output.GetCollectorOutput"
        ]:
            import capo_continuum._operations.continuum.get_collector

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.get_collector.async_get_collector(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetCollector")
        )
        input_: capo_continuum.types.get_collector_input.GetCollectorInput = {
            "collector_id": collector_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_collector(
        self,
        *,
        collector_id: "capo_continuum.types.collector_id.CollectorId",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        name: Optional["capo_continuum.types.collector_name.CollectorName"] = None,
        kubernetes_cluster_role: Optional[
            "capo_continuum.types.kubernetes_cluster_role_update.KubernetesClusterRoleUpdate"
        ] = None,
    ) -> "capo_continuum.types.update_collector_output.UpdateCollectorOutput":
        """<p>Updates the customer-controlled mutable properties of a Collector. Only the name and Kubernetes cluster IAM role can be changed.</p>

        Args:
            collector_id (str): <p>The identifier of the collector.</p>
            name (str, optional): <p>The name of the resource.</p>
            kubernetes_cluster_role (capo_continuum.types.kubernetes_cluster_role_update.KubernetesClusterRoleUpdate, optional): <p>The kubernetes Cluster Role.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the state of the resource and try again.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.update_collector_input.UpdateCollectorInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.update_collector_output.UpdateCollectorOutput"
        ]:
            import capo_continuum._operations.continuum.update_collector

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.update_collector.async_update_collector(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_continuum.types.update_collector_input.UpdateCollectorInput",
        ) -> dict[str, Any]:
            import capo_continuum.types.update_collector_input

            return capo_continuum.types.update_collector_input._redact_sensitive(input_)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("UpdateCollector", redact_input=_redact_input),
        )
        input_: capo_continuum.types.update_collector_input.UpdateCollectorInput = {
            "collector_id": collector_id
        }
        if name is not None:
            input_["name"] = name
        if kubernetes_cluster_role is not None:
            input_["kubernetes_cluster_role"] = kubernetes_cluster_role

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_collector(
        self,
        *,
        collector_id: "capo_continuum.types.collector_id.CollectorId",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> None:
        """<p>Deletes the Collector for the caller's account. The Collector first enters PENDING_DELETION, then the service removes its schedule, AWS Config service-linked recorder, versioned S3 bucket, KMS key, and persisted record.</p>

        Args:
            collector_id (str): <p>The identifier of the collector.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the state of the resource and try again.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.delete_collector_input.DeleteCollectorInput]",
        ) -> AsyncOperationResponse[None]:
            import capo_continuum._operations.continuum.delete_collector

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.delete_collector.async_delete_collector(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteCollector")
        )
        input_: capo_continuum.types.delete_collector_input.DeleteCollectorInput = {
            "collector_id": collector_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_collectors(
        self, *, config_overrides: Optional[AsyncContinuumClientConfig] = None
    ) -> "capo_continuum.types.list_collectors_output.ListCollectorsOutput":
        """<p>Lists the Collectors owned by the authenticated caller's account, including a Collector whose deletion is in progress. A Collector that is still being created is omitted. The account-scoped Collector quota currently permits at most one result, so no result ordering applies.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.list_collectors_input.ListCollectorsInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.list_collectors_output.ListCollectorsOutput"
        ]:
            import capo_continuum._operations.continuum.list_collectors

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.list_collectors.async_list_collectors(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListCollectors")
        )
        input_: capo_continuum.types.list_collectors_input.ListCollectorsInput = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_collector_data_access_authorization(
        self,
        *,
        account_id: "capo_continuum.types.aws_account_id.AwsAccountId",
        collector_id: "capo_continuum.types.collector_id.CollectorId",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        environment_arn: Optional[
            "capo_continuum.types.environment_arn.EnvironmentArn"
        ] = None,
    ) -> "capo_continuum.types.get_collector_data_access_authorization_output.GetCollectorDataAccessAuthorizationOutput":
        """<p>Authorizes an Environment's access to a Collector's data. Continuum calls this operation with the Environment's Collector data-access role before it reads the Collector's inventory, so grant continuum:GetCollectorDataAccessAuthorization to that role and, for a Collector in another account, in the Collector's resource policy. The operation evaluates the action against the exact Collector ARN and the Collector's current resource policy using IAM and the caller's authenticated request context, with environmentArn as the continuum:EnvironmentArn condition key. A successful request returns HTTP 200 with no response members. If access is not granted, the operation returns AccessDeniedException without disclosing Collector existence, ownership, or the policy layer that denied access. The service does not reinterpret the policy using only an account ID.</p>

        Args:
            account_id (str): <p>The identifier of the account.</p>
            collector_id (str): <p>The identifier of the collector.</p>
            environment_arn (str, optional): <p>The Amazon Resource Name (ARN) of the environment.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.get_collector_data_access_authorization_input.GetCollectorDataAccessAuthorizationInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.get_collector_data_access_authorization_output.GetCollectorDataAccessAuthorizationOutput"
        ]:
            import capo_continuum._operations.continuum.get_collector_data_access_authorization

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.get_collector_data_access_authorization.async_get_collector_data_access_authorization(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetCollectorDataAccessAuthorization")
        )
        input_: capo_continuum.types.get_collector_data_access_authorization_input.GetCollectorDataAccessAuthorizationInput = {
            "account_id": account_id,
            "collector_id": collector_id,
        }
        if environment_arn is not None:
            input_["environment_arn"] = environment_arn

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_associated_environments(
        self,
        *,
        collector_id: "capo_continuum.types.collector_id.CollectorId",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "capo_continuum.types.list_associated_environments_output.ListAssociatedEnvironmentsOutput":
        """<p>Lists the Environments currently associated with one Collector in lexicographically ascending environmentArn order. The ARN identifies each Environment across accounts within the Collector's Region.</p>

        Args:
            collector_id (str): <p>The identifier of the collector.</p>
            max_results (int, optional): Maximum number of Environment associations to return.
            next_token (str, optional): Pagination token returned by a prior request.

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.list_associated_environments_input.ListAssociatedEnvironmentsInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.list_associated_environments_output.ListAssociatedEnvironmentsOutput"
        ]:
            import capo_continuum._operations.continuum.list_associated_environments

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.list_associated_environments.async_list_associated_environments(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAssociatedEnvironments")
        )
        input_: capo_continuum.types.list_associated_environments_input.ListAssociatedEnvironmentsInput = {
            "collector_id": collector_id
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

    async def iter_list_associated_environments(
        self,
        *,
        collector_id: "capo_continuum.types.collector_id.CollectorId",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_continuum.types.associated_environment.AssociatedEnvironment]":
        _token = next_token
        while True:
            _response = await self.list_associated_environments(
                config_overrides=config_overrides,
                collector_id=collector_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("associated_environments",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def create_environment(
        self,
        *,
        name: "capo_continuum.types.environment_name.EnvironmentName",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        configuration: Optional[
            "capo_continuum.types.create_environment_configuration.CreateEnvironmentConfiguration"
        ] = None,
        tags: Optional["capo_continuum.types.tag_map.TagMap"] = None,
    ) -> "capo_continuum.types.create_environment_output.CreateEnvironmentOutput":
        """<p>Creates an environment and starts its validation and any requested provisioning. Storage provisioning and dependency checks may continue after the initial 201 response; use GetEnvironment to observe completion.</p>

        Args:
            name (str): <p>The name of the resource.</p>
            configuration (capo_continuum.types.create_environment_configuration.CreateEnvironmentConfiguration, optional): <p>The configuration.</p>
            tags (dict[str, str], optional): Tags to add to the environment when it is created.

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the state of the resource and try again.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota. Request a quota increase or reduce your usage, then try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.create_environment_input.CreateEnvironmentInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.create_environment_output.CreateEnvironmentOutput"
        ]:
            import capo_continuum._operations.continuum.create_environment

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.create_environment.async_create_environment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateEnvironment")
        )
        input_: capo_continuum.types.create_environment_input.CreateEnvironmentInput = {
            "name": name
        }
        if configuration is not None:
            input_["configuration"] = configuration
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_environment(
        self,
        *,
        environment_id: "capo_continuum.types.environment_id.EnvironmentId",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.get_environment_output.GetEnvironmentOutput":
        """<p>Retrieves the current state and configuration of an environment.</p>

        Args:
            environment_id (str): <p>The identifier of the environment.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.get_environment_input.GetEnvironmentInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.get_environment_output.GetEnvironmentOutput"
        ]:
            import capo_continuum._operations.continuum.get_environment

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.get_environment.async_get_environment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetEnvironment")
        )
        input_: capo_continuum.types.get_environment_input.GetEnvironmentInput = {
            "environment_id": environment_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_environment(
        self,
        *,
        environment_id: "capo_continuum.types.environment_id.EnvironmentId",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        name: Optional["capo_continuum.types.environment_name.EnvironmentName"] = None,
        configuration: Optional[
            "capo_continuum.types.update_environment_configuration.UpdateEnvironmentConfiguration"
        ] = None,
    ) -> "capo_continuum.types.update_environment_output.UpdateEnvironmentOutput":
        """<p>Updates the customer-controlled mutable properties of an environment. Only the name, the environment's S3 integration source and repository selections, its scan frequency, its network policy, and its patch creation policy can be changed.</p>

        Args:
            environment_id (str): <p>The identifier of the environment.</p>
            name (str, optional): <p>The name of the resource.</p>
            configuration (capo_continuum.types.update_environment_configuration.UpdateEnvironmentConfiguration, optional): <p>The configuration.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the state of the resource and try again.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.update_environment_input.UpdateEnvironmentInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.update_environment_output.UpdateEnvironmentOutput"
        ]:
            import capo_continuum._operations.continuum.update_environment

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.update_environment.async_update_environment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateEnvironment")
        )
        input_: capo_continuum.types.update_environment_input.UpdateEnvironmentInput = {
            "environment_id": environment_id
        }
        if name is not None:
            input_["name"] = name
        if configuration is not None:
            input_["configuration"] = configuration

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_environment(
        self,
        *,
        environment_id: "capo_continuum.types.environment_id.EnvironmentId",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> None:
        """<p>Deletes an environment and its associated resources.</p>

        Args:
            environment_id (str): <p>The identifier of the environment.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the state of the resource and try again.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.delete_environment_input.DeleteEnvironmentInput]",
        ) -> AsyncOperationResponse[None]:
            import capo_continuum._operations.continuum.delete_environment

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.delete_environment.async_delete_environment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteEnvironment")
        )
        input_: capo_continuum.types.delete_environment_input.DeleteEnvironmentInput = {
            "environment_id": environment_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_environments(
        self,
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "capo_continuum.types.list_environments_output.ListEnvironmentsOutput":
        """<p>Lists all environments in your account in descending environmentId order.</p>

        Args:
            max_results (int, optional): The maximum number of results to return in a single call.
            next_token (str, optional): A pagination token returned by a previous call. Set to null for the first request; use the returned token for subsequent calls.

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.list_environments_input.ListEnvironmentsInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.list_environments_output.ListEnvironmentsOutput"
        ]:
            import capo_continuum._operations.continuum.list_environments

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.list_environments.async_list_environments(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListEnvironments")
        )
        input_: capo_continuum.types.list_environments_input.ListEnvironmentsInput = {}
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

    async def iter_list_environments(
        self,
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_continuum.types.environment_list_entry.EnvironmentListEntry]":
        _token = next_token
        while True:
            _response = await self.list_environments(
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

    async def associate_collector(
        self,
        *,
        environment_id: "capo_continuum.types.environment_id.EnvironmentId",
        collector_arn: "capo_continuum.types.association_collector_arn.AssociationCollectorArn",
        collector_data_access_role_arn: "capo_continuum.types.environment_source_role_arn.EnvironmentSourceRoleArn",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        client_token: Optional[
            "capo_continuum.types.association_client_token.AssociationClientToken"
        ] = None,
    ) -> "capo_continuum.types.associate_collector_output.AssociateCollectorOutput":
        """<p>Associates one Collector with this Environment and configures the customer role Continuum uses to authorize access to associated Collector data. The caller must have permission on the Environment and permission to pass the role. Continuum assumes the supplied role and calls GetCollectorDataAccessAuthorization on the requested Collector; only a successful authorization response permits the association. The caller does not need Collector data-access permission. The Environment retains its other Collector associations. Calling again with an existing association is safe and does not create a duplicate.</p>

        Args:
            environment_id (str): <p>The identifier of the environment.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>
            collector_arn (str): <p>The Amazon Resource Name (ARN) of the collector.</p>
            collector_data_access_role_arn (str): <p>The Amazon Resource Name (ARN) of the collector Data Access Role.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the state of the resource and try again.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.associate_collector_input.AssociateCollectorInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.associate_collector_output.AssociateCollectorOutput"
        ]:
            import capo_continuum._operations.continuum.associate_collector

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.associate_collector.async_associate_collector(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateCollector")
        )
        input_: capo_continuum.types.associate_collector_input.AssociateCollectorInput = {
            "environment_id": environment_id,
            "collector_arn": collector_arn,
            "collector_data_access_role_arn": collector_data_access_role_arn,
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

    async def disassociate_collector(
        self,
        *,
        environment_id: "capo_continuum.types.environment_id.EnvironmentId",
        collector_arn: "capo_continuum.types.association_collector_arn.AssociationCollectorArn",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> None:
        """<p>Removes one Collector association from this Environment, preserving its other associations. The stored Collector data-access role is cleared when no Collector associations remain. The Environment owner must have permission to disassociate. A current Collector access grant is not required, and the Collector does not need to remain active or present, so stale or revoked associations can be cleaned up.</p>

        Args:
            environment_id (str): <p>The identifier of the environment.</p>
            collector_arn (str): <p>The Amazon Resource Name (ARN) of the collector.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the state of the resource and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.disassociate_collector_input.DisassociateCollectorInput]",
        ) -> AsyncOperationResponse[None]:
            import capo_continuum._operations.continuum.disassociate_collector

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.disassociate_collector.async_disassociate_collector(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateCollector")
        )
        input_: capo_continuum.types.disassociate_collector_input.DisassociateCollectorInput = {
            "environment_id": environment_id,
            "collector_arn": collector_arn,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_associated_collectors(
        self,
        *,
        environment_id: "capo_continuum.types.environment_id.EnvironmentId",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "capo_continuum.types.list_associated_collectors_output.ListAssociatedCollectorsOutput":
        """<p>Lists the Collectors currently associated with one Environment in ascending collectorId order. Each entry carries the Collector ARN, so a listed association can be passed straight to DisassociateCollector, including when the Collector belongs to another account. An association recorded before Continuum persisted the ARN is omitted from the response, because without the ARN it cannot be acted on.</p>

        Args:
            environment_id (str): <p>The identifier of the environment.</p>
            max_results (int, optional): Maximum number of associated Collectors to return.
            next_token (str, optional): Pagination token returned by a prior request.

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.list_associated_collectors_input.ListAssociatedCollectorsInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.list_associated_collectors_output.ListAssociatedCollectorsOutput"
        ]:
            import capo_continuum._operations.continuum.list_associated_collectors

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.list_associated_collectors.async_list_associated_collectors(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAssociatedCollectors")
        )
        input_: capo_continuum.types.list_associated_collectors_input.ListAssociatedCollectorsInput = {
            "environment_id": environment_id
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

    async def iter_list_associated_collectors(
        self,
        *,
        environment_id: "capo_continuum.types.environment_id.EnvironmentId",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_continuum.types.associated_collector.AssociatedCollector]":
        _token = next_token
        while True:
            _response = await self.list_associated_collectors(
                config_overrides=config_overrides,
                environment_id=environment_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("associated_collectors",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def create_code_finding(
        self,
        *,
        environment_id: "capo_continuum.types.environment_id.EnvironmentId",
        ocsf_document: object,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        client_token: Optional[
            "capo_continuum.types.finding_client_token.FindingClientToken"
        ] = None,
    ) -> "capo_continuum.types.create_code_finding_output.CreateCodeFindingOutput":
        """<p>Ingests a customer-supplied security finding into an environment. Continuum validates the document synchronously against the required overlay fields for the declared format; invalid documents are rejected with a ValidationException. The maximum accepted document size is 256 KB. The environment must have a source configured, and the finding must identify a code location so Continuum can tie it to a repository in the environment's build. Continuum assigns a findingId and stores the verbatim document. When no successful build yet contains the finding's repository, the finding stays SUBMITTED until the next successful build; if that build does not contain it either, the finding is DISCARDED with discardReason SOURCE_REPO_NOT_FOUND.</p>

        Args:
            environment_id (str): <p>The identifier of the environment.</p>
            ocsf_document (object): <p>The ocsf Document.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the state of the resource and try again.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.create_code_finding_input.CreateCodeFindingInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.create_code_finding_output.CreateCodeFindingOutput"
        ]:
            import capo_continuum._operations.continuum.create_code_finding

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.create_code_finding.async_create_code_finding(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateCodeFinding")
        )
        input_: capo_continuum.types.create_code_finding_input.CreateCodeFindingInput = {
            "environment_id": environment_id,
            "ocsf_document": ocsf_document,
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

    async def get_code_finding(
        self,
        *,
        environment_id: "capo_continuum.types.environment_id.EnvironmentId",
        finding_id: "capo_continuum.types.finding_id.FindingId",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.get_code_finding_output.GetCodeFindingOutput":
        """<p>Retrieves the current state and details of a finding.</p>

        Args:
            environment_id (str): <p>The identifier of the environment.</p>
            finding_id (str): <p>The identifier of the finding.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.get_code_finding_input.GetCodeFindingInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.get_code_finding_output.GetCodeFindingOutput"
        ]:
            import capo_continuum._operations.continuum.get_code_finding

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.get_code_finding.async_get_code_finding(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetCodeFinding")
        )
        input_: capo_continuum.types.get_code_finding_input.GetCodeFindingInput = {
            "environment_id": environment_id,
            "finding_id": finding_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_code_findings(
        self,
        *,
        environment_id: "capo_continuum.types.environment_id.EnvironmentId",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "capo_continuum.types.list_code_findings_output.ListCodeFindingsOutput":
        """<p>Lists the findings in an environment in descending findingId order.</p>

        Args:
            environment_id (str): <p>The identifier of the environment.</p>
            max_results (int, optional): The maximum number of results to return in a single call.
            next_token (str, optional): A pagination token returned by a previous call. Set to null for the first request; use the returned token for subsequent calls.

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.list_code_findings_input.ListCodeFindingsInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.list_code_findings_output.ListCodeFindingsOutput"
        ]:
            import capo_continuum._operations.continuum.list_code_findings

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.list_code_findings.async_list_code_findings(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListCodeFindings")
        )
        input_: capo_continuum.types.list_code_findings_input.ListCodeFindingsInput = {
            "environment_id": environment_id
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

    async def iter_list_code_findings(
        self,
        *,
        environment_id: "capo_continuum.types.environment_id.EnvironmentId",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_continuum.types.finding_summary.FindingSummary]":
        _token = next_token
        while True:
            _response = await self.list_code_findings(
                config_overrides=config_overrides,
                environment_id=environment_id,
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

    async def get_code_issue(
        self,
        *,
        environment_id: "capo_continuum.types.environment_id.EnvironmentId",
        issue_id: "capo_continuum.types.issue_id.IssueId",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.get_code_issue_output.GetCodeIssueOutput":
        """<p>Retrieves the current state and details of an issue.</p>

        Args:
            environment_id (str): <p>The identifier of the environment.</p>
            issue_id (str): <p>The identifier of the issue.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.get_code_issue_input.GetCodeIssueInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.get_code_issue_output.GetCodeIssueOutput"
        ]:
            import capo_continuum._operations.continuum.get_code_issue

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.get_code_issue.async_get_code_issue(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetCodeIssue")
        )
        input_: capo_continuum.types.get_code_issue_input.GetCodeIssueInput = {
            "environment_id": environment_id,
            "issue_id": issue_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_code_issues(
        self,
        *,
        environment_id: "capo_continuum.types.environment_id.EnvironmentId",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "capo_continuum.types.list_code_issues_output.ListCodeIssuesOutput":
        """<p>Lists the issues in an environment in descending issueId order.</p>

        Args:
            environment_id (str): <p>The identifier of the environment.</p>
            max_results (int, optional): The maximum number of results to return in a single call.
            next_token (str, optional): A pagination token returned by a previous call. Set to null for the first request; use the returned token for subsequent calls.

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.list_code_issues_input.ListCodeIssuesInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.list_code_issues_output.ListCodeIssuesOutput"
        ]:
            import capo_continuum._operations.continuum.list_code_issues

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.list_code_issues.async_list_code_issues(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListCodeIssues")
        )
        input_: capo_continuum.types.list_code_issues_input.ListCodeIssuesInput = {
            "environment_id": environment_id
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

    async def iter_list_code_issues(
        self,
        *,
        environment_id: "capo_continuum.types.environment_id.EnvironmentId",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_continuum.types.issue_summary.IssueSummary]":
        _token = next_token
        while True:
            _response = await self.list_code_issues(
                config_overrides=config_overrides,
                environment_id=environment_id,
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

    async def get_code_issue_artifact(
        self,
        *,
        environment_id: "capo_continuum.types.environment_id.EnvironmentId",
        issue_id: "capo_continuum.types.issue_id.IssueId",
        artifact_id: "capo_continuum.types.issue_artifact_id.IssueArtifactId",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> (
        "capo_continuum.types.get_code_issue_artifact_output.GetCodeIssueArtifactOutput"
    ):
        """<p>Retrieves one immutable artifact attached to an issue, including its content.</p>

        Args:
            environment_id (str): <p>The identifier of the environment.</p>
            issue_id (str): <p>The identifier of the issue.</p>
            artifact_id (str): <p>The identifier of the artifact.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.get_code_issue_artifact_input.GetCodeIssueArtifactInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.get_code_issue_artifact_output.GetCodeIssueArtifactOutput"
        ]:
            import capo_continuum._operations.continuum.get_code_issue_artifact

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.get_code_issue_artifact.async_get_code_issue_artifact(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetCodeIssueArtifact")
        )
        input_: capo_continuum.types.get_code_issue_artifact_input.GetCodeIssueArtifactInput = {
            "environment_id": environment_id,
            "issue_id": issue_id,
            "artifact_id": artifact_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_code_issue_artifacts(
        self,
        *,
        environment_id: "capo_continuum.types.environment_id.EnvironmentId",
        issue_id: "capo_continuum.types.issue_id.IssueId",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        artifact_type: Optional[
            "capo_continuum.types.issue_artifact_type.IssueArtifactType"
        ] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "capo_continuum.types.list_code_issue_artifacts_output.ListCodeIssueArtifactsOutput":
        """<p>Lists the artifacts attached to an issue in descending artifactId order. Content is returned by GetCodeIssueArtifact.</p>

        Args:
            environment_id (str): <p>The identifier of the environment.</p>
            issue_id (str): <p>The identifier of the issue.</p>
            artifact_type (capo_continuum.types.issue_artifact_type.IssueArtifactType, optional): <p>The artifact Type.</p>
            max_results (int, optional): The maximum number of results to return in a single call.
            next_token (str, optional): A pagination token returned by a previous call. Set to null for the first request; use the returned token for subsequent calls.

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.list_code_issue_artifacts_input.ListCodeIssueArtifactsInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.list_code_issue_artifacts_output.ListCodeIssueArtifactsOutput"
        ]:
            import capo_continuum._operations.continuum.list_code_issue_artifacts

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.list_code_issue_artifacts.async_list_code_issue_artifacts(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListCodeIssueArtifacts")
        )
        input_: capo_continuum.types.list_code_issue_artifacts_input.ListCodeIssueArtifactsInput = {
            "environment_id": environment_id,
            "issue_id": issue_id,
        }
        if artifact_type is not None:
            input_["artifact_type"] = artifact_type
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

    async def iter_list_code_issue_artifacts(
        self,
        *,
        environment_id: "capo_continuum.types.environment_id.EnvironmentId",
        issue_id: "capo_continuum.types.issue_id.IssueId",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        artifact_type: Optional[
            "capo_continuum.types.issue_artifact_type.IssueArtifactType"
        ] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_continuum.types.issue_artifact_item.IssueArtifactItem]":
        _token = next_token
        while True:
            _response = await self.list_code_issue_artifacts(
                config_overrides=config_overrides,
                environment_id=environment_id,
                issue_id=issue_id,
                artifact_type=artifact_type,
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

    async def create_code_scan(
        self,
        *,
        environment_id: "capo_continuum.types.environment_id.EnvironmentId",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        client_token: Optional[
            "capo_continuum.types.scan_client_token.ScanClientToken"
        ] = None,
    ) -> "capo_continuum.types.create_code_scan_output.CreateCodeScanOutput":
        """<p>Creates an explicit scan request for one environment. CP creates durable work before any queue delivery occurs.</p> <p>Retrying a request that succeeded, with the same clientToken on the same environment, returns the original scan instead of starting another one. Token handling is not yet atomic: requests with the same token that run at the same time, or a retry after a request that failed partway through, can leave an additional scan, which may end in the FAILED state with a message that it was superseded. Deleting the environment makes its tokens unusable; a later request with one of them returns ResourceNotFoundException.</p> <p>Each environment can have a limited number of scans in progress at the same time. Once that limit is enforced, a request that would exceed it returns ServiceQuotaExceededException; wait for a scan to finish (ListCodeScans shows each scan's status), then retry.</p>

        Args:
            environment_id (str): <p>The identifier of the environment.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the state of the resource and try again.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota. Request a quota increase or reduce your usage, then try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.create_code_scan_input.CreateCodeScanInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.create_code_scan_output.CreateCodeScanOutput"
        ]:
            import capo_continuum._operations.continuum.create_code_scan

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.create_code_scan.async_create_code_scan(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateCodeScan")
        )
        input_: capo_continuum.types.create_code_scan_input.CreateCodeScanInput = {
            "environment_id": environment_id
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

    async def get_code_scan(
        self,
        *,
        environment_id: "capo_continuum.types.environment_id.EnvironmentId",
        scan_run_id: "capo_continuum.types.scan_run_id.ScanRunId",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.get_code_scan_output.GetCodeScanOutput":
        """<p>Retrieves one customer-visible environment scan.</p>

        Args:
            environment_id (str): <p>The identifier of the environment.</p>
            scan_run_id (str): <p>The identifier of the scan Run.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.get_code_scan_input.GetCodeScanInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.get_code_scan_output.GetCodeScanOutput"
        ]:
            import capo_continuum._operations.continuum.get_code_scan

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.get_code_scan.async_get_code_scan(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetCodeScan")
        )
        input_: capo_continuum.types.get_code_scan_input.GetCodeScanInput = {
            "environment_id": environment_id,
            "scan_run_id": scan_run_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def wait_until_code_scan_succeeded(
        self,
        *,
        environment_id: "capo_continuum.types.environment_id.EnvironmentId",
        scan_run_id: "capo_continuum.types.scan_run_id.ScanRunId",
        max_wait_time: float,
        min_delay: float = 60,
        max_delay: float = 28800,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.get_code_scan_output.GetCodeScanOutput":
        """Waits until the scan reaches SUCCEEDED, at which point the scan has finished and its findings are available from ListCodeFindings (filter on scanRunId). Triage of those findings and creation of issues continue asynchronously after the scan succeeds. Fails if the scan reaches FAILED. Scans run a build followed by analysis and can take from minutes to several hours. SDKs that use exponential backoff wait at least 60 seconds between polls and back off to at most 8 hours between polls, until the caller's maximum wait time elapses. SDKs and the AWS CLI that use a fixed delay poll every 60 seconds for up to 480 attempts (8 hours).

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            environment_id (str): <p>The identifier of the environment.</p>
            scan_run_id (str): <p>The identifier of the scan Run.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_continuum.types.get_code_scan_output.GetCodeScanOutput | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_code_scan(  # noqa: F841
                    config_overrides=config_overrides,
                    environment_id=environment_id,
                    scan_run_id=scan_run_id,
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("scan.status", op_output), "stringEquals", "SUCCEEDED"
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("scan.status", op_output), "stringEquals", "FAILED"
            ):
                raise WaiterFailedError(
                    "code_scan_succeeded",
                    "output scan.status stringEquals FAILED (state=failure)",
                )
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("code_scan_succeeded", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def list_code_scans(
        self,
        *,
        environment_id: "capo_continuum.types.environment_id.EnvironmentId",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "capo_continuum.types.list_code_scans_output.ListCodeScansOutput":
        """<p>Lists customer-visible scans for one environment in descending scanRunId order.</p>

        Args:
            environment_id (str): <p>The identifier of the environment.</p>
            max_results (int, optional): Maximum number of scans to return.
            next_token (str, optional): Pagination token returned by a prior request.

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.list_code_scans_input.ListCodeScansInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.list_code_scans_output.ListCodeScansOutput"
        ]:
            import capo_continuum._operations.continuum.list_code_scans

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.list_code_scans.async_list_code_scans(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListCodeScans")
        )
        input_: capo_continuum.types.list_code_scans_input.ListCodeScansInput = {
            "environment_id": environment_id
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

    async def iter_list_code_scans(
        self,
        *,
        environment_id: "capo_continuum.types.environment_id.EnvironmentId",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_continuum.types.code_scan_summary.CodeScanSummary]":
        _token = next_token
        while True:
            _response = await self.list_code_scans(
                config_overrides=config_overrides,
                environment_id=environment_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("scans",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def create_integration(
        self,
        *,
        name: "capo_continuum.types.integration_name.IntegrationName",
        provider_configuration: "capo_continuum.types.provider_configuration.ProviderConfiguration",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        client_token: Optional[
            "capo_continuum.types.integration_client_token.IntegrationClientToken"
        ] = None,
        kms_key_id: Optional["capo_continuum.types.kms_key_id.KmsKeyId"] = None,
        tags: Optional["capo_continuum.types.tag_map.TagMap"] = None,
    ) -> "capo_continuum.types.create_integration_output.CreateIntegrationOutput":
        """<p>Creates a new integration with an external source provider. Repeating an identical request with the same clientToken returns the original integrationId, integrationArn, and createdAt. Token records are retained for eight hours after success or terminal failure, including after the integration is deleted; replaying a deleted integration's token does not recreate it. An identical request with a retained terminal failure returns the recorded error.</p> <p>Reusing a token with different parameters returns ValidationException. A fresh token starts a new create attempt; if the name is already owned by another integration, ConflictException includes that integration's identifier. An attempt still in progress may return ThrottlingException with retryAfterSeconds set to 1; retry with the same token and identical parameters.</p> <p>GitHub authorization codes are single use. Retry an unresolved attempt with its original token and unchanged parameters first. If the service reports a terminal failure, an expired attempt, or a successful token exchange whose integration could not be saved, restart GitHub authorization with a fresh token and authorization code. The service does not checkpoint provider results for recovery by another request.</p>

        Args:
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>
            name (str): <p>The name of the resource.</p>
            provider_configuration (capo_continuum.types.provider_configuration.ProviderConfiguration): <p>Provider-specific configuration. Exactly one union member is set.</p>
            kms_key_id (str, optional): <p>Identifies a customer managed KMS key. On create, accepts a key ID, key ARN, alias name, or alias ARN. On read, the service returns the resolved key ARN.</p>
            tags (dict[str, str], optional): <p>The tags on a resource, as a map of tag keys to tag values. A resource carries at most 50 tags of your own, plus up to 3 <code>aws:cloudformation:</code> tags when a CloudFormation stack creates it.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the state of the resource and try again.</p>
            capo_continuum.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota. Request a quota increase or reduce your usage, then try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.create_integration_input.CreateIntegrationInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.create_integration_output.CreateIntegrationOutput"
        ]:
            import capo_continuum._operations.continuum.create_integration

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.create_integration.async_create_integration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_continuum.types.create_integration_input.CreateIntegrationInput",
        ) -> dict[str, Any]:
            import capo_continuum.types.create_integration_input

            return capo_continuum.types.create_integration_input._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateIntegration", redact_input=_redact_input),
        )
        input_: capo_continuum.types.create_integration_input.CreateIntegrationInput = {
            "name": name,
            "provider_configuration": provider_configuration,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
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

    async def get_integration(
        self,
        *,
        integration_id: "capo_continuum.types.integration_id.IntegrationId",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.get_integration_output.GetIntegrationOutput":
        """<p>Retrieves information about an integration.</p>

        Args:
            integration_id (str): <p>The identifier of the integration.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.get_integration_input.GetIntegrationInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.get_integration_output.GetIntegrationOutput"
        ]:
            import capo_continuum._operations.continuum.get_integration

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.get_integration.async_get_integration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetIntegration")
        )
        input_: capo_continuum.types.get_integration_input.GetIntegrationInput = {
            "integration_id": integration_id
        }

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
        integration_id: "capo_continuum.types.integration_id.IntegrationId",
        provider_configuration: "capo_continuum.types.update_provider_configuration.UpdateProviderConfiguration",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.update_integration_output.UpdateIntegrationOutput":
        """<p>Rotates the credentials used by an Amazon S3 integration. Only S3 integrations can be updated; GitHub integrations cannot be modified. The integration's name, provider type, and bucket remain fixed.</p> <p>The caller must have iam:PassRole permission for the supplied role, including when only the external ID changes. Continuum verifies that the role can be assumed with the requested external ID and can access the existing bucket before saving both credentials atomically. Omitting externalId preserves its current value. Repeating both current credentials leaves updatedAt unchanged, but still requires authorization and access validation.</p>

        Args:
            integration_id (str): <p>The identifier of the integration.</p>
            provider_configuration (capo_continuum.types.update_provider_configuration.UpdateProviderConfiguration): <p>Provider-specific changes to apply. The union member must match the integration's provider type, and only S3 integrations can be updated.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the state of the resource and try again.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.update_integration_input.UpdateIntegrationInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.update_integration_output.UpdateIntegrationOutput"
        ]:
            import capo_continuum._operations.continuum.update_integration

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.update_integration.async_update_integration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_continuum.types.update_integration_input.UpdateIntegrationInput",
        ) -> dict[str, Any]:
            import capo_continuum.types.update_integration_input

            return capo_continuum.types.update_integration_input._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("UpdateIntegration", redact_input=_redact_input),
        )
        input_: capo_continuum.types.update_integration_input.UpdateIntegrationInput = {
            "integration_id": integration_id,
            "provider_configuration": provider_configuration,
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
        integration_id: "capo_continuum.types.integration_id.IntegrationId",
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> None:
        """<p>Deletes an integration and releases its name and account quota. Its retained CreateIntegration token receipt can still replay the original result without recreating the integration. Shared provider registrations are retained: deleting one integration does not remove provider access used by another integration. A fresh GitHub CreateIntegration attempt requires a fresh OAuth authorization code and a new clientToken.</p>

        Args:
            integration_id (str): <p>The identifier of the integration.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the state of the resource and try again.</p>
            capo_continuum.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource you requested doesn't exist. Check the identifier and try again.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.delete_integration_input.DeleteIntegrationInput]",
        ) -> AsyncOperationResponse[None]:
            import capo_continuum._operations.continuum.delete_integration

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.delete_integration.async_delete_integration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteIntegration")
        )
        input_: capo_continuum.types.delete_integration_input.DeleteIntegrationInput = {
            "integration_id": integration_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_integrations(
        self,
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "capo_continuum.types.list_integrations_output.ListIntegrationsOutput":
        """<p>Lists the integrations in your account in descending integrationId order.</p>

        Args:
            max_results (int, optional): <p>The maximum number of results to return in a single call. Must be between 1 and 100.</p>
            next_token (str, optional): <p>A pagination token returned by a previous call, used to retrieve the next page of results.</p>

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.validation_exception.ValidationException: <p>The request isn't valid. Check the request parameters and try again.</p>
            capo_continuum.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_continuum.types.list_integrations_input.ListIntegrationsInput]",
        ) -> AsyncOperationResponse[
            "capo_continuum.types.list_integrations_output.ListIntegrationsOutput"
        ]:
            import capo_continuum._operations.continuum.list_integrations

            (
                output,
                http_response,
            ) = await capo_continuum._operations.continuum.list_integrations.async_list_integrations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListIntegrations")
        )
        input_: capo_continuum.types.list_integrations_input.ListIntegrationsInput = {}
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

    async def iter_list_integrations(
        self,
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_continuum.types.integration_summary.IntegrationSummary]":
        _token = next_token
        while True:
            _response = await self.list_integrations(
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

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, exc_type: Any, exc: Any, tb: Any):
        await self._client.aclose()
