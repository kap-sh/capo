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
    import capo_continuum.types.create_supply_chain_policy_exception_request
    import capo_continuum.types.create_supply_chain_policy_exception_response
    import capo_continuum.types.create_supply_chain_policy_request
    import capo_continuum.types.create_supply_chain_policy_response
    import capo_continuum.types.decision_evidence
    import capo_continuum.types.decision_id
    import capo_continuum.types.delete_collector_input
    import capo_continuum.types.delete_environment_input
    import capo_continuum.types.delete_integration_input
    import capo_continuum.types.delete_supply_chain_policy_exception_request
    import capo_continuum.types.delete_supply_chain_policy_request
    import capo_continuum.types.disassociate_collector_input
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
    import capo_continuum.types.list_supply_chain_policies_request
    import capo_continuum.types.list_supply_chain_policies_response
    import capo_continuum.types.list_supply_chain_policy_exceptions_request
    import capo_continuum.types.list_supply_chain_policy_exceptions_response
    import capo_continuum.types.list_tags_for_resource_input
    import capo_continuum.types.list_tags_for_resource_output
    import capo_continuum.types.managed_policy_id
    import capo_continuum.types.max_results
    import capo_continuum.types.next_token
    import capo_continuum.types.package_decision_summary
    import capo_continuum.types.package_url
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
    import capo_continuum.types.start_integration_authorization_input
    import capo_continuum.types.start_integration_authorization_output
    import capo_continuum.types.supply_chain_policy
    import capo_continuum.types.supply_chain_policy_exception
    import capo_continuum.types.supply_chain_policy_type
    import capo_continuum.types.tag_key_list
    import capo_continuum.types.tag_map
    import capo_continuum.types.tag_resource_input
    import capo_continuum.types.tag_resource_output
    import capo_continuum.types.taggable_resource_arn
    import capo_continuum.types.untag_resource_input
    import capo_continuum.types.untag_resource_output
    import capo_continuum.types.update_collector_input
    import capo_continuum.types.update_collector_output
    import capo_continuum.types.update_environment_configuration
    import capo_continuum.types.update_environment_input
    import capo_continuum.types.update_environment_output
    import capo_continuum.types.update_integration_input
    import capo_continuum.types.update_integration_output
    import capo_continuum.types.update_provider_configuration
    import capo_continuum.types.update_supply_chain_policy_exception_request
    import capo_continuum.types.update_supply_chain_policy_exception_response
    import capo_continuum.types.update_supply_chain_policy_request
    import capo_continuum.types.update_supply_chain_policy_response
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

    def operation_options(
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

    async def create_package_decision(
        self,
        purl: "capo_continuum.types.package_url.PackageUrl",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        client_token: Optional["capo_continuum.types.client_token.ClientToken"] = None,
    ) -> "capo_continuum.types.create_package_decision_response.CreatePackageDecisionResponse":
        """<p>Evaluates one package against the service-managed malicious-package baseline and the calling account's policies, and records an immutable decision. Call it before installing a package to learn whether to allow or deny it.</p>

        Args:
            purl: <p>The package URL (purl) of the package version to evaluate, such as <code>pkg:npm/lodash@4.17.21</code>.</p>
            client_token: <p>Idempotency token. Generated SDKs fill it automatically. Within one hour, the same token with the same parameters returns the original decision, and the same token with different parameters returns ValidationException. Requests without a token are rejected with ValidationException.</p>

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

        interceptors_, options_ = self.operation_options(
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

    async def create_supply_chain_policy(
        self,
        policy: "capo_continuum.types.supply_chain_policy.SupplyChainPolicy",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        tags: Optional["capo_continuum.types.tag_map.TagMap"] = None,
        client_token: Optional["capo_continuum.types.client_token.ClientToken"] = None,
    ) -> "capo_continuum.types.create_supply_chain_policy_response.CreateSupplyChainPolicyResponse":
        """<p>Creates a Supply Chain policy in the calling account and Region. A policy holds up to five deny rules, which CreatePackageDecision evaluates for every package.</p>

        Args:
            policy: <p>The policy to create: its name, description, and rules.</p>
            tags: <p>Tags to add to the policy when it's created.</p>
            client_token: <p>Idempotency token. Generated SDKs fill it automatically. Within one hour, the same token with the same policy returns the policy it created. The same token with a different policy, or after that policy was deleted, returns ConflictException. Tags are not compared, and a repeated create leaves the policy's tags unchanged.</p>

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

        interceptors_, options_ = self.operation_options(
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
        exception: "capo_continuum.types.supply_chain_policy_exception.SupplyChainPolicyException",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        tags: Optional["capo_continuum.types.tag_map.TagMap"] = None,
        client_token: Optional["capo_continuum.types.client_token.ClientToken"] = None,
    ) -> "capo_continuum.types.create_supply_chain_policy_exception_response.CreateSupplyChainPolicyExceptionResponse":
        """<p>Creates a policy exception that suppresses specific rules of one policy, customer-managed or service-managed, for packages that match a package identity, until the exception expires. An exception never produces an allow decision on its own.</p>

        Args:
            exception: <p>The exception to create: the policy and rules it suppresses, the package it applies to, a justification, and an expiry time.</p>
            tags: <p>Tags to add to the policy exception when it's created.</p>
            client_token: <p>Idempotency token. Generated SDKs fill it automatically. Within one hour, the same token with the same exception returns the exception it created. The same token with a different exception, or after that exception was deleted, returns ConflictException. Tags are not compared, and a repeated create leaves the exception's tags unchanged.</p>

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

        interceptors_, options_ = self.operation_options(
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

    async def delete_supply_chain_policy(
        self,
        id: "capo_continuum.types.policy_id.PolicyId",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> None:
        """<p>Deletes a policy and every policy exception that references it.</p>

        Args:
            id: <p>The ID of the policy to delete.</p>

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

        interceptors_, options_ = self.operation_options(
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
        id: "capo_continuum.types.policy_exception_id.PolicyExceptionId",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> None:
        """<p>Deletes a policy exception. Subsequent decisions no longer consider this exception.</p>

        Args:
            id: <p>The ID of the policy exception to delete.</p>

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

        interceptors_, options_ = self.operation_options(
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

    async def get_package_decision(
        self,
        decision_id: "capo_continuum.types.decision_id.DecisionId",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> (
        "capo_continuum.types.get_package_decision_response.GetPackageDecisionResponse"
    ):
        """<p>Returns one package decision owned by the calling account. Never re-evaluates. Use ListDecisionEvidence to read the evidence recorded for the decision.</p>

        Args:
            decision_id: <p>The ID of the decision, as returned by CreatePackageDecision.</p>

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

        interceptors_, options_ = self.operation_options(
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
        arn: "capo_continuum.types.resource_policy_target_arn.ResourcePolicyTargetArn",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.get_resource_policy_output.GetResourcePolicyOutput":
        """Retrieves the resource policy attached to a Continuum resource.

        Args:
            arn: The ARN of a resource in the caller's account.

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

            return capo_continuum.types.get_resource_policy_output.redact_sensitive(
                output
            )

        interceptors_, options_ = self.operation_options(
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
        id: "capo_continuum.types.managed_policy_id.ManagedPolicyId",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.get_supply_chain_managed_policy_response.GetSupplyChainManagedPolicyResponse":
        """<p>Returns one read-only policy created and managed by an AWS service, such as the malicious-package baseline. You can read a service-managed policy and create policy exceptions for it, but you can't change or delete it.</p>

        Args:
            id: <p>The ID of the service-managed policy. ListSupplyChainPolicies returns the IDs.</p>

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

        interceptors_, options_ = self.operation_options(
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
        id: "capo_continuum.types.policy_id.PolicyId",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.get_supply_chain_policy_response.GetSupplyChainPolicyResponse":
        """<p>Returns one policy owned by the calling account. The path identifier is the opaque ID returned by CreateSupplyChainPolicy.</p>

        Args:
            id: <p>The ID of the policy.</p>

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

        interceptors_, options_ = self.operation_options(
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
        id: "capo_continuum.types.policy_exception_id.PolicyExceptionId",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.get_supply_chain_policy_exception_response.GetSupplyChainPolicyExceptionResponse":
        """<p>Returns one policy exception owned by the calling account, with its status computed from expiresAt. The path identifier is the opaque ID returned by CreateSupplyChainPolicyException.</p>

        Args:
            id: <p>The ID of the policy exception.</p>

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

        interceptors_, options_ = self.operation_options(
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
        vulnerability_id: "capo_continuum.types.vulnerability_id.VulnerabilityId",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.get_vulnerability_response.GetVulnerabilityResponse":
        """<p>Returns metadata for one vulnerability ID, such as an ID from MandatoryBaselineEvidence.vulnerabilityIds.</p>

        Args:
            vulnerability_id: <p>The vulnerability ID, such as CVE-2024-1234 or an ID from MandatoryBaselineEvidence.vulnerabilityIds.</p>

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

        interceptors_, options_ = self.operation_options(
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
        decision_id: "capo_continuum.types.decision_id.DecisionId",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "capo_continuum.types.list_decision_evidence_response.ListDecisionEvidenceResponse":
        """<p>Returns the immutable evidence recorded for one decision: which baseline, rules, and policy exceptions applied to the package. Never re-evaluates.</p>

        Args:
            decision_id: <p>The ID of the decision, as returned by CreatePackageDecision.</p>
            max_results: <p>The maximum number of evidence items to return, from 1 to 100.</p>
            next_token: <p>The token returned by a previous call, to get the next page of evidence.</p>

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

        interceptors_, options_ = self.operation_options(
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
        decision_id: "capo_continuum.types.decision_id.DecisionId",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_continuum.types.decision_evidence.DecisionEvidence]":
        _token = next_token
        while True:
            _response = await self.list_decision_evidence(
                decision_id=decision_id,
                config_overrides=config_overrides,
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
            completed_after: <p>Only return decisions completed at or after this time.</p>
            completed_before: <p>Only return decisions completed before this time.</p>
            max_results: <p>The maximum number of decisions to return, from 1 to 100.</p>
            next_token: <p>The token returned by a previous call, to get the next page of decisions.</p>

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

        interceptors_, options_ = self.operation_options(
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
            policy_type: <p>Filters the response by policy ownership. When omitted, both customer-managed and service-managed policies are returned.</p>
            max_results: <p>The maximum number of policies to return, from 1 to 100.</p>
            next_token: <p>The token returned by a previous call, to get the next page of policies.</p>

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

        interceptors_, options_ = self.operation_options(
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
            max_results: <p>The maximum number of policy exceptions to return, from 1 to 100.</p>
            next_token: <p>The token returned by a previous call, to get the next page of policy exceptions.</p>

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

        interceptors_, options_ = self.operation_options(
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
        resource_arn: "capo_continuum.types.taggable_resource_arn.TaggableResourceArn",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.list_tags_for_resource_output.ListTagsForResourceOutput":
        """<p>Returns the tags on a Continuum resource.</p>

        Args:
            resource_arn: <p>The ARN of the resource whose tags to return.</p>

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

        interceptors_, options_ = self.operation_options(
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

    async def put_resource_policy(
        self,
        arn: "capo_continuum.types.resource_policy_target_arn.ResourcePolicyTargetArn",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        policy: Optional[
            "capo_continuum.types.resource_policy_input_document.ResourcePolicyInputDocument"
        ] = None,
        expected_revision_id: Optional[
            "capo_continuum.types.resource_policy_revision_id.ResourcePolicyRevisionId"
        ] = None,
    ) -> "capo_continuum.types.put_resource_policy_output.PutResourcePolicyOutput":
        """Creates or replaces the resource policy attached to a Continuum resource.

        Args:
            arn: The ARN of a resource in the caller's account.
            policy: Omit or supply an empty Statement array to clear resource-policy grants and store the canonical empty-statement policy. Cross-account access is denied; same-account access remains subject to identity policies. Use an explicit Deny statement to deny same-account principals too.
            expected_revision_id: Optional optimistic-concurrency token for the currently observed policy.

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

            return capo_continuum.types.put_resource_policy_input.redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_continuum.types.put_resource_policy_output.PutResourcePolicyOutput",
        ) -> dict[str, Any]:
            import capo_continuum.types.put_resource_policy_output

            return capo_continuum.types.put_resource_policy_output.redact_sensitive(
                output
            )

        interceptors_, options_ = self.operation_options(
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
        provider_type: "capo_continuum.types.integration_authorization_provider_type.IntegrationAuthorizationProviderType",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        name: Optional["capo_continuum.types.integration_name.IntegrationName"] = None,
    ) -> "capo_continuum.types.start_integration_authorization_output.StartIntegrationAuthorizationOutput":
        """Starts an OAuth authorization for a new Continuum integration. Returns a server-stored OAuth `state` nonce and the PKCE code challenge for the matching code verifier HoFES retains. The caller sends the state and code challenge to the provider's authorize endpoint; CreateIntegration redeems the authorization code with the matching state.

        Args:
            provider_type: Provider to authorize.
            name: Optional name the resulting integration will be created with. When set, the service pre-reserves the name against the forwarded customer account.

        Raises:
            capo_continuum.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.</p>
            capo_continuum.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred on the server. Try the request again.</p>
            capo_continuum.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_continuum.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the state of the resource and try again.</p>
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

            return capo_continuum.types.start_integration_authorization_output.redact_sensitive(
                output
            )

        interceptors_, options_ = self.operation_options(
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

    async def tag_resource(
        self,
        resource_arn: "capo_continuum.types.taggable_resource_arn.TaggableResourceArn",
        tags: "capo_continuum.types.tag_map.TagMap",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.tag_resource_output.TagResourceOutput":
        """<p>Adds tags to a Continuum resource, or changes the values of tags that it already has. Tags that the request doesn't name stay as they are.</p>

        Args:
            resource_arn: <p>The ARN of the resource to tag.</p>
            tags: <p>The tags to add, as a map of tag keys to tag values.</p>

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

        interceptors_, options_ = self.operation_options(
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
        resource_arn: "capo_continuum.types.taggable_resource_arn.TaggableResourceArn",
        tag_keys: "capo_continuum.types.tag_key_list.TagKeyList",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.untag_resource_output.UntagResourceOutput":
        """<p>Removes tags from a Continuum resource. A key that the resource doesn't have is ignored.</p>

        Args:
            resource_arn: <p>The ARN of the resource to untag.</p>
            tag_keys: <p>The keys of the tags to remove.</p>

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

        interceptors_, options_ = self.operation_options(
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

    async def update_supply_chain_policy(
        self,
        id: "capo_continuum.types.policy_id.PolicyId",
        policy: "capo_continuum.types.supply_chain_policy.SupplyChainPolicy",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.update_supply_chain_policy_response.UpdateSupplyChainPolicyResponse":
        """<p>Updates an existing policy. You can change the description, add rules, and change rules that have no active policy exception. The name can't be changed, existing rules can't be removed, and rules with an active policy exception can't be changed until the exception expires or is deleted. The policy's ID, ARN, and tags don't change.</p>

        Args:
            id: <p>The ID of the policy to update.</p>
            policy: <p>The updated policy. The name must match the existing name, and the rules must include every existing rule ID.</p>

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

        interceptors_, options_ = self.operation_options(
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
        id: "capo_continuum.types.policy_exception_id.PolicyExceptionId",
        exception: "capo_continuum.types.supply_chain_policy_exception.SupplyChainPolicyException",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.update_supply_chain_policy_exception_response.UpdateSupplyChainPolicyExceptionResponse":
        """<p>Replaces the mutable fields of an active policy exception: the rules it suppresses, the package it applies to, the justification, and the expiry time. The name and the referenced policy can't be changed, and an expired exception can't be updated. The exception's ID, ARN, and tags don't change.</p>

        Args:
            id: <p>The ID of the policy exception to update.</p>
            exception: <p>The updated policy exception. The name and policyArn must match the existing exception.</p>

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

        interceptors_, options_ = self.operation_options(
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
    ) -> "capo_continuum.types.create_collector_output.CreateCollectorOutput":
        """Creates the Collector for the caller's account. Provisions an AWS Config service-linked recorder using the caller's federated access session and begins recording infrastructure changes.

        Args:
            type: Source to collect. Defaults to AWS_COLLECTOR when omitted.
            kubernetes_cluster_role: IAM role configuration used to collect Kubernetes cluster metadata. The authenticated caller must be allowed to pass its exact roleArn to Continuum.
            client_token: Caller-provided token that makes retried create requests return the original Collector rather than creating a duplicate.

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

            return capo_continuum.types.create_collector_input.redact_sensitive(input_)

        interceptors_, options_ = self.operation_options(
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

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_collector(
        self,
        collector_id: "capo_continuum.types.collector_id.CollectorId",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.get_collector_output.GetCollectorOutput":
        """Retrieves the current state of the Collector for the caller's account.

        Args:
            collector_id: The unique identifier of the Collector to retrieve.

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

        interceptors_, options_ = self.operation_options(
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
        collector_id: "capo_continuum.types.collector_id.CollectorId",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        name: Optional["capo_continuum.types.collector_name.CollectorName"] = None,
        kubernetes_cluster_role: Optional[
            "capo_continuum.types.kubernetes_cluster_role_update.KubernetesClusterRoleUpdate"
        ] = None,
    ) -> "capo_continuum.types.update_collector_output.UpdateCollectorOutput":
        """Updates the customer-controlled mutable properties of a Collector. Only the name and Kubernetes cluster IAM role can be changed.

        Args:
            collector_id: The unique identifier of the Collector to update.
            name: The new customer-visible name.
            kubernetes_cluster_role: Atomic update to the IAM role configuration used to collect Kubernetes cluster metadata. The set variant requires a complete configuration; the authenticated caller must be allowed to pass its exact roleArn to Continuum. The remove variant clears both the role and external ID.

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

            return capo_continuum.types.update_collector_input.redact_sensitive(input_)

        interceptors_, options_ = self.operation_options(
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
        collector_id: "capo_continuum.types.collector_id.CollectorId",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> None:
        """Deletes the Collector for the caller's account. The Collector first enters PENDING_DELETION, then the service removes its schedule, AWS Config service-linked recorder, versioned S3 bucket, KMS key, and persisted record.

        Args:
            collector_id: The unique identifier of the Collector to delete.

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

        interceptors_, options_ = self.operation_options(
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
        """Lists the Collectors owned by the authenticated caller's account, including a Collector whose deletion is in progress. A Collector that is still being created is omitted. The account-scoped Collector quota currently permits at most one result, so no result ordering applies.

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

        interceptors_, options_ = self.operation_options(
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
        account_id: "capo_continuum.types.aws_account_id.AwsAccountId",
        collector_id: "capo_continuum.types.collector_id.CollectorId",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        environment_arn: Optional[
            "capo_continuum.types.environment_arn.EnvironmentArn"
        ] = None,
    ) -> "capo_continuum.types.get_collector_data_access_authorization_output.GetCollectorDataAccessAuthorizationOutput":
        """Authorizes an Environment's access to a Collector's data. Continuum calls this operation with the Environment's Collector data-access role before it reads the Collector's inventory, so grant continuum:GetCollectorDataAccessAuthorization to that role and, for a Collector in another account, in the Collector's resource policy. The operation evaluates the action against the exact Collector ARN and the Collector's current resource policy using IAM and the caller's authenticated request context, with environmentArn as the continuum:EnvironmentArn condition key. A successful request returns HTTP 200 with no response members. If access is not granted, the operation returns AccessDeniedException without disclosing Collector existence, ownership, or the policy layer that denied access. The service does not reinterpret the policy using only an account ID.

        Args:
            account_id: The AWS account that owns the Collector.
            collector_id: The unique identifier of the Collector.
            environment_arn: The full ARN of the Environment requesting the Collector's data. The Environment must be in the caller's account. Continuum supplies this value as the continuum:EnvironmentArn condition key.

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

        interceptors_, options_ = self.operation_options(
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
        collector_id: "capo_continuum.types.collector_id.CollectorId",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "capo_continuum.types.list_associated_environments_output.ListAssociatedEnvironmentsOutput":
        """Lists the Environments currently associated with one Collector in lexicographically ascending environmentArn order. The ARN identifies each Environment across accounts within the Collector's Region.

        Args:
            collector_id: The unique identifier of the Collector whose associations to list.
            max_results: Maximum number of Environment associations to return.
            next_token: Pagination token returned by a prior request.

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

        interceptors_, options_ = self.operation_options(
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
        collector_id: "capo_continuum.types.collector_id.CollectorId",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_continuum.types.associated_environment.AssociatedEnvironment]":
        _token = next_token
        while True:
            _response = await self.list_associated_environments(
                collector_id=collector_id,
                config_overrides=config_overrides,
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
        name: "capo_continuum.types.environment_name.EnvironmentName",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        configuration: Optional[
            "capo_continuum.types.create_environment_configuration.CreateEnvironmentConfiguration"
        ] = None,
    ) -> "capo_continuum.types.create_environment_output.CreateEnvironmentOutput":
        """Creates an environment and starts its validation and any requested provisioning. Storage provisioning and dependency checks may continue after the initial 201 response; use GetEnvironment to observe completion.

        Args:
            name: The customer-visible name of the environment.
            configuration: Type-specific configuration. Omission creates a code environment with the default operating policy and no sources.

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

        interceptors_, options_ = self.operation_options(
            config_overrides, OperationLogging("CreateEnvironment")
        )
        input_: capo_continuum.types.create_environment_input.CreateEnvironmentInput = {
            "name": name
        }
        if configuration is not None:
            input_["configuration"] = configuration

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_environment(
        self,
        environment_id: "capo_continuum.types.environment_id.EnvironmentId",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.get_environment_output.GetEnvironmentOutput":
        """Retrieves the current state and configuration of an environment.

        Args:
            environment_id: The unique identifier of the environment to retrieve.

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

        interceptors_, options_ = self.operation_options(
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
        environment_id: "capo_continuum.types.environment_id.EnvironmentId",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        name: Optional["capo_continuum.types.environment_name.EnvironmentName"] = None,
        configuration: Optional[
            "capo_continuum.types.update_environment_configuration.UpdateEnvironmentConfiguration"
        ] = None,
    ) -> "capo_continuum.types.update_environment_output.UpdateEnvironmentOutput":
        """Updates the customer-controlled mutable properties of an environment. Only the name, the environment's S3 integration source and repository selections, its scan frequency, its network policy, its patch creation policy, its focus mode, and its pentest configuration can be changed.

        Args:
            environment_id: The unique identifier of the environment to update.
            name: The new customer-visible name.
            configuration: Type-specific configuration changes. Omission preserves the configuration.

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

        interceptors_, options_ = self.operation_options(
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
        environment_id: "capo_continuum.types.environment_id.EnvironmentId",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> None:
        """Deletes an environment and its associated resources.

        Args:
            environment_id: The unique identifier of the environment to delete.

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

        interceptors_, options_ = self.operation_options(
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
        """Lists all environments in your account in descending environmentId order. This complete-inventory operation intentionally has no response filters; see the input documentation for the API standards justification.

        Args:
            max_results: The maximum number of results to return in a single call.
            next_token: A pagination token returned by a previous call. Set to null for the first request; use the returned token for subsequent calls.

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

        interceptors_, options_ = self.operation_options(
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
        environment_id: "capo_continuum.types.environment_id.EnvironmentId",
        collector_arn: "capo_continuum.types.association_collector_arn.AssociationCollectorArn",
        collector_data_access_role_arn: "capo_continuum.types.environment_source_role_arn.EnvironmentSourceRoleArn",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        client_token: Optional[
            "capo_continuum.types.association_client_token.AssociationClientToken"
        ] = None,
    ) -> "capo_continuum.types.associate_collector_output.AssociateCollectorOutput":
        """Associates one Collector with this Environment and configures the customer role Continuum uses to authorize access to associated Collector data. The caller must have permission on the Environment and permission to pass the role. Continuum assumes the supplied role and calls GetCollectorDataAccessAuthorization on the requested Collector; only a successful authorization response permits the association. The caller does not need Collector data-access permission. The Environment retains its other Collector associations. Calling again with an existing association is safe and does not create a duplicate.

        Args:
            environment_id: The unique identifier of the Environment making the association.
            client_token: Caller-provided token that makes retried association requests idempotent. The first successful request binds the token to the complete Collector ARN, supplied role, and result for at least 24 hours. During that retry window, reusing it with a different request fails with ConflictException. A matching replay still requires the supplied role to have current Collector access. Once authorized, a matching replay returns the stored result without changing association state. Revocation can deny a replay; it does not remove the stored association or its original result.
            collector_arn: The ARN of the Collector to associate with this Environment.
            collector_data_access_role_arn: IAM role in the Environment account that Continuum assumes before authorizing access to associated Collector inventory. Every association, including a same-account association, requires this role. The supplied ARN replaces the Environment's previously stored role. The customer is responsible for granting the role access to every Collector that should contribute data.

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

        interceptors_, options_ = self.operation_options(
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
        environment_id: "capo_continuum.types.environment_id.EnvironmentId",
        collector_arn: "capo_continuum.types.association_collector_arn.AssociationCollectorArn",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> None:
        """Removes one Collector association from this Environment, preserving its other associations. The stored Collector data-access role is cleared when no Collector associations remain. The Environment owner must have permission to disassociate. A current Collector access grant is not required, and the Collector does not need to remain active or present, so stale or revoked associations can be cleaned up.

        Args:
            environment_id: The unique identifier of the Environment whose associations are updated.
            collector_arn: The ARN of the Collector to disassociate from this Environment.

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

        interceptors_, options_ = self.operation_options(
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
        environment_id: "capo_continuum.types.environment_id.EnvironmentId",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "capo_continuum.types.list_associated_collectors_output.ListAssociatedCollectorsOutput":
        """Lists the Collectors currently associated with one Environment in ascending collectorId order. Each entry carries the Collector ARN, so a listed association can be passed straight to DisassociateCollector, including when the Collector belongs to another account. An association recorded before Continuum persisted the ARN is omitted from the response, because without the ARN it cannot be acted on.

        Args:
            environment_id: The unique identifier of the Environment whose associations to list.
            max_results: Maximum number of associated Collectors to return.
            next_token: Pagination token returned by a prior request.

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

        interceptors_, options_ = self.operation_options(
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
        environment_id: "capo_continuum.types.environment_id.EnvironmentId",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_continuum.types.associated_collector.AssociatedCollector]":
        _token = next_token
        while True:
            _response = await self.list_associated_collectors(
                environment_id=environment_id,
                config_overrides=config_overrides,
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
        environment_id: "capo_continuum.types.environment_id.EnvironmentId",
        ocsf_document: object,
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        client_token: Optional[
            "capo_continuum.types.finding_client_token.FindingClientToken"
        ] = None,
    ) -> "capo_continuum.types.create_code_finding_output.CreateCodeFindingOutput":
        """Ingests a customer-supplied security finding into an environment. Continuum validates the document synchronously against the required overlay fields for the declared format; invalid documents are rejected with a ValidationException. The maximum accepted document size is 256 KB. The environment must have a source configured, and the finding must identify a code location so Continuum can tie it to a repository in the environment's build. Continuum assigns a findingId and stores the verbatim document. When no successful build yet contains the finding's repository, the finding stays SUBMITTED until the next successful build; if that build does not contain it either, the finding is DISCARDED with discardReason SOURCE_REPO_NOT_FOUND.

        Args:
            environment_id: The environment to ingest the finding into.
            ocsf_document: The OCSF finding document to ingest, verbatim. Must declare a class_uid Continuum supports (2002 Vulnerability Finding, or 2007 Application Security Posture Finding) and validate against the vendored OCSF JSON Schema for that class, including the Continuum overlay requirements that finding_info.uid be present and that vulnerabilities[0].affected_code[0].file identify the code location. With several repositories in the environment, the file path must begin with the repository name. Maximum size 256 KB. Stored verbatim and normalized into the typed Finding members returned by GetCodeFinding. GetCodeFinding does not return the document itself.
            client_token: Caller-provided idempotency token. A retry with the same token and an identical finding document replays the original result; the same token with different content is rejected.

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

        interceptors_, options_ = self.operation_options(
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
        environment_id: "capo_continuum.types.environment_id.EnvironmentId",
        finding_id: "capo_continuum.types.finding_id.FindingId",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.get_code_finding_output.GetCodeFindingOutput":
        """Retrieves the current state and details of a finding.

        Args:
            environment_id: The environment that owns the finding.
            finding_id: The unique identifier of the finding to retrieve.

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

        interceptors_, options_ = self.operation_options(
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
        environment_id: "capo_continuum.types.environment_id.EnvironmentId",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "capo_continuum.types.list_code_findings_output.ListCodeFindingsOutput":
        """Lists the findings in an environment in descending findingId order.

        Args:
            environment_id: The environment whose findings to list.
            max_results: The maximum number of results to return in a single call.
            next_token: A pagination token returned by a previous call. Set to null for the first request; use the returned token for subsequent calls.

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

        interceptors_, options_ = self.operation_options(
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
        environment_id: "capo_continuum.types.environment_id.EnvironmentId",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_continuum.types.finding_summary.FindingSummary]":
        _token = next_token
        while True:
            _response = await self.list_code_findings(
                environment_id=environment_id,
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

    async def get_code_issue(
        self,
        environment_id: "capo_continuum.types.environment_id.EnvironmentId",
        issue_id: "capo_continuum.types.issue_id.IssueId",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.get_code_issue_output.GetCodeIssueOutput":
        """Retrieves the current state and details of an issue.

        Args:
            environment_id: The environment that owns the issue.
            issue_id: The unique identifier of the issue to retrieve.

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

        interceptors_, options_ = self.operation_options(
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
        environment_id: "capo_continuum.types.environment_id.EnvironmentId",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "capo_continuum.types.list_code_issues_output.ListCodeIssuesOutput":
        """Lists the issues in an environment in descending issueId order.

        Args:
            environment_id: The environment whose issues to list.
            max_results: The maximum number of results to return in a single call.
            next_token: A pagination token returned by a previous call. Set to null for the first request; use the returned token for subsequent calls.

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

        interceptors_, options_ = self.operation_options(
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
        environment_id: "capo_continuum.types.environment_id.EnvironmentId",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_continuum.types.issue_summary.IssueSummary]":
        _token = next_token
        while True:
            _response = await self.list_code_issues(
                environment_id=environment_id,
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

    async def get_code_issue_artifact(
        self,
        environment_id: "capo_continuum.types.environment_id.EnvironmentId",
        issue_id: "capo_continuum.types.issue_id.IssueId",
        artifact_id: "capo_continuum.types.issue_artifact_id.IssueArtifactId",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> (
        "capo_continuum.types.get_code_issue_artifact_output.GetCodeIssueArtifactOutput"
    ):
        """Retrieves one immutable artifact attached to an issue, including its content.

        Args:
            environment_id: The environment that owns the issue.
            issue_id: The issue the artifact is attached to.
            artifact_id: The unique identifier of the artifact to retrieve.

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

        interceptors_, options_ = self.operation_options(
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
        environment_id: "capo_continuum.types.environment_id.EnvironmentId",
        issue_id: "capo_continuum.types.issue_id.IssueId",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        artifact_type: Optional[
            "capo_continuum.types.issue_artifact_type.IssueArtifactType"
        ] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "capo_continuum.types.list_code_issue_artifacts_output.ListCodeIssueArtifactsOutput":
        """Lists the artifacts attached to an issue in descending artifactId order. Content is returned by GetCodeIssueArtifact.

        Args:
            environment_id: The environment that owns the issue.
            issue_id: The issue whose artifacts to list.
            artifact_type: Optional filter for a semantic artifact category. Omit to list all artifacts attached to the issue.
            max_results: The maximum number of results to return in a single call.
            next_token: A pagination token returned by a previous call. Set to null for the first request; use the returned token for subsequent calls.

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

        interceptors_, options_ = self.operation_options(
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
        environment_id: "capo_continuum.types.environment_id.EnvironmentId",
        issue_id: "capo_continuum.types.issue_id.IssueId",
        *,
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
                environment_id=environment_id,
                issue_id=issue_id,
                config_overrides=config_overrides,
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
        environment_id: "capo_continuum.types.environment_id.EnvironmentId",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        client_token: Optional[
            "capo_continuum.types.scan_client_token.ScanClientToken"
        ] = None,
    ) -> "capo_continuum.types.create_code_scan_output.CreateCodeScanOutput":
        """Creates an explicit scan request for one environment. CP creates durable work before any queue delivery occurs. Retrying a request that succeeded, with the same clientToken on the same environment, returns the original scan instead of starting another one. Token handling is not yet atomic: requests with the same token that run at the same time, or a retry after a request that failed partway through, can leave an additional scan, which may end in the FAILED state with a message that it was superseded. Deleting the environment makes its tokens unusable; a later request with one of them returns ResourceNotFoundException. Each environment can have a limited number of scans in progress at the same time. Once that limit is enforced, a request that would exceed it returns ServiceQuotaExceededException; wait for a scan to finish (ListCodeScans shows each scan's status), then retry.

        Args:
            environment_id: Environment to scan.
            client_token: An optional token identifying one scan request for this environment. SDKs generate a token when omitted. If a request reaches the service without a token, the service generates one for that request, so each request without a token starts a new scan. To retry a request after a lost response, supply the same token on the same environment; once a request with that token has succeeded, a retry returns the original scan. Concurrent requests with the same token, or a retry after a request that failed partway through, can leave an additional scan, which may end FAILED as superseded. A token is bound to its scan for as long as the service retains the scan's build record, with no shorter expiry. Deleting the environment makes the binding inaccessible: a later request with the token returns ResourceNotFoundException.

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

        interceptors_, options_ = self.operation_options(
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
        environment_id: "capo_continuum.types.environment_id.EnvironmentId",
        scan_run_id: "capo_continuum.types.scan_run_id.ScanRunId",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.get_code_scan_output.GetCodeScanOutput":
        """Retrieves one customer-visible environment scan.

        Args:
            environment_id: Environment that owns the scan.
            scan_run_id: Scan to retrieve.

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

        interceptors_, options_ = self.operation_options(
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
        environment_id: "capo_continuum.types.environment_id.EnvironmentId",
        scan_run_id: "capo_continuum.types.scan_run_id.ScanRunId",
        *,
        max_wait_time: float,
        min_delay: float = 60,
        max_delay: float = 28800,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.get_code_scan_output.GetCodeScanOutput":
        """Waits until the scan reaches SUCCEEDED, at which point the scan has finished and its findings are available from ListCodeFindings (filter on scanRunId). Triage of those findings and creation of issues continue asynchronously after the scan succeeds. Fails if the scan reaches FAILED. Scans run a build followed by analysis and can take from minutes to several hours. SDKs that use exponential backoff wait at least 60 seconds between polls and back off to at most 8 hours between polls, until the caller's maximum wait time elapses. SDKs and the AWS CLI that use a fixed delay poll every 60 seconds for up to 480 attempts (8 hours).

        Args:
            environment_id: Environment that owns the scan.
            scan_run_id: Scan to retrieve.
            max_wait_time: Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay: Minimum seconds between operation attempts (spec default 2).
            max_delay: Maximum seconds between operation attempts (spec default 120).
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_continuum.types.get_code_scan_output.GetCodeScanOutput | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_code_scan(  # noqa: F841
                    environment_id=environment_id,
                    scan_run_id=scan_run_id,
                    config_overrides=config_overrides,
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
        environment_id: "capo_continuum.types.environment_id.EnvironmentId",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "capo_continuum.types.list_code_scans_output.ListCodeScansOutput":
        """Lists customer-visible scans for one environment in descending scanRunId order.

        Args:
            environment_id: Environment whose scans to list.
            max_results: Maximum number of scans to return.
            next_token: Pagination token returned by a prior request.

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

        interceptors_, options_ = self.operation_options(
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
        environment_id: "capo_continuum.types.environment_id.EnvironmentId",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        max_results: Optional["capo_continuum.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_continuum.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_continuum.types.code_scan_summary.CodeScanSummary]":
        _token = next_token
        while True:
            _response = await self.list_code_scans(
                environment_id=environment_id,
                config_overrides=config_overrides,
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
        name: "capo_continuum.types.integration_name.IntegrationName",
        provider_configuration: "capo_continuum.types.provider_configuration.ProviderConfiguration",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
        client_token: Optional[
            "capo_continuum.types.integration_client_token.IntegrationClientToken"
        ] = None,
        kms_key_id: Optional["capo_continuum.types.kms_key_id.KmsKeyId"] = None,
        tags: Optional["capo_continuum.types.tag_map.TagMap"] = None,
    ) -> "capo_continuum.types.create_integration_output.CreateIntegrationOutput":
        """Creates a Continuum Integration. The ContinuumControlPlane adapter Lambda forwards the API Gateway event (customer identity + FAS) to HoFES, which executes this operation.

        Args:
            client_token: Optional idempotency token identifying one create attempt within the caller's account, Region, and operation. The service treats requests with the same token and identical input as replays of the first attempt.
            name: Caller-provided name for the new integration. Unique per account.
            provider_configuration: Provider-specific configuration. Exactly one union member is set.
            kms_key_id: Optional customer managed KMS key ID. If present, Continuum provisions a Miyu CMK domain on this key and binds the integration's secrets to it.
            tags: Tags to add to the integration when it's created.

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

            return capo_continuum.types.create_integration_input.redact_sensitive(
                input_
            )

        interceptors_, options_ = self.operation_options(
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
        integration_id: "capo_continuum.types.integration_id.IntegrationId",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.get_integration_output.GetIntegrationOutput":
        """Reads a Continuum integration owned by the forwarded customer account.

        Args:
            integration_id: <p>The unique identifier of the integration to retrieve.</p>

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

        interceptors_, options_ = self.operation_options(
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
        integration_id: "capo_continuum.types.integration_id.IntegrationId",
        provider_configuration: "capo_continuum.types.update_provider_configuration.UpdateProviderConfiguration",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> "capo_continuum.types.update_integration_output.UpdateIntegrationOutput":
        """Updates a Continuum integration. Only S3 integrations can be updated today; GitHub integrations cannot be modified. The integration's name, provider type, and bucket remain fixed.

        Args:
            integration_id: <p>The unique identifier of the S3 integration to update.</p>
            provider_configuration: Provider-specific changes to apply. The union member must match the integration's provider type, and only S3 integrations can be updated.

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

            return capo_continuum.types.update_integration_input.redact_sensitive(
                input_
            )

        interceptors_, options_ = self.operation_options(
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
        integration_id: "capo_continuum.types.integration_id.IntegrationId",
        *,
        config_overrides: Optional[AsyncContinuumClientConfig] = None,
    ) -> None:
        """Deletes a Continuum integration owned by the forwarded customer account.

        Args:
            integration_id: <p>The unique identifier of the integration to delete.</p>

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

        interceptors_, options_ = self.operation_options(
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
        """Lists Continuum integrations owned by the forwarded customer account.

        Args:
            max_results: Maximum number of integrations to return per page.
            next_token: Pagination token returned by a previous call. Omit for the first request.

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

        interceptors_, options_ = self.operation_options(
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
