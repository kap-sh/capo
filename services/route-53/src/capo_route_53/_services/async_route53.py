"""Generated from Smithy shape ``com.amazonaws.route53#AWSDnsV20130401``."""

import random
import time
import uuid
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

import jmespath
from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_route_53._auth._signers
import capo_route_53._auth._sigv4
from capo_route_53._async import anysleep
from capo_route_53._auth._identity import Credentials
from capo_route_53._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_route_53._auth._zapros_handler import AuthMiddleware
from capo_route_53._pagination import resolve_path as _resolve_path
from capo_route_53._services._aws_config import aaws_config
from capo_route_53._services._pipeline import (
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
from capo_route_53._waiters import path_matches
from capo_route_53.errors import ServiceError, WaiterFailedError, WaiterTimeoutError

if TYPE_CHECKING:
    import capo_route_53.types.accelerated_recovery_enabled
    import capo_route_53.types.account_limit_type
    import capo_route_53.types.activate_key_signing_key_request
    import capo_route_53.types.activate_key_signing_key_response
    import capo_route_53.types.alarm_identifier
    import capo_route_53.types.associate_vpc_comment
    import capo_route_53.types.associate_vpc_with_hosted_zone_request
    import capo_route_53.types.associate_vpc_with_hosted_zone_response
    import capo_route_53.types.change_batch
    import capo_route_53.types.change_batch_summary
    import capo_route_53.types.change_cidr_collection_request
    import capo_route_53.types.change_cidr_collection_response
    import capo_route_53.types.change_guardrails
    import capo_route_53.types.change_history_sort_order
    import capo_route_53.types.change_history_time_bound
    import capo_route_53.types.change_id
    import capo_route_53.types.change_resource_record_sets_request
    import capo_route_53.types.change_resource_record_sets_response
    import capo_route_53.types.change_tags_for_resource_request
    import capo_route_53.types.change_tags_for_resource_response
    import capo_route_53.types.child_health_check_list
    import capo_route_53.types.cidr_block_summary
    import capo_route_53.types.cidr_collection_changes
    import capo_route_53.types.cidr_location_name_default_not_allowed
    import capo_route_53.types.cidr_nonce
    import capo_route_53.types.cloud_watch_logs_log_group_arn
    import capo_route_53.types.collection_name
    import capo_route_53.types.collection_summary
    import capo_route_53.types.collection_version
    import capo_route_53.types.create_cidr_collection_request
    import capo_route_53.types.create_cidr_collection_response
    import capo_route_53.types.create_health_check_request
    import capo_route_53.types.create_health_check_response
    import capo_route_53.types.create_health_check_source_request
    import capo_route_53.types.create_health_check_source_response
    import capo_route_53.types.create_hosted_zone_request
    import capo_route_53.types.create_hosted_zone_response
    import capo_route_53.types.create_key_signing_key_request
    import capo_route_53.types.create_key_signing_key_response
    import capo_route_53.types.create_query_logging_config_request
    import capo_route_53.types.create_query_logging_config_response
    import capo_route_53.types.create_resource_record_set_protections_request
    import capo_route_53.types.create_resource_record_set_protections_response
    import capo_route_53.types.create_reusable_delegation_set_request
    import capo_route_53.types.create_reusable_delegation_set_response
    import capo_route_53.types.create_traffic_policy_instance_request
    import capo_route_53.types.create_traffic_policy_instance_response
    import capo_route_53.types.create_traffic_policy_request
    import capo_route_53.types.create_traffic_policy_response
    import capo_route_53.types.create_traffic_policy_version_request
    import capo_route_53.types.create_traffic_policy_version_response
    import capo_route_53.types.create_vpc_association_authorization_request
    import capo_route_53.types.create_vpc_association_authorization_response
    import capo_route_53.types.deactivate_key_signing_key_request
    import capo_route_53.types.deactivate_key_signing_key_response
    import capo_route_53.types.delete_cidr_collection_request
    import capo_route_53.types.delete_cidr_collection_response
    import capo_route_53.types.delete_health_check_request
    import capo_route_53.types.delete_health_check_response
    import capo_route_53.types.delete_health_check_source_request
    import capo_route_53.types.delete_health_check_source_response
    import capo_route_53.types.delete_hosted_zone_request
    import capo_route_53.types.delete_hosted_zone_response
    import capo_route_53.types.delete_key_signing_key_request
    import capo_route_53.types.delete_key_signing_key_response
    import capo_route_53.types.delete_query_logging_config_request
    import capo_route_53.types.delete_query_logging_config_response
    import capo_route_53.types.delete_resource_record_set_protections_request
    import capo_route_53.types.delete_resource_record_set_protections_response
    import capo_route_53.types.delete_reusable_delegation_set_request
    import capo_route_53.types.delete_reusable_delegation_set_response
    import capo_route_53.types.delete_traffic_policy_instance_request
    import capo_route_53.types.delete_traffic_policy_instance_response
    import capo_route_53.types.delete_traffic_policy_request
    import capo_route_53.types.delete_traffic_policy_response
    import capo_route_53.types.delete_vpc_association_authorization_request
    import capo_route_53.types.delete_vpc_association_authorization_response
    import capo_route_53.types.disable_hosted_zone_dnssec_request
    import capo_route_53.types.disable_hosted_zone_dnssec_response
    import capo_route_53.types.disabled
    import capo_route_53.types.disassociate_vpc_comment
    import capo_route_53.types.disassociate_vpc_from_hosted_zone_request
    import capo_route_53.types.disassociate_vpc_from_hosted_zone_response
    import capo_route_53.types.dns_name
    import capo_route_53.types.dry_run
    import capo_route_53.types.enable_hosted_zone_dnssec_request
    import capo_route_53.types.enable_hosted_zone_dnssec_response
    import capo_route_53.types.enable_sni
    import capo_route_53.types.failure_threshold
    import capo_route_53.types.fully_qualified_domain_name
    import capo_route_53.types.geo_location_continent_code
    import capo_route_53.types.geo_location_country_code
    import capo_route_53.types.geo_location_subdivision_code
    import capo_route_53.types.get_account_limit_request
    import capo_route_53.types.get_account_limit_response
    import capo_route_53.types.get_change_request
    import capo_route_53.types.get_change_response
    import capo_route_53.types.get_checker_ip_ranges_request
    import capo_route_53.types.get_checker_ip_ranges_response
    import capo_route_53.types.get_dnssec_request
    import capo_route_53.types.get_dnssec_response
    import capo_route_53.types.get_geo_location_request
    import capo_route_53.types.get_geo_location_response
    import capo_route_53.types.get_health_check_count_request
    import capo_route_53.types.get_health_check_count_response
    import capo_route_53.types.get_health_check_last_failure_reason_request
    import capo_route_53.types.get_health_check_last_failure_reason_response
    import capo_route_53.types.get_health_check_request
    import capo_route_53.types.get_health_check_response
    import capo_route_53.types.get_health_check_source_request
    import capo_route_53.types.get_health_check_source_response
    import capo_route_53.types.get_health_check_status_request
    import capo_route_53.types.get_health_check_status_response
    import capo_route_53.types.get_hosted_zone_change_batch_request
    import capo_route_53.types.get_hosted_zone_change_batch_response
    import capo_route_53.types.get_hosted_zone_count_request
    import capo_route_53.types.get_hosted_zone_count_response
    import capo_route_53.types.get_hosted_zone_limit_request
    import capo_route_53.types.get_hosted_zone_limit_response
    import capo_route_53.types.get_hosted_zone_request
    import capo_route_53.types.get_hosted_zone_response
    import capo_route_53.types.get_query_logging_config_request
    import capo_route_53.types.get_query_logging_config_response
    import capo_route_53.types.get_reusable_delegation_set_limit_request
    import capo_route_53.types.get_reusable_delegation_set_limit_response
    import capo_route_53.types.get_reusable_delegation_set_request
    import capo_route_53.types.get_reusable_delegation_set_response
    import capo_route_53.types.get_traffic_policy_instance_count_request
    import capo_route_53.types.get_traffic_policy_instance_count_response
    import capo_route_53.types.get_traffic_policy_instance_request
    import capo_route_53.types.get_traffic_policy_instance_response
    import capo_route_53.types.get_traffic_policy_request
    import capo_route_53.types.get_traffic_policy_response
    import capo_route_53.types.health_check
    import capo_route_53.types.health_check_config
    import capo_route_53.types.health_check_id
    import capo_route_53.types.health_check_nonce
    import capo_route_53.types.health_check_region_list
    import capo_route_53.types.health_check_source
    import capo_route_53.types.health_check_source_config
    import capo_route_53.types.health_check_source_id
    import capo_route_53.types.health_check_version
    import capo_route_53.types.health_threshold
    import capo_route_53.types.hosted_zone
    import capo_route_53.types.hosted_zone_config
    import capo_route_53.types.hosted_zone_limit_type
    import capo_route_53.types.hosted_zone_summary
    import capo_route_53.types.hosted_zone_tier
    import capo_route_53.types.hosted_zone_type
    import capo_route_53.types.insufficient_data_health_status
    import capo_route_53.types.inverted
    import capo_route_53.types.ip_address
    import capo_route_53.types.list_cidr_blocks_request
    import capo_route_53.types.list_cidr_blocks_response
    import capo_route_53.types.list_cidr_collections_request
    import capo_route_53.types.list_cidr_collections_response
    import capo_route_53.types.list_cidr_locations_request
    import capo_route_53.types.list_cidr_locations_response
    import capo_route_53.types.list_geo_locations_request
    import capo_route_53.types.list_geo_locations_response
    import capo_route_53.types.list_health_check_sources_request
    import capo_route_53.types.list_health_check_sources_response
    import capo_route_53.types.list_health_checks_by_source_request
    import capo_route_53.types.list_health_checks_by_source_response
    import capo_route_53.types.list_health_checks_request
    import capo_route_53.types.list_health_checks_response
    import capo_route_53.types.list_hosted_zone_change_batches_request
    import capo_route_53.types.list_hosted_zone_change_batches_response
    import capo_route_53.types.list_hosted_zones_by_name_request
    import capo_route_53.types.list_hosted_zones_by_name_response
    import capo_route_53.types.list_hosted_zones_by_vpc_request
    import capo_route_53.types.list_hosted_zones_by_vpc_response
    import capo_route_53.types.list_hosted_zones_request
    import capo_route_53.types.list_hosted_zones_response
    import capo_route_53.types.list_query_logging_configs_request
    import capo_route_53.types.list_query_logging_configs_response
    import capo_route_53.types.list_resource_record_set_changes_request
    import capo_route_53.types.list_resource_record_set_changes_response
    import capo_route_53.types.list_resource_record_set_protections_request
    import capo_route_53.types.list_resource_record_set_protections_response
    import capo_route_53.types.list_resource_record_sets_request
    import capo_route_53.types.list_resource_record_sets_response
    import capo_route_53.types.list_reusable_delegation_sets_request
    import capo_route_53.types.list_reusable_delegation_sets_response
    import capo_route_53.types.list_tags_for_resource_request
    import capo_route_53.types.list_tags_for_resource_response
    import capo_route_53.types.list_tags_for_resources_request
    import capo_route_53.types.list_tags_for_resources_response
    import capo_route_53.types.list_traffic_policies_request
    import capo_route_53.types.list_traffic_policies_response
    import capo_route_53.types.list_traffic_policy_instances_by_hosted_zone_request
    import capo_route_53.types.list_traffic_policy_instances_by_hosted_zone_response
    import capo_route_53.types.list_traffic_policy_instances_by_policy_request
    import capo_route_53.types.list_traffic_policy_instances_by_policy_response
    import capo_route_53.types.list_traffic_policy_instances_request
    import capo_route_53.types.list_traffic_policy_instances_response
    import capo_route_53.types.list_traffic_policy_versions_request
    import capo_route_53.types.list_traffic_policy_versions_response
    import capo_route_53.types.list_vpc_association_authorizations_request
    import capo_route_53.types.list_vpc_association_authorizations_response
    import capo_route_53.types.location_summary
    import capo_route_53.types.nonce
    import capo_route_53.types.page_marker
    import capo_route_53.types.pagination_token
    import capo_route_53.types.port
    import capo_route_53.types.public_dns_fallback_enabled
    import capo_route_53.types.query_logging_config
    import capo_route_53.types.query_logging_config_id
    import capo_route_53.types.resettable_element_name_list
    import capo_route_53.types.resource_description
    import capo_route_53.types.resource_id
    import capo_route_53.types.resource_path
    import capo_route_53.types.resource_record_set_change
    import capo_route_53.types.resource_record_set_identifier
    import capo_route_53.types.resource_record_set_protection
    import capo_route_53.types.resource_record_set_protection_config_batch
    import capo_route_53.types.resource_record_set_protection_key_batch
    import capo_route_53.types.reusable_delegation_set_limit_type
    import capo_route_53.types.rr_type
    import capo_route_53.types.search_string
    import capo_route_53.types.signing_key_name
    import capo_route_53.types.signing_key_status
    import capo_route_53.types.signing_key_string
    import capo_route_53.types.subnet_mask
    import capo_route_53.types.tag_key_list
    import capo_route_53.types.tag_list
    import capo_route_53.types.tag_resource_id
    import capo_route_53.types.tag_resource_id_list
    import capo_route_53.types.tag_resource_type
    import capo_route_53.types.test_dns_answer_request
    import capo_route_53.types.test_dns_answer_response
    import capo_route_53.types.traffic_policy_comment
    import capo_route_53.types.traffic_policy_document
    import capo_route_53.types.traffic_policy_id
    import capo_route_53.types.traffic_policy_instance_id
    import capo_route_53.types.traffic_policy_name
    import capo_route_53.types.traffic_policy_version
    import capo_route_53.types.traffic_policy_version_marker
    import capo_route_53.types.ttl
    import capo_route_53.types.update_health_check_request
    import capo_route_53.types.update_health_check_response
    import capo_route_53.types.update_hosted_zone_comment_request
    import capo_route_53.types.update_hosted_zone_comment_response
    import capo_route_53.types.update_hosted_zone_features_request
    import capo_route_53.types.update_hosted_zone_features_response
    import capo_route_53.types.update_hosted_zone_tier_request
    import capo_route_53.types.update_hosted_zone_tier_response
    import capo_route_53.types.update_traffic_policy_comment_request
    import capo_route_53.types.update_traffic_policy_comment_response
    import capo_route_53.types.update_traffic_policy_instance_request
    import capo_route_53.types.update_traffic_policy_instance_response
    import capo_route_53.types.uuid
    import capo_route_53.types.vpc
    import capo_route_53.types.vpc_id
    import capo_route_53.types.vpc_region


class AsyncRoute53ClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    region: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncRoute53Client:
    """A client for the ``Route53`` service.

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
        self._config = AsyncRoute53ClientConfig(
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

    def _operation_options(
        self,
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncRoute53ClientConfig = config_overrides or {}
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

    async def activate_key_signing_key(
        self,
        *,
        hosted_zone_id: "capo_route_53.types.resource_id.ResourceId",
        name: "capo_route_53.types.signing_key_name.SigningKeyName",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> "capo_route_53.types.activate_key_signing_key_response.ActivateKeySigningKeyResponse":
        """<p>Activates a key-signing key (KSK) so that it can be used for signing by DNSSEC. This operation changes the KSK status to <code>ACTIVE</code>.</p>

        Args:
            hosted_zone_id (str): <p>A unique string used to identify a hosted zone.</p>
            name (str): <p>A string used to identify a key-signing key (KSK). <code>Name</code> can include numbers, letters, and underscores (_). <code>Name</code> must be unique for each key-signing key in the same hosted zone.</p>

        Raises:
            capo_route_53.errors.concurrent_modification.ConcurrentModification: <p>Another user submitted a request to create, update, or delete the object at the same time that you did. Retry the request. </p>
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.invalid_key_signing_key_status.InvalidKeySigningKeyStatus: <p>The key-signing key (KSK) status isn't valid or another KSK has the status <code>INTERNAL_FAILURE</code>.</p>
            capo_route_53.errors.invalid_kms_arn.InvalidKMSArn: <p>The KeyManagementServiceArn that you specified isn't valid to use with DNSSEC signing.</p>
            capo_route_53.errors.invalid_signing_status.InvalidSigningStatus: <p>Your hosted zone status isn't valid for this operation. In the hosted zone, change the status to enable <code>DNSSEC</code> or disable <code>DNSSEC</code>.</p>
            capo_route_53.errors.no_such_key_signing_key.NoSuchKeySigningKey: <p>The specified key-signing key (KSK) doesn't exist.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.activate_key_signing_key_request.ActivateKeySigningKeyRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.activate_key_signing_key_response.ActivateKeySigningKeyResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.activate_key_signing_key

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.activate_key_signing_key.async_activate_key_signing_key(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ActivateKeySigningKey")
        )
        input_: capo_route_53.types.activate_key_signing_key_request.ActivateKeySigningKeyRequest = {
            "hosted_zone_id": hosted_zone_id,
            "name": name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def associate_vpc_with_hosted_zone(
        self,
        *,
        hosted_zone_id: "capo_route_53.types.resource_id.ResourceId",
        vpc: "capo_route_53.types.vpc.VPC",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        comment: Optional[
            "capo_route_53.types.associate_vpc_comment.AssociateVPCComment"
        ] = None,
    ) -> "capo_route_53.types.associate_vpc_with_hosted_zone_response.AssociateVPCWithHostedZoneResponse":
        """<p>Associates an Amazon VPC with a private hosted zone. </p> <important> <p>To perform the association, the VPC and the private hosted zone must already exist. You can't convert a public hosted zone into a private hosted zone.</p> </important> <note> <p>If you want to associate a VPC that was created by using one Amazon Web Services account with a private hosted zone that was created by using a different account, the Amazon Web Services account that created the private hosted zone must first submit a <code>CreateVPCAssociationAuthorization</code> request. Then the account that created the VPC must submit an <code>AssociateVPCWithHostedZone</code> request.</p> </note> <note> <p>When granting access, the hosted zone and the Amazon VPC must belong to the same partition. A partition is a group of Amazon Web Services Regions. Each Amazon Web Services account is scoped to one partition.</p> <p>The following are the supported partitions:</p> <ul> <li> <p> <code>aws</code> - Amazon Web Services Regions</p> </li> <li> <p> <code>aws-cn</code> - China Regions</p> </li> <li> <p> <code>aws-us-gov</code> - Amazon Web Services GovCloud (US) Region</p> </li> </ul> <p>For more information, see <a href="https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html">Access Management</a> in the <i>Amazon Web Services General Reference</i>.</p> </note>

        Args:
            hosted_zone_id (str): <p>The ID of the private hosted zone that you want to associate an Amazon VPC with.</p> <p>Note that you can't associate a VPC with a hosted zone that doesn't have an existing VPC association.</p>
            vpc (capo_route_53.types.vpc.VPC): <p>A complex type that contains information about the VPC that you want to associate with a private hosted zone.</p>
            comment (str, optional): <p> <i>Optional:</i> A comment about the association request.</p>

        Raises:
            capo_route_53.errors.conflicting_domain_exists.ConflictingDomainExists: <p>The cause of this error depends on the operation that you're performing:</p> <ul> <li> <p> <b>Create a public hosted zone:</b> Two hosted zones that have the same name or that have a parent/child relationship (example.com and test.example.com) can't have any common name servers. You tried to create a hosted zone that has the same name as an existing hosted zone or that's the parent or child of an existing hosted zone, and you specified a delegation set that shares one or more name servers with the existing hosted zone. For more information, see <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_CreateReusableDelegationSet.html">CreateReusableDelegationSet</a>.</p> </li> <li> <p> <b>Create a private hosted zone:</b> A hosted zone with the specified name already exists and is already associated with the Amazon VPC that you specified.</p> </li> <li> <p> <b>Associate VPCs with a private hosted zone:</b> The VPC that you specified is already associated with another hosted zone that has the same name.</p> </li> </ul>
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.invalid_vpc_id.InvalidVPCId: <p>The VPC ID that you specified either isn't a valid ID or the current account is not authorized to access this VPC.</p>
            capo_route_53.errors.limits_exceeded.LimitsExceeded: <p>This operation can't be completed because the current account has reached the limit on the resource you are trying to create. To request a higher limit, <a href="http://aws.amazon.com/route53-request">create a case</a> with the Amazon Web Services Support Center.</p>
            capo_route_53.errors.no_such_hosted_zone.NoSuchHostedZone: <p>No hosted zone exists with the ID that you specified.</p>
            capo_route_53.errors.not_authorized_exception.NotAuthorizedException: <p>Associating the specified VPC with the specified hosted zone has not been authorized.</p>
            capo_route_53.errors.prior_request_not_complete.PriorRequestNotComplete: <p>If Amazon Route 53 can't process a request before the next request arrives, it will reject subsequent requests for the same hosted zone and return an <code>HTTP 400 error</code> (<code>Bad request</code>). If Route 53 returns this error repeatedly for the same request, we recommend that you wait, in intervals of increasing duration, before you try the request again.</p>
            capo_route_53.errors.public_zone_vpc_association.PublicZoneVPCAssociation: <p>You're trying to associate a VPC with a public hosted zone. Amazon Route 53 doesn't support associating a VPC with a public hosted zone.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To associate a VPC with a hosted zone
            The following example associates the VPC with ID vpc-1a2b3c4d with the hosted zone with ID Z3M3LMPEXAMPLE.

            >>> await client.associate_vpc_with_hosted_zone(hosted_zone_id='Z3M3LMPEXAMPLE', vpc={'VPCId': 'vpc-1a2b3c4d', 'VPCRegion': 'us-east-2'}, comment='')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.associate_vpc_with_hosted_zone_request.AssociateVPCWithHostedZoneRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.associate_vpc_with_hosted_zone_response.AssociateVPCWithHostedZoneResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.associate_vpc_with_hosted_zone

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.associate_vpc_with_hosted_zone.async_associate_vpc_with_hosted_zone(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateVPCWithHostedZone")
        )
        input_: capo_route_53.types.associate_vpc_with_hosted_zone_request.AssociateVPCWithHostedZoneRequest = {
            "hosted_zone_id": hosted_zone_id,
            "vpc": vpc,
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

    async def change_cidr_collection(
        self,
        *,
        id: "capo_route_53.types.uuid.UUID",
        changes: "capo_route_53.types.cidr_collection_changes.CidrCollectionChanges",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        collection_version: Optional[
            "capo_route_53.types.collection_version.CollectionVersion"
        ] = None,
    ) -> "capo_route_53.types.change_cidr_collection_response.ChangeCidrCollectionResponse":
        """<p>Creates, changes, or deletes CIDR blocks within a collection. Contains authoritative IP information mapping blocks to one or multiple locations.</p> <p>A change request can update multiple locations in a collection at a time, which is helpful if you want to move one or more CIDR blocks from one location to another in one transaction, without downtime. </p> <p> <b>Limits</b> </p> <p>The max number of CIDR blocks included in the request is 1000. As a result, big updates require multiple API calls.</p> <p> <b> PUT and DELETE_IF_EXISTS</b> </p> <p>Use <code>ChangeCidrCollection</code> to perform the following actions:</p> <ul> <li> <p> <code>PUT</code>: Create a CIDR block within the specified collection.</p> </li> <li> <p> <code> DELETE_IF_EXISTS</code>: Delete an existing CIDR block from the collection.</p> </li> </ul>

        Args:
            id (str): <p>The UUID of the CIDR collection to update.</p>
            collection_version (int, optional): <p>A sequential counter that Amazon Route 53 sets to 1 when you create a collection and increments it by 1 each time you update the collection.</p> <p>We recommend that you use <code>ListCidrCollection</code> to get the current value of <code>CollectionVersion</code> for the collection that you want to update, and then include that value with the change request. This prevents Route 53 from overwriting an intervening update: </p> <ul> <li> <p>If the value in the request matches the value of <code>CollectionVersion</code> in the collection, Route 53 updates the collection.</p> </li> <li> <p>If the value of <code>CollectionVersion</code> in the collection is greater than the value in the request, the collection was changed after you got the version number. Route 53 does not update the collection, and it returns a <code>CidrCollectionVersionMismatch</code> error. </p> </li> </ul>
            changes (list[capo_route_53.types.cidr_collection_change.CidrCollectionChange]): <p> Information about changes to a CIDR collection.</p>

        Raises:
            capo_route_53.errors.cidr_block_in_use_exception.CidrBlockInUseException: <p>This CIDR block is already in use.</p>
            capo_route_53.errors.cidr_collection_version_mismatch_exception.CidrCollectionVersionMismatchException: <p>The CIDR collection version you provided, doesn't match the one in the <code>ListCidrCollections</code> operation.</p>
            capo_route_53.errors.concurrent_modification.ConcurrentModification: <p>Another user submitted a request to create, update, or delete the object at the same time that you did. Retry the request. </p>
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.limits_exceeded.LimitsExceeded: <p>This operation can't be completed because the current account has reached the limit on the resource you are trying to create. To request a higher limit, <a href="http://aws.amazon.com/route53-request">create a case</a> with the Amazon Web Services Support Center.</p>
            capo_route_53.errors.no_such_cidr_collection_exception.NoSuchCidrCollectionException: <p>The CIDR collection you specified, doesn't exist.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.change_cidr_collection_request.ChangeCidrCollectionRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.change_cidr_collection_response.ChangeCidrCollectionResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.change_cidr_collection

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.change_cidr_collection.async_change_cidr_collection(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ChangeCidrCollection")
        )
        input_: capo_route_53.types.change_cidr_collection_request.ChangeCidrCollectionRequest = {
            "id": id,
            "changes": changes,
        }
        if collection_version is not None:
            input_["collection_version"] = collection_version

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def change_resource_record_sets(
        self,
        *,
        hosted_zone_id: "capo_route_53.types.resource_id.ResourceId",
        change_batch: "capo_route_53.types.change_batch.ChangeBatch",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> "capo_route_53.types.change_resource_record_sets_response.ChangeResourceRecordSetsResponse":
        """<p>Creates, changes, or deletes a resource record set, which contains authoritative DNS information for a specified domain name or subdomain name. For example, you can use <code>ChangeResourceRecordSets</code> to create a resource record set that routes traffic for test.example.com to a web server that has an IP address of 192.0.2.44.</p> <p> <b>Deleting Resource Record Sets</b> </p> <p>To delete a resource record set, you must specify all the same values that you specified when you created it.</p> <p> <b>Change Batches and Transactional Changes</b> </p> <p>The request body must include a document with a <code>ChangeResourceRecordSetsRequest</code> element. The request body contains a list of change items, known as a change batch. Change batches are considered transactional changes. Route 53 validates the changes in the request and then either makes all or none of the changes in the change batch request. This ensures that DNS routing isn't adversely affected by partial changes to the resource record sets in a hosted zone. </p> <p>For example, suppose a change batch request contains two changes: it deletes the <code>CNAME</code> resource record set for www.example.com and creates an alias resource record set for www.example.com. If validation for both records succeeds, Route 53 deletes the first resource record set and creates the second resource record set in a single operation. If validation for either the <code>DELETE</code> or the <code>CREATE</code> action fails, then the request is canceled, and the original <code>CNAME</code> record continues to exist.</p> <note> <p>If you try to delete the same resource record set more than once in a single change batch, Route 53 returns an <code>InvalidChangeBatch</code> error.</p> </note> <p> <b>Protected Resource Record Sets</b> </p> <p>If a resource record set protection exists for a name and type, Route 53 rejects any change in the change batch that creates, updates, or deletes a resource record set with that name and type. Because change batches are transactional, Route 53 rejects the entire request and returns an <code>InvalidChangeBatch</code> error. Route 53 identifies each protected resource record set in the error message and includes the protection's comment, if any. To make the change, first delete the protection by using <code>DeleteResourceRecordSetProtections</code>. To see which resource record sets are protected, use <code>ListResourceRecordSetProtections</code>.</p> <p> <b>Traffic Flow</b> </p> <p>To create resource record sets for complex routing configurations, use either the traffic flow visual editor in the Route 53 console or the API actions for traffic policies and traffic policy instances. Save the configuration as a traffic policy, then associate the traffic policy with one or more domain names (such as example.com) or subdomain names (such as www.example.com), in the same hosted zone or in multiple hosted zones. You can roll back the updates if the new configuration isn't performing as expected. For more information, see <a href="https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/traffic-flow.html">Using Traffic Flow to Route DNS Traffic</a> in the <i>Amazon Route 53 Developer Guide</i>.</p> <p> <b>Create, Delete, and Upsert</b> </p> <p>Use <code>ChangeResourceRecordsSetsRequest</code> to perform the following actions:</p> <ul> <li> <p> <code>CREATE</code>: Creates a resource record set that has the specified values.</p> </li> <li> <p> <code>DELETE</code>: Deletes an existing resource record set that has the specified values.</p> </li> <li> <p> <code>UPSERT</code>: If a resource set doesn't exist, Route 53 creates it. If a resource set exists Route 53 updates it with the values in the request. </p> </li> </ul> <p> <b>Syntaxes for Creating, Updating, and Deleting Resource Record Sets</b> </p> <p>The syntax for a request depends on the type of resource record set that you want to create, delete, or update, such as weighted, alias, or failover. The XML elements in your request must appear in the order listed in the syntax. </p> <p>For an example for each type of resource record set, see "Examples."</p> <p>Don't refer to the syntax in the "Parameter Syntax" section, which includes all of the elements for every kind of resource record set that you can create, delete, or update by using <code>ChangeResourceRecordSets</code>. </p> <p> <b>Change Propagation to Route 53 DNS Servers</b> </p> <p>When you submit a <code>ChangeResourceRecordSets</code> request, Route 53 propagates your changes to all of the Route 53 authoritative DNS servers managing the hosted zone. While your changes are propagating, <code>GetChange</code> returns a status of <code>PENDING</code>. When propagation is complete, <code>GetChange</code> returns a status of <code>INSYNC</code>. Changes generally propagate to all Route 53 name servers managing the hosted zone within 60 seconds. For more information, see <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_GetChange.html">GetChange</a>.</p> <p> <b>Limits on ChangeResourceRecordSets Requests</b> </p> <p>For information about the limits on a <code>ChangeResourceRecordSets</code> request, see <a href="https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/DNSLimitations.html">Limits</a> in the <i>Amazon Route 53 Developer Guide</i>.</p>

        Args:
            hosted_zone_id (str): <p>The ID of the hosted zone that contains the resource record sets that you want to change.</p>
            change_batch (capo_route_53.types.change_batch.ChangeBatch): <p>A complex type that contains an optional comment and the <code>Changes</code> element.</p>

        Raises:
            capo_route_53.errors.invalid_change_batch.InvalidChangeBatch: <p>This exception contains a list of messages that might contain one or more error messages. Each error message indicates one error in the change batch.</p> <p>Route 53 also returns this error when the change batch creates, updates, or deletes a resource record set whose name and type have a resource record set protection. To make the change, first delete the protection by using <code>DeleteResourceRecordSetProtections</code>.</p>
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.no_such_health_check.NoSuchHealthCheck: <p>No health check exists with the specified ID.</p>
            capo_route_53.errors.no_such_hosted_zone.NoSuchHostedZone: <p>No hosted zone exists with the ID that you specified.</p>
            capo_route_53.errors.prior_request_not_complete.PriorRequestNotComplete: <p>If Amazon Route 53 can't process a request before the next request arrives, it will reject subsequent requests for the same hosted zone and return an <code>HTTP 400 error</code> (<code>Bad request</code>). If Route 53 returns this error repeatedly for the same request, we recommend that you wait, in intervals of increasing duration, before you try the request again.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To create an alias resource record set
            The following example creates an alias resource record set that routes traffic to a CloudFront distribution.

            >>> await client.change_resource_record_sets(hosted_zone_id='Z3M3LMPEXAMPLE', change_batch={'Comment': 'CloudFront distribution for example.com', 'Changes': [{'Action': 'CREATE', 'ResourceRecordSet': {'Name': 'example.com', 'Type': 'A', 'AliasTarget': {'HostedZoneId': 'Z2FDTNDATAQYW2', 'DNSName': 'd123rk29d0stfj.cloudfront.net', 'EvaluateTargetHealth': False}}}]})
            To create failover alias resource record sets
            The following example creates primary and secondary failover alias resource record sets that route traffic to ELB load balancers. Traffic is generally routed to the primary resource, in the Ohio region. If that resource is unavailable, traffic is routed to the secondary resource, in the Oregon region.

            >>> await client.change_resource_record_sets(hosted_zone_id='Z3M3LMPEXAMPLE', change_batch={'Comment': 'Failover alias configuration for example.com', 'Changes': [{'Action': 'CREATE', 'ResourceRecordSet': {'Name': 'example.com', 'Type': 'A', 'SetIdentifier': 'Ohio region', 'Failover': 'PRIMARY', 'AliasTarget': {'HostedZoneId': 'Z3AADJGX6KTTL2', 'DNSName': 'example-com-123456789.us-east-2.elb.amazonaws.com ', 'EvaluateTargetHealth': True}}}, {'Action': 'CREATE', 'ResourceRecordSet': {'Name': 'example.com', 'Type': 'A', 'SetIdentifier': 'Oregon region', 'Failover': 'SECONDARY', 'AliasTarget': {'HostedZoneId': 'Z1H1FL5HABSF5', 'DNSName': 'example-com-987654321.us-west-2.elb.amazonaws.com ', 'EvaluateTargetHealth': True}}}]})
            To create failover resource record sets
            The following example creates primary and secondary failover resource record sets that route traffic to EC2 instances. Traffic is generally routed to the primary resource, in the Ohio region. If that resource is unavailable, traffic is routed to the secondary resource, in the Oregon region.

            >>> await client.change_resource_record_sets(hosted_zone_id='Z3M3LMPEXAMPLE', change_batch={'Comment': 'Failover configuration for example.com', 'Changes': [{'Action': 'CREATE', 'ResourceRecordSet': {'Name': 'example.com', 'Type': 'A', 'SetIdentifier': 'Ohio region', 'Failover': 'PRIMARY', 'TTL': 60, 'ResourceRecords': [{'Value': '192.0.2.44'}], 'HealthCheckId': 'abcdef11-2222-3333-4444-555555fedcba'}}, {'Action': 'CREATE', 'ResourceRecordSet': {'Name': 'example.com', 'Type': 'A', 'SetIdentifier': 'Oregon region', 'Failover': 'SECONDARY', 'TTL': 60, 'ResourceRecords': [{'Value': '192.0.2.45'}], 'HealthCheckId': 'abcdef66-7777-8888-9999-000000fedcba'}}]})
            To create geolocation alias resource record sets
            The following example creates four geolocation alias resource record sets that route traffic to ELB load balancers. Traffic is routed to one of four IP addresses, for North America (NA), for South America (SA), for Europe (EU), and for all other locations (*).

            >>> await client.change_resource_record_sets(hosted_zone_id='Z3M3LMPEXAMPLE', change_batch={'Comment': 'Geolocation alias configuration for example.com', 'Changes': [{'Action': 'CREATE', 'ResourceRecordSet': {'Name': 'example.com', 'Type': 'A', 'SetIdentifier': 'North America', 'GeoLocation': {'ContinentCode': 'NA'}, 'AliasTarget': {'HostedZoneId': 'Z3AADJGX6KTTL2', 'DNSName': 'example-com-123456789.us-east-2.elb.amazonaws.com ', 'EvaluateTargetHealth': True}}}, {'Action': 'CREATE', 'ResourceRecordSet': {'Name': 'example.com', 'Type': 'A', 'SetIdentifier': 'South America', 'GeoLocation': {'ContinentCode': 'SA'}, 'AliasTarget': {'HostedZoneId': 'Z2P70J7HTTTPLU', 'DNSName': 'example-com-234567890.sa-east-1.elb.amazonaws.com ', 'EvaluateTargetHealth': True}}}, {'Action': 'CREATE', 'ResourceRecordSet': {'Name': 'example.com', 'Type': 'A', 'SetIdentifier': 'Europe', 'GeoLocation': {'ContinentCode': 'EU'}, 'AliasTarget': {'HostedZoneId': 'Z215JYRZR1TBD5', 'DNSName': 'example-com-234567890.eu-central-1.elb.amazonaws.com ', 'EvaluateTargetHealth': True}}}, {'Action': 'CREATE', 'ResourceRecordSet': {'Name': 'example.com', 'Type': 'A', 'SetIdentifier': 'Other locations', 'GeoLocation': {'CountryCode': '*'}, 'AliasTarget': {'HostedZoneId': 'Z1LMS91P8CMLE5', 'DNSName': 'example-com-234567890.ap-southeast-1.elb.amazonaws.com ', 'EvaluateTargetHealth': True}}}]})
            To create geolocation resource record sets
            The following example creates four geolocation resource record sets that use IPv4 addresses to route traffic to resources such as web servers running on EC2 instances. Traffic is routed to one of four IP addresses, for North America (NA), for South America (SA), for Europe (EU), and for all other locations (*).

            >>> await client.change_resource_record_sets(hosted_zone_id='Z3M3LMPEXAMPLE', change_batch={'Comment': 'Geolocation configuration for example.com', 'Changes': [{'Action': 'CREATE', 'ResourceRecordSet': {'Name': 'example.com', 'Type': 'A', 'SetIdentifier': 'North America', 'GeoLocation': {'ContinentCode': 'NA'}, 'TTL': 60, 'ResourceRecords': [{'Value': '192.0.2.44'}]}}, {'Action': 'CREATE', 'ResourceRecordSet': {'Name': 'example.com', 'Type': 'A', 'SetIdentifier': 'South America', 'GeoLocation': {'ContinentCode': 'SA'}, 'TTL': 60, 'ResourceRecords': [{'Value': '192.0.2.45'}]}}, {'Action': 'CREATE', 'ResourceRecordSet': {'Name': 'example.com', 'Type': 'A', 'SetIdentifier': 'Europe', 'GeoLocation': {'ContinentCode': 'EU'}, 'TTL': 60, 'ResourceRecords': [{'Value': '192.0.2.46'}]}}, {'Action': 'CREATE', 'ResourceRecordSet': {'Name': 'example.com', 'Type': 'A', 'SetIdentifier': 'Other locations', 'GeoLocation': {'CountryCode': '*'}, 'TTL': 60, 'ResourceRecords': [{'Value': '192.0.2.47'}]}}]})
            To create latency alias resource record sets
            The following example creates two latency alias resource record sets that route traffic for example.com to ELB load balancers. Requests are routed either to the Ohio region or the Oregon region, depending on the latency between the user and those regions.

            >>> await client.change_resource_record_sets(hosted_zone_id='Z3M3LMPEXAMPLE', change_batch={'Comment': 'ELB load balancers for example.com', 'Changes': [{'Action': 'CREATE', 'ResourceRecordSet': {'Name': 'example.com', 'Type': 'A', 'SetIdentifier': 'Ohio region', 'Region': 'us-east-2', 'AliasTarget': {'HostedZoneId': 'Z3AADJGX6KTTL2', 'DNSName': 'example-com-123456789.us-east-2.elb.amazonaws.com ', 'EvaluateTargetHealth': True}}}, {'Action': 'CREATE', 'ResourceRecordSet': {'Name': 'example.com', 'Type': 'A', 'SetIdentifier': 'Oregon region', 'Region': 'us-west-2', 'AliasTarget': {'HostedZoneId': 'Z1H1FL5HABSF5', 'DNSName': 'example-com-987654321.us-west-2.elb.amazonaws.com ', 'EvaluateTargetHealth': True}}}]})
            To create latency resource record sets
            The following example creates two latency resource record sets that route traffic to EC2 instances. Traffic for example.com is routed either to the Ohio region or the Oregon region, depending on the latency between the user and those regions.

            >>> await client.change_resource_record_sets(hosted_zone_id='Z3M3LMPEXAMPLE', change_batch={'Comment': 'EC2 instances for example.com', 'Changes': [{'Action': 'CREATE', 'ResourceRecordSet': {'Name': 'example.com', 'Type': 'A', 'SetIdentifier': 'Ohio region', 'Region': 'us-east-2', 'TTL': 60, 'ResourceRecords': [{'Value': '192.0.2.44'}], 'HealthCheckId': 'abcdef11-2222-3333-4444-555555fedcba'}}, {'Action': 'CREATE', 'ResourceRecordSet': {'Name': 'example.com', 'Type': 'A', 'SetIdentifier': 'Oregon region', 'Region': 'us-west-2', 'TTL': 60, 'ResourceRecords': [{'Value': '192.0.2.45'}], 'HealthCheckId': 'abcdef66-7777-8888-9999-000000fedcba'}}]})
            To create a basic resource record set
            The following example creates a resource record set that routes Internet traffic to a resource with an IP address of 192.0.2.44.

            >>> await client.change_resource_record_sets(hosted_zone_id='Z3M3LMPEXAMPLE', change_batch={'Comment': 'Web server for example.com', 'Changes': [{'Action': 'CREATE', 'ResourceRecordSet': {'Name': 'example.com', 'Type': 'A', 'TTL': 60, 'ResourceRecords': [{'Value': '192.0.2.44'}]}}]})
            To create weighted alias resource record sets
            The following example creates two weighted alias resource record sets that route traffic to ELB load balancers. The resource with a Weight of 100 will get 1/3rd of traffic (100/100+200), and the other resource will get the rest of the traffic for example.com.

            >>> await client.change_resource_record_sets(hosted_zone_id='Z3M3LMPEXAMPLE', change_batch={'Comment': 'ELB load balancers for example.com', 'Changes': [{'Action': 'CREATE', 'ResourceRecordSet': {'Name': 'example.com', 'Type': 'A', 'SetIdentifier': 'Ohio region', 'Weight': 100, 'AliasTarget': {'HostedZoneId': 'Z3AADJGX6KTTL2', 'DNSName': 'example-com-123456789.us-east-2.elb.amazonaws.com ', 'EvaluateTargetHealth': True}}}, {'Action': 'CREATE', 'ResourceRecordSet': {'Name': 'example.com', 'Type': 'A', 'SetIdentifier': 'Oregon region', 'Weight': 200, 'AliasTarget': {'HostedZoneId': 'Z1H1FL5HABSF5', 'DNSName': 'example-com-987654321.us-west-2.elb.amazonaws.com ', 'EvaluateTargetHealth': True}}}]})
            To create weighted resource record sets
            The following example creates two weighted resource record sets. The resource with a Weight of 100 will get 1/3rd of traffic (100/100+200), and the other resource will get the rest of the traffic for example.com.

            >>> await client.change_resource_record_sets(hosted_zone_id='Z3M3LMPEXAMPLE', change_batch={'Comment': 'Web servers for example.com', 'Changes': [{'Action': 'CREATE', 'ResourceRecordSet': {'Name': 'example.com', 'Type': 'A', 'SetIdentifier': 'Seattle data center', 'Weight': 100, 'TTL': 60, 'ResourceRecords': [{'Value': '192.0.2.44'}], 'HealthCheckId': 'abcdef11-2222-3333-4444-555555fedcba'}}, {'Action': 'CREATE', 'ResourceRecordSet': {'Name': 'example.com', 'Type': 'A', 'SetIdentifier': 'Portland data center', 'Weight': 200, 'TTL': 60, 'ResourceRecords': [{'Value': '192.0.2.45'}], 'HealthCheckId': 'abcdef66-7777-8888-9999-000000fedcba'}}]})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.change_resource_record_sets_request.ChangeResourceRecordSetsRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.change_resource_record_sets_response.ChangeResourceRecordSetsResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.change_resource_record_sets

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.change_resource_record_sets.async_change_resource_record_sets(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ChangeResourceRecordSets")
        )
        input_: capo_route_53.types.change_resource_record_sets_request.ChangeResourceRecordSetsRequest = {
            "hosted_zone_id": hosted_zone_id,
            "change_batch": change_batch,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def change_tags_for_resource(
        self,
        *,
        resource_type: "capo_route_53.types.tag_resource_type.TagResourceType",
        resource_id: "capo_route_53.types.tag_resource_id.TagResourceId",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        add_tags: Optional["capo_route_53.types.tag_list.TagList"] = None,
        remove_tag_keys: Optional["capo_route_53.types.tag_key_list.TagKeyList"] = None,
    ) -> "capo_route_53.types.change_tags_for_resource_response.ChangeTagsForResourceResponse":
        """<p>Adds, edits, or deletes tags for a health check, a health check source, or a hosted zone.</p> <p>For information about using tags for cost allocation, see <a href="https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/cost-alloc-tags.html">Using Cost Allocation Tags</a> in the <i>Billing and Cost Management User Guide</i>.</p>

        Args:
            resource_type (capo_route_53.types.tag_resource_type.TagResourceType): <p>The type of the resource.</p> <ul> <li> <p>The resource type for health checks is <code>healthcheck</code>.</p> </li> <li> <p>The resource type for health check sources is <code>healthchecksource</code>.</p> </li> <li> <p>The resource type for hosted zones is <code>hostedzone</code>.</p> </li> </ul>
            resource_id (str): <p>The ID of the resource for which you want to add, change, or delete tags.</p>
            add_tags (list[capo_route_53.types.tag.Tag], optional): <p>A complex type that contains a list of the tags that you want to add to the specified health check, health check source, or hosted zone and/or the tags that you want to edit <code>Value</code> for.</p> <p>You can add a maximum of 10 tags to a health check, a health check source, or a hosted zone.</p>
            remove_tag_keys (list[str], optional): <p>A complex type that contains a list of the tags that you want to delete from the specified health check or hosted zone. You can specify up to 10 keys.</p>

        Raises:
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.no_such_health_check.NoSuchHealthCheck: <p>No health check exists with the specified ID.</p>
            capo_route_53.errors.no_such_health_check_source.NoSuchHealthCheckSource: <p>No health check source exists with the specified ID. Verify that the ID is correct and that the health check source hasn't been deleted.</p>
            capo_route_53.errors.no_such_hosted_zone.NoSuchHostedZone: <p>No hosted zone exists with the ID that you specified.</p>
            capo_route_53.errors.prior_request_not_complete.PriorRequestNotComplete: <p>If Amazon Route 53 can't process a request before the next request arrives, it will reject subsequent requests for the same hosted zone and return an <code>HTTP 400 error</code> (<code>Bad request</code>). If Route 53 returns this error repeatedly for the same request, we recommend that you wait, in intervals of increasing duration, before you try the request again.</p>
            capo_route_53.errors.throttling_exception.ThrottlingException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To add or remove tags from a hosted zone or health check
            The following example adds two tags and removes one tag from the hosted zone with ID Z3M3LMPEXAMPLE.

            >>> await client.change_tags_for_resource(resource_type='hostedzone', resource_id='Z3M3LMPEXAMPLE', add_tags=[{'Key': 'apex', 'Value': '3874'}, {'Key': 'acme', 'Value': '4938'}], remove_tag_keys=['Nadir'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.change_tags_for_resource_request.ChangeTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.change_tags_for_resource_response.ChangeTagsForResourceResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.change_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.change_tags_for_resource.async_change_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ChangeTagsForResource")
        )
        input_: capo_route_53.types.change_tags_for_resource_request.ChangeTagsForResourceRequest = {
            "resource_type": resource_type,
            "resource_id": resource_id,
        }
        if add_tags is not None:
            input_["add_tags"] = add_tags
        if remove_tag_keys is not None:
            input_["remove_tag_keys"] = remove_tag_keys

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_cidr_collection(
        self,
        *,
        name: "capo_route_53.types.collection_name.CollectionName",
        caller_reference: "capo_route_53.types.cidr_nonce.CidrNonce",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> "capo_route_53.types.create_cidr_collection_response.CreateCidrCollectionResponse":
        """<p>Creates a CIDR collection in the current Amazon Web Services account.</p>

        Args:
            name (str): <p>A unique identifier for the account that can be used to reference the collection from other API calls.</p>
            caller_reference (str): <p>A client-specific token that allows requests to be securely retried so that the intended outcome will only occur once, retries receive a similar response, and there are no additional edge cases to handle.</p>

        Raises:
            capo_route_53.errors.cidr_collection_already_exists_exception.CidrCollectionAlreadyExistsException: <p>A CIDR collection with this name and a different caller reference already exists in this account.</p>
            capo_route_53.errors.concurrent_modification.ConcurrentModification: <p>Another user submitted a request to create, update, or delete the object at the same time that you did. Retry the request. </p>
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.limits_exceeded.LimitsExceeded: <p>This operation can't be completed because the current account has reached the limit on the resource you are trying to create. To request a higher limit, <a href="http://aws.amazon.com/route53-request">create a case</a> with the Amazon Web Services Support Center.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.create_cidr_collection_request.CreateCidrCollectionRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.create_cidr_collection_response.CreateCidrCollectionResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.create_cidr_collection

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.create_cidr_collection.async_create_cidr_collection(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateCidrCollection")
        )
        input_: capo_route_53.types.create_cidr_collection_request.CreateCidrCollectionRequest = {
            "name": name,
            "caller_reference": caller_reference,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_health_check(
        self,
        *,
        caller_reference: "capo_route_53.types.health_check_nonce.HealthCheckNonce",
        health_check_config: "capo_route_53.types.health_check_config.HealthCheckConfig",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> "capo_route_53.types.create_health_check_response.CreateHealthCheckResponse":
        """<p>Creates a new health check.</p> <p>For information about adding health checks to resource record sets, see <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_ResourceRecordSet.html#Route53-Type-ResourceRecordSet-HealthCheckId">HealthCheckId</a> in <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_ChangeResourceRecordSets.html">ChangeResourceRecordSets</a>. </p> <p> <b>ELB Load Balancers</b> </p> <p>If you're registering EC2 instances with an Elastic Load Balancing (ELB) load balancer, do not create Amazon Route 53 health checks for the EC2 instances. When you register an EC2 instance with a load balancer, you configure settings for an ELB health check, which performs a similar function to a Route 53 health check.</p> <p> <b>Private Hosted Zones</b> </p> <p>You can associate health checks with failover resource record sets in a private hosted zone. Note the following:</p> <ul> <li> <p>For a public health check, Route 53 health checkers are outside the VPC. To check the health of an endpoint within a VPC by IP address, you must assign a public IP address to the instance in the VPC.</p> </li> <li> <p>To check the health of an endpoint within a VPC by using a private IP address, use a private endpoint health check (<code>EndpointType</code> of <code>PRIVATE</code>). For more information, see <code>CreateHealthCheckSource</code>.</p> </li> <li> <p>You can configure a health checker to check the health of an external resource that the instance relies on, such as a database server.</p> </li> <li> <p>You can create a CloudWatch metric, associate an alarm with the metric, and then create a health check that is based on the state of the alarm. For example, you might create a CloudWatch metric that checks the status of the Amazon EC2 <code>StatusCheckFailed</code> metric, add an alarm to the metric, and then create a health check that is based on the state of the alarm. For information about creating CloudWatch metrics and alarms by using the CloudWatch console, see the <a href="https://docs.aws.amazon.com/AmazonCloudWatch/latest/DeveloperGuide/WhatIsCloudWatch.html">Amazon CloudWatch User Guide</a>.</p> </li> </ul>

        Args:
            caller_reference (str): <p>A unique string that identifies the request and that allows you to retry a failed <code>CreateHealthCheck</code> request without the risk of creating two identical health checks:</p> <ul> <li> <p>If you send a <code>CreateHealthCheck</code> request with the same <code>CallerReference</code> and settings as a previous request, and if the health check doesn't exist, Amazon Route 53 creates the health check. If the health check does exist, Route 53 returns the health check configuration in the response. </p> </li> <li> <p>If you send a <code>CreateHealthCheck</code> request with the same <code>CallerReference</code> as a deleted health check, regardless of the settings, Route 53 returns a <code>HealthCheckAlreadyExists</code> error.</p> </li> <li> <p>If you send a <code>CreateHealthCheck</code> request with the same <code>CallerReference</code> as an existing health check but with different settings, Route 53 returns a <code>HealthCheckAlreadyExists</code> error.</p> </li> <li> <p>If you send a <code>CreateHealthCheck</code> request with a unique <code>CallerReference</code> but settings identical to an existing health check, Route 53 creates the health check.</p> </li> </ul> <p> Route 53 does not store the <code>CallerReference</code> for a deleted health check indefinitely. The <code>CallerReference</code> for a deleted health check will be deleted after a number of days.</p>
            health_check_config (capo_route_53.types.health_check_config.HealthCheckConfig): <p>A complex type that contains settings for a new health check.</p>

        Raises:
            capo_route_53.errors.health_check_already_exists.HealthCheckAlreadyExists: <p> The health check you're attempting to create already exists. Amazon Route 53 returns this error when you submit a request that has the following values:</p> <ul> <li> <p>The same value for <code>CallerReference</code> as an existing health check, and one or more values that differ from the existing health check that has the same caller reference.</p> </li> <li> <p>The same value for <code>CallerReference</code> as a health check that you created and later deleted, regardless of the other settings in the request.</p> </li> </ul>
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.too_many_health_checks.TooManyHealthChecks: <p>This health check can't be created because the current account has reached the limit on the number of active health checks, or because the health check source for a private health check has reached its limit on active health checks. In the second case, specify a different health check source.</p> <p>For information about default limits, see <a href="https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/DNSLimitations.html">Limits</a> in the <i>Amazon Route 53 Developer Guide</i>.</p> <p>For information about how to get the current limit for an account, see <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_GetAccountLimit.html">GetAccountLimit</a>. To request a higher limit, <a href="http://aws.amazon.com/route53-request">create a case</a> with the Amazon Web Services Support Center.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.create_health_check_request.CreateHealthCheckRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.create_health_check_response.CreateHealthCheckResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.create_health_check

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.create_health_check.async_create_health_check(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateHealthCheck")
        )
        input_: capo_route_53.types.create_health_check_request.CreateHealthCheckRequest = {
            "caller_reference": caller_reference,
            "health_check_config": health_check_config,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_health_check_source(
        self,
        *,
        health_check_source_config: "capo_route_53.types.health_check_source_config.HealthCheckSourceConfig",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        caller_reference: Optional[
            "capo_route_53.types.health_check_nonce.HealthCheckNonce"
        ] = None,
        tags: Optional["capo_route_53.types.tag_list.TagList"] = None,
    ) -> "capo_route_53.types.create_health_check_source_response.CreateHealthCheckSourceResponse":
        """<p>Creates a health check source, which defines the virtual private cloud (VPC), subnets, and security groups from which Route 53 sends private endpoint health check requests. To use this operation, you must have the <code>route53:CreateHealthCheckSource</code> permission. You must also have permission to create a service-linked role.</p> <p>Specify a VPC, one subnet in each Availability Zone that Route 53 uses for private endpoint health checks in the Amazon Web Services Region, and one or more security groups for each subnet. The security groups must allow outbound traffic to the endpoints that you want to check.</p> <p>Route 53 creates a health check source asynchronously, and the initial <code>HealthCheckSourceStatus</code> is <code>CREATE_PENDING</code>. Call <code>GetHealthCheckSource</code> until the status is <code>CREATE_COMPLETED</code> before you create health checks that use the source. You can't change the configuration of a health check source after you create it.</p> <p>If AWS Identity and Access Management (IAM) is still deleting the Route 53 service-linked role for your account, the request fails with <code>InvalidInput</code>. Retry after the deletion completes.</p>

        Args:
            caller_reference (str, optional): <p>A unique, case-sensitive identifier that ensures that the operation completes no more than one time. If you retry a <code>CreateHealthCheckSource</code> request with the same <code>CallerReference</code> and the same settings as a previous request, Route 53 returns the existing health check source without creating a duplicate. If that health check source has a status of <code>CREATE_FAILED</code>, Route 53 tries to create it again. To create a new health check source after a failure, specify a new value for <code>CallerReference</code>. If a health check source with the same <code>CallerReference</code> already exists and the settings differ, Route 53 returns a <code>HealthCheckSourceAlreadyExists</code> error.</p>
            health_check_source_config (capo_route_53.types.health_check_source_config.HealthCheckSourceConfig): <p>A complex type that contains the virtual private cloud (VPC), subnets, and security groups for the health check source.</p>
            tags (list[capo_route_53.types.tag.Tag], optional): <p>A complex type that contains a list of the tags that you want to apply to the health check source when you create it.</p>

        Raises:
            capo_route_53.errors.health_check_source_already_exists.HealthCheckSourceAlreadyExists: <p>The health check source that you're attempting to create already exists. Route 53 returns this error when you submit a request that has the same value for <code>CallerReference</code> as an existing health check source and one or more values that differ from the existing health check source. To create another health check source, specify a new value for <code>CallerReference</code>. To find the existing health check source, call <code>ListHealthCheckSources</code>.</p>
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.invalid_vpc_id.InvalidVPCId: <p>The VPC ID that you specified either isn't a valid ID or the current account is not authorized to access this VPC.</p>
            capo_route_53.errors.too_many_health_check_sources.TooManyHealthCheckSources: <p>You can't create this health check source because the current account has reached its maximum number of health check sources. The maximum includes every health check source that hasn't reached <code>DELETE_COMPLETED</code> status, including a health check source with a status of <code>CREATE_FAILED</code>.</p> <p>For information about default limits, see <a href="https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/DNSLimitations.html">Limits</a> in the <i>Amazon Route 53 Developer Guide</i>.</p> <p>For information about how to get the current limit for an account, see <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_GetAccountLimit.html">GetAccountLimit</a>. To request a higher limit, <a href="http://aws.amazon.com/route53-request">create a case</a> with the Amazon Web Services Support Center.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.create_health_check_source_request.CreateHealthCheckSourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.create_health_check_source_response.CreateHealthCheckSourceResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.create_health_check_source

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.create_health_check_source.async_create_health_check_source(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateHealthCheckSource")
        )
        input_: capo_route_53.types.create_health_check_source_request.CreateHealthCheckSourceRequest = {
            "health_check_source_config": health_check_source_config
        }
        if caller_reference is None:
            caller_reference = str(uuid.uuid4())
        input_["caller_reference"] = caller_reference
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_hosted_zone(
        self,
        *,
        name: "capo_route_53.types.dns_name.DNSName",
        caller_reference: "capo_route_53.types.nonce.Nonce",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        vpc: Optional["capo_route_53.types.vpc.VPC"] = None,
        hosted_zone_config: Optional[
            "capo_route_53.types.hosted_zone_config.HostedZoneConfig"
        ] = None,
        delegation_set_id: Optional[
            "capo_route_53.types.resource_id.ResourceId"
        ] = None,
        enable_public_dns_fallback: Optional[
            "capo_route_53.types.public_dns_fallback_enabled.PublicDNSFallbackEnabled"
        ] = None,
        change_guardrails: Optional[
            "capo_route_53.types.change_guardrails.ChangeGuardrails"
        ] = None,
    ) -> "capo_route_53.types.create_hosted_zone_response.CreateHostedZoneResponse":
        """<p>Creates a new public or private hosted zone. You create records in a public hosted zone to define how you want to route traffic on the internet for a domain, such as example.com, and its subdomains (apex.example.com, acme.example.com). You create records in a private hosted zone to define how you want to route traffic for a domain and its subdomains within one or more Amazon Virtual Private Clouds (Amazon VPCs). </p> <important> <p>You can't convert a public hosted zone to a private hosted zone or vice versa. Instead, you must create a new hosted zone with the same name and create new resource record sets.</p> </important> <p>For more information about charges for hosted zones, see <a href="http://aws.amazon.com/route53/pricing/">Amazon Route 53 Pricing</a>.</p> <p>Note the following:</p> <ul> <li> <p>You can't create a hosted zone for a top-level domain (TLD) such as .com.</p> </li> <li> <p>For public hosted zones, Route 53 automatically creates a default SOA record and four NS records for the zone. For more information about SOA and NS records, see <a href="https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/SOA-NSrecords.html">NS and SOA Records that Route 53 Creates for a Hosted Zone</a> in the <i>Amazon Route 53 Developer Guide</i>.</p> <p>If you want to use the same name servers for multiple public hosted zones, you can optionally associate a reusable delegation set with the hosted zone. See the <code>DelegationSetId</code> element.</p> </li> <li> <p>If your domain is registered with a registrar other than Route 53, you must update the name servers with your registrar to make Route 53 the DNS service for the domain. For more information, see <a href="https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/MigratingDNS.html">Migrating DNS Service for an Existing Domain to Amazon Route 53</a> in the <i>Amazon Route 53 Developer Guide</i>. </p> </li> </ul> <p>When you submit a <code>CreateHostedZone</code> request, the initial status of the hosted zone is <code>PENDING</code>. For public hosted zones, this means that the NS and SOA records are not yet available on all Route 53 DNS servers. When the NS and SOA records are available, the status of the zone changes to <code>INSYNC</code>.</p> <p>The <code>CreateHostedZone</code> request requires the caller to have an <code>ec2:DescribeVpcs</code> permission.</p> <note> <p>When creating private hosted zones, the Amazon VPC must belong to the same partition where the hosted zone is created. A partition is a group of Amazon Web Services Regions. Each Amazon Web Services account is scoped to one partition.</p> <p>The following are the supported partitions:</p> <ul> <li> <p> <code>aws</code> - Amazon Web Services Regions</p> </li> <li> <p> <code>aws-cn</code> - China Regions</p> </li> <li> <p> <code>aws-us-gov</code> - Amazon Web Services GovCloud (US) Region</p> </li> </ul> <p>For more information, see <a href="https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html">Access Management</a> in the <i>Amazon Web Services General Reference</i>.</p> </note>

        Args:
            name (str): <p>The name of the domain. Specify a fully qualified domain name, for example, <i>www.example.com</i>. The trailing dot is optional; Amazon Route 53 assumes that the domain name is fully qualified. This means that Route 53 treats <i>www.example.com</i> (without a trailing dot) and <i>www.example.com.</i> (with a trailing dot) as identical.</p> <p>If you're creating a public hosted zone, this is the name you have registered with your DNS registrar. If your domain name is registered with a registrar other than Route 53, change the name servers for your domain to the set of <code>NameServers</code> that <code>CreateHostedZone</code> returns in <code>DelegationSet</code>.</p>
            vpc (capo_route_53.types.vpc.VPC, optional): <p>(Private hosted zones only) A complex type that contains information about the Amazon VPC that you're associating with this hosted zone.</p> <p>You can specify only one Amazon VPC when you create a private hosted zone. If you are associating a VPC with a hosted zone with this request, the paramaters <code>VPCId</code> and <code>VPCRegion</code> are also required.</p> <p>To associate additional Amazon VPCs with the hosted zone, use <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_AssociateVPCWithHostedZone.html">AssociateVPCWithHostedZone</a> after you create a hosted zone.</p>
            caller_reference (str): <p>A unique string that identifies the request and that allows failed <code>CreateHostedZone</code> requests to be retried without the risk of executing the operation twice. You must use a unique <code>CallerReference</code> string every time you submit a <code>CreateHostedZone</code> request. <code>CallerReference</code> can be any unique string, for example, a date/time stamp.</p>
            hosted_zone_config (capo_route_53.types.hosted_zone_config.HostedZoneConfig, optional): <p>(Optional) A complex type that contains the following optional values:</p> <ul> <li> <p>For public and private hosted zones, an optional comment</p> </li> <li> <p>For private hosted zones, an optional <code>PrivateZone</code> element</p> </li> </ul> <p>If you don't specify a comment or the <code>PrivateZone</code> element, omit <code>HostedZoneConfig</code> and the other elements.</p>
            delegation_set_id (str, optional): <p>If you want to associate a reusable delegation set with this hosted zone, the ID that Amazon Route 53 assigned to the reusable delegation set when you created it. For more information about reusable delegation sets, see <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_CreateReusableDelegationSet.html">CreateReusableDelegationSet</a>.</p> <p>If you are using a reusable delegation set to create a public hosted zone for a subdomain, make sure that the parent hosted zone doesn't use one or more of the same name servers. If you have overlapping nameservers, the operation will cause a <code>ConflictingDomainsExist</code> error.</p>
            enable_public_dns_fallback (bool, optional): <p>Specifies whether to enable public DNS fallback for the hosted zone. When public DNS fallback is enabled and a query for a domain name in the private hosted zone matches no existing name (<code>NXDOMAIN</code>), Route 53 retries the query against public DNS instead of returning a negative response. Fallback does not occur when the name exists but has no record of the requested type.</p> <p>Set to <code>true</code> to enable public DNS fallback, or <code>false</code> to disable it. The default is <code>false</code>.</p> <p>Public DNS fallback is supported only for private hosted zones. If you specify <code>true</code> for a public hosted zone, the request fails with an <code>InvalidInput</code> error.</p>
            change_guardrails (list[capo_route_53.types.change_guardrail.ChangeGuardrail], optional): <p>Specify the optional Change Guardrails to turn on for the hosted zone. Each entry specifies the name and status of a guardrail. For the guardrail names and statuses, see <code>ChangeGuardrail</code>.</p> <p>Route 53 turns on the guardrails that the tier of the hosted zone includes, so you don't need to specify them. If you turn on a guardrail that the tier doesn't offer, Route 53 returns an <code>InvalidInput</code> error.</p>

        Raises:
            capo_route_53.errors.conflicting_domain_exists.ConflictingDomainExists: <p>The cause of this error depends on the operation that you're performing:</p> <ul> <li> <p> <b>Create a public hosted zone:</b> Two hosted zones that have the same name or that have a parent/child relationship (example.com and test.example.com) can't have any common name servers. You tried to create a hosted zone that has the same name as an existing hosted zone or that's the parent or child of an existing hosted zone, and you specified a delegation set that shares one or more name servers with the existing hosted zone. For more information, see <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_CreateReusableDelegationSet.html">CreateReusableDelegationSet</a>.</p> </li> <li> <p> <b>Create a private hosted zone:</b> A hosted zone with the specified name already exists and is already associated with the Amazon VPC that you specified.</p> </li> <li> <p> <b>Associate VPCs with a private hosted zone:</b> The VPC that you specified is already associated with another hosted zone that has the same name.</p> </li> </ul>
            capo_route_53.errors.delegation_set_not_available.DelegationSetNotAvailable: <p>You can create a hosted zone that has the same name as an existing hosted zone (example.com is common), but there is a limit to the number of hosted zones that have the same name. If you get this error, Amazon Route 53 has reached that limit. If you own the domain name and Route 53 generates this error, contact Customer Support.</p>
            capo_route_53.errors.delegation_set_not_reusable.DelegationSetNotReusable: <p>A reusable delegation set with the specified ID does not exist.</p>
            capo_route_53.errors.hosted_zone_already_exists.HostedZoneAlreadyExists: <p>The hosted zone you're trying to create already exists. Amazon Route 53 returns this error when a hosted zone has already been created with the specified <code>CallerReference</code>.</p>
            capo_route_53.errors.invalid_domain_name.InvalidDomainName: <p>The specified domain name is not valid.</p>
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.invalid_vpc_id.InvalidVPCId: <p>The VPC ID that you specified either isn't a valid ID or the current account is not authorized to access this VPC.</p>
            capo_route_53.errors.no_such_delegation_set.NoSuchDelegationSet: <p>A reusable delegation set with the specified ID does not exist.</p>
            capo_route_53.errors.too_many_hosted_zones.TooManyHostedZones: <p>This operation can't be completed either because the current account has reached the limit on the number of hosted zones or because you've reached the limit on the number of hosted zones that can be associated with a reusable delegation set.</p> <p>For information about default limits, see <a href="https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/DNSLimitations.html">Limits</a> in the <i>Amazon Route 53 Developer Guide</i>.</p> <p>To get the current limit on hosted zones that can be created by an account, see <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_GetAccountLimit.html">GetAccountLimit</a>.</p> <p>To get the current limit on hosted zones that can be associated with a reusable delegation set, see <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_GetReusableDelegationSetLimit.html">GetReusableDelegationSetLimit</a>.</p> <p>To request a higher limit, <a href="http://aws.amazon.com/route53-request">create a case</a> with the Amazon Web Services Support Center.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.create_hosted_zone_request.CreateHostedZoneRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.create_hosted_zone_response.CreateHostedZoneResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.create_hosted_zone

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.create_hosted_zone.async_create_hosted_zone(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateHostedZone")
        )
        input_: capo_route_53.types.create_hosted_zone_request.CreateHostedZoneRequest = {
            "name": name,
            "caller_reference": caller_reference,
        }
        if vpc is not None:
            input_["vpc"] = vpc
        if hosted_zone_config is not None:
            input_["hosted_zone_config"] = hosted_zone_config
        if delegation_set_id is not None:
            input_["delegation_set_id"] = delegation_set_id
        if enable_public_dns_fallback is not None:
            input_["enable_public_dns_fallback"] = enable_public_dns_fallback
        if change_guardrails is not None:
            input_["change_guardrails"] = change_guardrails

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_key_signing_key(
        self,
        *,
        caller_reference: "capo_route_53.types.nonce.Nonce",
        hosted_zone_id: "capo_route_53.types.resource_id.ResourceId",
        key_management_service_arn: "capo_route_53.types.signing_key_string.SigningKeyString",
        name: "capo_route_53.types.signing_key_name.SigningKeyName",
        status: "capo_route_53.types.signing_key_status.SigningKeyStatus",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> "capo_route_53.types.create_key_signing_key_response.CreateKeySigningKeyResponse":
        """<p>Creates a new key-signing key (KSK) associated with a hosted zone. You can only have two KSKs per hosted zone.</p>

        Args:
            caller_reference (str): <p>A unique string that identifies the request.</p>
            hosted_zone_id (str): <p>The unique string (ID) used to identify a hosted zone.</p>
            key_management_service_arn (str): <p>The Amazon resource name (ARN) for a customer managed key in Key Management Service (KMS). The <code>KeyManagementServiceArn</code> must be unique for each key-signing key (KSK) in a single hosted zone. To see an example of <code>KeyManagementServiceArn</code> that grants the correct permissions for DNSSEC, scroll down to <b>Example</b>. </p> <p>You must configure the customer managed customer managed key as follows:</p> <dl> <dt>Status</dt> <dd> <p>Enabled</p> </dd> <dt>Key spec</dt> <dd> <p>ECC_NIST_P256</p> </dd> <dt>Key usage</dt> <dd> <p>Sign and verify</p> </dd> <dt>Key policy</dt> <dd> <p>The key policy must give permission for the following actions:</p> <ul> <li> <p>DescribeKey</p> </li> <li> <p>GetPublicKey</p> </li> <li> <p>Sign</p> </li> </ul> <p>The key policy must also include the Amazon Route 53 service in the principal for your account. Specify the following:</p> <ul> <li> <p> <code>"Service": "dnssec-route53.amazonaws.com"</code> </p> </li> </ul> </dd> </dl> <p>For more information about working with a customer managed key in KMS, see <a href="https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html">Key Management Service concepts</a>.</p>
            name (str): <p>A string used to identify a key-signing key (KSK). <code>Name</code> can include numbers, letters, and underscores (_). <code>Name</code> must be unique for each key-signing key in the same hosted zone.</p>
            status (str): <p>A string specifying the initial status of the key-signing key (KSK). You can set the value to <code>ACTIVE</code> or <code>INACTIVE</code>.</p>

        Raises:
            capo_route_53.errors.concurrent_modification.ConcurrentModification: <p>Another user submitted a request to create, update, or delete the object at the same time that you did. Retry the request. </p>
            capo_route_53.errors.invalid_argument.InvalidArgument: <p>Parameter name is not valid.</p>
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.invalid_key_signing_key_name.InvalidKeySigningKeyName: <p>The key-signing key (KSK) name that you specified isn't a valid name.</p>
            capo_route_53.errors.invalid_key_signing_key_status.InvalidKeySigningKeyStatus: <p>The key-signing key (KSK) status isn't valid or another KSK has the status <code>INTERNAL_FAILURE</code>.</p>
            capo_route_53.errors.invalid_kms_arn.InvalidKMSArn: <p>The KeyManagementServiceArn that you specified isn't valid to use with DNSSEC signing.</p>
            capo_route_53.errors.invalid_signing_status.InvalidSigningStatus: <p>Your hosted zone status isn't valid for this operation. In the hosted zone, change the status to enable <code>DNSSEC</code> or disable <code>DNSSEC</code>.</p>
            capo_route_53.errors.key_signing_key_already_exists.KeySigningKeyAlreadyExists: <p>You've already created a key-signing key (KSK) with this name or with the same customer managed key ARN.</p>
            capo_route_53.errors.no_such_hosted_zone.NoSuchHostedZone: <p>No hosted zone exists with the ID that you specified.</p>
            capo_route_53.errors.too_many_key_signing_keys.TooManyKeySigningKeys: <p>You've reached the limit for the number of key-signing keys (KSKs). Remove at least one KSK, and then try again.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.create_key_signing_key_request.CreateKeySigningKeyRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.create_key_signing_key_response.CreateKeySigningKeyResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.create_key_signing_key

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.create_key_signing_key.async_create_key_signing_key(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateKeySigningKey")
        )
        input_: capo_route_53.types.create_key_signing_key_request.CreateKeySigningKeyRequest = {
            "caller_reference": caller_reference,
            "hosted_zone_id": hosted_zone_id,
            "key_management_service_arn": key_management_service_arn,
            "name": name,
            "status": status,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_query_logging_config(
        self,
        *,
        hosted_zone_id: "capo_route_53.types.resource_id.ResourceId",
        cloud_watch_logs_log_group_arn: "capo_route_53.types.cloud_watch_logs_log_group_arn.CloudWatchLogsLogGroupArn",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> "capo_route_53.types.create_query_logging_config_response.CreateQueryLoggingConfigResponse":
        """<p>Creates a configuration for DNS query logging. After you create a query logging configuration, Amazon Route 53 begins to publish log data to an Amazon CloudWatch Logs log group.</p> <p>DNS query logs contain information about the queries that Route 53 receives for a specified public hosted zone, such as the following:</p> <ul> <li> <p>Route 53 edge location that responded to the DNS query</p> </li> <li> <p>Domain or subdomain that was requested</p> </li> <li> <p>DNS record type, such as A or AAAA</p> </li> <li> <p>DNS response code, such as <code>NoError</code> or <code>ServFail</code> </p> </li> </ul> <dl> <dt>Log Group and Resource Policy</dt> <dd> <p>Before you create a query logging configuration, perform the following operations.</p> <note> <p>If you create a query logging configuration using the Route 53 console, Route 53 performs these operations automatically.</p> </note> <ol> <li> <p>Create a CloudWatch Logs log group, and make note of the ARN, which you specify when you create a query logging configuration. Note the following:</p> <ul> <li> <p>You must create the log group in the us-east-1 region.</p> </li> <li> <p>You must use the same Amazon Web Services account to create the log group and the hosted zone that you want to configure query logging for.</p> </li> <li> <p>When you create log groups for query logging, we recommend that you use a consistent prefix, for example:</p> <p> <code>/aws/route53/<i>hosted zone name</i> </code> </p> <p>In the next step, you'll create a resource policy, which controls access to one or more log groups and the associated Amazon Web Services resources, such as Route 53 hosted zones. There's a limit on the number of resource policies that you can create, so we recommend that you use a consistent prefix so you can use the same resource policy for all the log groups that you create for query logging.</p> </li> </ul> </li> <li> <p>Create a CloudWatch Logs resource policy, and give it the permissions that Route 53 needs to create log streams and to send query logs to log streams. You must create the CloudWatch Logs resource policy in the us-east-1 region. For the value of <code>Resource</code>, specify the ARN for the log group that you created in the previous step. To use the same resource policy for all the CloudWatch Logs log groups that you created for query logging configurations, replace the hosted zone name with <code>*</code>, for example:</p> <p> <code>arn:aws:logs:us-east-1:123412341234:log-group:/aws/route53/*</code> </p> <p>To avoid the confused deputy problem, a security issue where an entity without a permission for an action can coerce a more-privileged entity to perform it, you can optionally limit the permissions that a service has to a resource in a resource-based policy by supplying the following values:</p> <ul> <li> <p>For <code>aws:SourceArn</code>, supply the hosted zone ARN used in creating the query logging configuration. For example, <code>aws:SourceArn: arn:aws:route53:::hostedzone/hosted zone ID</code>.</p> </li> <li> <p>For <code>aws:SourceAccount</code>, supply the account ID for the account that creates the query logging configuration. For example, <code>aws:SourceAccount:111111111111</code>.</p> </li> </ul> <p>For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/confused-deputy.html">The confused deputy problem</a> in the <i>Amazon Web Services IAM User Guide</i>.</p> <note> <p>You can't use the CloudWatch console to create or edit a resource policy. You must use the CloudWatch API, one of the Amazon Web Services SDKs, or the CLI.</p> </note> </li> </ol> </dd> <dt>Log Streams and Edge Locations</dt> <dd> <p>When Route 53 finishes creating the configuration for DNS query logging, it does the following:</p> <ul> <li> <p>Creates a log stream for an edge location the first time that the edge location responds to DNS queries for the specified hosted zone. That log stream is used to log all queries that Route 53 responds to for that edge location.</p> </li> <li> <p>Begins to send query logs to the applicable log stream.</p> </li> </ul> <p>The name of each log stream is in the following format:</p> <p> <code> <i>hosted zone ID</i>/<i>edge location code</i> </code> </p> <p>The edge location code is a three-letter code and an arbitrarily assigned number, for example, DFW3. The three-letter code typically corresponds with the International Air Transport Association airport code for an airport near the edge location. (These abbreviations might change in the future.) For a list of edge locations, see "The Route 53 Global Network" on the <a href="http://aws.amazon.com/route53/details/">Route 53 Product Details</a> page.</p> </dd> <dt>Queries That Are Logged</dt> <dd> <p>Query logs contain only the queries that DNS resolvers forward to Route 53. If a DNS resolver has already cached the response to a query (such as the IP address for a load balancer for example.com), the resolver will continue to return the cached response. It doesn't forward another query to Route 53 until the TTL for the corresponding resource record set expires. Depending on how many DNS queries are submitted for a resource record set, and depending on the TTL for that resource record set, query logs might contain information about only one query out of every several thousand queries that are submitted to DNS. For more information about how DNS works, see <a href="https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/welcome-dns-service.html">Routing Internet Traffic to Your Website or Web Application</a> in the <i>Amazon Route 53 Developer Guide</i>.</p> </dd> <dt>Log File Format</dt> <dd> <p>For a list of the values in each query log and the format of each value, see <a href="https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/query-logs.html">Logging DNS Queries</a> in the <i>Amazon Route 53 Developer Guide</i>.</p> </dd> <dt>Pricing</dt> <dd> <p>For information about charges for query logs, see <a href="http://aws.amazon.com/cloudwatch/pricing/">Amazon CloudWatch Pricing</a>.</p> </dd> <dt>How to Stop Logging</dt> <dd> <p>If you want Route 53 to stop sending query logs to CloudWatch Logs, delete the query logging configuration. For more information, see <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_DeleteQueryLoggingConfig.html">DeleteQueryLoggingConfig</a>.</p> </dd> </dl>

        Args:
            hosted_zone_id (str): <p>The ID of the hosted zone that you want to log queries for. You can log queries only for public hosted zones.</p>
            cloud_watch_logs_log_group_arn (str): <p>The Amazon Resource Name (ARN) for the log group that you want to Amazon Route 53 to send query logs to. This is the format of the ARN:</p> <p>arn:aws:logs:<i>region</i>:<i>account-id</i>:log-group:<i>log_group_name</i> </p> <p>To get the ARN for a log group, you can use the CloudWatch console, the <a href="https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_DescribeLogGroups.html">DescribeLogGroups</a> API action, the <a href="https://docs.aws.amazon.com/cli/latest/reference/logs/describe-log-groups.html">describe-log-groups</a> command, or the applicable command in one of the Amazon Web Services SDKs.</p>

        Raises:
            capo_route_53.errors.concurrent_modification.ConcurrentModification: <p>Another user submitted a request to create, update, or delete the object at the same time that you did. Retry the request. </p>
            capo_route_53.errors.insufficient_cloud_watch_logs_resource_policy.InsufficientCloudWatchLogsResourcePolicy: <p>Amazon Route 53 doesn't have the permissions required to create log streams and send query logs to log streams. Possible causes include the following:</p> <ul> <li> <p>There is no resource policy that specifies the log group ARN in the value for <code>Resource</code>.</p> </li> <li> <p>The resource policy that includes the log group ARN in the value for <code>Resource</code> doesn't have the necessary permissions.</p> </li> <li> <p>The resource policy hasn't finished propagating yet.</p> </li> <li> <p>The Key management service (KMS) key you specified doesn’t exist or it can’t be used with the log group associated with query log. Update or provide a resource policy to grant permissions for the KMS key.</p> </li> <li> <p>The Key management service (KMS) key you specified is marked as disabled for the log group associated with query log. Update or provide a resource policy to grant permissions for the KMS key.</p> </li> </ul>
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.no_such_cloud_watch_logs_log_group.NoSuchCloudWatchLogsLogGroup: <p>There is no CloudWatch Logs log group with the specified ARN.</p>
            capo_route_53.errors.no_such_hosted_zone.NoSuchHostedZone: <p>No hosted zone exists with the ID that you specified.</p>
            capo_route_53.errors.query_logging_config_already_exists.QueryLoggingConfigAlreadyExists: <p>You can create only one query logging configuration for a hosted zone, and a query logging configuration already exists for this hosted zone.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.create_query_logging_config_request.CreateQueryLoggingConfigRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.create_query_logging_config_response.CreateQueryLoggingConfigResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.create_query_logging_config

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.create_query_logging_config.async_create_query_logging_config(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateQueryLoggingConfig")
        )
        input_: capo_route_53.types.create_query_logging_config_request.CreateQueryLoggingConfigRequest = {
            "hosted_zone_id": hosted_zone_id,
            "cloud_watch_logs_log_group_arn": cloud_watch_logs_log_group_arn,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_resource_record_set_protections(
        self,
        *,
        hosted_zone_id: "capo_route_53.types.resource_id.ResourceId",
        protections: "capo_route_53.types.resource_record_set_protection_config_batch.ResourceRecordSetProtectionConfigBatch",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> "capo_route_53.types.create_resource_record_set_protections_response.CreateResourceRecordSetProtectionsResponse":
        """<p>Creates one or more resource record set protections in a hosted zone. A protection applies to every resource record set in the hosted zone that has the specified name and type. While a protection exists, Route 53 rejects any <code>ChangeResourceRecordSets</code> request that creates, updates, or deletes a resource record set with that name and type, and returns an <code>InvalidChangeBatch</code> error. To change a protected resource record set, first delete its protection by using <code>DeleteResourceRecordSetProtections</code>.</p> <p>You can create a protection for a name and type that doesn't have a resource record set yet. In that case, Route 53 also rejects requests to create that resource record set.</p> <p>You can't delete a hosted zone that has protections. To delete the hosted zone, first delete all of its protections by using <code>DeleteResourceRecordSetProtections</code>.</p> <p>The request is atomic. Route 53 either creates all of the protections in the request or none of them. If one or more entries fail, the response is an error that lists the failing entries and the reason that each one failed. Route 53 checks for invalid entries before it checks for existing protections, so if any entry is invalid, the error lists only the invalid entries.</p> <p>The error that Route 53 returns depends on the failures:</p> <ul> <li> <p>If every entry already has a protection, Route 53 returns a <code>ProtectionAlreadyExists</code> error.</p> </li> <li> <p>For any other combination of failures, Route 53 returns an <code>InvalidResourceRecordSetProtectionBatch</code> error.</p> </li> </ul> <p>You can specify up to 100 protections in one request. The number of protections that you can have in a hosted zone is limited by a quota. If the request would exceed that quota, Route 53 returns a <code>LimitsExceeded</code> error.</p>

        Args:
            hosted_zone_id (str): <p>The ID of the hosted zone that contains the resource record sets that you want to protect.</p>
            protections (list[capo_route_53.types.resource_record_set_protection_config.ResourceRecordSetProtectionConfig]): <p>The protections to create. Each entry specifies a resource record set name and type, and an optional comment. The list must contain at least one entry and can contain up to 100 entries. Each name and type can appear only once in the list.</p>

        Raises:
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.invalid_resource_record_set_protection_batch.InvalidResourceRecordSetProtectionBatch: <p>One or more entries in the request couldn't be processed, so Route 53 didn't create or delete any of the protections in the request. The <code>Errors</code> element lists the failing entries and the reason that each one failed.</p>
            capo_route_53.errors.limits_exceeded.LimitsExceeded: <p>This operation can't be completed because the current account has reached the limit on the resource you are trying to create. To request a higher limit, <a href="http://aws.amazon.com/route53-request">create a case</a> with the Amazon Web Services Support Center.</p>
            capo_route_53.errors.no_such_hosted_zone.NoSuchHostedZone: <p>No hosted zone exists with the ID that you specified.</p>
            capo_route_53.errors.prior_request_not_complete.PriorRequestNotComplete: <p>If Amazon Route 53 can't process a request before the next request arrives, it will reject subsequent requests for the same hosted zone and return an <code>HTTP 400 error</code> (<code>Bad request</code>). If Route 53 returns this error repeatedly for the same request, we recommend that you wait, in intervals of increasing duration, before you try the request again.</p>
            capo_route_53.errors.protection_already_exists.ProtectionAlreadyExists: <p>A protection already exists for every name and type in the request, so Route 53 didn't create any protections. The <code>Errors</code> element lists each entry.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.create_resource_record_set_protections_request.CreateResourceRecordSetProtectionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.create_resource_record_set_protections_response.CreateResourceRecordSetProtectionsResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.create_resource_record_set_protections

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.create_resource_record_set_protections.async_create_resource_record_set_protections(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateResourceRecordSetProtections")
        )
        input_: capo_route_53.types.create_resource_record_set_protections_request.CreateResourceRecordSetProtectionsRequest = {
            "hosted_zone_id": hosted_zone_id,
            "protections": protections,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_reusable_delegation_set(
        self,
        *,
        caller_reference: "capo_route_53.types.nonce.Nonce",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        hosted_zone_id: Optional["capo_route_53.types.resource_id.ResourceId"] = None,
    ) -> "capo_route_53.types.create_reusable_delegation_set_response.CreateReusableDelegationSetResponse":
        """<p>Creates a delegation set (a group of four name servers) that can be reused by multiple hosted zones that were created by the same Amazon Web Services account. </p> <p>You can also create a reusable delegation set that uses the four name servers that are associated with an existing hosted zone. Specify the hosted zone ID in the <code>CreateReusableDelegationSet</code> request.</p> <note> <p>You can't associate a reusable delegation set with a private hosted zone.</p> </note> <p>For information about using a reusable delegation set to configure white label name servers, see <a href="https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/white-label-name-servers.html">Configuring White Label Name Servers</a>.</p> <p>The process for migrating existing hosted zones to use a reusable delegation set is comparable to the process for configuring white label name servers. You need to perform the following steps:</p> <ol> <li> <p>Create a reusable delegation set.</p> </li> <li> <p>Recreate hosted zones, and reduce the TTL to 60 seconds or less.</p> </li> <li> <p>Recreate resource record sets in the new hosted zones.</p> </li> <li> <p>Change the registrar's name servers to use the name servers for the new hosted zones.</p> </li> <li> <p>Monitor traffic for the website or application.</p> </li> <li> <p>Change TTLs back to their original values.</p> </li> </ol> <p>If you want to migrate existing hosted zones to use a reusable delegation set, the existing hosted zones can't use any of the name servers that are assigned to the reusable delegation set. If one or more hosted zones do use one or more name servers that are assigned to the reusable delegation set, you can do one of the following:</p> <ul> <li> <p>For small numbers of hosted zones—up to a few hundred—it's relatively easy to create reusable delegation sets until you get one that has four name servers that don't overlap with any of the name servers in your hosted zones.</p> </li> <li> <p>For larger numbers of hosted zones, the easiest solution is to use more than one reusable delegation set.</p> </li> <li> <p>For larger numbers of hosted zones, you can also migrate hosted zones that have overlapping name servers to hosted zones that don't have overlapping name servers, then migrate the hosted zones again to use the reusable delegation set.</p> </li> </ul>

        Args:
            caller_reference (str): <p>A unique string that identifies the request, and that allows you to retry failed <code>CreateReusableDelegationSet</code> requests without the risk of executing the operation twice. You must use a unique <code>CallerReference</code> string every time you submit a <code>CreateReusableDelegationSet</code> request. <code>CallerReference</code> can be any unique string, for example a date/time stamp.</p>
            hosted_zone_id (str, optional): <p>If you want to mark the delegation set for an existing hosted zone as reusable, the ID for that hosted zone.</p>

        Raises:
            capo_route_53.errors.delegation_set_already_created.DelegationSetAlreadyCreated: <p>A delegation set with the same owner and caller reference combination has already been created.</p>
            capo_route_53.errors.delegation_set_already_reusable.DelegationSetAlreadyReusable: <p>The specified delegation set has already been marked as reusable.</p>
            capo_route_53.errors.delegation_set_not_available.DelegationSetNotAvailable: <p>You can create a hosted zone that has the same name as an existing hosted zone (example.com is common), but there is a limit to the number of hosted zones that have the same name. If you get this error, Amazon Route 53 has reached that limit. If you own the domain name and Route 53 generates this error, contact Customer Support.</p>
            capo_route_53.errors.hosted_zone_not_found.HostedZoneNotFound: <p>The specified HostedZone can't be found.</p>
            capo_route_53.errors.invalid_argument.InvalidArgument: <p>Parameter name is not valid.</p>
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.limits_exceeded.LimitsExceeded: <p>This operation can't be completed because the current account has reached the limit on the resource you are trying to create. To request a higher limit, <a href="http://aws.amazon.com/route53-request">create a case</a> with the Amazon Web Services Support Center.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.create_reusable_delegation_set_request.CreateReusableDelegationSetRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.create_reusable_delegation_set_response.CreateReusableDelegationSetResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.create_reusable_delegation_set

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.create_reusable_delegation_set.async_create_reusable_delegation_set(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateReusableDelegationSet")
        )
        input_: capo_route_53.types.create_reusable_delegation_set_request.CreateReusableDelegationSetRequest = {
            "caller_reference": caller_reference
        }
        if hosted_zone_id is not None:
            input_["hosted_zone_id"] = hosted_zone_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_traffic_policy(
        self,
        *,
        name: "capo_route_53.types.traffic_policy_name.TrafficPolicyName",
        document: "capo_route_53.types.traffic_policy_document.TrafficPolicyDocument",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        comment: Optional[
            "capo_route_53.types.traffic_policy_comment.TrafficPolicyComment"
        ] = None,
    ) -> (
        "capo_route_53.types.create_traffic_policy_response.CreateTrafficPolicyResponse"
    ):
        """<p>Creates a traffic policy, which you use to create multiple DNS resource record sets for one domain name (such as example.com) or one subdomain name (such as www.example.com).</p>

        Args:
            name (str): <p>The name of the traffic policy.</p>
            document (str): <p>The definition of this traffic policy in JSON format. For more information, see <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/api-policies-traffic-policy-document-format.html">Traffic Policy Document Format</a>.</p>
            comment (str, optional): <p>(Optional) Any comments that you want to include about the traffic policy.</p>

        Raises:
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.invalid_traffic_policy_document.InvalidTrafficPolicyDocument: <p>The format of the traffic policy document that you specified in the <code>Document</code> element is not valid.</p>
            capo_route_53.errors.too_many_traffic_policies.TooManyTrafficPolicies: <p>This traffic policy can't be created because the current account has reached the limit on the number of traffic policies.</p> <p>For information about default limits, see <a href="https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/DNSLimitations.html">Limits</a> in the <i>Amazon Route 53 Developer Guide</i>.</p> <p>To get the current limit for an account, see <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_GetAccountLimit.html">GetAccountLimit</a>. </p> <p>To request a higher limit, <a href="http://aws.amazon.com/route53-request">create a case</a> with the Amazon Web Services Support Center.</p>
            capo_route_53.errors.traffic_policy_already_exists.TrafficPolicyAlreadyExists: <p>A traffic policy that has the same value for <code>Name</code> already exists.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.create_traffic_policy_request.CreateTrafficPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.create_traffic_policy_response.CreateTrafficPolicyResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.create_traffic_policy

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.create_traffic_policy.async_create_traffic_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateTrafficPolicy")
        )
        input_: capo_route_53.types.create_traffic_policy_request.CreateTrafficPolicyRequest = {
            "name": name,
            "document": document,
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

    async def create_traffic_policy_instance(
        self,
        *,
        hosted_zone_id: "capo_route_53.types.resource_id.ResourceId",
        name: "capo_route_53.types.dns_name.DNSName",
        ttl: "capo_route_53.types.ttl.TTL",
        traffic_policy_id: "capo_route_53.types.traffic_policy_id.TrafficPolicyId",
        traffic_policy_version: "capo_route_53.types.traffic_policy_version.TrafficPolicyVersion",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> "capo_route_53.types.create_traffic_policy_instance_response.CreateTrafficPolicyInstanceResponse":
        """<p>Creates resource record sets in a specified hosted zone based on the settings in a specified traffic policy version. In addition, <code>CreateTrafficPolicyInstance</code> associates the resource record sets with a specified domain name (such as example.com) or subdomain name (such as www.example.com). Amazon Route 53 responds to DNS queries for the domain or subdomain name by using the resource record sets that <code>CreateTrafficPolicyInstance</code> created.</p> <note> <p>After you submit an <code>CreateTrafficPolicyInstance</code> request, there's a brief delay while Amazon Route 53 creates the resource record sets that are specified in the traffic policy definition. Use <code>GetTrafficPolicyInstance</code> with the <code>id</code> of new traffic policy instance to confirm that the <code>CreateTrafficPolicyInstance</code> request completed successfully. For more information, see the <code>State</code> response element.</p> </note>

        Args:
            hosted_zone_id (str): <p>The ID of the hosted zone that you want Amazon Route 53 to create resource record sets in by using the configuration in a traffic policy.</p>
            name (str): <p>The domain name (such as example.com) or subdomain name (such as www.example.com) for which Amazon Route 53 responds to DNS queries by using the resource record sets that Route 53 creates for this traffic policy instance.</p>
            ttl (int): <p>(Optional) The TTL that you want Amazon Route 53 to assign to all of the resource record sets that it creates in the specified hosted zone.</p>
            traffic_policy_id (str): <p>The ID of the traffic policy that you want to use to create resource record sets in the specified hosted zone.</p>
            traffic_policy_version (int): <p>The version of the traffic policy that you want to use to create resource record sets in the specified hosted zone.</p>

        Raises:
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.no_such_hosted_zone.NoSuchHostedZone: <p>No hosted zone exists with the ID that you specified.</p>
            capo_route_53.errors.no_such_traffic_policy.NoSuchTrafficPolicy: <p>No traffic policy exists with the specified ID.</p>
            capo_route_53.errors.too_many_traffic_policy_instances.TooManyTrafficPolicyInstances: <p>This traffic policy instance can't be created because the current account has reached the limit on the number of traffic policy instances.</p> <p>For information about default limits, see <a href="https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/DNSLimitations.html">Limits</a> in the <i>Amazon Route 53 Developer Guide</i>.</p> <p>For information about how to get the current limit for an account, see <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_GetAccountLimit.html">GetAccountLimit</a>.</p> <p>To request a higher limit, <a href="http://aws.amazon.com/route53-request">create a case</a> with the Amazon Web Services Support Center.</p>
            capo_route_53.errors.traffic_policy_instance_already_exists.TrafficPolicyInstanceAlreadyExists: <p>There is already a traffic policy instance with the specified ID.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.create_traffic_policy_instance_request.CreateTrafficPolicyInstanceRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.create_traffic_policy_instance_response.CreateTrafficPolicyInstanceResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.create_traffic_policy_instance

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.create_traffic_policy_instance.async_create_traffic_policy_instance(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateTrafficPolicyInstance")
        )
        input_: capo_route_53.types.create_traffic_policy_instance_request.CreateTrafficPolicyInstanceRequest = {
            "hosted_zone_id": hosted_zone_id,
            "name": name,
            "ttl": ttl,
            "traffic_policy_id": traffic_policy_id,
            "traffic_policy_version": traffic_policy_version,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_traffic_policy_version(
        self,
        *,
        id: "capo_route_53.types.traffic_policy_id.TrafficPolicyId",
        document: "capo_route_53.types.traffic_policy_document.TrafficPolicyDocument",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        comment: Optional[
            "capo_route_53.types.traffic_policy_comment.TrafficPolicyComment"
        ] = None,
    ) -> "capo_route_53.types.create_traffic_policy_version_response.CreateTrafficPolicyVersionResponse":
        """<p>Creates a new version of an existing traffic policy. When you create a new version of a traffic policy, you specify the ID of the traffic policy that you want to update and a JSON-formatted document that describes the new version. You use traffic policies to create multiple DNS resource record sets for one domain name (such as example.com) or one subdomain name (such as www.example.com). You can create a maximum of 1000 versions of a traffic policy. If you reach the limit and need to create another version, you'll need to start a new traffic policy.</p>

        Args:
            id (str): <p>The ID of the traffic policy for which you want to create a new version.</p>
            document (str): <p>The definition of this version of the traffic policy, in JSON format. You specified the JSON in the <code>CreateTrafficPolicyVersion</code> request. For more information about the JSON format, see <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_CreateTrafficPolicy.html">CreateTrafficPolicy</a>.</p>
            comment (str, optional): <p>The comment that you specified in the <code>CreateTrafficPolicyVersion</code> request, if any.</p>

        Raises:
            capo_route_53.errors.concurrent_modification.ConcurrentModification: <p>Another user submitted a request to create, update, or delete the object at the same time that you did. Retry the request. </p>
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.invalid_traffic_policy_document.InvalidTrafficPolicyDocument: <p>The format of the traffic policy document that you specified in the <code>Document</code> element is not valid.</p>
            capo_route_53.errors.no_such_traffic_policy.NoSuchTrafficPolicy: <p>No traffic policy exists with the specified ID.</p>
            capo_route_53.errors.too_many_traffic_policy_versions_for_current_policy.TooManyTrafficPolicyVersionsForCurrentPolicy: <p>This traffic policy version can't be created because you've reached the limit of 1000 on the number of versions that you can create for the current traffic policy.</p> <p>To create more traffic policy versions, you can use <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_GetTrafficPolicy.html">GetTrafficPolicy</a> to get the traffic policy document for a specified traffic policy version, and then use <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_CreateTrafficPolicy.html">CreateTrafficPolicy</a> to create a new traffic policy using the traffic policy document.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.create_traffic_policy_version_request.CreateTrafficPolicyVersionRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.create_traffic_policy_version_response.CreateTrafficPolicyVersionResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.create_traffic_policy_version

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.create_traffic_policy_version.async_create_traffic_policy_version(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateTrafficPolicyVersion")
        )
        input_: capo_route_53.types.create_traffic_policy_version_request.CreateTrafficPolicyVersionRequest = {
            "id": id,
            "document": document,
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

    async def create_vpc_association_authorization(
        self,
        *,
        hosted_zone_id: "capo_route_53.types.resource_id.ResourceId",
        vpc: "capo_route_53.types.vpc.VPC",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> "capo_route_53.types.create_vpc_association_authorization_response.CreateVPCAssociationAuthorizationResponse":
        """<p>Authorizes the Amazon Web Services account that created a specified VPC to submit an <code>AssociateVPCWithHostedZone</code> request to associate the VPC with a specified hosted zone that was created by a different account. To submit a <code>CreateVPCAssociationAuthorization</code> request, you must use the account that created the hosted zone. After you authorize the association, use the account that created the VPC to submit an <code>AssociateVPCWithHostedZone</code> request.</p> <note> <p>If you want to associate multiple VPCs that you created by using one account with a hosted zone that you created by using a different account, you must submit one authorization request for each VPC.</p> </note>

        Args:
            hosted_zone_id (str): <p>The ID of the private hosted zone that you want to authorize associating a VPC with.</p>
            vpc (capo_route_53.types.vpc.VPC): <p>A complex type that contains the VPC ID and region for the VPC that you want to authorize associating with your hosted zone.</p>

        Raises:
            capo_route_53.errors.concurrent_modification.ConcurrentModification: <p>Another user submitted a request to create, update, or delete the object at the same time that you did. Retry the request. </p>
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.invalid_vpc_id.InvalidVPCId: <p>The VPC ID that you specified either isn't a valid ID or the current account is not authorized to access this VPC.</p>
            capo_route_53.errors.no_such_hosted_zone.NoSuchHostedZone: <p>No hosted zone exists with the ID that you specified.</p>
            capo_route_53.errors.too_many_vpc_association_authorizations.TooManyVPCAssociationAuthorizations: <p>You've created the maximum number of authorizations that can be created for the specified hosted zone. To authorize another VPC to be associated with the hosted zone, submit a <code>DeleteVPCAssociationAuthorization</code> request to remove an existing authorization. To get a list of existing authorizations, submit a <code>ListVPCAssociationAuthorizations</code> request.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.create_vpc_association_authorization_request.CreateVPCAssociationAuthorizationRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.create_vpc_association_authorization_response.CreateVPCAssociationAuthorizationResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.create_vpc_association_authorization

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.create_vpc_association_authorization.async_create_vpc_association_authorization(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateVPCAssociationAuthorization")
        )
        input_: capo_route_53.types.create_vpc_association_authorization_request.CreateVPCAssociationAuthorizationRequest = {
            "hosted_zone_id": hosted_zone_id,
            "vpc": vpc,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def deactivate_key_signing_key(
        self,
        *,
        hosted_zone_id: "capo_route_53.types.resource_id.ResourceId",
        name: "capo_route_53.types.signing_key_name.SigningKeyName",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> "capo_route_53.types.deactivate_key_signing_key_response.DeactivateKeySigningKeyResponse":
        """<p>Deactivates a key-signing key (KSK) so that it will not be used for signing by DNSSEC. This operation changes the KSK status to <code>INACTIVE</code>.</p>

        Args:
            hosted_zone_id (str): <p>A unique string used to identify a hosted zone.</p>
            name (str): <p>A string used to identify a key-signing key (KSK).</p>

        Raises:
            capo_route_53.errors.concurrent_modification.ConcurrentModification: <p>Another user submitted a request to create, update, or delete the object at the same time that you did. Retry the request. </p>
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.invalid_key_signing_key_status.InvalidKeySigningKeyStatus: <p>The key-signing key (KSK) status isn't valid or another KSK has the status <code>INTERNAL_FAILURE</code>.</p>
            capo_route_53.errors.invalid_signing_status.InvalidSigningStatus: <p>Your hosted zone status isn't valid for this operation. In the hosted zone, change the status to enable <code>DNSSEC</code> or disable <code>DNSSEC</code>.</p>
            capo_route_53.errors.key_signing_key_in_parent_ds_record.KeySigningKeyInParentDSRecord: <p>The key-signing key (KSK) is specified in a parent DS record.</p>
            capo_route_53.errors.key_signing_key_in_use.KeySigningKeyInUse: <p>The key-signing key (KSK) that you specified can't be deactivated because it's the only KSK for a currently-enabled DNSSEC. Disable DNSSEC signing, or add or enable another KSK.</p>
            capo_route_53.errors.no_such_key_signing_key.NoSuchKeySigningKey: <p>The specified key-signing key (KSK) doesn't exist.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.deactivate_key_signing_key_request.DeactivateKeySigningKeyRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.deactivate_key_signing_key_response.DeactivateKeySigningKeyResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.deactivate_key_signing_key

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.deactivate_key_signing_key.async_deactivate_key_signing_key(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeactivateKeySigningKey")
        )
        input_: capo_route_53.types.deactivate_key_signing_key_request.DeactivateKeySigningKeyRequest = {
            "hosted_zone_id": hosted_zone_id,
            "name": name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_cidr_collection(
        self,
        *,
        id: "capo_route_53.types.uuid.UUID",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> "capo_route_53.types.delete_cidr_collection_response.DeleteCidrCollectionResponse":
        """<p>Deletes a CIDR collection in the current Amazon Web Services account. The collection must be empty before it can be deleted.</p>

        Args:
            id (str): <p>The UUID of the collection to delete.</p>

        Raises:
            capo_route_53.errors.cidr_collection_in_use_exception.CidrCollectionInUseException: <p>This CIDR collection is in use, and isn't empty.</p>
            capo_route_53.errors.concurrent_modification.ConcurrentModification: <p>Another user submitted a request to create, update, or delete the object at the same time that you did. Retry the request. </p>
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.no_such_cidr_collection_exception.NoSuchCidrCollectionException: <p>The CIDR collection you specified, doesn't exist.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.delete_cidr_collection_request.DeleteCidrCollectionRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.delete_cidr_collection_response.DeleteCidrCollectionResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.delete_cidr_collection

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.delete_cidr_collection.async_delete_cidr_collection(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteCidrCollection")
        )
        input_: capo_route_53.types.delete_cidr_collection_request.DeleteCidrCollectionRequest = {
            "id": id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_health_check(
        self,
        *,
        health_check_id: "capo_route_53.types.health_check_id.HealthCheckId",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> "capo_route_53.types.delete_health_check_response.DeleteHealthCheckResponse":
        """<p>Deletes a health check.</p> <important> <p>Amazon Route 53 does not prevent you from deleting a health check even if the health check is associated with one or more resource record sets. If you delete a health check and you don't update the associated resource record sets, the future status of the health check can't be predicted and may change. This will affect the routing of DNS queries for your DNS failover configuration. For more information, see <a href="https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/health-checks-creating-deleting.html#health-checks-deleting.html">Replacing and Deleting Health Checks</a> in the <i>Amazon Route 53 Developer Guide</i>.</p> </important> <p>If you're using Cloud Map and you configured Cloud Map to create a Route 53 health check when you register an instance, you can't use the Route 53 <code>DeleteHealthCheck</code> command to delete the health check. The health check is deleted automatically when you deregister the instance; there can be a delay of several hours before the health check is deleted from Route 53. </p>

        Args:
            health_check_id (str): <p>The ID of the health check that you want to delete.</p>

        Raises:
            capo_route_53.errors.health_check_in_use.HealthCheckInUse: <p>This error code is not in use.</p>
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.no_such_health_check.NoSuchHealthCheck: <p>No health check exists with the specified ID.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.delete_health_check_request.DeleteHealthCheckRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.delete_health_check_response.DeleteHealthCheckResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.delete_health_check

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.delete_health_check.async_delete_health_check(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteHealthCheck")
        )
        input_: capo_route_53.types.delete_health_check_request.DeleteHealthCheckRequest = {
            "health_check_id": health_check_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_health_check_source(
        self,
        *,
        health_check_source_id: "capo_route_53.types.health_check_source_id.HealthCheckSourceId",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> "capo_route_53.types.delete_health_check_source_response.DeleteHealthCheckSourceResponse":
        """<p>Deletes a health check source. Before you delete a health check source, delete or update any health checks that reference it. Otherwise, the request fails with <code>InvalidInput</code>. The request also fails with <code>InvalidInput</code> if the status of the health check source is <code>CREATE_PENDING</code> or <code>CREATE_IN_PROGRESS</code>. Wait until the status is <code>CREATE_COMPLETED</code> or <code>CREATE_FAILED</code>, and then try again.</p> <p>Route 53 deletes a health check source asynchronously, and the initial <code>HealthCheckSourceStatus</code> is <code>DELETE_PENDING</code>. Call <code>GetHealthCheckSource</code> to track progress. After the deletion completes, <code>GetHealthCheckSource</code> returns <code>NoSuchHealthCheckSource</code> and the health check source no longer appears in the results of <code>ListHealthCheckSources</code>. If you delete a health check source that is already deleted, the request fails with <code>NoSuchHealthCheckSource</code>.</p> <p>To use this operation, you must have the <code>route53:DeleteHealthCheckSource</code> permission. You must also have permission to create a service-linked role.</p>

        Args:
            health_check_source_id (str): <p>The ID of the health check source that you want to delete.</p>

        Raises:
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.no_such_health_check_source.NoSuchHealthCheckSource: <p>No health check source exists with the specified ID. Verify that the ID is correct and that the health check source hasn't been deleted.</p>
            capo_route_53.errors.prior_request_not_complete.PriorRequestNotComplete: <p>If Amazon Route 53 can't process a request before the next request arrives, it will reject subsequent requests for the same hosted zone and return an <code>HTTP 400 error</code> (<code>Bad request</code>). If Route 53 returns this error repeatedly for the same request, we recommend that you wait, in intervals of increasing duration, before you try the request again.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.delete_health_check_source_request.DeleteHealthCheckSourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.delete_health_check_source_response.DeleteHealthCheckSourceResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.delete_health_check_source

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.delete_health_check_source.async_delete_health_check_source(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteHealthCheckSource")
        )
        input_: capo_route_53.types.delete_health_check_source_request.DeleteHealthCheckSourceRequest = {
            "health_check_source_id": health_check_source_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_hosted_zone(
        self,
        *,
        id: "capo_route_53.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> "capo_route_53.types.delete_hosted_zone_response.DeleteHostedZoneResponse":
        """<p>Deletes a hosted zone.</p> <p>If the hosted zone was created by another service, such as Cloud Map, see <a href="https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/DeleteHostedZone.html#delete-public-hosted-zone-created-by-another-service">Deleting Public Hosted Zones That Were Created by Another Service</a> in the <i>Amazon Route 53 Developer Guide</i> for information about how to delete it. (The process is the same for public and private hosted zones that were created by another service.)</p> <p>If you want to keep your domain registration but you want to stop routing internet traffic to your website or web application, we recommend that you delete resource record sets in the hosted zone instead of deleting the hosted zone.</p> <important> <p>If you delete a hosted zone, you can't undelete it. You must create a new hosted zone and update the name servers for your domain registration, which can require up to 48 hours to take effect. (If you delegated responsibility for a subdomain to a hosted zone and you delete the child hosted zone, you must update the name servers in the parent hosted zone.) In addition, if you delete a hosted zone, someone could hijack the domain and route traffic to their own resources using your domain name.</p> </important> <p>If you want to avoid the monthly charge for the hosted zone, you can transfer DNS service for the domain to a free DNS service. When you transfer DNS service, you have to update the name servers for the domain registration. If the domain is registered with Route 53, see <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_UpdateDomainNameservers.html">UpdateDomainNameservers</a> for information about how to replace Route 53 name servers with name servers for the new DNS service. If the domain is registered with another registrar, use the method provided by the registrar to update name servers for the domain registration. For more information, perform an internet search on "free DNS service."</p> <p>You can delete a hosted zone only if it contains only the default SOA and NS records and has DNSSEC signing disabled. If the hosted zone contains other records or has DNSSEC enabled, you must delete the records and disable DNSSEC before deletion. Attempting to delete a hosted zone with additional records or DNSSEC enabled returns a <code>HostedZoneNotEmpty</code> error. For information about deleting records, see <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_ChangeResourceRecordSets.html">ChangeResourceRecordSets</a>. </p> <p>You also can't delete a hosted zone that has resource record set protections. To see the protections in a hosted zone, use <code>ListResourceRecordSetProtections</code>. To delete them, use <code>DeleteResourceRecordSetProtections</code>.</p> <p>To verify that the hosted zone has been deleted, do one of the following:</p> <ul> <li> <p>Use the <code>GetHostedZone</code> action to request information about the hosted zone.</p> </li> <li> <p>Use the <code>ListHostedZones</code> action to get a list of the hosted zones associated with the current Amazon Web Services account.</p> </li> </ul>

        Args:
            id (str): <p>The ID of the hosted zone you want to delete.</p>

        Raises:
            capo_route_53.errors.hosted_zone_not_empty.HostedZoneNotEmpty: <p>The hosted zone contains resource records that are not SOA or NS records.</p>
            capo_route_53.errors.invalid_domain_name.InvalidDomainName: <p>The specified domain name is not valid.</p>
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.no_such_hosted_zone.NoSuchHostedZone: <p>No hosted zone exists with the ID that you specified.</p>
            capo_route_53.errors.prior_request_not_complete.PriorRequestNotComplete: <p>If Amazon Route 53 can't process a request before the next request arrives, it will reject subsequent requests for the same hosted zone and return an <code>HTTP 400 error</code> (<code>Bad request</code>). If Route 53 returns this error repeatedly for the same request, we recommend that you wait, in intervals of increasing duration, before you try the request again.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.delete_hosted_zone_request.DeleteHostedZoneRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.delete_hosted_zone_response.DeleteHostedZoneResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.delete_hosted_zone

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.delete_hosted_zone.async_delete_hosted_zone(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteHostedZone")
        )
        input_: capo_route_53.types.delete_hosted_zone_request.DeleteHostedZoneRequest = {
            "id": id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_key_signing_key(
        self,
        *,
        hosted_zone_id: "capo_route_53.types.resource_id.ResourceId",
        name: "capo_route_53.types.signing_key_name.SigningKeyName",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> "capo_route_53.types.delete_key_signing_key_response.DeleteKeySigningKeyResponse":
        """<p>Deletes a key-signing key (KSK). Before you can delete a KSK, you must deactivate it. The KSK must be deactivated before you can delete it regardless of whether the hosted zone is enabled for DNSSEC signing.</p> <p>You can use <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_DeactivateKeySigningKey.html">DeactivateKeySigningKey</a> to deactivate the key before you delete it.</p> <p>Use <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_GetDNSSEC.html">GetDNSSEC</a> to verify that the KSK is in an <code>INACTIVE</code> status.</p>

        Args:
            hosted_zone_id (str): <p>A unique string used to identify a hosted zone.</p>
            name (str): <p>A string used to identify a key-signing key (KSK).</p>

        Raises:
            capo_route_53.errors.concurrent_modification.ConcurrentModification: <p>Another user submitted a request to create, update, or delete the object at the same time that you did. Retry the request. </p>
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.invalid_key_signing_key_status.InvalidKeySigningKeyStatus: <p>The key-signing key (KSK) status isn't valid or another KSK has the status <code>INTERNAL_FAILURE</code>.</p>
            capo_route_53.errors.invalid_kms_arn.InvalidKMSArn: <p>The KeyManagementServiceArn that you specified isn't valid to use with DNSSEC signing.</p>
            capo_route_53.errors.invalid_signing_status.InvalidSigningStatus: <p>Your hosted zone status isn't valid for this operation. In the hosted zone, change the status to enable <code>DNSSEC</code> or disable <code>DNSSEC</code>.</p>
            capo_route_53.errors.no_such_key_signing_key.NoSuchKeySigningKey: <p>The specified key-signing key (KSK) doesn't exist.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.delete_key_signing_key_request.DeleteKeySigningKeyRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.delete_key_signing_key_response.DeleteKeySigningKeyResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.delete_key_signing_key

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.delete_key_signing_key.async_delete_key_signing_key(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteKeySigningKey")
        )
        input_: capo_route_53.types.delete_key_signing_key_request.DeleteKeySigningKeyRequest = {
            "hosted_zone_id": hosted_zone_id,
            "name": name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_query_logging_config(
        self,
        *,
        id: "capo_route_53.types.query_logging_config_id.QueryLoggingConfigId",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> "capo_route_53.types.delete_query_logging_config_response.DeleteQueryLoggingConfigResponse":
        """<p>Deletes a configuration for DNS query logging. If you delete a configuration, Amazon Route 53 stops sending query logs to CloudWatch Logs. Route 53 doesn't delete any logs that are already in CloudWatch Logs.</p> <p>For more information about DNS query logs, see <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_CreateQueryLoggingConfig.html">CreateQueryLoggingConfig</a>.</p>

        Args:
            id (str): <p>The ID of the configuration that you want to delete. </p>

        Raises:
            capo_route_53.errors.concurrent_modification.ConcurrentModification: <p>Another user submitted a request to create, update, or delete the object at the same time that you did. Retry the request. </p>
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.no_such_query_logging_config.NoSuchQueryLoggingConfig: <p>There is no DNS query logging configuration with the specified ID.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.delete_query_logging_config_request.DeleteQueryLoggingConfigRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.delete_query_logging_config_response.DeleteQueryLoggingConfigResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.delete_query_logging_config

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.delete_query_logging_config.async_delete_query_logging_config(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteQueryLoggingConfig")
        )
        input_: capo_route_53.types.delete_query_logging_config_request.DeleteQueryLoggingConfigRequest = {
            "id": id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_resource_record_set_protections(
        self,
        *,
        hosted_zone_id: "capo_route_53.types.resource_id.ResourceId",
        protections: "capo_route_53.types.resource_record_set_protection_key_batch.ResourceRecordSetProtectionKeyBatch",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> "capo_route_53.types.delete_resource_record_set_protections_response.DeleteResourceRecordSetProtectionsResponse":
        """<p>Deletes one or more resource record set protections from a hosted zone. After a protection is deleted, you can change the resource record sets that have that name and type by using <code>ChangeResourceRecordSets</code>.</p> <p>The request is atomic. Route 53 either deletes all of the protections in the request or none of them. If one or more entries fail, for example because no protection exists for the specified name and type, Route 53 returns an <code>InvalidResourceRecordSetProtectionBatch</code> error that lists the failing entries and the reason that each one failed.</p> <p>You can specify up to 100 protections in one request.</p>

        Args:
            hosted_zone_id (str): <p>The ID of the hosted zone that contains the protections that you want to delete.</p>
            protections (list[capo_route_53.types.resource_record_set_protection_key.ResourceRecordSetProtectionKey]): <p>The name and type of each protection to delete. The list must contain at least one entry and can contain up to 100 entries. Each name and type can appear only once in the list.</p>

        Raises:
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.invalid_resource_record_set_protection_batch.InvalidResourceRecordSetProtectionBatch: <p>One or more entries in the request couldn't be processed, so Route 53 didn't create or delete any of the protections in the request. The <code>Errors</code> element lists the failing entries and the reason that each one failed.</p>
            capo_route_53.errors.no_such_hosted_zone.NoSuchHostedZone: <p>No hosted zone exists with the ID that you specified.</p>
            capo_route_53.errors.prior_request_not_complete.PriorRequestNotComplete: <p>If Amazon Route 53 can't process a request before the next request arrives, it will reject subsequent requests for the same hosted zone and return an <code>HTTP 400 error</code> (<code>Bad request</code>). If Route 53 returns this error repeatedly for the same request, we recommend that you wait, in intervals of increasing duration, before you try the request again.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.delete_resource_record_set_protections_request.DeleteResourceRecordSetProtectionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.delete_resource_record_set_protections_response.DeleteResourceRecordSetProtectionsResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.delete_resource_record_set_protections

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.delete_resource_record_set_protections.async_delete_resource_record_set_protections(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteResourceRecordSetProtections")
        )
        input_: capo_route_53.types.delete_resource_record_set_protections_request.DeleteResourceRecordSetProtectionsRequest = {
            "hosted_zone_id": hosted_zone_id,
            "protections": protections,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_reusable_delegation_set(
        self,
        *,
        id: "capo_route_53.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> "capo_route_53.types.delete_reusable_delegation_set_response.DeleteReusableDelegationSetResponse":
        """<p>Deletes a reusable delegation set.</p> <important> <p>You can delete a reusable delegation set only if it isn't associated with any hosted zones.</p> </important> <p>To verify that the reusable delegation set is not associated with any hosted zones, submit a <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_GetReusableDelegationSet.html">GetReusableDelegationSet</a> request and specify the ID of the reusable delegation set that you want to delete.</p>

        Args:
            id (str): <p>The ID of the reusable delegation set that you want to delete.</p>

        Raises:
            capo_route_53.errors.delegation_set_in_use.DelegationSetInUse: <p>The specified delegation contains associated hosted zones which must be deleted before the reusable delegation set can be deleted.</p>
            capo_route_53.errors.delegation_set_not_reusable.DelegationSetNotReusable: <p>A reusable delegation set with the specified ID does not exist.</p>
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.no_such_delegation_set.NoSuchDelegationSet: <p>A reusable delegation set with the specified ID does not exist.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.delete_reusable_delegation_set_request.DeleteReusableDelegationSetRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.delete_reusable_delegation_set_response.DeleteReusableDelegationSetResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.delete_reusable_delegation_set

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.delete_reusable_delegation_set.async_delete_reusable_delegation_set(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteReusableDelegationSet")
        )
        input_: capo_route_53.types.delete_reusable_delegation_set_request.DeleteReusableDelegationSetRequest = {
            "id": id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_traffic_policy(
        self,
        *,
        id: "capo_route_53.types.traffic_policy_id.TrafficPolicyId",
        version: "capo_route_53.types.traffic_policy_version.TrafficPolicyVersion",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> (
        "capo_route_53.types.delete_traffic_policy_response.DeleteTrafficPolicyResponse"
    ):
        """<p>Deletes a traffic policy.</p> <p>When you delete a traffic policy, Route 53 sets a flag on the policy to indicate that it has been deleted. However, Route 53 never fully deletes the traffic policy. Note the following:</p> <ul> <li> <p>Deleted traffic policies aren't listed if you run <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_ListTrafficPolicies.html">ListTrafficPolicies</a>.</p> </li> <li> <p> There's no way to get a list of deleted policies.</p> </li> <li> <p>If you retain the ID of the policy, you can get information about the policy, including the traffic policy document, by running <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_GetTrafficPolicy.html">GetTrafficPolicy</a>.</p> </li> </ul>

        Args:
            id (str): <p>The ID of the traffic policy that you want to delete.</p>
            version (int): <p>The version number of the traffic policy that you want to delete.</p>

        Raises:
            capo_route_53.errors.concurrent_modification.ConcurrentModification: <p>Another user submitted a request to create, update, or delete the object at the same time that you did. Retry the request. </p>
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.no_such_traffic_policy.NoSuchTrafficPolicy: <p>No traffic policy exists with the specified ID.</p>
            capo_route_53.errors.traffic_policy_in_use.TrafficPolicyInUse: <p>One or more traffic policy instances were created by using the specified traffic policy.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.delete_traffic_policy_request.DeleteTrafficPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.delete_traffic_policy_response.DeleteTrafficPolicyResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.delete_traffic_policy

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.delete_traffic_policy.async_delete_traffic_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteTrafficPolicy")
        )
        input_: capo_route_53.types.delete_traffic_policy_request.DeleteTrafficPolicyRequest = {
            "id": id,
            "version": version,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_traffic_policy_instance(
        self,
        *,
        id: "capo_route_53.types.traffic_policy_instance_id.TrafficPolicyInstanceId",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> "capo_route_53.types.delete_traffic_policy_instance_response.DeleteTrafficPolicyInstanceResponse":
        """<p>Deletes a traffic policy instance and all of the resource record sets that Amazon Route 53 created when you created the instance.</p> <note> <p>In the Route 53 console, traffic policy instances are known as policy records.</p> </note>

        Args:
            id (str): <p>The ID of the traffic policy instance that you want to delete. </p> <important> <p>When you delete a traffic policy instance, Amazon Route 53 also deletes all of the resource record sets that were created when you created the traffic policy instance.</p> </important>

        Raises:
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.no_such_traffic_policy_instance.NoSuchTrafficPolicyInstance: <p>No traffic policy instance exists with the specified ID.</p>
            capo_route_53.errors.prior_request_not_complete.PriorRequestNotComplete: <p>If Amazon Route 53 can't process a request before the next request arrives, it will reject subsequent requests for the same hosted zone and return an <code>HTTP 400 error</code> (<code>Bad request</code>). If Route 53 returns this error repeatedly for the same request, we recommend that you wait, in intervals of increasing duration, before you try the request again.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.delete_traffic_policy_instance_request.DeleteTrafficPolicyInstanceRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.delete_traffic_policy_instance_response.DeleteTrafficPolicyInstanceResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.delete_traffic_policy_instance

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.delete_traffic_policy_instance.async_delete_traffic_policy_instance(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteTrafficPolicyInstance")
        )
        input_: capo_route_53.types.delete_traffic_policy_instance_request.DeleteTrafficPolicyInstanceRequest = {
            "id": id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_vpc_association_authorization(
        self,
        *,
        hosted_zone_id: "capo_route_53.types.resource_id.ResourceId",
        vpc: "capo_route_53.types.vpc.VPC",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> "capo_route_53.types.delete_vpc_association_authorization_response.DeleteVPCAssociationAuthorizationResponse":
        """<p>Removes authorization to submit an <code>AssociateVPCWithHostedZone</code> request to associate a specified VPC with a hosted zone that was created by a different account. You must use the account that created the hosted zone to submit a <code>DeleteVPCAssociationAuthorization</code> request.</p> <important> <p>Sending this request only prevents the Amazon Web Services account that created the VPC from associating the VPC with the Amazon Route 53 hosted zone in the future. If the VPC is already associated with the hosted zone, <code>DeleteVPCAssociationAuthorization</code> won't disassociate the VPC from the hosted zone. If you want to delete an existing association, use <code>DisassociateVPCFromHostedZone</code>.</p> </important>

        Args:
            hosted_zone_id (str): <p>When removing authorization to associate a VPC that was created by one Amazon Web Services account with a hosted zone that was created with a different Amazon Web Services account, the ID of the hosted zone.</p>
            vpc (capo_route_53.types.vpc.VPC): <p>When removing authorization to associate a VPC that was created by one Amazon Web Services account with a hosted zone that was created with a different Amazon Web Services account, a complex type that includes the ID and region of the VPC.</p>

        Raises:
            capo_route_53.errors.concurrent_modification.ConcurrentModification: <p>Another user submitted a request to create, update, or delete the object at the same time that you did. Retry the request. </p>
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.invalid_vpc_id.InvalidVPCId: <p>The VPC ID that you specified either isn't a valid ID or the current account is not authorized to access this VPC.</p>
            capo_route_53.errors.no_such_hosted_zone.NoSuchHostedZone: <p>No hosted zone exists with the ID that you specified.</p>
            capo_route_53.errors.vpc_association_authorization_not_found.VPCAssociationAuthorizationNotFound: <p>The VPC that you specified is not authorized to be associated with the hosted zone.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.delete_vpc_association_authorization_request.DeleteVPCAssociationAuthorizationRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.delete_vpc_association_authorization_response.DeleteVPCAssociationAuthorizationResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.delete_vpc_association_authorization

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.delete_vpc_association_authorization.async_delete_vpc_association_authorization(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteVPCAssociationAuthorization")
        )
        input_: capo_route_53.types.delete_vpc_association_authorization_request.DeleteVPCAssociationAuthorizationRequest = {
            "hosted_zone_id": hosted_zone_id,
            "vpc": vpc,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disable_hosted_zone_dnssec(
        self,
        *,
        hosted_zone_id: "capo_route_53.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> "capo_route_53.types.disable_hosted_zone_dnssec_response.DisableHostedZoneDNSSECResponse":
        """<p>Disables DNSSEC signing in a specific hosted zone. This action does not deactivate any key-signing keys (KSKs) that are active in the hosted zone.</p>

        Args:
            hosted_zone_id (str): <p>A unique string used to identify a hosted zone.</p>

        Raises:
            capo_route_53.errors.concurrent_modification.ConcurrentModification: <p>Another user submitted a request to create, update, or delete the object at the same time that you did. Retry the request. </p>
            capo_route_53.errors.dnssec_not_found.DNSSECNotFound: <p>The hosted zone doesn't have any DNSSEC resources.</p>
            capo_route_53.errors.invalid_argument.InvalidArgument: <p>Parameter name is not valid.</p>
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.invalid_key_signing_key_status.InvalidKeySigningKeyStatus: <p>The key-signing key (KSK) status isn't valid or another KSK has the status <code>INTERNAL_FAILURE</code>.</p>
            capo_route_53.errors.invalid_kms_arn.InvalidKMSArn: <p>The KeyManagementServiceArn that you specified isn't valid to use with DNSSEC signing.</p>
            capo_route_53.errors.key_signing_key_in_parent_ds_record.KeySigningKeyInParentDSRecord: <p>The key-signing key (KSK) is specified in a parent DS record.</p>
            capo_route_53.errors.no_such_hosted_zone.NoSuchHostedZone: <p>No hosted zone exists with the ID that you specified.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.disable_hosted_zone_dnssec_request.DisableHostedZoneDNSSECRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.disable_hosted_zone_dnssec_response.DisableHostedZoneDNSSECResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.disable_hosted_zone_dnssec

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.disable_hosted_zone_dnssec.async_disable_hosted_zone_dnssec(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisableHostedZoneDNSSEC")
        )
        input_: capo_route_53.types.disable_hosted_zone_dnssec_request.DisableHostedZoneDNSSECRequest = {
            "hosted_zone_id": hosted_zone_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disassociate_vpc_from_hosted_zone(
        self,
        *,
        hosted_zone_id: "capo_route_53.types.resource_id.ResourceId",
        vpc: "capo_route_53.types.vpc.VPC",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        comment: Optional[
            "capo_route_53.types.disassociate_vpc_comment.DisassociateVPCComment"
        ] = None,
    ) -> "capo_route_53.types.disassociate_vpc_from_hosted_zone_response.DisassociateVPCFromHostedZoneResponse":
        """<p>Disassociates an Amazon Virtual Private Cloud (Amazon VPC) from an Amazon Route 53 private hosted zone. Note the following:</p> <ul> <li> <p>You can't disassociate the last Amazon VPC from a private hosted zone.</p> </li> <li> <p>You can't convert a private hosted zone into a public hosted zone.</p> </li> <li> <p>You can submit a <code>DisassociateVPCFromHostedZone</code> request using either the account that created the hosted zone or the account that created the Amazon VPC.</p> </li> <li> <p>Some services, such as Cloud Map and Amazon Elastic File System (Amazon EFS) automatically create hosted zones and associate VPCs with the hosted zones. A service can create a hosted zone using your account or using its own account. You can disassociate a VPC from a hosted zone only if the service created the hosted zone using your account.</p> <p>When you run <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_ListHostedZonesByVPC.html">DisassociateVPCFromHostedZone</a>, if the hosted zone has a value for <code>OwningAccount</code>, you can use <code>DisassociateVPCFromHostedZone</code>. If the hosted zone has a value for <code>OwningService</code>, you can't use <code>DisassociateVPCFromHostedZone</code>.</p> </li> </ul> <note> <p>When revoking access, the hosted zone and the Amazon VPC must belong to the same partition. A partition is a group of Amazon Web Services Regions. Each Amazon Web Services account is scoped to one partition.</p> <p>The following are the supported partitions:</p> <ul> <li> <p> <code>aws</code> - Amazon Web Services Regions</p> </li> <li> <p> <code>aws-cn</code> - China Regions</p> </li> <li> <p> <code>aws-us-gov</code> - Amazon Web Services GovCloud (US) Region</p> </li> </ul> <p>For more information, see <a href="https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html">Access Management</a> in the <i>Amazon Web Services General Reference</i>.</p> </note>

        Args:
            hosted_zone_id (str): <p>The ID of the private hosted zone that you want to disassociate a VPC from.</p>
            vpc (capo_route_53.types.vpc.VPC): <p>A complex type that contains information about the VPC that you're disassociating from the specified hosted zone.</p>
            comment (str, optional): <p> <i>Optional:</i> A comment about the disassociation request.</p>

        Raises:
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.invalid_vpc_id.InvalidVPCId: <p>The VPC ID that you specified either isn't a valid ID or the current account is not authorized to access this VPC.</p>
            capo_route_53.errors.last_vpc_association.LastVPCAssociation: <p>The VPC that you're trying to disassociate from the private hosted zone is the last VPC that is associated with the hosted zone. Amazon Route 53 doesn't support disassociating the last VPC from a hosted zone.</p>
            capo_route_53.errors.no_such_hosted_zone.NoSuchHostedZone: <p>No hosted zone exists with the ID that you specified.</p>
            capo_route_53.errors.vpc_association_not_found.VPCAssociationNotFound: <p>The specified VPC and hosted zone are not currently associated.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.disassociate_vpc_from_hosted_zone_request.DisassociateVPCFromHostedZoneRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.disassociate_vpc_from_hosted_zone_response.DisassociateVPCFromHostedZoneResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.disassociate_vpc_from_hosted_zone

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.disassociate_vpc_from_hosted_zone.async_disassociate_vpc_from_hosted_zone(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateVPCFromHostedZone")
        )
        input_: capo_route_53.types.disassociate_vpc_from_hosted_zone_request.DisassociateVPCFromHostedZoneRequest = {
            "hosted_zone_id": hosted_zone_id,
            "vpc": vpc,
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

    async def enable_hosted_zone_dnssec(
        self,
        *,
        hosted_zone_id: "capo_route_53.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> "capo_route_53.types.enable_hosted_zone_dnssec_response.EnableHostedZoneDNSSECResponse":
        """<p>Enables DNSSEC signing in a specific hosted zone.</p>

        Args:
            hosted_zone_id (str): <p>A unique string used to identify a hosted zone.</p>

        Raises:
            capo_route_53.errors.concurrent_modification.ConcurrentModification: <p>Another user submitted a request to create, update, or delete the object at the same time that you did. Retry the request. </p>
            capo_route_53.errors.dnssec_not_found.DNSSECNotFound: <p>The hosted zone doesn't have any DNSSEC resources.</p>
            capo_route_53.errors.hosted_zone_partially_delegated.HostedZonePartiallyDelegated: <p>The hosted zone nameservers don't match the parent nameservers. The hosted zone and parent must have the same nameservers.</p>
            capo_route_53.errors.invalid_argument.InvalidArgument: <p>Parameter name is not valid.</p>
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.invalid_key_signing_key_status.InvalidKeySigningKeyStatus: <p>The key-signing key (KSK) status isn't valid or another KSK has the status <code>INTERNAL_FAILURE</code>.</p>
            capo_route_53.errors.invalid_kms_arn.InvalidKMSArn: <p>The KeyManagementServiceArn that you specified isn't valid to use with DNSSEC signing.</p>
            capo_route_53.errors.key_signing_key_with_active_status_not_found.KeySigningKeyWithActiveStatusNotFound: <p>A key-signing key (KSK) with <code>ACTIVE</code> status wasn't found.</p>
            capo_route_53.errors.no_such_hosted_zone.NoSuchHostedZone: <p>No hosted zone exists with the ID that you specified.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.enable_hosted_zone_dnssec_request.EnableHostedZoneDNSSECRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.enable_hosted_zone_dnssec_response.EnableHostedZoneDNSSECResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.enable_hosted_zone_dnssec

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.enable_hosted_zone_dnssec.async_enable_hosted_zone_dnssec(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("EnableHostedZoneDNSSEC")
        )
        input_: capo_route_53.types.enable_hosted_zone_dnssec_request.EnableHostedZoneDNSSECRequest = {
            "hosted_zone_id": hosted_zone_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_account_limit(
        self,
        *,
        type: "capo_route_53.types.account_limit_type.AccountLimitType",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> "capo_route_53.types.get_account_limit_response.GetAccountLimitResponse":
        """<p>Gets the specified limit for the current account, for example, the maximum number of health checks that you can create using the account.</p> <p>For the default limit, see <a href="https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/DNSLimitations.html">Limits</a> in the <i>Amazon Route 53 Developer Guide</i>. To request a higher limit, <a href="https://console.aws.amazon.com/support/home#/case/create?issueType=service-limit-increase&limitType=service-code-route53">open a case</a>.</p> <note> <p>You can also view account limits in Amazon Web Services Trusted Advisor. Sign in to the Amazon Web Services Management Console and open the Trusted Advisor console at <a href="https://console.aws.amazon.com/trustedadvisor">https://console.aws.amazon.com/trustedadvisor/</a>. Then choose <b>Service limits</b> in the navigation pane.</p> </note>

        Args:
            type (capo_route_53.types.account_limit_type.AccountLimitType): <p>The limit that you want to get. Valid values include the following:</p> <ul> <li> <p> <b>MAX_HEALTH_CHECKS_BY_OWNER</b>: The maximum number of health checks that you can create using the current account.</p> </li> <li> <p> <b>MAX_HEALTH_CHECK_SOURCES_BY_OWNER</b>: The maximum number of health check sources that you can create using the current account.</p> </li> <li> <p> <b>MAX_HOSTED_ZONES_BY_OWNER</b>: The maximum number of hosted zones that you can create using the current account.</p> </li> <li> <p> <b>MAX_REUSABLE_DELEGATION_SETS_BY_OWNER</b>: The maximum number of reusable delegation sets that you can create using the current account.</p> </li> <li> <p> <b>MAX_TRAFFIC_POLICIES_BY_OWNER</b>: The maximum number of traffic policies that you can create using the current account.</p> </li> <li> <p> <b>MAX_TRAFFIC_POLICY_INSTANCES_BY_OWNER</b>: The maximum number of traffic policy instances that you can create using the current account. (Traffic policy instances are referred to as traffic flow policy records in the Amazon Route 53 console.)</p> </li> </ul>

        Raises:
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.get_account_limit_request.GetAccountLimitRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.get_account_limit_response.GetAccountLimitResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.get_account_limit

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.get_account_limit.async_get_account_limit(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAccountLimit")
        )
        input_: capo_route_53.types.get_account_limit_request.GetAccountLimitRequest = {
            "type": type
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_change(
        self,
        *,
        id: "capo_route_53.types.change_id.ChangeId",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> "capo_route_53.types.get_change_response.GetChangeResponse":
        """<p>Returns the current status of a change batch request. The status is one of the following values:</p> <ul> <li> <p> <code>PENDING</code> indicates that the changes in this request have not propagated to all Amazon Route 53 DNS servers managing the hosted zone. This is the initial status of all change batch requests.</p> </li> <li> <p> <code>INSYNC</code> indicates that the changes have propagated to all Route 53 DNS servers managing the hosted zone. </p> </li> </ul>

        Args:
            id (str): <p>The ID of the change batch request. The value that you specify here is the value that <code>ChangeResourceRecordSets</code> returned in the <code>Id</code> element when you submitted the request.</p>

        Raises:
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.no_such_change.NoSuchChange: <p>A change with the specified change ID does not exist.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.get_change_request.GetChangeRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.get_change_response.GetChangeResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.get_change

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.get_change.async_get_change(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetChange")
        )
        input_: capo_route_53.types.get_change_request.GetChangeRequest = {"id": id}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def wait_until_resource_record_sets_changed(
        self,
        *,
        id: "capo_route_53.types.change_id.ChangeId",
        max_wait_time: float,
        min_delay: float = 30,
        max_delay: float = 120,
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> "capo_route_53.types.get_change_response.GetChangeResponse":
        """Wait for resource_record_sets_changed.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            id (str): <p>The ID of the change batch request. The value that you specify here is the value that <code>ChangeResourceRecordSets</code> returned in the <code>Id</code> element when you submitted the request.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_route_53.types.get_change_response.GetChangeResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_change(  # noqa: F841
                    config_overrides=config_overrides, id=id
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("change_info.status", op_output),
                "stringEquals",
                "INSYNC",
            ):
                return op_output
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("resource_record_sets_changed", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def get_checker_ip_ranges(
        self, *, config_overrides: Optional[AsyncRoute53ClientConfig] = None
    ) -> (
        "capo_route_53.types.get_checker_ip_ranges_response.GetCheckerIpRangesResponse"
    ):
        """<p>Route 53 does not perform authorization for this API because it retrieves information that is already available to the public.</p> <important> <p> <code>GetCheckerIpRanges</code> still works, but we recommend that you download ip-ranges.json, which includes IP address ranges for all Amazon Web Services services. For more information, see <a href="https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/route-53-ip-addresses.html">IP Address Ranges of Amazon Route 53 Servers</a> in the <i>Amazon Route 53 Developer Guide</i>.</p> </important>

        Raises:
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.get_checker_ip_ranges_request.GetCheckerIpRangesRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.get_checker_ip_ranges_response.GetCheckerIpRangesResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.get_checker_ip_ranges

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.get_checker_ip_ranges.async_get_checker_ip_ranges(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetCheckerIpRanges")
        )
        input_: capo_route_53.types.get_checker_ip_ranges_request.GetCheckerIpRangesRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_dnssec(
        self,
        *,
        hosted_zone_id: "capo_route_53.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> "capo_route_53.types.get_dnssec_response.GetDNSSECResponse":
        """<p>Returns information about DNSSEC for a specific hosted zone, including the key-signing keys (KSKs) in the hosted zone.</p>

        Args:
            hosted_zone_id (str): <p>A unique string used to identify a hosted zone.</p>

        Raises:
            capo_route_53.errors.invalid_argument.InvalidArgument: <p>Parameter name is not valid.</p>
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.no_such_hosted_zone.NoSuchHostedZone: <p>No hosted zone exists with the ID that you specified.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.get_dnssec_request.GetDNSSECRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.get_dnssec_response.GetDNSSECResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.get_dnssec

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.get_dnssec.async_get_dnssec(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetDNSSEC")
        )
        input_: capo_route_53.types.get_dnssec_request.GetDNSSECRequest = {
            "hosted_zone_id": hosted_zone_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_geo_location(
        self,
        *,
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        continent_code: Optional[
            "capo_route_53.types.geo_location_continent_code.GeoLocationContinentCode"
        ] = None,
        country_code: Optional[
            "capo_route_53.types.geo_location_country_code.GeoLocationCountryCode"
        ] = None,
        subdivision_code: Optional[
            "capo_route_53.types.geo_location_subdivision_code.GeoLocationSubdivisionCode"
        ] = None,
    ) -> "capo_route_53.types.get_geo_location_response.GetGeoLocationResponse":
        """<p>Gets information about whether a specified geographic location is supported for Amazon Route 53 geolocation resource record sets.</p> <p>Route 53 does not perform authorization for this API because it retrieves information that is already available to the public.</p> <p>Use the following syntax to determine whether a continent is supported for geolocation:</p> <p> <code>GET /2013-04-01/geolocation?continentcode=<i>two-letter abbreviation for a continent</i> </code> </p> <p>Use the following syntax to determine whether a country is supported for geolocation:</p> <p> <code>GET /2013-04-01/geolocation?countrycode=<i>two-character country code</i> </code> </p> <p>Use the following syntax to determine whether a subdivision of a country is supported for geolocation:</p> <p> <code>GET /2013-04-01/geolocation?countrycode=<i>two-character country code</i>&subdivisioncode=<i>subdivision code</i> </code> </p>

        Args:
            continent_code (str, optional): <p>For geolocation resource record sets, a two-letter abbreviation that identifies a continent. Amazon Route 53 supports the following continent codes:</p> <ul> <li> <p> <b>AF</b>: Africa</p> </li> <li> <p> <b>AN</b>: Antarctica</p> </li> <li> <p> <b>AS</b>: Asia</p> </li> <li> <p> <b>EU</b>: Europe</p> </li> <li> <p> <b>OC</b>: Oceania</p> </li> <li> <p> <b>NA</b>: North America</p> </li> <li> <p> <b>SA</b>: South America</p> </li> </ul>
            country_code (str, optional): <p>Amazon Route 53 uses the two-letter country codes that are specified in <a href="https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2">ISO standard 3166-1 alpha-2</a>.</p> <p>Route 53 also supports the country code <b>UA</b> for Ukraine.</p>
            subdivision_code (str, optional): <p>The code for the subdivision, such as a particular state within the United States. For a list of US state abbreviations, see <a href="https://pe.usps.com/text/pub28/28apb.htm">Appendix B: Two–Letter State and Possession Abbreviations</a> on the United States Postal Service website. For a list of all supported subdivision codes, use the <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_ListGeoLocations.html">ListGeoLocations</a> API.</p>

        Raises:
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.no_such_geo_location.NoSuchGeoLocation: <p>Amazon Route 53 doesn't support the specified geographic location. For a list of supported geolocation codes, see the <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_GeoLocation.html">GeoLocation</a> data type.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.get_geo_location_request.GetGeoLocationRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.get_geo_location_response.GetGeoLocationResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.get_geo_location

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.get_geo_location.async_get_geo_location(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetGeoLocation")
        )
        input_: capo_route_53.types.get_geo_location_request.GetGeoLocationRequest = {}
        if continent_code is not None:
            input_["continent_code"] = continent_code
        if country_code is not None:
            input_["country_code"] = country_code
        if subdivision_code is not None:
            input_["subdivision_code"] = subdivision_code

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_health_check(
        self,
        *,
        health_check_id: "capo_route_53.types.health_check_id.HealthCheckId",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> "capo_route_53.types.get_health_check_response.GetHealthCheckResponse":
        """<p>Gets information about a specified health check.</p>

        Args:
            health_check_id (str): <p>The identifier that Amazon Route 53 assigned to the health check when you created it. When you add or update a resource record set, you use this value to specify which health check to use. The value can be up to 64 characters long.</p>

        Raises:
            capo_route_53.errors.incompatible_version.IncompatibleVersion: <p>The resource you're trying to access is unsupported on this Amazon Route 53 endpoint.</p>
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.no_such_health_check.NoSuchHealthCheck: <p>No health check exists with the specified ID.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.get_health_check_request.GetHealthCheckRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.get_health_check_response.GetHealthCheckResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.get_health_check

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.get_health_check.async_get_health_check(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetHealthCheck")
        )
        input_: capo_route_53.types.get_health_check_request.GetHealthCheckRequest = {
            "health_check_id": health_check_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_health_check_count(
        self, *, config_overrides: Optional[AsyncRoute53ClientConfig] = None
    ) -> "capo_route_53.types.get_health_check_count_response.GetHealthCheckCountResponse":
        """<p>Retrieves the number of health checks that are associated with the current Amazon Web Services account.</p>

        Raises:
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.get_health_check_count_request.GetHealthCheckCountRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.get_health_check_count_response.GetHealthCheckCountResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.get_health_check_count

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.get_health_check_count.async_get_health_check_count(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetHealthCheckCount")
        )
        input_: capo_route_53.types.get_health_check_count_request.GetHealthCheckCountRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_health_check_last_failure_reason(
        self,
        *,
        health_check_id: "capo_route_53.types.health_check_id.HealthCheckId",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> "capo_route_53.types.get_health_check_last_failure_reason_response.GetHealthCheckLastFailureReasonResponse":
        """<p>Gets the reason that a specified health check failed most recently.</p>

        Args:
            health_check_id (str): <p>The ID for the health check for which you want the last failure reason. When you created the health check, <code>CreateHealthCheck</code> returned the ID in the response, in the <code>HealthCheckId</code> element.</p> <note> <p>If you want to get the last failure reason for a calculated health check, you must use the Amazon Route 53 console or the CloudWatch console. You can't use <code>GetHealthCheckLastFailureReason</code> for a calculated health check.</p> </note>

        Raises:
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.no_such_health_check.NoSuchHealthCheck: <p>No health check exists with the specified ID.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.get_health_check_last_failure_reason_request.GetHealthCheckLastFailureReasonRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.get_health_check_last_failure_reason_response.GetHealthCheckLastFailureReasonResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.get_health_check_last_failure_reason

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.get_health_check_last_failure_reason.async_get_health_check_last_failure_reason(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetHealthCheckLastFailureReason")
        )
        input_: capo_route_53.types.get_health_check_last_failure_reason_request.GetHealthCheckLastFailureReasonRequest = {
            "health_check_id": health_check_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_health_check_source(
        self,
        *,
        health_check_source_id: "capo_route_53.types.health_check_source_id.HealthCheckSourceId",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> "capo_route_53.types.get_health_check_source_response.GetHealthCheckSourceResponse":
        """<p>Gets information about a specified health check source, including its status and the virtual private cloud (VPC), subnets, and security groups that it uses.</p>

        Args:
            health_check_source_id (str): <p>The ID of the health check source that you want to get information about.</p>

        Raises:
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.no_such_health_check_source.NoSuchHealthCheckSource: <p>No health check source exists with the specified ID. Verify that the ID is correct and that the health check source hasn't been deleted.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.get_health_check_source_request.GetHealthCheckSourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.get_health_check_source_response.GetHealthCheckSourceResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.get_health_check_source

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.get_health_check_source.async_get_health_check_source(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetHealthCheckSource")
        )
        input_: capo_route_53.types.get_health_check_source_request.GetHealthCheckSourceRequest = {
            "health_check_source_id": health_check_source_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def wait_until_health_check_source_created(
        self,
        *,
        health_check_source_id: "capo_route_53.types.health_check_source_id.HealthCheckSourceId",
        max_wait_time: float,
        min_delay: float = 15,
        max_delay: float = 120,
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> "capo_route_53.types.get_health_check_source_response.GetHealthCheckSourceResponse":
        """Wait for health_check_source_created.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            health_check_source_id (str): <p>The ID of the health check source that you want to get information about.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_route_53.types.get_health_check_source_response.GetHealthCheckSourceResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_health_check_source(  # noqa: F841
                    config_overrides=config_overrides,
                    health_check_source_id=health_check_source_id,
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search(
                    "health_check_source.health_check_source_status", op_output
                ),
                "stringEquals",
                "CREATE_COMPLETED",
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search(
                    "health_check_source.health_check_source_status", op_output
                ),
                "stringEquals",
                "CREATE_FAILED",
            ):
                raise WaiterFailedError(
                    "health_check_source_created",
                    "output HealthCheckSource.HealthCheckSourceStatus stringEquals CREATE_FAILED (state=failure)",
                )
            elif op_error is not None and op_error.code == "NoSuchHealthCheckSource":
                pass
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("health_check_source_created", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def wait_until_health_check_source_deleted(
        self,
        *,
        health_check_source_id: "capo_route_53.types.health_check_source_id.HealthCheckSourceId",
        max_wait_time: float,
        min_delay: float = 15,
        max_delay: float = 120,
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> "capo_route_53.types.get_health_check_source_response.GetHealthCheckSourceResponse | ServiceError":
        """Wait for health_check_source_deleted.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            health_check_source_id (str): <p>The ID of the health check source that you want to get information about.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_route_53.types.get_health_check_source_response.GetHealthCheckSourceResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_health_check_source(  # noqa: F841
                    config_overrides=config_overrides,
                    health_check_source_id=health_check_source_id,
                )
            except ServiceError as e:
                op_error = e
            if op_error is not None and op_error.code == "NoSuchHealthCheckSource":
                return op_error
            elif op_output is not None and path_matches(
                jmespath.search(
                    "health_check_source.health_check_source_status", op_output
                ),
                "stringEquals",
                "DELETE_COMPLETED",
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search(
                    "health_check_source.health_check_source_status", op_output
                ),
                "stringEquals",
                "DELETE_FAILED",
            ):
                raise WaiterFailedError(
                    "health_check_source_deleted",
                    "output HealthCheckSource.HealthCheckSourceStatus stringEquals DELETE_FAILED (state=failure)",
                )
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("health_check_source_deleted", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def get_health_check_status(
        self,
        *,
        health_check_id: "capo_route_53.types.health_check_id.HealthCheckId",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> "capo_route_53.types.get_health_check_status_response.GetHealthCheckStatusResponse":
        """<p>Gets status of a specified health check. </p> <important> <p>This API is intended for use during development to diagnose behavior. It doesn’t support production use-cases with high query rates that require immediate and actionable responses.</p> </important>

        Args:
            health_check_id (str): <p>The ID for the health check that you want the current status for. When you created the health check, <code>CreateHealthCheck</code> returned the ID in the response, in the <code>HealthCheckId</code> element.</p> <note> <p>If you want to check the status of a calculated health check, you must use the Amazon Route 53 console or the CloudWatch console. You can't use <code>GetHealthCheckStatus</code> to get the status of a calculated health check.</p> </note>

        Raises:
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.no_such_health_check.NoSuchHealthCheck: <p>No health check exists with the specified ID.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.get_health_check_status_request.GetHealthCheckStatusRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.get_health_check_status_response.GetHealthCheckStatusResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.get_health_check_status

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.get_health_check_status.async_get_health_check_status(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetHealthCheckStatus")
        )
        input_: capo_route_53.types.get_health_check_status_request.GetHealthCheckStatusRequest = {
            "health_check_id": health_check_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_hosted_zone(
        self,
        *,
        id: "capo_route_53.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> "capo_route_53.types.get_hosted_zone_response.GetHostedZoneResponse":
        """<p>Gets information about a specified hosted zone including the four name servers assigned to the hosted zone.</p> <p> <code></code> returns the VPCs associated with the specified hosted zone and does not reflect the VPC associations by Route 53 Profiles. To get the associations to a Profile, call the <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53profiles_ListProfileAssociations.html">ListProfileAssociations</a> API.</p>

        Args:
            id (str): <p>The ID of the hosted zone that you want to get information about.</p>

        Raises:
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.no_such_hosted_zone.NoSuchHostedZone: <p>No hosted zone exists with the ID that you specified.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To get information about a hosted zone
            The following example gets information about the Z3M3LMPEXAMPLE hosted zone.

            >>> await client.get_hosted_zone(id='Z3M3LMPEXAMPLE')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.get_hosted_zone_request.GetHostedZoneRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.get_hosted_zone_response.GetHostedZoneResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.get_hosted_zone

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.get_hosted_zone.async_get_hosted_zone(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetHostedZone")
        )
        input_: capo_route_53.types.get_hosted_zone_request.GetHostedZoneRequest = {
            "id": id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_hosted_zone_change_batch(
        self,
        *,
        hosted_zone_id: "capo_route_53.types.resource_id.ResourceId",
        change_id: "capo_route_53.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> "capo_route_53.types.get_hosted_zone_change_batch_response.GetHostedZoneChangeBatchResponse":
        """<p>Returns one change batch from the change history of a hosted zone, including every change in the batch. Each resource record set is in the same form that <code>ListResourceRecordSets</code> returns. For example, the name is in lowercase and ends with a dot. For an <code>UPSERT</code> or a <code>DELETE</code>, the response doesn't contain the values that the resource record set had before the change.</p> <p>If the change batch isn't in the hosted zone's retained change history, for example because it's in another hosted zone, it expired, or it's from before <code>RetentionStartsAt</code>, Route 53 returns a <code>NoSuchChange</code> error. If Change History isn't turned on for the hosted zone, Route 53 returns a <code>FeatureNotEnabled</code> error.</p>

        Args:
            hosted_zone_id (str): <p>The ID of the hosted zone that contains the change batch.</p>
            change_id (str): <p>The ID of the change batch that you want to get. This is the ID that <code>ChangeResourceRecordSets</code> returns in <code>ChangeInfo/Id</code>. You can specify the ID with or without the <code>/change/</code> prefix.</p>

        Raises:
            capo_route_53.errors.feature_not_enabled.FeatureNotEnabled: <p>This error occurs when a feature that the operation requires isn't turned on for the hosted zone. For example, the tier of the hosted zone doesn't include Change History. To resolve this error, turn on the feature, or move the hosted zone to a tier that includes it.</p>
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.no_such_change.NoSuchChange: <p>A change with the specified change ID does not exist.</p>
            capo_route_53.errors.no_such_hosted_zone.NoSuchHostedZone: <p>No hosted zone exists with the ID that you specified.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.get_hosted_zone_change_batch_request.GetHostedZoneChangeBatchRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.get_hosted_zone_change_batch_response.GetHostedZoneChangeBatchResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.get_hosted_zone_change_batch

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.get_hosted_zone_change_batch.async_get_hosted_zone_change_batch(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetHostedZoneChangeBatch")
        )
        input_: capo_route_53.types.get_hosted_zone_change_batch_request.GetHostedZoneChangeBatchRequest = {
            "hosted_zone_id": hosted_zone_id,
            "change_id": change_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_hosted_zone_count(
        self, *, config_overrides: Optional[AsyncRoute53ClientConfig] = None
    ) -> (
        "capo_route_53.types.get_hosted_zone_count_response.GetHostedZoneCountResponse"
    ):
        """<p>Retrieves the number of hosted zones that are associated with the current Amazon Web Services account.</p>

        Raises:
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.get_hosted_zone_count_request.GetHostedZoneCountRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.get_hosted_zone_count_response.GetHostedZoneCountResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.get_hosted_zone_count

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.get_hosted_zone_count.async_get_hosted_zone_count(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetHostedZoneCount")
        )
        input_: capo_route_53.types.get_hosted_zone_count_request.GetHostedZoneCountRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_hosted_zone_limit(
        self,
        *,
        type: "capo_route_53.types.hosted_zone_limit_type.HostedZoneLimitType",
        hosted_zone_id: "capo_route_53.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> (
        "capo_route_53.types.get_hosted_zone_limit_response.GetHostedZoneLimitResponse"
    ):
        """<p>Gets the specified limit for a specified hosted zone, for example, the maximum number of records that you can create in the hosted zone. </p> <p>For the default limit, see <a href="https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/DNSLimitations.html">Limits</a> in the <i>Amazon Route 53 Developer Guide</i>. To request a higher limit, <a href="https://console.aws.amazon.com/support/home#/case/create?issueType=service-limit-increase&limitType=service-code-route53">open a case</a>.</p>

        Args:
            type (capo_route_53.types.hosted_zone_limit_type.HostedZoneLimitType): <p>The limit that you want to get. Valid values include the following:</p> <ul> <li> <p> <b>MAX_RRSETS_BY_ZONE</b>: The maximum number of records that you can create in the specified hosted zone.</p> </li> <li> <p> <b>MAX_VPCS_ASSOCIATED_BY_ZONE</b>: The maximum number of Amazon VPCs that you can associate with the specified private hosted zone.</p> </li> </ul>
            hosted_zone_id (str): <p>The ID of the hosted zone that you want to get a limit for.</p>

        Raises:
            capo_route_53.errors.hosted_zone_not_private.HostedZoneNotPrivate: <p>The specified hosted zone is a public hosted zone, not a private hosted zone.</p>
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.no_such_hosted_zone.NoSuchHostedZone: <p>No hosted zone exists with the ID that you specified.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.get_hosted_zone_limit_request.GetHostedZoneLimitRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.get_hosted_zone_limit_response.GetHostedZoneLimitResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.get_hosted_zone_limit

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.get_hosted_zone_limit.async_get_hosted_zone_limit(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetHostedZoneLimit")
        )
        input_: capo_route_53.types.get_hosted_zone_limit_request.GetHostedZoneLimitRequest = {
            "type": type,
            "hosted_zone_id": hosted_zone_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_query_logging_config(
        self,
        *,
        id: "capo_route_53.types.query_logging_config_id.QueryLoggingConfigId",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> "capo_route_53.types.get_query_logging_config_response.GetQueryLoggingConfigResponse":
        """<p>Gets information about a specified configuration for DNS query logging.</p> <p>For more information about DNS query logs, see <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_CreateQueryLoggingConfig.html">CreateQueryLoggingConfig</a> and <a href="https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/query-logs.html">Logging DNS Queries</a>.</p>

        Args:
            id (str): <p>The ID of the configuration for DNS query logging that you want to get information about.</p>

        Raises:
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.no_such_query_logging_config.NoSuchQueryLoggingConfig: <p>There is no DNS query logging configuration with the specified ID.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.get_query_logging_config_request.GetQueryLoggingConfigRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.get_query_logging_config_response.GetQueryLoggingConfigResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.get_query_logging_config

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.get_query_logging_config.async_get_query_logging_config(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetQueryLoggingConfig")
        )
        input_: capo_route_53.types.get_query_logging_config_request.GetQueryLoggingConfigRequest = {
            "id": id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_reusable_delegation_set(
        self,
        *,
        id: "capo_route_53.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> "capo_route_53.types.get_reusable_delegation_set_response.GetReusableDelegationSetResponse":
        """<p>Retrieves information about a specified reusable delegation set, including the four name servers that are assigned to the delegation set.</p>

        Args:
            id (str): <p>The ID of the reusable delegation set that you want to get a list of name servers for.</p>

        Raises:
            capo_route_53.errors.delegation_set_not_reusable.DelegationSetNotReusable: <p>A reusable delegation set with the specified ID does not exist.</p>
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.no_such_delegation_set.NoSuchDelegationSet: <p>A reusable delegation set with the specified ID does not exist.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.get_reusable_delegation_set_request.GetReusableDelegationSetRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.get_reusable_delegation_set_response.GetReusableDelegationSetResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.get_reusable_delegation_set

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.get_reusable_delegation_set.async_get_reusable_delegation_set(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetReusableDelegationSet")
        )
        input_: capo_route_53.types.get_reusable_delegation_set_request.GetReusableDelegationSetRequest = {
            "id": id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_reusable_delegation_set_limit(
        self,
        *,
        type: "capo_route_53.types.reusable_delegation_set_limit_type.ReusableDelegationSetLimitType",
        delegation_set_id: "capo_route_53.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> "capo_route_53.types.get_reusable_delegation_set_limit_response.GetReusableDelegationSetLimitResponse":
        """<p>Gets the maximum number of hosted zones that you can associate with the specified reusable delegation set.</p> <p>For the default limit, see <a href="https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/DNSLimitations.html">Limits</a> in the <i>Amazon Route 53 Developer Guide</i>. To request a higher limit, <a href="https://console.aws.amazon.com/support/home#/case/create?issueType=service-limit-increase&limitType=service-code-route53">open a case</a>.</p>

        Args:
            type (capo_route_53.types.reusable_delegation_set_limit_type.ReusableDelegationSetLimitType): <p>Specify <code>MAX_ZONES_BY_REUSABLE_DELEGATION_SET</code> to get the maximum number of hosted zones that you can associate with the specified reusable delegation set.</p>
            delegation_set_id (str): <p>The ID of the delegation set that you want to get the limit for.</p>

        Raises:
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.no_such_delegation_set.NoSuchDelegationSet: <p>A reusable delegation set with the specified ID does not exist.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.get_reusable_delegation_set_limit_request.GetReusableDelegationSetLimitRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.get_reusable_delegation_set_limit_response.GetReusableDelegationSetLimitResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.get_reusable_delegation_set_limit

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.get_reusable_delegation_set_limit.async_get_reusable_delegation_set_limit(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetReusableDelegationSetLimit")
        )
        input_: capo_route_53.types.get_reusable_delegation_set_limit_request.GetReusableDelegationSetLimitRequest = {
            "type": type,
            "delegation_set_id": delegation_set_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_traffic_policy(
        self,
        *,
        id: "capo_route_53.types.traffic_policy_id.TrafficPolicyId",
        version: "capo_route_53.types.traffic_policy_version.TrafficPolicyVersion",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> "capo_route_53.types.get_traffic_policy_response.GetTrafficPolicyResponse":
        """<p>Gets information about a specific traffic policy version.</p> <p>For information about how of deleting a traffic policy affects the response from <code>GetTrafficPolicy</code>, see <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_DeleteTrafficPolicy.html">DeleteTrafficPolicy</a>. </p>

        Args:
            id (str): <p>The ID of the traffic policy that you want to get information about.</p>
            version (int): <p>The version number of the traffic policy that you want to get information about.</p>

        Raises:
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.no_such_traffic_policy.NoSuchTrafficPolicy: <p>No traffic policy exists with the specified ID.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.get_traffic_policy_request.GetTrafficPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.get_traffic_policy_response.GetTrafficPolicyResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.get_traffic_policy

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.get_traffic_policy.async_get_traffic_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTrafficPolicy")
        )
        input_: capo_route_53.types.get_traffic_policy_request.GetTrafficPolicyRequest = {
            "id": id,
            "version": version,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_traffic_policy_instance(
        self,
        *,
        id: "capo_route_53.types.traffic_policy_instance_id.TrafficPolicyInstanceId",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> "capo_route_53.types.get_traffic_policy_instance_response.GetTrafficPolicyInstanceResponse":
        """<p>Gets information about a specified traffic policy instance.</p> <note> <p> Use <code>GetTrafficPolicyInstance</code> with the <code>id</code> of new traffic policy instance to confirm that the <code>CreateTrafficPolicyInstance</code> or an <code>UpdateTrafficPolicyInstance</code> request completed successfully. For more information, see the <code>State</code> response element.</p> </note> <note> <p>In the Route 53 console, traffic policy instances are known as policy records.</p> </note>

        Args:
            id (str): <p>The ID of the traffic policy instance that you want to get information about.</p>

        Raises:
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.no_such_traffic_policy_instance.NoSuchTrafficPolicyInstance: <p>No traffic policy instance exists with the specified ID.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.get_traffic_policy_instance_request.GetTrafficPolicyInstanceRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.get_traffic_policy_instance_response.GetTrafficPolicyInstanceResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.get_traffic_policy_instance

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.get_traffic_policy_instance.async_get_traffic_policy_instance(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTrafficPolicyInstance")
        )
        input_: capo_route_53.types.get_traffic_policy_instance_request.GetTrafficPolicyInstanceRequest = {
            "id": id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_traffic_policy_instance_count(
        self, *, config_overrides: Optional[AsyncRoute53ClientConfig] = None
    ) -> "capo_route_53.types.get_traffic_policy_instance_count_response.GetTrafficPolicyInstanceCountResponse":
        """<p>Gets the number of traffic policy instances that are associated with the current Amazon Web Services account.</p>

        Raises:
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.get_traffic_policy_instance_count_request.GetTrafficPolicyInstanceCountRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.get_traffic_policy_instance_count_response.GetTrafficPolicyInstanceCountResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.get_traffic_policy_instance_count

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.get_traffic_policy_instance_count.async_get_traffic_policy_instance_count(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTrafficPolicyInstanceCount")
        )
        input_: capo_route_53.types.get_traffic_policy_instance_count_request.GetTrafficPolicyInstanceCountRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_cidr_blocks(
        self,
        *,
        collection_id: "capo_route_53.types.uuid.UUID",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        location_name: Optional[
            "capo_route_53.types.cidr_location_name_default_not_allowed.CidrLocationNameDefaultNotAllowed"
        ] = None,
        next_token: Optional[
            "capo_route_53.types.pagination_token.PaginationToken"
        ] = None,
        max_results: Optional[int] = None,
    ) -> "capo_route_53.types.list_cidr_blocks_response.ListCidrBlocksResponse":
        """<p>Returns a paginated list of location objects and their CIDR blocks.</p>

        Args:
            collection_id (str): <p>The UUID of the CIDR collection.</p>
            location_name (str, optional): <p>The name of the CIDR collection location.</p>
            next_token (str, optional): <p>An opaque pagination token to indicate where the service is to begin enumerating results.</p>
            max_results (int, optional): <p>Maximum number of results you want returned.</p>

        Raises:
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.no_such_cidr_collection_exception.NoSuchCidrCollectionException: <p>The CIDR collection you specified, doesn't exist.</p>
            capo_route_53.errors.no_such_cidr_location_exception.NoSuchCidrLocationException: <p>The CIDR collection location doesn't match any locations in your account.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.list_cidr_blocks_request.ListCidrBlocksRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.list_cidr_blocks_response.ListCidrBlocksResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.list_cidr_blocks

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.list_cidr_blocks.async_list_cidr_blocks(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListCidrBlocks")
        )
        input_: capo_route_53.types.list_cidr_blocks_request.ListCidrBlocksRequest = {
            "collection_id": collection_id
        }
        if location_name is not None:
            input_["location_name"] = location_name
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

    async def iter_list_cidr_blocks(
        self,
        *,
        collection_id: "capo_route_53.types.uuid.UUID",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        location_name: Optional[
            "capo_route_53.types.cidr_location_name_default_not_allowed.CidrLocationNameDefaultNotAllowed"
        ] = None,
        next_token: Optional[
            "capo_route_53.types.pagination_token.PaginationToken"
        ] = None,
        max_results: Optional[int] = None,
    ) -> "AsyncIterator[capo_route_53.types.cidr_block_summary.CidrBlockSummary]":
        _token = next_token
        while True:
            _response = await self.list_cidr_blocks(
                config_overrides=config_overrides,
                collection_id=collection_id,
                location_name=location_name,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("cidr_blocks",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_cidr_collections(
        self,
        *,
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        next_token: Optional[
            "capo_route_53.types.pagination_token.PaginationToken"
        ] = None,
        max_results: Optional[int] = None,
    ) -> (
        "capo_route_53.types.list_cidr_collections_response.ListCidrCollectionsResponse"
    ):
        """<p>Returns a paginated list of CIDR collections in the Amazon Web Services account (metadata only).</p>

        Args:
            next_token (str, optional): <p>An opaque pagination token to indicate where the service is to begin enumerating results.</p> <p>If no value is provided, the listing of results starts from the beginning.</p>
            max_results (int, optional): <p>The maximum number of CIDR collections to return in the response.</p>

        Raises:
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.list_cidr_collections_request.ListCidrCollectionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.list_cidr_collections_response.ListCidrCollectionsResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.list_cidr_collections

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.list_cidr_collections.async_list_cidr_collections(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListCidrCollections")
        )
        input_: capo_route_53.types.list_cidr_collections_request.ListCidrCollectionsRequest = {}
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

    async def iter_list_cidr_collections(
        self,
        *,
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        next_token: Optional[
            "capo_route_53.types.pagination_token.PaginationToken"
        ] = None,
        max_results: Optional[int] = None,
    ) -> "AsyncIterator[capo_route_53.types.collection_summary.CollectionSummary]":
        _token = next_token
        while True:
            _response = await self.list_cidr_collections(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("cidr_collections",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_cidr_locations(
        self,
        *,
        collection_id: "capo_route_53.types.uuid.UUID",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        next_token: Optional[
            "capo_route_53.types.pagination_token.PaginationToken"
        ] = None,
        max_results: Optional[int] = None,
    ) -> "capo_route_53.types.list_cidr_locations_response.ListCidrLocationsResponse":
        """<p>Returns a paginated list of CIDR locations for the given collection (metadata only, does not include CIDR blocks).</p>

        Args:
            collection_id (str): <p>The CIDR collection ID.</p>
            next_token (str, optional): <p>An opaque pagination token to indicate where the service is to begin enumerating results.</p> <p>If no value is provided, the listing of results starts from the beginning.</p>
            max_results (int, optional): <p>The maximum number of CIDR collection locations to return in the response.</p>

        Raises:
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.no_such_cidr_collection_exception.NoSuchCidrCollectionException: <p>The CIDR collection you specified, doesn't exist.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.list_cidr_locations_request.ListCidrLocationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.list_cidr_locations_response.ListCidrLocationsResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.list_cidr_locations

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.list_cidr_locations.async_list_cidr_locations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListCidrLocations")
        )
        input_: capo_route_53.types.list_cidr_locations_request.ListCidrLocationsRequest = {
            "collection_id": collection_id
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

    async def iter_list_cidr_locations(
        self,
        *,
        collection_id: "capo_route_53.types.uuid.UUID",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        next_token: Optional[
            "capo_route_53.types.pagination_token.PaginationToken"
        ] = None,
        max_results: Optional[int] = None,
    ) -> "AsyncIterator[capo_route_53.types.location_summary.LocationSummary]":
        _token = next_token
        while True:
            _response = await self.list_cidr_locations(
                config_overrides=config_overrides,
                collection_id=collection_id,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("cidr_locations",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_geo_locations(
        self,
        *,
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        start_continent_code: Optional[
            "capo_route_53.types.geo_location_continent_code.GeoLocationContinentCode"
        ] = None,
        start_country_code: Optional[
            "capo_route_53.types.geo_location_country_code.GeoLocationCountryCode"
        ] = None,
        start_subdivision_code: Optional[
            "capo_route_53.types.geo_location_subdivision_code.GeoLocationSubdivisionCode"
        ] = None,
        max_items: Optional[int] = None,
    ) -> "capo_route_53.types.list_geo_locations_response.ListGeoLocationsResponse":
        """<p>Retrieves a list of supported geographic locations.</p> <p>Countries are listed first, and continents are listed last. If Amazon Route 53 supports subdivisions for a country (for example, states or provinces), the subdivisions for that country are listed in alphabetical order immediately after the corresponding country.</p> <p>Route 53 does not perform authorization for this API because it retrieves information that is already available to the public.</p> <p>For a list of supported geolocation codes, see the <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_GeoLocation.html">GeoLocation</a> data type.</p>

        Args:
            start_continent_code (str, optional): <p>The code for the continent with which you want to start listing locations that Amazon Route 53 supports for geolocation. If Route 53 has already returned a page or more of results, if <code>IsTruncated</code> is true, and if <code>NextContinentCode</code> from the previous response has a value, enter that value in <code>startcontinentcode</code> to return the next page of results.</p> <p>Include <code>startcontinentcode</code> only if you want to list continents. Don't include <code>startcontinentcode</code> when you're listing countries or countries with their subdivisions.</p>
            start_country_code (str, optional): <p>The code for the country with which you want to start listing locations that Amazon Route 53 supports for geolocation. If Route 53 has already returned a page or more of results, if <code>IsTruncated</code> is <code>true</code>, and if <code>NextCountryCode</code> from the previous response has a value, enter that value in <code>startcountrycode</code> to return the next page of results.</p>
            start_subdivision_code (str, optional): <p>The code for the state of the United States with which you want to start listing locations that Amazon Route 53 supports for geolocation. If Route 53 has already returned a page or more of results, if <code>IsTruncated</code> is <code>true</code>, and if <code>NextSubdivisionCode</code> from the previous response has a value, enter that value in <code>startsubdivisioncode</code> to return the next page of results.</p> <p>To list subdivisions (U.S. states), you must include both <code>startcountrycode</code> and <code>startsubdivisioncode</code>.</p>
            max_items (int, optional): <p>(Optional) The maximum number of geolocations to be included in the response body for this request. If more than <code>maxitems</code> geolocations remain to be listed, then the value of the <code>IsTruncated</code> element in the response is <code>true</code>.</p>

        Raises:
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.list_geo_locations_request.ListGeoLocationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.list_geo_locations_response.ListGeoLocationsResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.list_geo_locations

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.list_geo_locations.async_list_geo_locations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListGeoLocations")
        )
        input_: capo_route_53.types.list_geo_locations_request.ListGeoLocationsRequest = {}
        if start_continent_code is not None:
            input_["start_continent_code"] = start_continent_code
        if start_country_code is not None:
            input_["start_country_code"] = start_country_code
        if start_subdivision_code is not None:
            input_["start_subdivision_code"] = start_subdivision_code
        if max_items is not None:
            input_["max_items"] = max_items

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_health_checks(
        self,
        *,
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        marker: Optional["capo_route_53.types.page_marker.PageMarker"] = None,
        max_items: Optional[int] = None,
    ) -> "capo_route_53.types.list_health_checks_response.ListHealthChecksResponse":
        """<p>Retrieve a list of the health checks that are associated with the current Amazon Web Services account. </p>

        Args:
            marker (str, optional): <p>If the value of <code>IsTruncated</code> in the previous response was <code>true</code>, you have more health checks. To get another group, submit another <code>ListHealthChecks</code> request. </p> <p>For the value of <code>marker</code>, specify the value of <code>NextMarker</code> from the previous response, which is the ID of the first health check that Amazon Route 53 will return if you submit another request.</p> <p>If the value of <code>IsTruncated</code> in the previous response was <code>false</code>, there are no more health checks to get.</p>
            max_items (int, optional): <p>The maximum number of health checks that you want <code>ListHealthChecks</code> to return in response to the current request. Amazon Route 53 returns a maximum of 1000 items. If you set <code>MaxItems</code> to a value greater than 1000, Route 53 returns only the first 1000 health checks. </p>

        Raises:
            capo_route_53.errors.incompatible_version.IncompatibleVersion: <p>The resource you're trying to access is unsupported on this Amazon Route 53 endpoint.</p>
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.list_health_checks_request.ListHealthChecksRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.list_health_checks_response.ListHealthChecksResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.list_health_checks

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.list_health_checks.async_list_health_checks(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListHealthChecks")
        )
        input_: capo_route_53.types.list_health_checks_request.ListHealthChecksRequest = {}
        if marker is not None:
            input_["marker"] = marker
        if max_items is not None:
            input_["max_items"] = max_items

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_health_checks(
        self,
        *,
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        marker: Optional["capo_route_53.types.page_marker.PageMarker"] = None,
        max_items: Optional[int] = None,
    ) -> "AsyncIterator[capo_route_53.types.health_check.HealthCheck]":
        _token = marker
        while True:
            _response = await self.list_health_checks(
                config_overrides=config_overrides,
                marker=_token,
                max_items=max_items,
            )
            _page = _resolve_path(_response, ("health_checks",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_marker",))
            if (
                not _next_token
                or _next_token == _token
                or not _resolve_path(_response, ("is_truncated",))
            ):
                break
            _token = _next_token

    async def list_health_checks_by_source(
        self,
        *,
        health_check_source_id: "capo_route_53.types.health_check_source_id.HealthCheckSourceId",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        marker: Optional["capo_route_53.types.page_marker.PageMarker"] = None,
        max_items: Optional[int] = None,
    ) -> "capo_route_53.types.list_health_checks_by_source_response.ListHealthChecksBySourceResponse":
        """<p>Retrieves a list of the health checks that use a specified health check source.</p> <p>Results are paginated. If <code>IsTruncated</code> is <code>true</code>, specify the <code>NextMarker</code> value for <code>marker</code> to get more results.</p>

        Args:
            health_check_source_id (str): <p>The ID of the health check source whose health checks you want to list.</p>
            marker (str, optional): <p>The <code>NextMarker</code> value from the previous response, if the value of <code>IsTruncated</code> was <code>true</code>. Specify it to get the next group of health checks. If <code>IsTruncated</code> was <code>false</code>, there are no more health checks to get.</p>
            max_items (int, optional): <p>The maximum number of health checks that you want <code>ListHealthChecksBySource</code> to return. Route 53 returns a maximum of 1000 health checks. If you specify a value greater than 1000, Route 53 returns only the first 1000.</p>

        Raises:
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.no_such_health_check_source.NoSuchHealthCheckSource: <p>No health check source exists with the specified ID. Verify that the ID is correct and that the health check source hasn't been deleted.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.list_health_checks_by_source_request.ListHealthChecksBySourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.list_health_checks_by_source_response.ListHealthChecksBySourceResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.list_health_checks_by_source

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.list_health_checks_by_source.async_list_health_checks_by_source(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListHealthChecksBySource")
        )
        input_: capo_route_53.types.list_health_checks_by_source_request.ListHealthChecksBySourceRequest = {
            "health_check_source_id": health_check_source_id
        }
        if marker is not None:
            input_["marker"] = marker
        if max_items is not None:
            input_["max_items"] = max_items

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_health_checks_by_source(
        self,
        *,
        health_check_source_id: "capo_route_53.types.health_check_source_id.HealthCheckSourceId",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        marker: Optional["capo_route_53.types.page_marker.PageMarker"] = None,
        max_items: Optional[int] = None,
    ) -> "AsyncIterator[capo_route_53.types.health_check.HealthCheck]":
        _token = marker
        while True:
            _response = await self.list_health_checks_by_source(
                config_overrides=config_overrides,
                health_check_source_id=health_check_source_id,
                marker=_token,
                max_items=max_items,
            )
            _page = _resolve_path(_response, ("health_checks",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_marker",))
            if (
                not _next_token
                or _next_token == _token
                or not _resolve_path(_response, ("is_truncated",))
            ):
                break
            _token = _next_token

    async def list_health_check_sources(
        self,
        *,
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        next_token: Optional["capo_route_53.types.page_marker.PageMarker"] = None,
        max_results: Optional[int] = None,
    ) -> "capo_route_53.types.list_health_check_sources_response.ListHealthCheckSourcesResponse":
        """<p>Retrieves a list of the health check sources that are associated with the current Amazon Web Services account.</p> <p>Results are paginated. To get more results, specify the <code>NextToken</code> value from the previous response for <code>NextToken</code>.</p>

        Args:
            next_token (str, optional): <p>The <code>NextToken</code> value from the previous response, if it included one. Specify it to get the next group of health check sources.</p>
            max_results (int, optional): <p>The maximum number of health check sources that you want <code>ListHealthCheckSources</code> to return. Route 53 returns a maximum of 100 health check sources. If you specify a value greater than 100, Route 53 returns only the first 100.</p>

        Raises:
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.list_health_check_sources_request.ListHealthCheckSourcesRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.list_health_check_sources_response.ListHealthCheckSourcesResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.list_health_check_sources

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.list_health_check_sources.async_list_health_check_sources(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListHealthCheckSources")
        )
        input_: capo_route_53.types.list_health_check_sources_request.ListHealthCheckSourcesRequest = {}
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

    async def iter_list_health_check_sources(
        self,
        *,
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        next_token: Optional["capo_route_53.types.page_marker.PageMarker"] = None,
        max_results: Optional[int] = None,
    ) -> "AsyncIterator[capo_route_53.types.health_check_source.HealthCheckSource]":
        _token = next_token
        while True:
            _response = await self.list_health_check_sources(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("health_check_sources",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_hosted_zone_change_batches(
        self,
        *,
        hosted_zone_id: "capo_route_53.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        submitted_after: Optional[
            "capo_route_53.types.change_history_time_bound.ChangeHistoryTimeBound"
        ] = None,
        submitted_before: Optional[
            "capo_route_53.types.change_history_time_bound.ChangeHistoryTimeBound"
        ] = None,
        start_after_change_id: Optional[
            "capo_route_53.types.resource_id.ResourceId"
        ] = None,
        sort_order: Optional[
            "capo_route_53.types.change_history_sort_order.ChangeHistorySortOrder"
        ] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_route_53.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_route_53.types.list_hosted_zone_change_batches_response.ListHostedZoneChangeBatchesResponse":
        """<p>Lists the change batches in an Amazon Route 53 hosted zone. For each change batch, the response contains its change ID, the operation that submitted it, and when and by whom it was submitted. It also contains the request ID, the comment if there is one, and the number of changes. Use this list to review who changed the hosted zone and when.</p> <p>Each change batch records one <code>ChangeResourceRecordSets</code> or <code>CreateHostedZone</code> request. A <code>CreateHostedZone</code> change batch has a <code>ChangeCount</code> of 0.</p> <p>You can read a change batch for 365 days after it was submitted, but not from before the <code>RetentionStartsAt</code> time that <code>GetHostedZone</code> returns in <code>Features/ChangeHistory</code>. If Change History isn't turned on for the hosted zone, Route 53 returns a <code>FeatureNotEnabled</code> error.</p> <p>Results are paginated. To get the next page, use the <code>NextToken</code> value from the response. To get the changes in a change batch, use <code>GetHostedZoneChangeBatch</code>.</p>

        Args:
            hosted_zone_id (str): <p>The ID of the hosted zone that you want to list change batches for.</p>
            submitted_after (str, optional): <p>The start of the time range, in ISO 8601 format with a UTC offset, for example <code>2026-12-01T00:00:00Z</code> or <code>2026-12-01T05:30:00.123+05:30</code>. You can specify up to nine fractional digits. Route 53 rounds a value with more than millisecond precision up to the next millisecond. The range includes <code>SubmittedAfter</code>.</p> <p>If you don't specify a value, the range starts at <code>RetentionStartsAt</code>. If you specify a value that's earlier than <code>RetentionStartsAt</code>, Route 53 returns an <code>InvalidInput</code> error that includes the earliest time that you can specify.</p> <p>Because submit times can be slightly out of order, a returned <code>SubmittedAt</code> can fall just outside the range that you requested.</p>
            submitted_before (str, optional): <p>The end of the time range, in ISO 8601 format with a UTC offset, for example <code>2026-12-02T00:00:00Z</code> or <code>2026-12-02T05:30:00.123+05:30</code>. You can specify up to nine fractional digits. Route 53 rounds a value with more than millisecond precision up to the next millisecond. The range excludes <code>SubmittedBefore</code>. The value must be at least one millisecond later than <code>SubmittedAfter</code>, or later than <code>RetentionStartsAt</code> if you omit <code>SubmittedAfter</code>.</p> <p>If the range ends within a few seconds of the current time, a later request for the same range might return more change batches.</p>
            start_after_change_id (str, optional): <p>Returns the change batches after the specified change batch, not including it. Use this to read new change batches since the last change batch that you processed.</p> <p>If you specify <code>StartAfterChangeId</code>, you must also specify <code>SortOrder</code> <code>ASCENDING</code>, and you can't specify <code>SubmittedAfter</code> or <code>SubmittedBefore</code>. If the change batch has expired, is from before <code>RetentionStartsAt</code>, or isn't in the hosted zone, Route 53 returns an <code>InvalidInput</code> error.</p>
            sort_order (capo_route_53.types.change_history_sort_order.ChangeHistorySortOrder, optional): <p>The order in which you want Route 53 to return change batches. Valid values:</p> <ul> <li> <p> <code>DESCENDING</code> – Newest first. This is the default.</p> </li> <li> <p> <code>ASCENDING</code> – Oldest first.</p> </li> </ul>
            max_results (int, optional): <p>The maximum number of change batches that you want Route 53 to return in this response. Specify a value from 1 to 1,000. If you don't specify a value, Route 53 returns up to 100 change batches.</p>
            next_token (str, optional): <p>If the response to a previous <code>ListHostedZoneChangeBatches</code> request included a <code>NextToken</code> element, specify that value here to get the next page of results. If the previous request included any of the following parameters, include them with exactly the same values: <code>SubmittedAfter</code>, <code>SubmittedBefore</code>, <code>SortOrder</code>, and <code>StartAfterChangeId</code>. If you don't, Route 53 returns an <code>InvalidInput</code> error. If you don't specify <code>NextToken</code>, Route 53 returns the first page of results.</p> <p>A <code>NextToken</code> expires 24 hours after Route 53 returns it, and you can use it only with the hosted zone that it was returned for.</p>

        Raises:
            capo_route_53.errors.feature_not_enabled.FeatureNotEnabled: <p>This error occurs when a feature that the operation requires isn't turned on for the hosted zone. For example, the tier of the hosted zone doesn't include Change History. To resolve this error, turn on the feature, or move the hosted zone to a tier that includes it.</p>
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.invalid_pagination_token.InvalidPaginationToken: <p>The value that you specified to get the second or subsequent page of results is invalid.</p>
            capo_route_53.errors.no_such_hosted_zone.NoSuchHostedZone: <p>No hosted zone exists with the ID that you specified.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.list_hosted_zone_change_batches_request.ListHostedZoneChangeBatchesRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.list_hosted_zone_change_batches_response.ListHostedZoneChangeBatchesResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.list_hosted_zone_change_batches

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.list_hosted_zone_change_batches.async_list_hosted_zone_change_batches(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListHostedZoneChangeBatches")
        )
        input_: capo_route_53.types.list_hosted_zone_change_batches_request.ListHostedZoneChangeBatchesRequest = {
            "hosted_zone_id": hosted_zone_id
        }
        if submitted_after is not None:
            input_["submitted_after"] = submitted_after
        if submitted_before is not None:
            input_["submitted_before"] = submitted_before
        if start_after_change_id is not None:
            input_["start_after_change_id"] = start_after_change_id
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

    async def iter_list_hosted_zone_change_batches(
        self,
        *,
        hosted_zone_id: "capo_route_53.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        submitted_after: Optional[
            "capo_route_53.types.change_history_time_bound.ChangeHistoryTimeBound"
        ] = None,
        submitted_before: Optional[
            "capo_route_53.types.change_history_time_bound.ChangeHistoryTimeBound"
        ] = None,
        start_after_change_id: Optional[
            "capo_route_53.types.resource_id.ResourceId"
        ] = None,
        sort_order: Optional[
            "capo_route_53.types.change_history_sort_order.ChangeHistorySortOrder"
        ] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_route_53.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_route_53.types.change_batch_summary.ChangeBatchSummary]":
        _token = next_token
        while True:
            _response = await self.list_hosted_zone_change_batches(
                config_overrides=config_overrides,
                hosted_zone_id=hosted_zone_id,
                submitted_after=submitted_after,
                submitted_before=submitted_before,
                start_after_change_id=start_after_change_id,
                sort_order=sort_order,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("change_batch_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_hosted_zones(
        self,
        *,
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        marker: Optional["capo_route_53.types.page_marker.PageMarker"] = None,
        max_items: Optional[int] = None,
        delegation_set_id: Optional[
            "capo_route_53.types.resource_id.ResourceId"
        ] = None,
        hosted_zone_type: Optional[
            "capo_route_53.types.hosted_zone_type.HostedZoneType"
        ] = None,
    ) -> "capo_route_53.types.list_hosted_zones_response.ListHostedZonesResponse":
        """<p>Retrieves a list of the public and private hosted zones that are associated with the current Amazon Web Services account. The response includes a <code>HostedZones</code> child element for each hosted zone.</p> <p>Amazon Route 53 returns a maximum of 100 items in each response. If you have a lot of hosted zones, you can use the <code>maxitems</code> parameter to list them in groups of up to 100.</p>

        Args:
            marker (str, optional): <p>If the value of <code>IsTruncated</code> in the previous response was <code>true</code>, you have more hosted zones. To get more hosted zones, submit another <code>ListHostedZones</code> request. </p> <p>For the value of <code>marker</code>, specify the value of <code>NextMarker</code> from the previous response, which is the ID of the first hosted zone that Amazon Route 53 will return if you submit another request.</p> <p>If the value of <code>IsTruncated</code> in the previous response was <code>false</code>, there are no more hosted zones to get.</p>
            max_items (int, optional): <p>(Optional) The maximum number of hosted zones that you want Amazon Route 53 to return. If you have more than <code>maxitems</code> hosted zones, the value of <code>IsTruncated</code> in the response is <code>true</code>, and the value of <code>NextMarker</code> is the hosted zone ID of the first hosted zone that Route 53 will return if you submit another request.</p>
            delegation_set_id (str, optional): <p>If you're using reusable delegation sets and you want to list all of the hosted zones that are associated with a reusable delegation set, specify the ID of that reusable delegation set. </p>
            hosted_zone_type (capo_route_53.types.hosted_zone_type.HostedZoneType, optional): <p> (Optional) Specifies if the hosted zone is private. </p>

        Raises:
            capo_route_53.errors.delegation_set_not_reusable.DelegationSetNotReusable: <p>A reusable delegation set with the specified ID does not exist.</p>
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.no_such_delegation_set.NoSuchDelegationSet: <p>A reusable delegation set with the specified ID does not exist.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.list_hosted_zones_request.ListHostedZonesRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.list_hosted_zones_response.ListHostedZonesResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.list_hosted_zones

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.list_hosted_zones.async_list_hosted_zones(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListHostedZones")
        )
        input_: capo_route_53.types.list_hosted_zones_request.ListHostedZonesRequest = {}
        if marker is not None:
            input_["marker"] = marker
        if max_items is not None:
            input_["max_items"] = max_items
        if delegation_set_id is not None:
            input_["delegation_set_id"] = delegation_set_id
        if hosted_zone_type is not None:
            input_["hosted_zone_type"] = hosted_zone_type

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_hosted_zones(
        self,
        *,
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        marker: Optional["capo_route_53.types.page_marker.PageMarker"] = None,
        max_items: Optional[int] = None,
        delegation_set_id: Optional[
            "capo_route_53.types.resource_id.ResourceId"
        ] = None,
        hosted_zone_type: Optional[
            "capo_route_53.types.hosted_zone_type.HostedZoneType"
        ] = None,
    ) -> "AsyncIterator[capo_route_53.types.hosted_zone.HostedZone]":
        _token = marker
        while True:
            _response = await self.list_hosted_zones(
                config_overrides=config_overrides,
                marker=_token,
                max_items=max_items,
                delegation_set_id=delegation_set_id,
                hosted_zone_type=hosted_zone_type,
            )
            _page = _resolve_path(_response, ("hosted_zones",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_marker",))
            if (
                not _next_token
                or _next_token == _token
                or not _resolve_path(_response, ("is_truncated",))
            ):
                break
            _token = _next_token

    async def list_hosted_zones_by_name(
        self,
        *,
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        dns_name: Optional["capo_route_53.types.dns_name.DNSName"] = None,
        hosted_zone_id: Optional["capo_route_53.types.resource_id.ResourceId"] = None,
        max_items: Optional[int] = None,
    ) -> "capo_route_53.types.list_hosted_zones_by_name_response.ListHostedZonesByNameResponse":
        r"""<p>Retrieves a list of your hosted zones in lexicographic order. The response includes a <code>HostedZones</code> child element for each hosted zone created by the current Amazon Web Services account. </p> <p> <code>ListHostedZonesByName</code> sorts hosted zones by name with the labels reversed. For example:</p> <p> <code>com.example.www.</code> </p> <p>Note the trailing dot, which can change the sort order in some circumstances.</p> <p>If the domain name includes escape characters or Punycode, <code>ListHostedZonesByName</code> alphabetizes the domain name using the escaped or Punycoded value, which is the format that Amazon Route 53 saves in its database. For example, to create a hosted zone for exämple.com, you specify ex\344mple.com for the domain name. <code>ListHostedZonesByName</code> alphabetizes it as:</p> <p> <code>com.ex\344mple.</code> </p> <p>The labels are reversed and alphabetized using the escaped value. For more information about valid domain name formats, including internationalized domain names, see <a href="https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/DomainNameFormat.html">DNS Domain Name Format</a> in the <i>Amazon Route 53 Developer Guide</i>.</p> <p>Route 53 returns up to 100 items in each response. If you have a lot of hosted zones, use the <code>MaxItems</code> parameter to list them in groups of up to 100. The response includes values that help navigate from one group of <code>MaxItems</code> hosted zones to the next:</p> <ul> <li> <p>The <code>DNSName</code> and <code>HostedZoneId</code> elements in the response contain the values, if any, specified for the <code>dnsname</code> and <code>hostedzoneid</code> parameters in the request that produced the current response.</p> </li> <li> <p>The <code>MaxItems</code> element in the response contains the value, if any, that you specified for the <code>maxitems</code> parameter in the request that produced the current response.</p> </li> <li> <p>If the value of <code>IsTruncated</code> in the response is true, there are more hosted zones associated with the current Amazon Web Services account. </p> <p>If <code>IsTruncated</code> is false, this response includes the last hosted zone that is associated with the current account. The <code>NextDNSName</code> element and <code>NextHostedZoneId</code> elements are omitted from the response.</p> </li> <li> <p>The <code>NextDNSName</code> and <code>NextHostedZoneId</code> elements in the response contain the domain name and the hosted zone ID of the next hosted zone that is associated with the current Amazon Web Services account. If you want to list more hosted zones, make another call to <code>ListHostedZonesByName</code>, and specify the value of <code>NextDNSName</code> and <code>NextHostedZoneId</code> in the <code>dnsname</code> and <code>hostedzoneid</code> parameters, respectively.</p> </li> </ul>

        Args:
            dns_name (str, optional): <p>(Optional) For your first request to <code>ListHostedZonesByName</code>, include the <code>dnsname</code> parameter only if you want to specify the name of the first hosted zone in the response. If you don't include the <code>dnsname</code> parameter, Amazon Route 53 returns all of the hosted zones that were created by the current Amazon Web Services account, in ASCII order. For subsequent requests, include both <code>dnsname</code> and <code>hostedzoneid</code> parameters. For <code>dnsname</code>, specify the value of <code>NextDNSName</code> from the previous response.</p>
            hosted_zone_id (str, optional): <p>(Optional) For your first request to <code>ListHostedZonesByName</code>, do not include the <code>hostedzoneid</code> parameter.</p> <p>If you have more hosted zones than the value of <code>maxitems</code>, <code>ListHostedZonesByName</code> returns only the first <code>maxitems</code> hosted zones. To get the next group of <code>maxitems</code> hosted zones, submit another request to <code>ListHostedZonesByName</code> and include both <code>dnsname</code> and <code>hostedzoneid</code> parameters. For the value of <code>hostedzoneid</code>, specify the value of the <code>NextHostedZoneId</code> element from the previous response.</p>
            max_items (int, optional): <p>The maximum number of hosted zones to be included in the response body for this request. If you have more than <code>maxitems</code> hosted zones, then the value of the <code>IsTruncated</code> element in the response is true, and the values of <code>NextDNSName</code> and <code>NextHostedZoneId</code> specify the first hosted zone in the next group of <code>maxitems</code> hosted zones. </p>

        Raises:
            capo_route_53.errors.invalid_domain_name.InvalidDomainName: <p>The specified domain name is not valid.</p>
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.list_hosted_zones_by_name_request.ListHostedZonesByNameRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.list_hosted_zones_by_name_response.ListHostedZonesByNameResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.list_hosted_zones_by_name

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.list_hosted_zones_by_name.async_list_hosted_zones_by_name(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListHostedZonesByName")
        )
        input_: capo_route_53.types.list_hosted_zones_by_name_request.ListHostedZonesByNameRequest = {}
        if dns_name is not None:
            input_["dns_name"] = dns_name
        if hosted_zone_id is not None:
            input_["hosted_zone_id"] = hosted_zone_id
        if max_items is not None:
            input_["max_items"] = max_items

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_hosted_zones_by_vpc(
        self,
        *,
        vpc_id: "capo_route_53.types.vpc_id.VPCId",
        vpc_region: "capo_route_53.types.vpc_region.VPCRegion",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        max_items: Optional[int] = None,
        next_token: Optional[
            "capo_route_53.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_route_53.types.list_hosted_zones_by_vpc_response.ListHostedZonesByVPCResponse":
        """<p>Lists all the private hosted zones that a specified VPC is associated with, regardless of which Amazon Web Services account or Amazon Web Services service owns the hosted zones. The <code>HostedZoneOwner</code> structure in the response contains one of the following values:</p> <ul> <li> <p>An <code>OwningAccount</code> element, which contains the account number of either the current Amazon Web Services account or another Amazon Web Services account. Some services, such as Cloud Map, create hosted zones using the current account. </p> </li> <li> <p>An <code>OwningService</code> element, which identifies the Amazon Web Services service that created and owns the hosted zone. For example, if a hosted zone was created by Amazon Elastic File System (Amazon EFS), the value of <code>Owner</code> is <code>efs.amazonaws.com</code>. </p> </li> </ul> <p> <code>ListHostedZonesByVPC</code> returns the hosted zones associated with the specified VPC and does not reflect the hosted zone associations to VPCs via Route 53 Profiles. To get the associations to a Profile, call the <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53profiles_ListProfileResourceAssociations.html">ListProfileResourceAssociations</a> API.</p> <note> <p>When listing private hosted zones, the hosted zone and the Amazon VPC must belong to the same partition where the hosted zones were created. A partition is a group of Amazon Web Services Regions. Each Amazon Web Services account is scoped to one partition.</p> <p>The following are the supported partitions:</p> <ul> <li> <p> <code>aws</code> - Amazon Web Services Regions</p> </li> <li> <p> <code>aws-cn</code> - China Regions</p> </li> <li> <p> <code>aws-us-gov</code> - Amazon Web Services GovCloud (US) Region</p> </li> </ul> <p>For more information, see <a href="https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html">Access Management</a> in the <i>Amazon Web Services General Reference</i>.</p> </note>

        Args:
            vpc_id (str): <p>The ID of the Amazon VPC that you want to list hosted zones for.</p>
            vpc_region (capo_route_53.types.vpc_region.VPCRegion): <p>For the Amazon VPC that you specified for <code>VPCId</code>, the Amazon Web Services Region that you created the VPC in. </p>
            max_items (int, optional): <p>(Optional) The maximum number of hosted zones that you want Amazon Route 53 to return. If the specified VPC is associated with more than <code>MaxItems</code> hosted zones, the response includes a <code>NextToken</code> element. <code>NextToken</code> contains an encrypted token that identifies the first hosted zone that Route 53 will return if you submit another request.</p>
            next_token (str, optional): <p>If the previous response included a <code>NextToken</code> element, the specified VPC is associated with more hosted zones. To get more hosted zones, submit another <code>ListHostedZonesByVPC</code> request. </p> <p>For the value of <code>NextToken</code>, specify the value of <code>NextToken</code> from the previous response.</p> <p>If the previous response didn't include a <code>NextToken</code> element, there are no more hosted zones to get.</p>

        Raises:
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.invalid_pagination_token.InvalidPaginationToken: <p>The value that you specified to get the second or subsequent page of results is invalid.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.list_hosted_zones_by_vpc_request.ListHostedZonesByVPCRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.list_hosted_zones_by_vpc_response.ListHostedZonesByVPCResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.list_hosted_zones_by_vpc

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.list_hosted_zones_by_vpc.async_list_hosted_zones_by_vpc(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListHostedZonesByVPC")
        )
        input_: capo_route_53.types.list_hosted_zones_by_vpc_request.ListHostedZonesByVPCRequest = {
            "vpc_id": vpc_id,
            "vpc_region": vpc_region,
        }
        if max_items is not None:
            input_["max_items"] = max_items
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_hosted_zones_by_vpc(
        self,
        *,
        vpc_id: "capo_route_53.types.vpc_id.VPCId",
        vpc_region: "capo_route_53.types.vpc_region.VPCRegion",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        max_items: Optional[int] = None,
        next_token: Optional[
            "capo_route_53.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_route_53.types.hosted_zone_summary.HostedZoneSummary]":
        _token = next_token
        while True:
            _response = await self.list_hosted_zones_by_vpc(
                config_overrides=config_overrides,
                vpc_id=vpc_id,
                vpc_region=vpc_region,
                max_items=max_items,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("hosted_zone_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_query_logging_configs(
        self,
        *,
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        hosted_zone_id: Optional["capo_route_53.types.resource_id.ResourceId"] = None,
        next_token: Optional[
            "capo_route_53.types.pagination_token.PaginationToken"
        ] = None,
        max_results: Optional[int] = None,
    ) -> "capo_route_53.types.list_query_logging_configs_response.ListQueryLoggingConfigsResponse":
        """<p>Lists the configurations for DNS query logging that are associated with the current Amazon Web Services account or the configuration that is associated with a specified hosted zone.</p> <p>For more information about DNS query logs, see <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_CreateQueryLoggingConfig.html">CreateQueryLoggingConfig</a>. Additional information, including the format of DNS query logs, appears in <a href="https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/query-logs.html">Logging DNS Queries</a> in the <i>Amazon Route 53 Developer Guide</i>.</p>

        Args:
            hosted_zone_id (str, optional): <p>(Optional) If you want to list the query logging configuration that is associated with a hosted zone, specify the ID in <code>HostedZoneId</code>. </p> <p>If you don't specify a hosted zone ID, <code>ListQueryLoggingConfigs</code> returns all of the configurations that are associated with the current Amazon Web Services account.</p>
            next_token (str, optional): <p>(Optional) If the current Amazon Web Services account has more than <code>MaxResults</code> query logging configurations, use <code>NextToken</code> to get the second and subsequent pages of results.</p> <p>For the first <code>ListQueryLoggingConfigs</code> request, omit this value.</p> <p>For the second and subsequent requests, get the value of <code>NextToken</code> from the previous response and specify that value for <code>NextToken</code> in the request.</p>
            max_results (int, optional): <p>(Optional) The maximum number of query logging configurations that you want Amazon Route 53 to return in response to the current request. If the current Amazon Web Services account has more than <code>MaxResults</code> configurations, use the value of <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_ListQueryLoggingConfigs.html#API_ListQueryLoggingConfigs_RequestSyntax">NextToken</a> in the response to get the next page of results.</p> <p>If you don't specify a value for <code>MaxResults</code>, Route 53 returns up to 100 configurations.</p>

        Raises:
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.invalid_pagination_token.InvalidPaginationToken: <p>The value that you specified to get the second or subsequent page of results is invalid.</p>
            capo_route_53.errors.no_such_hosted_zone.NoSuchHostedZone: <p>No hosted zone exists with the ID that you specified.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.list_query_logging_configs_request.ListQueryLoggingConfigsRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.list_query_logging_configs_response.ListQueryLoggingConfigsResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.list_query_logging_configs

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.list_query_logging_configs.async_list_query_logging_configs(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListQueryLoggingConfigs")
        )
        input_: capo_route_53.types.list_query_logging_configs_request.ListQueryLoggingConfigsRequest = {}
        if hosted_zone_id is not None:
            input_["hosted_zone_id"] = hosted_zone_id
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

    async def iter_list_query_logging_configs(
        self,
        *,
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        hosted_zone_id: Optional["capo_route_53.types.resource_id.ResourceId"] = None,
        next_token: Optional[
            "capo_route_53.types.pagination_token.PaginationToken"
        ] = None,
        max_results: Optional[int] = None,
    ) -> "AsyncIterator[capo_route_53.types.query_logging_config.QueryLoggingConfig]":
        _token = next_token
        while True:
            _response = await self.list_query_logging_configs(
                config_overrides=config_overrides,
                hosted_zone_id=hosted_zone_id,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("query_logging_configs",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_resource_record_set_changes(
        self,
        *,
        hosted_zone_id: "capo_route_53.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        record_name: Optional["capo_route_53.types.dns_name.DNSName"] = None,
        record_type: Optional["capo_route_53.types.rr_type.RRType"] = None,
        submitted_after: Optional[
            "capo_route_53.types.change_history_time_bound.ChangeHistoryTimeBound"
        ] = None,
        submitted_before: Optional[
            "capo_route_53.types.change_history_time_bound.ChangeHistoryTimeBound"
        ] = None,
        sort_order: Optional[
            "capo_route_53.types.change_history_sort_order.ChangeHistorySortOrder"
        ] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_route_53.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_route_53.types.list_resource_record_set_changes_response.ListResourceRecordSetChangesResponse":
        """<p>Lists the individual changes in the change history of a hosted zone. Each entry is one change, with the full resource record set that the change wrote or deleted. To list only the changes to the resource record sets that have a specific name and type, specify <code>RecordName</code> and <code>RecordType</code>. Weighted, latency, and other resource record sets that have the same name and type appear as separate entries, each with its <code>SetIdentifier</code>.</p> <p>A change can take a few seconds to appear in <code>ListResourceRecordSetChanges</code> after it appears in <code>ListHostedZoneChangeBatches</code>. For a complete, ordered list of changes, use <code>ListHostedZoneChangeBatches</code>.</p> <p>Results are paginated. To get the next page, use the <code>NextToken</code> value from the response.</p> <p>If Change History isn't turned on for the hosted zone, Route 53 returns a <code>FeatureNotEnabled</code> error.</p>

        Args:
            hosted_zone_id (str): <p>The ID of the hosted zone that you want to list changes for.</p>
            record_name (str, optional): <p>The name of the resource record sets that you want to list changes for, for example, <code>www.example.com</code>. The name must be the name of the hosted zone or a subdomain of it. If you specify <code>RecordName</code>, you must also specify <code>RecordType</code>. If you specify neither, the results include every change in the hosted zone.</p>
            record_type (capo_route_53.types.rr_type.RRType, optional): <p>The DNS record type of the resource record sets that you want to list changes for. If you specify <code>RecordType</code>, you must also specify <code>RecordName</code>.</p>
            submitted_after (str, optional): <p>The start of the time range, in ISO 8601 format with a UTC offset, for example <code>2026-12-01T00:00:00Z</code> or <code>2026-12-01T05:30:00.123+05:30</code>. You can specify up to nine fractional digits. Route 53 rounds a value with more than millisecond precision up to the next millisecond. The range includes <code>SubmittedAfter</code>.</p> <p>If you don't specify a value, the range starts at <code>RetentionStartsAt</code>. If you specify a value that's earlier than <code>RetentionStartsAt</code>, Route 53 returns an <code>InvalidInput</code> error that includes the earliest time that you can specify.</p> <p>Because submit times can be slightly out of order, a returned <code>SubmittedAt</code> can fall just outside the range that you requested.</p>
            submitted_before (str, optional): <p>The end of the time range, in ISO 8601 format with a UTC offset, for example <code>2026-12-02T00:00:00Z</code> or <code>2026-12-02T05:30:00.123+05:30</code>. You can specify up to nine fractional digits. Route 53 rounds a value with more than millisecond precision up to the next millisecond. The range excludes <code>SubmittedBefore</code>. The value must be at least one millisecond later than <code>SubmittedAfter</code>, or later than <code>RetentionStartsAt</code> if you omit <code>SubmittedAfter</code>.</p> <p>If the range ends within a few seconds of the current time, a later request for the same range might return more changes.</p>
            sort_order (capo_route_53.types.change_history_sort_order.ChangeHistorySortOrder, optional): <p>The order in which you want Route 53 to return changes. Valid values:</p> <ul> <li> <p> <code>DESCENDING</code> – Newest first. This is the default.</p> </li> <li> <p> <code>ASCENDING</code> – Oldest first.</p> </li> </ul>
            max_results (int, optional): <p>The maximum number of changes that you want Route 53 to return in this response. Specify a value from 1 to 100. If you don't specify a value, Route 53 returns up to 100 changes.</p>
            next_token (str, optional): <p>If the response to a previous <code>ListResourceRecordSetChanges</code> request included a <code>NextToken</code> element, specify that value here to get the next page of results. If the previous request included any of the following parameters, include them with exactly the same values: <code>SubmittedAfter</code>, <code>SubmittedBefore</code>, <code>SortOrder</code>, <code>RecordName</code>, and <code>RecordType</code>. If you don't, Route 53 returns an <code>InvalidInput</code> error. If you don't specify <code>NextToken</code>, Route 53 returns the first page of results.</p> <p>A <code>NextToken</code> expires 24 hours after Route 53 returns it, and you can use it only with the hosted zone that it was returned for.</p>

        Raises:
            capo_route_53.errors.feature_not_enabled.FeatureNotEnabled: <p>This error occurs when a feature that the operation requires isn't turned on for the hosted zone. For example, the tier of the hosted zone doesn't include Change History. To resolve this error, turn on the feature, or move the hosted zone to a tier that includes it.</p>
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.invalid_pagination_token.InvalidPaginationToken: <p>The value that you specified to get the second or subsequent page of results is invalid.</p>
            capo_route_53.errors.no_such_hosted_zone.NoSuchHostedZone: <p>No hosted zone exists with the ID that you specified.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.list_resource_record_set_changes_request.ListResourceRecordSetChangesRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.list_resource_record_set_changes_response.ListResourceRecordSetChangesResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.list_resource_record_set_changes

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.list_resource_record_set_changes.async_list_resource_record_set_changes(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListResourceRecordSetChanges")
        )
        input_: capo_route_53.types.list_resource_record_set_changes_request.ListResourceRecordSetChangesRequest = {
            "hosted_zone_id": hosted_zone_id
        }
        if record_name is not None:
            input_["record_name"] = record_name
        if record_type is not None:
            input_["record_type"] = record_type
        if submitted_after is not None:
            input_["submitted_after"] = submitted_after
        if submitted_before is not None:
            input_["submitted_before"] = submitted_before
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

    async def iter_list_resource_record_set_changes(
        self,
        *,
        hosted_zone_id: "capo_route_53.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        record_name: Optional["capo_route_53.types.dns_name.DNSName"] = None,
        record_type: Optional["capo_route_53.types.rr_type.RRType"] = None,
        submitted_after: Optional[
            "capo_route_53.types.change_history_time_bound.ChangeHistoryTimeBound"
        ] = None,
        submitted_before: Optional[
            "capo_route_53.types.change_history_time_bound.ChangeHistoryTimeBound"
        ] = None,
        sort_order: Optional[
            "capo_route_53.types.change_history_sort_order.ChangeHistorySortOrder"
        ] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_route_53.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_route_53.types.resource_record_set_change.ResourceRecordSetChange]":
        _token = next_token
        while True:
            _response = await self.list_resource_record_set_changes(
                config_overrides=config_overrides,
                hosted_zone_id=hosted_zone_id,
                record_name=record_name,
                record_type=record_type,
                submitted_after=submitted_after,
                submitted_before=submitted_before,
                sort_order=sort_order,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("resource_record_set_changes",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_resource_record_set_protections(
        self,
        *,
        hosted_zone_id: "capo_route_53.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        start_record_name: Optional["capo_route_53.types.dns_name.DNSName"] = None,
        start_record_type: Optional["capo_route_53.types.rr_type.RRType"] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_route_53.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_route_53.types.list_resource_record_set_protections_response.ListResourceRecordSetProtectionsResponse":
        """<p>Lists the resource record set protections in a hosted zone. We recommend using pagination to ensure that the operation returns quickly and successfully.</p> <p>If the response includes a <code>NextToken</code> element, there are more protections to list. To get the next page of results, submit another request and specify the value of <code>NextToken</code> in the <code>NextToken</code> parameter.</p>

        Args:
            hosted_zone_id (str): <p>The ID of the hosted zone that contains the protections that you want to list.</p>
            start_record_name (str, optional): <p>The first resource record set name that you want Route 53 to list protections for. If you don't specify a value, the list starts with the first protection in the hosted zone.</p> <p>If you specify <code>NextToken</code>, Route 53 ignores <code>StartRecordName</code>.</p>
            start_record_type (capo_route_53.types.rr_type.RRType, optional): <p>The first resource record set type, within the name specified by <code>StartRecordName</code>, that you want Route 53 to list protections for. If you specify <code>StartRecordType</code>, you must also specify <code>StartRecordName</code>.</p> <p>If you specify <code>NextToken</code>, Route 53 ignores <code>StartRecordType</code>.</p>
            max_results (int, optional): <p>The maximum number of protections that you want Route 53 to return in this response. If you don't specify a value, or if you specify a value greater than 300, Route 53 returns up to 300 protections.</p>
            next_token (str, optional): <p>If the response to a previous <code>ListResourceRecordSetProtections</code> request included a <code>NextToken</code> element, specify that value here to get the next page of results.</p>

        Raises:
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.invalid_pagination_token.InvalidPaginationToken: <p>The value that you specified to get the second or subsequent page of results is invalid.</p>
            capo_route_53.errors.no_such_hosted_zone.NoSuchHostedZone: <p>No hosted zone exists with the ID that you specified.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.list_resource_record_set_protections_request.ListResourceRecordSetProtectionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.list_resource_record_set_protections_response.ListResourceRecordSetProtectionsResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.list_resource_record_set_protections

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.list_resource_record_set_protections.async_list_resource_record_set_protections(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListResourceRecordSetProtections")
        )
        input_: capo_route_53.types.list_resource_record_set_protections_request.ListResourceRecordSetProtectionsRequest = {
            "hosted_zone_id": hosted_zone_id
        }
        if start_record_name is not None:
            input_["start_record_name"] = start_record_name
        if start_record_type is not None:
            input_["start_record_type"] = start_record_type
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

    async def iter_list_resource_record_set_protections(
        self,
        *,
        hosted_zone_id: "capo_route_53.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        start_record_name: Optional["capo_route_53.types.dns_name.DNSName"] = None,
        start_record_type: Optional["capo_route_53.types.rr_type.RRType"] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_route_53.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_route_53.types.resource_record_set_protection.ResourceRecordSetProtection]":
        _token = next_token
        while True:
            _response = await self.list_resource_record_set_protections(
                config_overrides=config_overrides,
                hosted_zone_id=hosted_zone_id,
                start_record_name=start_record_name,
                start_record_type=start_record_type,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("resource_record_set_protections",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_resource_record_sets(
        self,
        *,
        hosted_zone_id: "capo_route_53.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        start_record_name: Optional["capo_route_53.types.dns_name.DNSName"] = None,
        start_record_type: Optional["capo_route_53.types.rr_type.RRType"] = None,
        start_record_identifier: Optional[
            "capo_route_53.types.resource_record_set_identifier.ResourceRecordSetIdentifier"
        ] = None,
        max_items: Optional[int] = None,
    ) -> "capo_route_53.types.list_resource_record_sets_response.ListResourceRecordSetsResponse":
        """<p>Lists the resource record sets in a specified hosted zone.</p> <p> <code>ListResourceRecordSets</code> returns up to 300 resource record sets at a time in ASCII order, beginning at a position specified by the <code>name</code> and <code>type</code> elements.</p> <p> <b>Sort order</b> </p> <p> <code>ListResourceRecordSets</code> sorts results first by DNS name with the labels reversed, for example:</p> <p> <code>com.example.www.</code> </p> <p>Note the trailing dot, which can change the sort order when the record name contains characters that appear before <code>.</code> (decimal 46) in the ASCII table. These characters include the following: <code>! " # $ % & ' ( ) * + , -</code> </p> <p>When multiple records have the same DNS name, <code>ListResourceRecordSets</code> sorts results by the record type.</p> <p> <b>Specifying where to start listing records</b> </p> <p>You can use the name and type elements to specify the resource record set that the list begins with:</p> <dl> <dt>If you do not specify Name or Type</dt> <dd> <p>The results begin with the first resource record set that the hosted zone contains.</p> </dd> <dt>If you specify Name but not Type</dt> <dd> <p>The results begin with the first resource record set in the list whose name is greater than or equal to <code>Name</code>.</p> </dd> <dt>If you specify Type but not Name</dt> <dd> <p>Amazon Route 53 returns the <code>InvalidInput</code> error.</p> </dd> <dt>If you specify both Name and Type</dt> <dd> <p>The results begin with the first resource record set in the list whose name is greater than or equal to <code>Name</code>, and whose type is greater than or equal to <code>Type</code>.</p> <note> <p>Type is only used to sort between records with the same record Name.</p> </note> </dd> </dl> <p> <b>Resource record sets that are PENDING</b> </p> <p>This action returns the most current version of the records. This includes records that are <code>PENDING</code>, and that are not yet available on all Route 53 DNS servers.</p> <p> <b>Changing resource record sets</b> </p> <p>To ensure that you get an accurate listing of the resource record sets for a hosted zone at a point in time, do not submit a <code>ChangeResourceRecordSets</code> request while you're paging through the results of a <code>ListResourceRecordSets</code> request. If you do, some pages may display results without the latest changes while other pages display results with the latest changes.</p> <p> <b>Displaying the next page of results</b> </p> <p>If a <code>ListResourceRecordSets</code> command returns more than one page of results, the value of <code>IsTruncated</code> is <code>true</code>. To display the next page of results, get the values of <code>NextRecordName</code>, <code>NextRecordType</code>, and <code>NextRecordIdentifier</code> (if any) from the response. Then submit another <code>ListResourceRecordSets</code> request, and specify those values for <code>StartRecordName</code>, <code>StartRecordType</code>, and <code>StartRecordIdentifier</code>.</p>

        Args:
            hosted_zone_id (str): <p>The ID of the hosted zone that contains the resource record sets that you want to list.</p>
            start_record_name (str, optional): <p>The first name in the lexicographic ordering of resource record sets that you want to list. If the specified record name doesn't exist, the results begin with the first resource record set that has a name greater than the value of <code>name</code>.</p>
            start_record_type (capo_route_53.types.rr_type.RRType, optional): <p>The type of resource record set to begin the record listing from.</p> <p>Valid values for basic resource record sets: <code>A</code> | <code>AAAA</code> | <code>CAA</code> | <code>CNAME</code> | <code>MX</code> | <code>NAPTR</code> | <code>NS</code> | <code>PTR</code> | <code>SOA</code> | <code>SPF</code> | <code>SRV</code> | <code>TXT</code> </p> <p>Values for weighted, latency, geolocation, and failover resource record sets: <code>A</code> | <code>AAAA</code> | <code>CAA</code> | <code>CNAME</code> | <code>MX</code> | <code>NAPTR</code> | <code>PTR</code> | <code>SPF</code> | <code>SRV</code> | <code>TXT</code> </p> <p>Values for alias resource record sets: </p> <ul> <li> <p> <b>API Gateway custom regional API or edge-optimized API</b>: A</p> </li> <li> <p> <b>CloudFront distribution</b>: A or AAAA</p> </li> <li> <p> <b>Elastic Beanstalk environment that has a regionalized subdomain</b>: A</p> </li> <li> <p> <b>Elastic Load Balancing load balancer</b>: A | AAAA</p> </li> <li> <p> <b>S3 bucket</b>: A</p> </li> <li> <p> <b>VPC interface VPC endpoint</b>: A</p> </li> <li> <p> <b>Another resource record set in this hosted zone:</b> The type of the resource record set that the alias references.</p> </li> </ul> <p>Constraint: Specifying <code>type</code> without specifying <code>name</code> returns an <code>InvalidInput</code> error.</p>
            start_record_identifier (str, optional): <p> <i>Resource record sets that have a routing policy other than simple:</i> If results were truncated for a given DNS name and type, specify the value of <code>NextRecordIdentifier</code> from the previous response to get the next resource record set that has the current DNS name and type.</p>
            max_items (int, optional): <p>(Optional) The maximum number of resource records sets to include in the response body for this request. If the response includes more than <code>maxitems</code> resource record sets, the value of the <code>IsTruncated</code> element in the response is <code>true</code>, and the values of the <code>NextRecordName</code> and <code>NextRecordType</code> elements in the response identify the first resource record set in the next group of <code>maxitems</code> resource record sets.</p>

        Raises:
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.no_such_hosted_zone.NoSuchHostedZone: <p>No hosted zone exists with the ID that you specified.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.list_resource_record_sets_request.ListResourceRecordSetsRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.list_resource_record_sets_response.ListResourceRecordSetsResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.list_resource_record_sets

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.list_resource_record_sets.async_list_resource_record_sets(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListResourceRecordSets")
        )
        input_: capo_route_53.types.list_resource_record_sets_request.ListResourceRecordSetsRequest = {
            "hosted_zone_id": hosted_zone_id
        }
        if start_record_name is not None:
            input_["start_record_name"] = start_record_name
        if start_record_type is not None:
            input_["start_record_type"] = start_record_type
        if start_record_identifier is not None:
            input_["start_record_identifier"] = start_record_identifier
        if max_items is not None:
            input_["max_items"] = max_items

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_reusable_delegation_sets(
        self,
        *,
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        marker: Optional["capo_route_53.types.page_marker.PageMarker"] = None,
        max_items: Optional[int] = None,
    ) -> "capo_route_53.types.list_reusable_delegation_sets_response.ListReusableDelegationSetsResponse":
        """<p>Retrieves a list of the reusable delegation sets that are associated with the current Amazon Web Services account.</p>

        Args:
            marker (str, optional): <p>If the value of <code>IsTruncated</code> in the previous response was <code>true</code>, you have more reusable delegation sets. To get another group, submit another <code>ListReusableDelegationSets</code> request. </p> <p>For the value of <code>marker</code>, specify the value of <code>NextMarker</code> from the previous response, which is the ID of the first reusable delegation set that Amazon Route 53 will return if you submit another request.</p> <p>If the value of <code>IsTruncated</code> in the previous response was <code>false</code>, there are no more reusable delegation sets to get.</p>
            max_items (int, optional): <p>The number of reusable delegation sets that you want Amazon Route 53 to return in the response to this request. If you specify a value greater than 100, Route 53 returns only the first 100 reusable delegation sets.</p>

        Raises:
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.list_reusable_delegation_sets_request.ListReusableDelegationSetsRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.list_reusable_delegation_sets_response.ListReusableDelegationSetsResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.list_reusable_delegation_sets

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.list_reusable_delegation_sets.async_list_reusable_delegation_sets(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListReusableDelegationSets")
        )
        input_: capo_route_53.types.list_reusable_delegation_sets_request.ListReusableDelegationSetsRequest = {}
        if marker is not None:
            input_["marker"] = marker
        if max_items is not None:
            input_["max_items"] = max_items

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
        resource_type: "capo_route_53.types.tag_resource_type.TagResourceType",
        resource_id: "capo_route_53.types.tag_resource_id.TagResourceId",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> "capo_route_53.types.list_tags_for_resource_response.ListTagsForResourceResponse":
        """<p>Lists tags for one health check or hosted zone. </p> <p>For information about using tags for cost allocation, see <a href="https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/cost-alloc-tags.html">Using Cost Allocation Tags</a> in the <i>Billing and Cost Management User Guide</i>.</p>

        Args:
            resource_type (capo_route_53.types.tag_resource_type.TagResourceType): <p>The type of the resource.</p> <ul> <li> <p>The resource type for health checks is <code>healthcheck</code>.</p> </li> <li> <p>The resource type for health check sources is <code>healthchecksource</code>.</p> </li> <li> <p>The resource type for hosted zones is <code>hostedzone</code>.</p> </li> </ul>
            resource_id (str): <p>The ID of the resource for which you want to retrieve tags.</p>

        Raises:
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.no_such_health_check.NoSuchHealthCheck: <p>No health check exists with the specified ID.</p>
            capo_route_53.errors.no_such_health_check_source.NoSuchHealthCheckSource: <p>No health check source exists with the specified ID. Verify that the ID is correct and that the health check source hasn't been deleted.</p>
            capo_route_53.errors.no_such_hosted_zone.NoSuchHostedZone: <p>No hosted zone exists with the ID that you specified.</p>
            capo_route_53.errors.prior_request_not_complete.PriorRequestNotComplete: <p>If Amazon Route 53 can't process a request before the next request arrives, it will reject subsequent requests for the same hosted zone and return an <code>HTTP 400 error</code> (<code>Bad request</code>). If Route 53 returns this error repeatedly for the same request, we recommend that you wait, in intervals of increasing duration, before you try the request again.</p>
            capo_route_53.errors.throttling_exception.ThrottlingException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_route_53.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
            "resource_type": resource_type,
            "resource_id": resource_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_tags_for_resources(
        self,
        *,
        resource_type: "capo_route_53.types.tag_resource_type.TagResourceType",
        resource_ids: "capo_route_53.types.tag_resource_id_list.TagResourceIdList",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> "capo_route_53.types.list_tags_for_resources_response.ListTagsForResourcesResponse":
        """<p>Lists tags for up to 10 health checks or hosted zones.</p> <p>For information about using tags for cost allocation, see <a href="https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/cost-alloc-tags.html">Using Cost Allocation Tags</a> in the <i>Billing and Cost Management User Guide</i>.</p>

        Args:
            resource_type (capo_route_53.types.tag_resource_type.TagResourceType): <p>The type of the resources.</p> <ul> <li> <p>The resource type for health checks is <code>healthcheck</code>.</p> </li> <li> <p>The resource type for health check sources is <code>healthchecksource</code>.</p> </li> <li> <p>The resource type for hosted zones is <code>hostedzone</code>.</p> </li> </ul>
            resource_ids (list[str]): <p>A complex type that contains the ResourceId element for each resource for which you want to get a list of tags.</p>

        Raises:
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.no_such_health_check.NoSuchHealthCheck: <p>No health check exists with the specified ID.</p>
            capo_route_53.errors.no_such_health_check_source.NoSuchHealthCheckSource: <p>No health check source exists with the specified ID. Verify that the ID is correct and that the health check source hasn't been deleted.</p>
            capo_route_53.errors.no_such_hosted_zone.NoSuchHostedZone: <p>No hosted zone exists with the ID that you specified.</p>
            capo_route_53.errors.prior_request_not_complete.PriorRequestNotComplete: <p>If Amazon Route 53 can't process a request before the next request arrives, it will reject subsequent requests for the same hosted zone and return an <code>HTTP 400 error</code> (<code>Bad request</code>). If Route 53 returns this error repeatedly for the same request, we recommend that you wait, in intervals of increasing duration, before you try the request again.</p>
            capo_route_53.errors.throttling_exception.ThrottlingException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.list_tags_for_resources_request.ListTagsForResourcesRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.list_tags_for_resources_response.ListTagsForResourcesResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.list_tags_for_resources

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.list_tags_for_resources.async_list_tags_for_resources(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResources")
        )
        input_: capo_route_53.types.list_tags_for_resources_request.ListTagsForResourcesRequest = {
            "resource_type": resource_type,
            "resource_ids": resource_ids,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_traffic_policies(
        self,
        *,
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        traffic_policy_id_marker: Optional[
            "capo_route_53.types.traffic_policy_id.TrafficPolicyId"
        ] = None,
        max_items: Optional[int] = None,
    ) -> (
        "capo_route_53.types.list_traffic_policies_response.ListTrafficPoliciesResponse"
    ):
        """<p>Gets information about the latest version for every traffic policy that is associated with the current Amazon Web Services account. Policies are listed in the order that they were created in. </p> <p>For information about how of deleting a traffic policy affects the response from <code>ListTrafficPolicies</code>, see <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_DeleteTrafficPolicy.html">DeleteTrafficPolicy</a>. </p>

        Args:
            traffic_policy_id_marker (str, optional): <p>(Conditional) For your first request to <code>ListTrafficPolicies</code>, don't include the <code>TrafficPolicyIdMarker</code> parameter.</p> <p>If you have more traffic policies than the value of <code>MaxItems</code>, <code>ListTrafficPolicies</code> returns only the first <code>MaxItems</code> traffic policies. To get the next group of policies, submit another request to <code>ListTrafficPolicies</code>. For the value of <code>TrafficPolicyIdMarker</code>, specify the value of <code>TrafficPolicyIdMarker</code> that was returned in the previous response.</p>
            max_items (int, optional): <p>(Optional) The maximum number of traffic policies that you want Amazon Route 53 to return in response to this request. If you have more than <code>MaxItems</code> traffic policies, the value of <code>IsTruncated</code> in the response is <code>true</code>, and the value of <code>TrafficPolicyIdMarker</code> is the ID of the first traffic policy that Route 53 will return if you submit another request.</p>

        Raises:
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.list_traffic_policies_request.ListTrafficPoliciesRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.list_traffic_policies_response.ListTrafficPoliciesResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.list_traffic_policies

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.list_traffic_policies.async_list_traffic_policies(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTrafficPolicies")
        )
        input_: capo_route_53.types.list_traffic_policies_request.ListTrafficPoliciesRequest = {}
        if traffic_policy_id_marker is not None:
            input_["traffic_policy_id_marker"] = traffic_policy_id_marker
        if max_items is not None:
            input_["max_items"] = max_items

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_traffic_policy_instances(
        self,
        *,
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        hosted_zone_id_marker: Optional[
            "capo_route_53.types.resource_id.ResourceId"
        ] = None,
        traffic_policy_instance_name_marker: Optional[
            "capo_route_53.types.dns_name.DNSName"
        ] = None,
        traffic_policy_instance_type_marker: Optional[
            "capo_route_53.types.rr_type.RRType"
        ] = None,
        max_items: Optional[int] = None,
    ) -> "capo_route_53.types.list_traffic_policy_instances_response.ListTrafficPolicyInstancesResponse":
        """<p>Gets information about the traffic policy instances that you created by using the current Amazon Web Services account.</p> <note> <p>After you submit an <code>UpdateTrafficPolicyInstance</code> request, there's a brief delay while Amazon Route 53 creates the resource record sets that are specified in the traffic policy definition. For more information, see the <code>State</code> response element.</p> </note> <p>Route 53 returns a maximum of 100 items in each response. If you have a lot of traffic policy instances, you can use the <code>MaxItems</code> parameter to list them in groups of up to 100.</p>

        Args:
            hosted_zone_id_marker (str, optional): <p>If the value of <code>IsTruncated</code> in the previous response was <code>true</code>, you have more traffic policy instances. To get more traffic policy instances, submit another <code>ListTrafficPolicyInstances</code> request. For the value of <code>HostedZoneId</code>, specify the value of <code>HostedZoneIdMarker</code> from the previous response, which is the hosted zone ID of the first traffic policy instance in the next group of traffic policy instances.</p> <p>If the value of <code>IsTruncated</code> in the previous response was <code>false</code>, there are no more traffic policy instances to get.</p>
            traffic_policy_instance_name_marker (str, optional): <p>If the value of <code>IsTruncated</code> in the previous response was <code>true</code>, you have more traffic policy instances. To get more traffic policy instances, submit another <code>ListTrafficPolicyInstances</code> request. For the value of <code>trafficpolicyinstancename</code>, specify the value of <code>TrafficPolicyInstanceNameMarker</code> from the previous response, which is the name of the first traffic policy instance in the next group of traffic policy instances.</p> <p>If the value of <code>IsTruncated</code> in the previous response was <code>false</code>, there are no more traffic policy instances to get.</p>
            traffic_policy_instance_type_marker (capo_route_53.types.rr_type.RRType, optional): <p>If the value of <code>IsTruncated</code> in the previous response was <code>true</code>, you have more traffic policy instances. To get more traffic policy instances, submit another <code>ListTrafficPolicyInstances</code> request. For the value of <code>trafficpolicyinstancetype</code>, specify the value of <code>TrafficPolicyInstanceTypeMarker</code> from the previous response, which is the type of the first traffic policy instance in the next group of traffic policy instances.</p> <p>If the value of <code>IsTruncated</code> in the previous response was <code>false</code>, there are no more traffic policy instances to get.</p>
            max_items (int, optional): <p>The maximum number of traffic policy instances that you want Amazon Route 53 to return in response to a <code>ListTrafficPolicyInstances</code> request. If you have more than <code>MaxItems</code> traffic policy instances, the value of the <code>IsTruncated</code> element in the response is <code>true</code>, and the values of <code>HostedZoneIdMarker</code>, <code>TrafficPolicyInstanceNameMarker</code>, and <code>TrafficPolicyInstanceTypeMarker</code> represent the first traffic policy instance in the next group of <code>MaxItems</code> traffic policy instances.</p>

        Raises:
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.no_such_traffic_policy_instance.NoSuchTrafficPolicyInstance: <p>No traffic policy instance exists with the specified ID.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.list_traffic_policy_instances_request.ListTrafficPolicyInstancesRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.list_traffic_policy_instances_response.ListTrafficPolicyInstancesResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.list_traffic_policy_instances

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.list_traffic_policy_instances.async_list_traffic_policy_instances(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTrafficPolicyInstances")
        )
        input_: capo_route_53.types.list_traffic_policy_instances_request.ListTrafficPolicyInstancesRequest = {}
        if hosted_zone_id_marker is not None:
            input_["hosted_zone_id_marker"] = hosted_zone_id_marker
        if traffic_policy_instance_name_marker is not None:
            input_["traffic_policy_instance_name_marker"] = (
                traffic_policy_instance_name_marker
            )
        if traffic_policy_instance_type_marker is not None:
            input_["traffic_policy_instance_type_marker"] = (
                traffic_policy_instance_type_marker
            )
        if max_items is not None:
            input_["max_items"] = max_items

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_traffic_policy_instances_by_hosted_zone(
        self,
        *,
        hosted_zone_id: "capo_route_53.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        traffic_policy_instance_name_marker: Optional[
            "capo_route_53.types.dns_name.DNSName"
        ] = None,
        traffic_policy_instance_type_marker: Optional[
            "capo_route_53.types.rr_type.RRType"
        ] = None,
        max_items: Optional[int] = None,
    ) -> "capo_route_53.types.list_traffic_policy_instances_by_hosted_zone_response.ListTrafficPolicyInstancesByHostedZoneResponse":
        """<p>Gets information about the traffic policy instances that you created in a specified hosted zone.</p> <note> <p>After you submit a <code>CreateTrafficPolicyInstance</code> or an <code>UpdateTrafficPolicyInstance</code> request, there's a brief delay while Amazon Route 53 creates the resource record sets that are specified in the traffic policy definition. For more information, see the <code>State</code> response element.</p> </note> <p>Route 53 returns a maximum of 100 items in each response. If you have a lot of traffic policy instances, you can use the <code>MaxItems</code> parameter to list them in groups of up to 100.</p>

        Args:
            hosted_zone_id (str): <p>The ID of the hosted zone that you want to list traffic policy instances for.</p>
            traffic_policy_instance_name_marker (str, optional): <p>If the value of <code>IsTruncated</code> in the previous response is true, you have more traffic policy instances. To get more traffic policy instances, submit another <code>ListTrafficPolicyInstances</code> request. For the value of <code>trafficpolicyinstancename</code>, specify the value of <code>TrafficPolicyInstanceNameMarker</code> from the previous response, which is the name of the first traffic policy instance in the next group of traffic policy instances.</p> <p>If the value of <code>IsTruncated</code> in the previous response was <code>false</code>, there are no more traffic policy instances to get.</p>
            traffic_policy_instance_type_marker (capo_route_53.types.rr_type.RRType, optional): <p>If the value of <code>IsTruncated</code> in the previous response is true, you have more traffic policy instances. To get more traffic policy instances, submit another <code>ListTrafficPolicyInstances</code> request. For the value of <code>trafficpolicyinstancetype</code>, specify the value of <code>TrafficPolicyInstanceTypeMarker</code> from the previous response, which is the type of the first traffic policy instance in the next group of traffic policy instances.</p> <p>If the value of <code>IsTruncated</code> in the previous response was <code>false</code>, there are no more traffic policy instances to get.</p>
            max_items (int, optional): <p>The maximum number of traffic policy instances to be included in the response body for this request. If you have more than <code>MaxItems</code> traffic policy instances, the value of the <code>IsTruncated</code> element in the response is <code>true</code>, and the values of <code>HostedZoneIdMarker</code>, <code>TrafficPolicyInstanceNameMarker</code>, and <code>TrafficPolicyInstanceTypeMarker</code> represent the first traffic policy instance that Amazon Route 53 will return if you submit another request.</p>

        Raises:
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.no_such_hosted_zone.NoSuchHostedZone: <p>No hosted zone exists with the ID that you specified.</p>
            capo_route_53.errors.no_such_traffic_policy_instance.NoSuchTrafficPolicyInstance: <p>No traffic policy instance exists with the specified ID.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.list_traffic_policy_instances_by_hosted_zone_request.ListTrafficPolicyInstancesByHostedZoneRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.list_traffic_policy_instances_by_hosted_zone_response.ListTrafficPolicyInstancesByHostedZoneResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.list_traffic_policy_instances_by_hosted_zone

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.list_traffic_policy_instances_by_hosted_zone.async_list_traffic_policy_instances_by_hosted_zone(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTrafficPolicyInstancesByHostedZone")
        )
        input_: capo_route_53.types.list_traffic_policy_instances_by_hosted_zone_request.ListTrafficPolicyInstancesByHostedZoneRequest = {
            "hosted_zone_id": hosted_zone_id
        }
        if traffic_policy_instance_name_marker is not None:
            input_["traffic_policy_instance_name_marker"] = (
                traffic_policy_instance_name_marker
            )
        if traffic_policy_instance_type_marker is not None:
            input_["traffic_policy_instance_type_marker"] = (
                traffic_policy_instance_type_marker
            )
        if max_items is not None:
            input_["max_items"] = max_items

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_traffic_policy_instances_by_policy(
        self,
        *,
        traffic_policy_id: "capo_route_53.types.traffic_policy_id.TrafficPolicyId",
        traffic_policy_version: "capo_route_53.types.traffic_policy_version.TrafficPolicyVersion",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        hosted_zone_id_marker: Optional[
            "capo_route_53.types.resource_id.ResourceId"
        ] = None,
        traffic_policy_instance_name_marker: Optional[
            "capo_route_53.types.dns_name.DNSName"
        ] = None,
        traffic_policy_instance_type_marker: Optional[
            "capo_route_53.types.rr_type.RRType"
        ] = None,
        max_items: Optional[int] = None,
    ) -> "capo_route_53.types.list_traffic_policy_instances_by_policy_response.ListTrafficPolicyInstancesByPolicyResponse":
        """<p>Gets information about the traffic policy instances that you created by using a specify traffic policy version.</p> <note> <p>After you submit a <code>CreateTrafficPolicyInstance</code> or an <code>UpdateTrafficPolicyInstance</code> request, there's a brief delay while Amazon Route 53 creates the resource record sets that are specified in the traffic policy definition. For more information, see the <code>State</code> response element.</p> </note> <p>Route 53 returns a maximum of 100 items in each response. If you have a lot of traffic policy instances, you can use the <code>MaxItems</code> parameter to list them in groups of up to 100.</p>

        Args:
            traffic_policy_id (str): <p>The ID of the traffic policy for which you want to list traffic policy instances.</p>
            traffic_policy_version (int): <p>The version of the traffic policy for which you want to list traffic policy instances. The version must be associated with the traffic policy that is specified by <code>TrafficPolicyId</code>.</p>
            hosted_zone_id_marker (str, optional): <p>If the value of <code>IsTruncated</code> in the previous response was <code>true</code>, you have more traffic policy instances. To get more traffic policy instances, submit another <code>ListTrafficPolicyInstancesByPolicy</code> request. </p> <p>For the value of <code>hostedzoneid</code>, specify the value of <code>HostedZoneIdMarker</code> from the previous response, which is the hosted zone ID of the first traffic policy instance that Amazon Route 53 will return if you submit another request.</p> <p>If the value of <code>IsTruncated</code> in the previous response was <code>false</code>, there are no more traffic policy instances to get.</p>
            traffic_policy_instance_name_marker (str, optional): <p>If the value of <code>IsTruncated</code> in the previous response was <code>true</code>, you have more traffic policy instances. To get more traffic policy instances, submit another <code>ListTrafficPolicyInstancesByPolicy</code> request.</p> <p>For the value of <code>trafficpolicyinstancename</code>, specify the value of <code>TrafficPolicyInstanceNameMarker</code> from the previous response, which is the name of the first traffic policy instance that Amazon Route 53 will return if you submit another request.</p> <p>If the value of <code>IsTruncated</code> in the previous response was <code>false</code>, there are no more traffic policy instances to get.</p>
            traffic_policy_instance_type_marker (capo_route_53.types.rr_type.RRType, optional): <p>If the value of <code>IsTruncated</code> in the previous response was <code>true</code>, you have more traffic policy instances. To get more traffic policy instances, submit another <code>ListTrafficPolicyInstancesByPolicy</code> request.</p> <p>For the value of <code>trafficpolicyinstancetype</code>, specify the value of <code>TrafficPolicyInstanceTypeMarker</code> from the previous response, which is the name of the first traffic policy instance that Amazon Route 53 will return if you submit another request.</p> <p>If the value of <code>IsTruncated</code> in the previous response was <code>false</code>, there are no more traffic policy instances to get.</p>
            max_items (int, optional): <p>The maximum number of traffic policy instances to be included in the response body for this request. If you have more than <code>MaxItems</code> traffic policy instances, the value of the <code>IsTruncated</code> element in the response is <code>true</code>, and the values of <code>HostedZoneIdMarker</code>, <code>TrafficPolicyInstanceNameMarker</code>, and <code>TrafficPolicyInstanceTypeMarker</code> represent the first traffic policy instance that Amazon Route 53 will return if you submit another request.</p>

        Raises:
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.no_such_traffic_policy.NoSuchTrafficPolicy: <p>No traffic policy exists with the specified ID.</p>
            capo_route_53.errors.no_such_traffic_policy_instance.NoSuchTrafficPolicyInstance: <p>No traffic policy instance exists with the specified ID.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.list_traffic_policy_instances_by_policy_request.ListTrafficPolicyInstancesByPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.list_traffic_policy_instances_by_policy_response.ListTrafficPolicyInstancesByPolicyResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.list_traffic_policy_instances_by_policy

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.list_traffic_policy_instances_by_policy.async_list_traffic_policy_instances_by_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTrafficPolicyInstancesByPolicy")
        )
        input_: capo_route_53.types.list_traffic_policy_instances_by_policy_request.ListTrafficPolicyInstancesByPolicyRequest = {
            "traffic_policy_id": traffic_policy_id,
            "traffic_policy_version": traffic_policy_version,
        }
        if hosted_zone_id_marker is not None:
            input_["hosted_zone_id_marker"] = hosted_zone_id_marker
        if traffic_policy_instance_name_marker is not None:
            input_["traffic_policy_instance_name_marker"] = (
                traffic_policy_instance_name_marker
            )
        if traffic_policy_instance_type_marker is not None:
            input_["traffic_policy_instance_type_marker"] = (
                traffic_policy_instance_type_marker
            )
        if max_items is not None:
            input_["max_items"] = max_items

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_traffic_policy_versions(
        self,
        *,
        id: "capo_route_53.types.traffic_policy_id.TrafficPolicyId",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        traffic_policy_version_marker: Optional[
            "capo_route_53.types.traffic_policy_version_marker.TrafficPolicyVersionMarker"
        ] = None,
        max_items: Optional[int] = None,
    ) -> "capo_route_53.types.list_traffic_policy_versions_response.ListTrafficPolicyVersionsResponse":
        """<p>Gets information about all of the versions for a specified traffic policy.</p> <p>Traffic policy versions are listed in numerical order by <code>VersionNumber</code>.</p>

        Args:
            id (str): <p>Specify the value of <code>Id</code> of the traffic policy for which you want to list all versions.</p>
            traffic_policy_version_marker (str, optional): <p>For your first request to <code>ListTrafficPolicyVersions</code>, don't include the <code>TrafficPolicyVersionMarker</code> parameter.</p> <p>If you have more traffic policy versions than the value of <code>MaxItems</code>, <code>ListTrafficPolicyVersions</code> returns only the first group of <code>MaxItems</code> versions. To get more traffic policy versions, submit another <code>ListTrafficPolicyVersions</code> request. For the value of <code>TrafficPolicyVersionMarker</code>, specify the value of <code>TrafficPolicyVersionMarker</code> in the previous response.</p>
            max_items (int, optional): <p>The maximum number of traffic policy versions that you want Amazon Route 53 to include in the response body for this request. If the specified traffic policy has more than <code>MaxItems</code> versions, the value of <code>IsTruncated</code> in the response is <code>true</code>, and the value of the <code>TrafficPolicyVersionMarker</code> element is the ID of the first version that Route 53 will return if you submit another request.</p>

        Raises:
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.no_such_traffic_policy.NoSuchTrafficPolicy: <p>No traffic policy exists with the specified ID.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.list_traffic_policy_versions_request.ListTrafficPolicyVersionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.list_traffic_policy_versions_response.ListTrafficPolicyVersionsResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.list_traffic_policy_versions

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.list_traffic_policy_versions.async_list_traffic_policy_versions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTrafficPolicyVersions")
        )
        input_: capo_route_53.types.list_traffic_policy_versions_request.ListTrafficPolicyVersionsRequest = {
            "id": id
        }
        if traffic_policy_version_marker is not None:
            input_["traffic_policy_version_marker"] = traffic_policy_version_marker
        if max_items is not None:
            input_["max_items"] = max_items

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_vpc_association_authorizations(
        self,
        *,
        hosted_zone_id: "capo_route_53.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        next_token: Optional[
            "capo_route_53.types.pagination_token.PaginationToken"
        ] = None,
        max_results: Optional[int] = None,
    ) -> "capo_route_53.types.list_vpc_association_authorizations_response.ListVPCAssociationAuthorizationsResponse":
        """<p>Gets a list of the VPCs that were created by other accounts and that can be associated with a specified hosted zone because you've submitted one or more <code>CreateVPCAssociationAuthorization</code> requests. </p> <p>The response includes a <code>VPCs</code> element with a <code>VPC</code> child element for each VPC that can be associated with the hosted zone.</p>

        Args:
            hosted_zone_id (str): <p>The ID of the hosted zone for which you want a list of VPCs that can be associated with the hosted zone.</p>
            next_token (str, optional): <p> <i>Optional</i>: If a response includes a <code>NextToken</code> element, there are more VPCs that can be associated with the specified hosted zone. To get the next page of results, submit another request, and include the value of <code>NextToken</code> from the response in the <code>nexttoken</code> parameter in another <code>ListVPCAssociationAuthorizations</code> request.</p>
            max_results (int, optional): <p> <i>Optional</i>: An integer that specifies the maximum number of VPCs that you want Amazon Route 53 to return. If you don't specify a value for <code>MaxResults</code>, Route 53 returns up to 50 VPCs per page.</p>

        Raises:
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.invalid_pagination_token.InvalidPaginationToken: <p>The value that you specified to get the second or subsequent page of results is invalid.</p>
            capo_route_53.errors.no_such_hosted_zone.NoSuchHostedZone: <p>No hosted zone exists with the ID that you specified.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.list_vpc_association_authorizations_request.ListVPCAssociationAuthorizationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.list_vpc_association_authorizations_response.ListVPCAssociationAuthorizationsResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.list_vpc_association_authorizations

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.list_vpc_association_authorizations.async_list_vpc_association_authorizations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListVPCAssociationAuthorizations")
        )
        input_: capo_route_53.types.list_vpc_association_authorizations_request.ListVPCAssociationAuthorizationsRequest = {
            "hosted_zone_id": hosted_zone_id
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

    async def test_dns_answer(
        self,
        *,
        hosted_zone_id: "capo_route_53.types.resource_id.ResourceId",
        record_name: "capo_route_53.types.dns_name.DNSName",
        record_type: "capo_route_53.types.rr_type.RRType",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        resolver_ip: Optional["capo_route_53.types.ip_address.IPAddress"] = None,
        edns0_client_subnet_ip: Optional[
            "capo_route_53.types.ip_address.IPAddress"
        ] = None,
        edns0_client_subnet_mask: Optional[
            "capo_route_53.types.subnet_mask.SubnetMask"
        ] = None,
    ) -> "capo_route_53.types.test_dns_answer_response.TestDNSAnswerResponse":
        """<p>Gets the value that Amazon Route 53 returns in response to a DNS request for a specified record name and type. You can optionally specify the IP address of a DNS resolver, an EDNS0 client subnet IP address, and a subnet mask. </p> <p>This call only supports querying public hosted zones.</p> <note> <p>The <code>TestDnsAnswer </code> returns information similar to what you would expect from the answer section of the <code>dig</code> command. Therefore, if you query for the name servers of a subdomain that point to the parent name servers, those will not be returned.</p> </note>

        Args:
            hosted_zone_id (str): <p>The ID of the hosted zone that you want Amazon Route 53 to simulate a query for.</p>
            record_name (str): <p>The name of the resource record set that you want Amazon Route 53 to simulate a query for.</p>
            record_type (capo_route_53.types.rr_type.RRType): <p>The type of the resource record set.</p>
            resolver_ip (str, optional): <p>If you want to simulate a request from a specific DNS resolver, specify the IP address for that resolver. If you omit this value, <code>TestDnsAnswer</code> uses the IP address of a DNS resolver in the Amazon Web Services US East (N. Virginia) Region (<code>us-east-1</code>).</p>
            edns0_client_subnet_ip (str, optional): <p>If the resolver that you specified for resolverip supports EDNS0, specify the IPv4 or IPv6 address of a client in the applicable location, for example, <code>192.0.2.44</code> or <code>2001:db8:85a3::8a2e:370:7334</code>.</p>
            edns0_client_subnet_mask (str, optional): <p>If you specify an IP address for <code>edns0clientsubnetip</code>, you can optionally specify the number of bits of the IP address that you want the checking tool to include in the DNS query. For example, if you specify <code>192.0.2.44</code> for <code>edns0clientsubnetip</code> and <code>24</code> for <code>edns0clientsubnetmask</code>, the checking tool will simulate a request from 192.0.2.0/24. The default value is 24 bits for IPv4 addresses and 64 bits for IPv6 addresses.</p> <p>The range of valid values depends on whether <code>edns0clientsubnetip</code> is an IPv4 or an IPv6 address:</p> <ul> <li> <p> <b>IPv4</b>: Specify a value between 0 and 32</p> </li> <li> <p> <b>IPv6</b>: Specify a value between 0 and 128</p> </li> </ul>

        Raises:
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.no_such_hosted_zone.NoSuchHostedZone: <p>No hosted zone exists with the ID that you specified.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.test_dns_answer_request.TestDNSAnswerRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.test_dns_answer_response.TestDNSAnswerResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.test_dns_answer

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.test_dns_answer.async_test_dns_answer(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TestDNSAnswer")
        )
        input_: capo_route_53.types.test_dns_answer_request.TestDNSAnswerRequest = {
            "hosted_zone_id": hosted_zone_id,
            "record_name": record_name,
            "record_type": record_type,
        }
        if resolver_ip is not None:
            input_["resolver_ip"] = resolver_ip
        if edns0_client_subnet_ip is not None:
            input_["edns0_client_subnet_ip"] = edns0_client_subnet_ip
        if edns0_client_subnet_mask is not None:
            input_["edns0_client_subnet_mask"] = edns0_client_subnet_mask

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_health_check(
        self,
        *,
        health_check_id: "capo_route_53.types.health_check_id.HealthCheckId",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        health_check_version: Optional[
            "capo_route_53.types.health_check_version.HealthCheckVersion"
        ] = None,
        ip_address: Optional["capo_route_53.types.ip_address.IPAddress"] = None,
        port: Optional["capo_route_53.types.port.Port"] = None,
        resource_path: Optional[
            "capo_route_53.types.resource_path.ResourcePath"
        ] = None,
        fully_qualified_domain_name: Optional[
            "capo_route_53.types.fully_qualified_domain_name.FullyQualifiedDomainName"
        ] = None,
        search_string: Optional[
            "capo_route_53.types.search_string.SearchString"
        ] = None,
        failure_threshold: Optional[
            "capo_route_53.types.failure_threshold.FailureThreshold"
        ] = None,
        inverted: Optional["capo_route_53.types.inverted.Inverted"] = None,
        disabled: Optional["capo_route_53.types.disabled.Disabled"] = None,
        health_threshold: Optional[
            "capo_route_53.types.health_threshold.HealthThreshold"
        ] = None,
        child_health_checks: Optional[
            "capo_route_53.types.child_health_check_list.ChildHealthCheckList"
        ] = None,
        enable_sni: Optional["capo_route_53.types.enable_sni.EnableSNI"] = None,
        regions: Optional[
            "capo_route_53.types.health_check_region_list.HealthCheckRegionList"
        ] = None,
        alarm_identifier: Optional[
            "capo_route_53.types.alarm_identifier.AlarmIdentifier"
        ] = None,
        insufficient_data_health_status: Optional[
            "capo_route_53.types.insufficient_data_health_status.InsufficientDataHealthStatus"
        ] = None,
        reset_elements: Optional[
            "capo_route_53.types.resettable_element_name_list.ResettableElementNameList"
        ] = None,
        health_check_source_id: Optional[
            "capo_route_53.types.health_check_source_id.HealthCheckSourceId"
        ] = None,
    ) -> "capo_route_53.types.update_health_check_response.UpdateHealthCheckResponse":
        """<p>Updates an existing health check. Note that some values can't be updated. </p> <p>For more information about updating health checks, see <a href="https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/health-checks-creating-deleting.html">Creating, Updating, and Deleting Health Checks</a> in the <i>Amazon Route 53 Developer Guide</i>.</p>

        Args:
            health_check_id (str): <p>The ID for the health check for which you want detailed information. When you created the health check, <code>CreateHealthCheck</code> returned the ID in the response, in the <code>HealthCheckId</code> element.</p>
            health_check_version (int, optional): <p>A sequential counter that Amazon Route 53 sets to <code>1</code> when you create a health check and increments by 1 each time you update settings for the health check.</p> <p>We recommend that you use <code>GetHealthCheck</code> or <code>ListHealthChecks</code> to get the current value of <code>HealthCheckVersion</code> for the health check that you want to update, and that you include that value in your <code>UpdateHealthCheck</code> request. This prevents Route 53 from overwriting an intervening update:</p> <ul> <li> <p>If the value in the <code>UpdateHealthCheck</code> request matches the value of <code>HealthCheckVersion</code> in the health check, Route 53 updates the health check with the new settings.</p> </li> <li> <p>If the value of <code>HealthCheckVersion</code> in the health check is greater, the health check was changed after you got the version number. Route 53 does not update the health check, and it returns a <code>HealthCheckVersionMismatch</code> error.</p> </li> </ul>
            ip_address (str, optional): <p>The IPv4 or IPv6 IP address for the endpoint that you want Amazon Route 53 to perform health checks on. If you don't specify a value for <code>IPAddress</code>, Route 53 sends a DNS request to resolve the domain name that you specify in <code>FullyQualifiedDomainName</code> at the interval that you specify in <code>RequestInterval</code>. Using an IP address that is returned by DNS, Route 53 then checks the health of the endpoint.</p> <p>Use one of the following formats for the value of <code>IPAddress</code>: </p> <ul> <li> <p> <b>IPv4 address</b>: four values between 0 and 255, separated by periods (.), for example, <code>192.0.2.44</code>.</p> </li> <li> <p> <b>IPv6 address</b>: eight groups of four hexadecimal values, separated by colons (:), for example, <code>2001:0db8:85a3:0000:0000:abcd:0001:2345</code>. You can also shorten IPv6 addresses as described in RFC 5952, for example, <code>2001:db8:85a3::abcd:1:2345</code>.</p> </li> </ul> <p>For a public health check, if the endpoint is an EC2 instance, we recommend that you create an Elastic IP address, associate it with your EC2 instance, and specify the Elastic IP address for <code>IPAddress</code>. This ensures that the IP address of your instance never changes. For more information, see the applicable documentation:</p> <ul> <li> <p>Linux: <a href="https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/elastic-ip-addresses-eip.html">Elastic IP Addresses (EIP)</a> in the <i>Amazon EC2 User Guide for Linux Instances</i> </p> </li> <li> <p>Windows: <a href="https://docs.aws.amazon.com/AWSEC2/latest/WindowsGuide/elastic-ip-addresses-eip.html">Elastic IP Addresses (EIP)</a> in the <i>Amazon EC2 User Guide for Windows Instances</i> </p> </li> </ul> <note> <p>If a health check already has a value for <code>IPAddress</code>, you can change the value. However, you can't update an existing health check to add or remove the value of <code>IPAddress</code>. </p> </note> <p>For more information, see <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_UpdateHealthCheck.html#Route53-UpdateHealthCheck-request-FullyQualifiedDomainName">FullyQualifiedDomainName</a>. </p> <p>Constraints: For a public health check (<code>EndpointType</code> of <code>PUBLIC</code>, the default), Route 53 can't check the health of endpoints for which the IP address is in local, private, non-routable, or multicast ranges. For more information about IP addresses for which you can't create public health checks, see the following documents:</p> <ul> <li> <p> <a href="https://tools.ietf.org/html/rfc5735">RFC 5735, Special Use IPv4 Addresses</a> </p> </li> <li> <p> <a href="https://tools.ietf.org/html/rfc6598">RFC 6598, IANA-Reserved IPv4 Prefix for Shared Address Space</a> </p> </li> <li> <p> <a href="https://tools.ietf.org/html/rfc5156">RFC 5156, Special-Use IPv6 Addresses</a> </p> </li> </ul> <p>For a private endpoint health check (<code>EndpointType</code> of <code>PRIVATE</code>), if you specify <code>IPAddress</code>, it must be a private IPv4 or IPv6 address. Route 53 sends health checks to it from the health check source that you specify in <code>HealthCheckSourceId</code>.</p>
            port (int, optional): <p>The port on the endpoint that you want Amazon Route 53 to perform health checks on.</p> <note> <p>Don't specify a value for <code>Port</code> when you specify a value for <code>Type</code> of <code>CLOUDWATCH_METRIC</code> or <code>CALCULATED</code>.</p> </note>
            resource_path (str, optional): <p>The path that you want Amazon Route 53 to request when performing health checks. The path can be any value for which your endpoint will return an HTTP status code of 2xx or 3xx when the endpoint is healthy, for example the file /docs/route53-health-check.html. You can also include query string parameters, for example, <code>/welcome.html?language=jp&login=y</code>. </p> <p>Specify this value only if you want to change it.</p>
            fully_qualified_domain_name (str, optional): <p>Amazon Route 53 behavior depends on whether you specify a value for <code>IPAddress</code>.</p> <note> <p>If a health check already has a value for <code>IPAddress</code>, you can change the value. However, you can't update an existing health check to add or remove the value of <code>IPAddress</code>. </p> </note> <p> <b>If you specify a value for</b> <code>IPAddress</code>:</p> <p>Route 53 sends health check requests to the specified IPv4 or IPv6 address and passes the value of <code>FullyQualifiedDomainName</code> in the <code>Host</code> header for all health checks except TCP health checks. This is typically the fully qualified DNS name of the endpoint on which you want Route 53 to perform health checks.</p> <p>When Route 53 checks the health of an endpoint, here is how it constructs the <code>Host</code> header:</p> <ul> <li> <p>If you specify a value of <code>80</code> for <code>Port</code> and <code>HTTP</code> or <code>HTTP_STR_MATCH</code> for <code>Type</code>, Route 53 passes the value of <code>FullyQualifiedDomainName</code> to the endpoint in the <code>Host</code> header.</p> </li> <li> <p>If you specify a value of <code>443</code> for <code>Port</code> and <code>HTTPS</code> or <code>HTTPS_STR_MATCH</code> for <code>Type</code>, Route 53 passes the value of <code>FullyQualifiedDomainName</code> to the endpoint in the <code>Host</code> header.</p> </li> <li> <p>If you specify another value for <code>Port</code> and any value except <code>TCP</code> for <code>Type</code>, Route 53 passes <i> <code>FullyQualifiedDomainName</code>:<code>Port</code> </i> to the endpoint in the <code>Host</code> header.</p> </li> </ul> <p>If you don't specify a value for <code>FullyQualifiedDomainName</code>, Route 53 substitutes the value of <code>IPAddress</code> in the <code>Host</code> header in each of the above cases.</p> <p> <b>If you don't specify a value for</b> <code>IPAddress</code>:</p> <p>If you don't specify a value for <code>IPAddress</code>, Route 53 sends a DNS request to the domain that you specify in <code>FullyQualifiedDomainName</code> at the interval you specify in <code>RequestInterval</code>. Using an IPv4 address that is returned by DNS, Route 53 then checks the health of the endpoint.</p> <p>If you don't specify a value for <code>IPAddress</code>, you can’t update the health check to remove the <code>FullyQualifiedDomainName</code>; if you don’t specify a value for <code>IPAddress</code> on creation, a <code>FullyQualifiedDomainName</code> is required.</p> <note> <p>If you don't specify a value for <code>IPAddress</code>, Route 53 uses only IPv4 to send health checks to the endpoint. If there's no resource record set with a type of A for the name that you specify for <code>FullyQualifiedDomainName</code>, the health check fails with a "DNS resolution failed" error.</p> </note> <p>If you want to check the health of weighted, latency, or failover resource record sets and you choose to specify the endpoint only by <code>FullyQualifiedDomainName</code>, we recommend that you create a separate health check for each endpoint. For example, create a health check for each HTTP server that is serving content for www.example.com. For the value of <code>FullyQualifiedDomainName</code>, specify the domain name of the server (such as <code>us-east-2-www.example.com</code>), not the name of the resource record sets (www.example.com).</p> <important> <p>In this configuration, if the value of <code>FullyQualifiedDomainName</code> matches the name of the resource record sets and you then associate the health check with those resource record sets, health check results will be unpredictable.</p> </important> <p>In addition, if the value of <code>Type</code> is <code>HTTP</code>, <code>HTTPS</code>, <code>HTTP_STR_MATCH</code>, or <code>HTTPS_STR_MATCH</code>, Route 53 passes the value of <code>FullyQualifiedDomainName</code> in the <code>Host</code> header, as it does when you specify a value for <code>IPAddress</code>. If the value of <code>Type</code> is <code>TCP</code>, Route 53 doesn't pass a <code>Host</code> header.</p>
            search_string (str, optional): <p>If the value of <code>Type</code> is <code>HTTP_STR_MATCH</code> or <code>HTTPS_STR_MATCH</code>, the string that you want Amazon Route 53 to search for in the response body from the specified resource. If the string appears in the response body, Route 53 considers the resource healthy. (You can't change the value of <code>Type</code> when you update a health check.)</p>
            failure_threshold (int, optional): <p>The number of consecutive health checks that an endpoint must pass or fail for Amazon Route 53 to change the current status of the endpoint from unhealthy to healthy or vice versa. For more information, see <a href="https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover-determining-health-of-endpoints.html">How Amazon Route 53 Determines Whether an Endpoint Is Healthy</a> in the <i>Amazon Route 53 Developer Guide</i>.</p> <p>Otherwise, if you don't specify a value for <code>FailureThreshold</code>, the default value is three health checks.</p>
            inverted (bool, optional): <p>Specify whether you want Amazon Route 53 to invert the status of a health check, for example, to consider a health check unhealthy when it otherwise would be considered healthy.</p>
            disabled (bool, optional): <p>Stops Route 53 from performing health checks. When you disable a health check, here's what happens:</p> <ul> <li> <p> <b>Health checks that check the health of endpoints:</b> Route 53 stops submitting requests to your application, server, or other resource.</p> </li> <li> <p> <b>Calculated health checks:</b> Route 53 stops aggregating the status of the referenced health checks.</p> </li> <li> <p> <b>Health checks that monitor CloudWatch alarms:</b> Route 53 stops monitoring the corresponding CloudWatch metrics.</p> </li> </ul> <p>After you disable a health check, Route 53 considers the status of the health check to always be healthy. If you configured DNS failover, Route 53 continues to route traffic to the corresponding resources. Additionally, in disabled state, you can also invert the status of the health check to route traffic differently. For more information, see <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_UpdateHealthCheck.html#Route53-UpdateHealthCheck-request-Inverted">Inverted</a>. </p> <p>Charges for a health check still apply when the health check is disabled. For more information, see <a href="http://aws.amazon.com/route53/pricing/">Amazon Route 53 Pricing</a>.</p>
            health_threshold (int, optional): <p>The number of child health checks that are associated with a <code>CALCULATED</code> health that Amazon Route 53 must consider healthy for the <code>CALCULATED</code> health check to be considered healthy. To specify the child health checks that you want to associate with a <code>CALCULATED</code> health check, use the <code>ChildHealthChecks</code> and <code>ChildHealthCheck</code> elements.</p> <p>Note the following:</p> <ul> <li> <p>If you specify a number greater than the number of child health checks, Route 53 always considers this health check to be unhealthy.</p> </li> <li> <p>If you specify <code>0</code>, Route 53 always considers this health check to be healthy.</p> </li> </ul>
            child_health_checks (list[str], optional): <p>A complex type that contains one <code>ChildHealthCheck</code> element for each health check that you want to associate with a <code>CALCULATED</code> health check.</p>
            enable_sni (bool, optional): <p>Specify whether you want Amazon Route 53 to send the value of <code>FullyQualifiedDomainName</code> to the endpoint in the <code>client_hello</code> message during <code>TLS</code> negotiation. This allows the endpoint to respond to <code>HTTPS</code> health check requests with the applicable SSL/TLS certificate.</p> <p>Some endpoints require that HTTPS requests include the host name in the <code>client_hello</code> message. If you don't enable SNI, the status of the health check will be SSL alert <code>handshake_failure</code>. A health check can also have that status for other reasons. If SNI is enabled and you're still getting the error, check the SSL/TLS configuration on your endpoint and confirm that your certificate is valid.</p> <p>The SSL/TLS certificate on your endpoint includes a domain name in the <code>Common Name</code> field and possibly several more in the <code>Subject Alternative Names</code> field. One of the domain names in the certificate should match the value that you specify for <code>FullyQualifiedDomainName</code>. If the endpoint responds to the <code>client_hello</code> message with a certificate that does not include the domain name that you specified in <code>FullyQualifiedDomainName</code>, a health checker will retry the handshake. In the second attempt, the health checker will omit <code>FullyQualifiedDomainName</code> from the <code>client_hello</code> message.</p>
            regions (list[capo_route_53.types.health_check_region.HealthCheckRegion], optional): <p>A complex type that contains one <code>Region</code> element for each region that you want Amazon Route 53 health checkers to check the specified endpoint from.</p>
            alarm_identifier (capo_route_53.types.alarm_identifier.AlarmIdentifier, optional): <p>A complex type that identifies the CloudWatch alarm that you want Amazon Route 53 health checkers to use to determine whether the specified health check is healthy.</p>
            insufficient_data_health_status (capo_route_53.types.insufficient_data_health_status.InsufficientDataHealthStatus, optional): <p>When CloudWatch has insufficient data about the metric to determine the alarm state, the status that you want Amazon Route 53 to assign to the health check:</p> <ul> <li> <p> <code>Healthy</code>: Route 53 considers the health check to be healthy.</p> </li> <li> <p> <code>Unhealthy</code>: Route 53 considers the health check to be unhealthy.</p> </li> <li> <p> <code>LastKnownStatus</code>: By default, Route 53 uses the status of the health check from the last time CloudWatch had sufficient data to determine the alarm state. For new health checks that have no last known status, the status for the health check is healthy.</p> </li> </ul>
            reset_elements (list[capo_route_53.types.resettable_element_name.ResettableElementName], optional): <p>A complex type that contains one <code>ResettableElementName</code> element for each element that you want to reset to the default value. Valid values for <code>ResettableElementName</code> include the following:</p> <ul> <li> <p> <code>ChildHealthChecks</code>: Amazon Route 53 resets <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_HealthCheckConfig.html#Route53-Type-HealthCheckConfig-ChildHealthChecks">ChildHealthChecks</a> to null.</p> </li> <li> <p> <code>FullyQualifiedDomainName</code>: Route 53 resets <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_UpdateHealthCheck.html#Route53-UpdateHealthCheck-request-FullyQualifiedDomainName">FullyQualifiedDomainName</a>. to null.</p> </li> <li> <p> <code>Regions</code>: Route 53 resets the <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_HealthCheckConfig.html#Route53-Type-HealthCheckConfig-Regions">Regions</a> list to the default set of regions. </p> </li> <li> <p> <code>ResourcePath</code>: Route 53 resets <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_HealthCheckConfig.html#Route53-Type-HealthCheckConfig-ResourcePath">ResourcePath</a> to null.</p> </li> </ul>
            health_check_source_id (str, optional): <p>The ID of the health check source from which Route 53 sends requests to the endpoint. Applies only to health checks that have an <code>EndpointType</code> of <code>PRIVATE</code>. The health check source must be in the same account and have a status of <code>CREATE_COMPLETED</code>.</p> <p>Each health check source supports a limited number of active health checks. If you reach that limit, specify a different health check source.</p>

        Raises:
            capo_route_53.errors.health_check_version_mismatch.HealthCheckVersionMismatch: <p>The value of <code>HealthCheckVersion</code> in the request doesn't match the value of <code>HealthCheckVersion</code> in the health check.</p>
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.no_such_health_check.NoSuchHealthCheck: <p>No health check exists with the specified ID.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.update_health_check_request.UpdateHealthCheckRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.update_health_check_response.UpdateHealthCheckResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.update_health_check

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.update_health_check.async_update_health_check(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateHealthCheck")
        )
        input_: capo_route_53.types.update_health_check_request.UpdateHealthCheckRequest = {
            "health_check_id": health_check_id
        }
        if health_check_version is not None:
            input_["health_check_version"] = health_check_version
        if ip_address is not None:
            input_["ip_address"] = ip_address
        if port is not None:
            input_["port"] = port
        if resource_path is not None:
            input_["resource_path"] = resource_path
        if fully_qualified_domain_name is not None:
            input_["fully_qualified_domain_name"] = fully_qualified_domain_name
        if search_string is not None:
            input_["search_string"] = search_string
        if failure_threshold is not None:
            input_["failure_threshold"] = failure_threshold
        if inverted is not None:
            input_["inverted"] = inverted
        if disabled is not None:
            input_["disabled"] = disabled
        if health_threshold is not None:
            input_["health_threshold"] = health_threshold
        if child_health_checks is not None:
            input_["child_health_checks"] = child_health_checks
        if enable_sni is not None:
            input_["enable_sni"] = enable_sni
        if regions is not None:
            input_["regions"] = regions
        if alarm_identifier is not None:
            input_["alarm_identifier"] = alarm_identifier
        if insufficient_data_health_status is not None:
            input_["insufficient_data_health_status"] = insufficient_data_health_status
        if reset_elements is not None:
            input_["reset_elements"] = reset_elements
        if health_check_source_id is not None:
            input_["health_check_source_id"] = health_check_source_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_hosted_zone_comment(
        self,
        *,
        id: "capo_route_53.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        comment: Optional[
            "capo_route_53.types.resource_description.ResourceDescription"
        ] = None,
    ) -> "capo_route_53.types.update_hosted_zone_comment_response.UpdateHostedZoneCommentResponse":
        """<p>Updates the comment for a specified hosted zone.</p>

        Args:
            id (str): <p>The ID for the hosted zone that you want to update the comment for.</p>
            comment (str, optional): <p>The new comment for the hosted zone. If you don't specify a value for <code>Comment</code>, Amazon Route 53 deletes the existing value of the <code>Comment</code> element, if any.</p>

        Raises:
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.no_such_hosted_zone.NoSuchHostedZone: <p>No hosted zone exists with the ID that you specified.</p>
            capo_route_53.errors.prior_request_not_complete.PriorRequestNotComplete: <p>If Amazon Route 53 can't process a request before the next request arrives, it will reject subsequent requests for the same hosted zone and return an <code>HTTP 400 error</code> (<code>Bad request</code>). If Route 53 returns this error repeatedly for the same request, we recommend that you wait, in intervals of increasing duration, before you try the request again.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.update_hosted_zone_comment_request.UpdateHostedZoneCommentRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.update_hosted_zone_comment_response.UpdateHostedZoneCommentResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.update_hosted_zone_comment

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.update_hosted_zone_comment.async_update_hosted_zone_comment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateHostedZoneComment")
        )
        input_: capo_route_53.types.update_hosted_zone_comment_request.UpdateHostedZoneCommentRequest = {
            "id": id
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

    async def update_hosted_zone_features(
        self,
        *,
        hosted_zone_id: "capo_route_53.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        enable_accelerated_recovery: Optional[
            "capo_route_53.types.accelerated_recovery_enabled.AcceleratedRecoveryEnabled"
        ] = None,
        enable_public_dns_fallback: Optional[
            "capo_route_53.types.public_dns_fallback_enabled.PublicDNSFallbackEnabled"
        ] = None,
        change_guardrails: Optional[
            "capo_route_53.types.change_guardrails.ChangeGuardrails"
        ] = None,
        dry_run: Optional["capo_route_53.types.dry_run.DryRun"] = None,
    ) -> "capo_route_53.types.update_hosted_zone_features_response.UpdateHostedZoneFeaturesResponse":
        """<p>Updates the features configuration for a hosted zone. This operation allows you to enable or disable specific features for your hosted zone, such as accelerated recovery and public DNS fallback.</p> <p>Accelerated recovery enables you to update DNS records in your public hosted zone even when the us-east-1 region is unavailable.</p> <p>Public DNS fallback enables Route 53 to retry a query against public DNS when a query for a domain name in a private hosted zone matches no existing name (<code>NXDOMAIN</code>). Fallback does not occur when the name exists but has no record of the requested type. Public DNS fallback is supported only for private hosted zones.</p>

        Args:
            hosted_zone_id (str): <p>The ID of the hosted zone for which you want to update features. This is the unique identifier for your hosted zone.</p>
            enable_accelerated_recovery (bool, optional): <p>Specifies whether to enable accelerated recovery for the hosted zone. Set to <code>true</code> to enable accelerated recovery, or <code>false</code> to disable it.</p>
            enable_public_dns_fallback (bool, optional): <p>Specifies whether to enable public DNS fallback for the hosted zone. Set to <code>true</code> to enable public DNS fallback, or <code>false</code> to disable it.</p> <p>Public DNS fallback applies to the entire hosted zone and to all VPCs that are associated with it. To check whether a change has propagated, call <code>GetHostedZone</code> and review <code>PublicDNSFallbackStatus</code> in the response.</p> <p>Public DNS fallback is supported only for private hosted zones.</p>
            change_guardrails (list[capo_route_53.types.change_guardrail.ChangeGuardrail], optional): <p>Specify the Change Guardrails to turn on or off for the hosted zone. Each entry specifies the name of a guardrail and one of the following statuses:</p> <ul> <li> <p> <code>ENABLED</code>: Turns on the guardrail.</p> </li> <li> <p> <code>DISABLED</code>: Turns off the guardrail.</p> </li> </ul> <p>Guardrails that aren't in the request keep their current status.</p> <p>You can turn on an optional guardrail only if the tier of the hosted zone offers it. You can't turn off a guardrail that the tier includes, such as <code>NS_FORMAT_CHECK</code>. In either case, Route 53 returns an <code>InvalidInput</code> error.</p>
            dry_run (bool, optional): <p>Specifies whether to validate the request without changing any features. Route 53 returns the same errors as for a real request, but doesn't change the hosted zone. The default is <code>false</code>.</p>

        Raises:
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.limits_exceeded.LimitsExceeded: <p>This operation can't be completed because the current account has reached the limit on the resource you are trying to create. To request a higher limit, <a href="http://aws.amazon.com/route53-request">create a case</a> with the Amazon Web Services Support Center.</p>
            capo_route_53.errors.no_such_hosted_zone.NoSuchHostedZone: <p>No hosted zone exists with the ID that you specified.</p>
            capo_route_53.errors.prior_request_not_complete.PriorRequestNotComplete: <p>If Amazon Route 53 can't process a request before the next request arrives, it will reject subsequent requests for the same hosted zone and return an <code>HTTP 400 error</code> (<code>Bad request</code>). If Route 53 returns this error repeatedly for the same request, we recommend that you wait, in intervals of increasing duration, before you try the request again.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.update_hosted_zone_features_request.UpdateHostedZoneFeaturesRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.update_hosted_zone_features_response.UpdateHostedZoneFeaturesResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.update_hosted_zone_features

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.update_hosted_zone_features.async_update_hosted_zone_features(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateHostedZoneFeatures")
        )
        input_: capo_route_53.types.update_hosted_zone_features_request.UpdateHostedZoneFeaturesRequest = {
            "hosted_zone_id": hosted_zone_id
        }
        if enable_accelerated_recovery is not None:
            input_["enable_accelerated_recovery"] = enable_accelerated_recovery
        if enable_public_dns_fallback is not None:
            input_["enable_public_dns_fallback"] = enable_public_dns_fallback
        if change_guardrails is not None:
            input_["change_guardrails"] = change_guardrails
        if dry_run is not None:
            input_["dry_run"] = dry_run

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_hosted_zone_tier(
        self,
        *,
        hosted_zone_id: "capo_route_53.types.resource_id.ResourceId",
        hosted_zone_tier: "capo_route_53.types.hosted_zone_tier.HostedZoneTier",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
        dry_run: Optional["capo_route_53.types.dry_run.DryRun"] = None,
    ) -> "capo_route_53.types.update_hosted_zone_tier_response.UpdateHostedZoneTierResponse":
        """<p>Changes the tier of a hosted zone. The tier determines which features the hosted zone includes and which optional features you can turn on. For pricing information, see <a href="https://aws.amazon.com/route53/pricing/">Amazon Route 53 pricing</a> on the AWS website.</p> <p>When the hosted zone moves to a new tier, Route 53 turns on the features that the new tier includes. Route 53 also disables any enabled features that the new tier doesn't include.</p> <p>Before you move a hosted zone to a tier that doesn't offer an optional feature that you turned on, turn off that feature. You can't change the tier of a hosted zone that uses a CloudFront flat-rate pricing plan.</p>

        Args:
            hosted_zone_id (str): <p>Specify the ID of the hosted zone whose tier you want to change.</p>
            hosted_zone_tier (capo_route_53.types.hosted_zone_tier.HostedZoneTier): <p>Specify the tier to move the hosted zone to. Valid values are the following:</p> <ul> <li> <p> <code>STANDARD</code>: The default tier for new hosted zones.</p> </li> <li> <p> <code>ADVANCED</code>: A tier that includes Change History and offers more optional features.</p> </li> </ul>
            dry_run (bool, optional): <p>Specifies whether to validate the request without changing the tier. Route 53 returns the same errors as for a real request, but doesn't change the hosted zone. The default is <code>false</code>.</p>

        Raises:
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.no_such_hosted_zone.NoSuchHostedZone: <p>No hosted zone exists with the ID that you specified.</p>
            capo_route_53.errors.prior_request_not_complete.PriorRequestNotComplete: <p>If Amazon Route 53 can't process a request before the next request arrives, it will reject subsequent requests for the same hosted zone and return an <code>HTTP 400 error</code> (<code>Bad request</code>). If Route 53 returns this error repeatedly for the same request, we recommend that you wait, in intervals of increasing duration, before you try the request again.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.update_hosted_zone_tier_request.UpdateHostedZoneTierRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.update_hosted_zone_tier_response.UpdateHostedZoneTierResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.update_hosted_zone_tier

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.update_hosted_zone_tier.async_update_hosted_zone_tier(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateHostedZoneTier")
        )
        input_: capo_route_53.types.update_hosted_zone_tier_request.UpdateHostedZoneTierRequest = {
            "hosted_zone_id": hosted_zone_id,
            "hosted_zone_tier": hosted_zone_tier,
        }
        if dry_run is not None:
            input_["dry_run"] = dry_run

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_traffic_policy_comment(
        self,
        *,
        id: "capo_route_53.types.traffic_policy_id.TrafficPolicyId",
        version: "capo_route_53.types.traffic_policy_version.TrafficPolicyVersion",
        comment: "capo_route_53.types.traffic_policy_comment.TrafficPolicyComment",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> "capo_route_53.types.update_traffic_policy_comment_response.UpdateTrafficPolicyCommentResponse":
        """<p>Updates the comment for a specified traffic policy version.</p>

        Args:
            id (str): <p>The value of <code>Id</code> for the traffic policy that you want to update the comment for.</p>
            version (int): <p>The value of <code>Version</code> for the traffic policy that you want to update the comment for.</p>
            comment (str): <p>The new comment for the specified traffic policy and version.</p>

        Raises:
            capo_route_53.errors.concurrent_modification.ConcurrentModification: <p>Another user submitted a request to create, update, or delete the object at the same time that you did. Retry the request. </p>
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.no_such_traffic_policy.NoSuchTrafficPolicy: <p>No traffic policy exists with the specified ID.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.update_traffic_policy_comment_request.UpdateTrafficPolicyCommentRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.update_traffic_policy_comment_response.UpdateTrafficPolicyCommentResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.update_traffic_policy_comment

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.update_traffic_policy_comment.async_update_traffic_policy_comment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateTrafficPolicyComment")
        )
        input_: capo_route_53.types.update_traffic_policy_comment_request.UpdateTrafficPolicyCommentRequest = {
            "id": id,
            "version": version,
            "comment": comment,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_traffic_policy_instance(
        self,
        *,
        id: "capo_route_53.types.traffic_policy_instance_id.TrafficPolicyInstanceId",
        ttl: "capo_route_53.types.ttl.TTL",
        traffic_policy_id: "capo_route_53.types.traffic_policy_id.TrafficPolicyId",
        traffic_policy_version: "capo_route_53.types.traffic_policy_version.TrafficPolicyVersion",
        config_overrides: Optional[AsyncRoute53ClientConfig] = None,
    ) -> "capo_route_53.types.update_traffic_policy_instance_response.UpdateTrafficPolicyInstanceResponse":
        """<note> <p>After you submit a <code>UpdateTrafficPolicyInstance</code> request, there's a brief delay while Route 53 creates the resource record sets that are specified in the traffic policy definition. Use <code>GetTrafficPolicyInstance</code> with the <code>id</code> of updated traffic policy instance confirm that the <code>UpdateTrafficPolicyInstance</code> request completed successfully. For more information, see the <code>State</code> response element.</p> </note> <p>Updates the resource record sets in a specified hosted zone that were created based on the settings in a specified traffic policy version.</p> <p>When you update a traffic policy instance, Amazon Route 53 continues to respond to DNS queries for the root resource record set name (such as example.com) while it replaces one group of resource record sets with another. Route 53 performs the following operations:</p> <ol> <li> <p>Route 53 creates a new group of resource record sets based on the specified traffic policy. This is true regardless of how significant the differences are between the existing resource record sets and the new resource record sets. </p> </li> <li> <p>When all of the new resource record sets have been created, Route 53 starts to respond to DNS queries for the root resource record set name (such as example.com) by using the new resource record sets.</p> </li> <li> <p>Route 53 deletes the old group of resource record sets that are associated with the root resource record set name.</p> </li> </ol>

        Args:
            id (str): <p>The ID of the traffic policy instance that you want to update.</p>
            ttl (int): <p>The TTL that you want Amazon Route 53 to assign to all of the updated resource record sets.</p>
            traffic_policy_id (str): <p>The ID of the traffic policy that you want Amazon Route 53 to use to update resource record sets for the specified traffic policy instance.</p>
            traffic_policy_version (int): <p>The version of the traffic policy that you want Amazon Route 53 to use to update resource record sets for the specified traffic policy instance.</p>

        Raises:
            capo_route_53.errors.conflicting_types.ConflictingTypes: <p>You tried to update a traffic policy instance by using a traffic policy version that has a different DNS type than the current type for the instance. You specified the type in the JSON document in the <code>CreateTrafficPolicy</code> or <code>CreateTrafficPolicyVersion</code>request. </p>
            capo_route_53.errors.invalid_input.InvalidInput: <p>The input is not valid.</p>
            capo_route_53.errors.no_such_traffic_policy.NoSuchTrafficPolicy: <p>No traffic policy exists with the specified ID.</p>
            capo_route_53.errors.no_such_traffic_policy_instance.NoSuchTrafficPolicyInstance: <p>No traffic policy instance exists with the specified ID.</p>
            capo_route_53.errors.prior_request_not_complete.PriorRequestNotComplete: <p>If Amazon Route 53 can't process a request before the next request arrives, it will reject subsequent requests for the same hosted zone and return an <code>HTTP 400 error</code> (<code>Bad request</code>). If Route 53 returns this error repeatedly for the same request, we recommend that you wait, in intervals of increasing duration, before you try the request again.</p>
            capo_route_53.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route_53.types.update_traffic_policy_instance_request.UpdateTrafficPolicyInstanceRequest]",
        ) -> AsyncOperationResponse[
            "capo_route_53.types.update_traffic_policy_instance_response.UpdateTrafficPolicyInstanceResponse"
        ]:
            import capo_route_53._operations.aws_dns_v20130401.update_traffic_policy_instance

            (
                output,
                http_response,
            ) = await capo_route_53._operations.aws_dns_v20130401.update_traffic_policy_instance.async_update_traffic_policy_instance(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateTrafficPolicyInstance")
        )
        input_: capo_route_53.types.update_traffic_policy_instance_request.UpdateTrafficPolicyInstanceRequest = {
            "id": id,
            "ttl": ttl,
            "traffic_policy_id": traffic_policy_id,
            "traffic_policy_version": traffic_policy_version,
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
