"""Generated from Smithy shape ``com.amazonaws.dsql#DSQL``."""

import random
import time
import uuid
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

import jmespath
from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_dsql._auth._signers
import capo_dsql._auth._sigv4
from capo_dsql._async import anysleep
from capo_dsql._auth._identity import Credentials
from capo_dsql._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_dsql._auth._zapros_handler import AuthMiddleware
from capo_dsql._auth_token import presign_auth_token
from capo_dsql._pagination import resolve_path as _resolve_path
from capo_dsql._resources.dsql.cluster import AsyncCluster
from capo_dsql._resources.dsql.stream import AsyncStream
from capo_dsql._services._aws_config import aaws_config, load_aws_settings
from capo_dsql._services._pipeline import (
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
from capo_dsql._waiters import path_matches
from capo_dsql.errors import ServiceError, WaiterTimeoutError

if TYPE_CHECKING:
    import capo_dsql.types.arn
    import capo_dsql.types.bypass_policy_lockout_safety_check
    import capo_dsql.types.client_token
    import capo_dsql.types.cluster_id
    import capo_dsql.types.cluster_source
    import capo_dsql.types.cluster_summary
    import capo_dsql.types.create_cluster_input
    import capo_dsql.types.create_cluster_output
    import capo_dsql.types.create_stream_input
    import capo_dsql.types.create_stream_output
    import capo_dsql.types.delete_cluster_input
    import capo_dsql.types.delete_cluster_output
    import capo_dsql.types.delete_cluster_policy_input
    import capo_dsql.types.delete_cluster_policy_output
    import capo_dsql.types.delete_stream_input
    import capo_dsql.types.delete_stream_output
    import capo_dsql.types.deletion_protection_enabled
    import capo_dsql.types.early_access_feature_list
    import capo_dsql.types.ephemeral_duration
    import capo_dsql.types.get_cluster_input
    import capo_dsql.types.get_cluster_output
    import capo_dsql.types.get_cluster_policy_input
    import capo_dsql.types.get_cluster_policy_output
    import capo_dsql.types.get_stream_input
    import capo_dsql.types.get_stream_output
    import capo_dsql.types.get_vpc_endpoint_service_name_input
    import capo_dsql.types.get_vpc_endpoint_service_name_output
    import capo_dsql.types.include_deleted
    import capo_dsql.types.kms_encryption_key
    import capo_dsql.types.list_clusters_input
    import capo_dsql.types.list_clusters_output
    import capo_dsql.types.list_streams_input
    import capo_dsql.types.list_streams_output
    import capo_dsql.types.list_tags_for_resource_input
    import capo_dsql.types.list_tags_for_resource_output
    import capo_dsql.types.max_results
    import capo_dsql.types.metric_group_request_list
    import capo_dsql.types.multi_region_properties
    import capo_dsql.types.next_token
    import capo_dsql.types.policy_document
    import capo_dsql.types.policy_version
    import capo_dsql.types.put_cluster_policy_input
    import capo_dsql.types.put_cluster_policy_output
    import capo_dsql.types.recovery_period_in_days
    import capo_dsql.types.stream_format
    import capo_dsql.types.stream_id
    import capo_dsql.types.stream_ordering
    import capo_dsql.types.stream_summary
    import capo_dsql.types.tag_key_list
    import capo_dsql.types.tag_map
    import capo_dsql.types.tag_resource_input
    import capo_dsql.types.target_definition
    import capo_dsql.types.untag_resource_input
    import capo_dsql.types.update_cluster_input
    import capo_dsql.types.update_cluster_output
    import capo_dsql.types.version_entry_request_list
    import capo_dsql.types.version_list


class AsyncDSQLClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    use_fips: bool | None
    endpoint: str | None
    region: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncDSQLClient:
    """A client for the ``DSQL`` service.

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
        self._config = AsyncDSQLClientConfig(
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
        self.cluster = AsyncCluster(self)
        self.stream = AsyncStream(self)

    def _operation_options(
        self,
        config_overrides: Optional[AsyncDSQLClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncDSQLClientConfig = config_overrides or {}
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

    async def list_tags_for_resource(
        self,
        *,
        resource_arn: "capo_dsql.types.arn.Arn",
        config_overrides: Optional[AsyncDSQLClientConfig] = None,
    ) -> "capo_dsql.types.list_tags_for_resource_output.ListTagsForResourceOutput":
        """<p>Lists all of the tags for a resource.</p>

        Args:
            resource_arn (str): <p>The ARN of the resource for which you want to list the tags.</p>

        Raises:
            capo_dsql.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_dsql.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception or failure.</p>
            capo_dsql.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_dsql.errors.validation_exception.ValidationException: <p>The input failed to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_dsql.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_dsql.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List Tags For Resource

            >>> await client.list_tags_for_resource(resource_arn='arn:aws:dsql:us-east-1:111111222222:cluster/kiqenqglxyl2snyvkvnj2c3s2e')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_dsql.types.list_tags_for_resource_input.ListTagsForResourceInput]",
        ) -> AsyncOperationResponse[
            "capo_dsql.types.list_tags_for_resource_output.ListTagsForResourceOutput"
        ]:
            import capo_dsql._operations.dsql.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_dsql._operations.dsql.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_dsql.types.list_tags_for_resource_input.ListTagsForResourceInput = {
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
        resource_arn: "capo_dsql.types.arn.Arn",
        tags: "capo_dsql.types.tag_map.TagMap",
        config_overrides: Optional[AsyncDSQLClientConfig] = None,
    ) -> None:
        """<p>Tags a resource with a map of key and value pairs.</p>

        Args:
            resource_arn (str): <p>The ARN of the resource that you want to tag.</p>
            tags (dict[str, str]): <p>A map of key and value pairs to use to tag your resource.</p>

        Raises:
            capo_dsql.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_dsql.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception or failure.</p>
            capo_dsql.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_dsql.errors.validation_exception.ValidationException: <p>The input failed to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_dsql.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_dsql.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The service limit was exceeded.</p>
            capo_dsql.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Tag Resource

            >>> await client.tag_resource(resource_arn='arn:aws:dsql:us-east-1:111111222222:cluster/kiqenqglxyl2snyvkvnj2c3s2e', tags={'MyKey': 'MyValue'})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_dsql.types.tag_resource_input.TagResourceInput]",
        ) -> AsyncOperationResponse[None]:
            import capo_dsql._operations.dsql.tag_resource

            (
                output,
                http_response,
            ) = await capo_dsql._operations.dsql.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_dsql.types.tag_resource_input.TagResourceInput = {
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
        resource_arn: "capo_dsql.types.arn.Arn",
        tag_keys: "capo_dsql.types.tag_key_list.TagKeyList",
        config_overrides: Optional[AsyncDSQLClientConfig] = None,
    ) -> None:
        """<p>Removes a tag from a resource.</p>

        Args:
            resource_arn (str): <p>The ARN of the resource from which to remove tags.</p>
            tag_keys (list[str]): <p>The array of keys of the tags that you want to remove.</p>

        Raises:
            capo_dsql.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_dsql.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception or failure.</p>
            capo_dsql.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_dsql.errors.validation_exception.ValidationException: <p>The input failed to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_dsql.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_dsql.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Untag Resource

            >>> await client.untag_resource(resource_arn='arn:aws:dsql:us-east-1:111111222222:cluster/kiqenqglxyl2snyvkvnj2c3s2e', tag_keys=['MyKeyA', 'MyKeyB'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_dsql.types.untag_resource_input.UntagResourceInput]",
        ) -> AsyncOperationResponse[None]:
            import capo_dsql._operations.dsql.untag_resource

            (
                output,
                http_response,
            ) = await capo_dsql._operations.dsql.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_dsql.types.untag_resource_input.UntagResourceInput = {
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

    async def create_cluster(
        self,
        *,
        config_overrides: Optional[AsyncDSQLClientConfig] = None,
        deletion_protection_enabled: Optional[
            "capo_dsql.types.deletion_protection_enabled.DeletionProtectionEnabled"
        ] = None,
        kms_encryption_key: Optional[
            "capo_dsql.types.kms_encryption_key.KmsEncryptionKey"
        ] = None,
        tags: Optional["capo_dsql.types.tag_map.TagMap"] = None,
        client_token: Optional["capo_dsql.types.client_token.ClientToken"] = None,
        multi_region_properties: Optional[
            "capo_dsql.types.multi_region_properties.MultiRegionProperties"
        ] = None,
        policy: Optional["capo_dsql.types.policy_document.PolicyDocument"] = None,
        recovery_period_in_days: Optional[
            "capo_dsql.types.recovery_period_in_days.RecoveryPeriodInDays"
        ] = None,
        source: Optional["capo_dsql.types.cluster_source.ClusterSource"] = None,
        metric_groups: Optional[
            "capo_dsql.types.metric_group_request_list.MetricGroupRequestList"
        ] = None,
        bypass_policy_lockout_safety_check: Optional[
            "capo_dsql.types.bypass_policy_lockout_safety_check.BypassPolicyLockoutSafetyCheck"
        ] = None,
        ephemeral: Optional[
            "capo_dsql.types.ephemeral_duration.EphemeralDuration"
        ] = None,
        early_access: Optional[
            "capo_dsql.types.early_access_feature_list.EarlyAccessFeatureList"
        ] = None,
        versions: Optional["capo_dsql.types.version_list.VersionList"] = None,
    ) -> "capo_dsql.types.create_cluster_output.CreateClusterOutput":
        """<p>The CreateCluster API allows you to create both single-Region clusters and multi-Region clusters. Use the <i>multiRegionProperties</i> parameter to create a multi-Region cluster. A multi-Region cluster has either two peer Regions and a witness Region, or three peer Regions and no witness Region.</p> <note> <p>Creating multi-Region clusters requires additional IAM permissions beyond those needed for single-Region clusters, as detailed in the <b>Required permissions</b> section below.</p> </note> <p> <b>Required permissions</b> </p> <dl> <dt>dsql:CreateCluster</dt> <dd> <p>Required to create a cluster.</p> <p>Resources: <code>arn:aws:dsql:region:account-id:cluster/*</code> </p> </dd> <dt>dsql:TagResource</dt> <dd> <p>Permission to add tags to a resource.</p> <p>Resources: <code>arn:aws:dsql:region:account-id:cluster/*</code> </p> </dd> <dt>dsql:PutMultiRegionProperties</dt> <dd> <p>Permission to configure multi-Region properties for a cluster.</p> <p>Resources: <code>arn:aws:dsql:region:account-id:cluster/*</code> </p> </dd> <dt>dsql:AddPeerCluster</dt> <dd> <p>When specifying <code>multiRegionProperties.clusters</code>, permission to add peer clusters.</p> <p>Resources:</p> <ul> <li> <p>Local cluster: <code>arn:aws:dsql:region:account-id:cluster/*</code> </p> </li> <li> <p>Each peer cluster: exact ARN of each specified peer cluster</p> </li> </ul> </dd> <dt>dsql:UpdateClusterRecoveryConfiguration</dt> <dd> <p>With this permission, you can set the cluster's recovery period. You need this permission when you specify <code>recoveryPeriodInDays</code>.</p> <p>Resources: <code>arn:aws:dsql:region:account-id:cluster/*</code> </p> </dd> <dt>dsql:CreateClusterFromSource</dt> <dd> <p>With this permission, you can create a cluster from a source cluster's data. You need this permission when you specify <code>source</code>.</p> <p>Resources: exact ARN of the source cluster</p> </dd> <dt>dsql:PutWitnessRegion</dt> <dd> <p>When specifying <code>multiRegionProperties.witnessRegion</code>, permission to set a witness Region. This permission is checked both in the cluster Region and in the witness Region.</p> <p>Resources: <code>arn:aws:dsql:region:account-id:cluster/*</code> </p> <p>Condition Keys: <code>dsql:WitnessRegion</code> (matching the specified witness region)</p> </dd> </dl> <important> <ul> <li> <p>The witness Region specified in <code>multiRegionProperties.witnessRegion</code> cannot be the same as the cluster's Region.</p> </li> </ul> </important>

        Args:
            deletion_protection_enabled (bool, optional): <p>If enabled, you can't delete your cluster. You must first disable this property before you can delete your cluster.</p>
            kms_encryption_key (str, optional): <p>The KMS key that encrypts and protects the data on your cluster. You can specify the ARN, ID, or alias of an existing key or have Amazon Web Services create a default key for you.</p>
            tags (dict[str, str], optional): <p>A map of key and value pairs to use to tag your cluster.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Idempotency ensures that an API request completes only once. With an idempotent request, if the original request completes successfully, the subsequent retries with the same client token return the result from the original successful request and they have no additional effect.</p> <p>If you don't specify a client token, the Amazon Web Services SDK automatically generates one.</p>
            multi_region_properties (capo_dsql.types.multi_region_properties.MultiRegionProperties, optional): <p>Specifies the multi-Region cluster configuration for the new cluster, such as the <code>multiRegionEnabled</code> setting, a witness Region, or a set of peer clusters. The members you provide depend on the cluster's topology.</p>
            policy (str, optional): <p>An optional resource-based policy document in JSON format that defines access permissions for the cluster.</p>
            recovery_period_in_days (int, optional): <p>The number of days that you can recover the cluster to an earlier point in time. To opt the cluster out of point-in-time recovery, specify 0.</p> <p>If you don't specify <code>recoveryPeriodInDays</code> and you create a new cluster, it defaults to 0. If you create a cluster from a source and don't specify it, the new cluster copies the source cluster's recovery period, unless the new cluster is ephemeral.</p> <p>You can't recover an ephemeral cluster to an earlier point in time. If you specify <code>ephemeral</code>, the recovery period is 0, even if you create the cluster from a source cluster that has a recovery period. If you specify <code>ephemeral</code> and a <code>recoveryPeriodInDays</code> greater than 0, the request fails.</p>
            source (capo_dsql.types.cluster_source.ClusterSource, optional): <p>The data to create the cluster from. To create a cluster from a source cluster's data at a point in time, specify <code>pointInTime</code>. If you omit this parameter, the cluster is created empty.</p> <p>Creating a cluster from a source doesn't change the source cluster. The new cluster is <code>CREATING</code> until its data is restored. While it is, <i>GetCluster</i> returns its progress in <code>creationProgressPercent</code>.</p> <p>To create an ephemeral copy of the source cluster, also specify <code>ephemeral</code> and <code>earlyAccess</code>.</p> <p>To create a multi-Region cluster from a multi-Region source, call <i>CreateCluster</i> in each Region with that Region's source cluster and the same point in time, then peer the new clusters. If the Regions don't agree on the source, the clusters fail when they peer, and <i>GetCluster</i> returns the reason in <code>statusReason</code>.</p>
            metric_groups (list[capo_dsql.types.metric_group_request.MetricGroupRequest], optional): <p>The metric groups to enable for advanced monitoring on the cluster. Advanced monitoring collects detailed database metrics and logs to help you analyze and resolve performance issues. If you omit this parameter, no metric groups are enabled.</p>
            bypass_policy_lockout_safety_check (bool, optional): <p>An optional field that controls whether to bypass the lockout prevention check. When set to true, this parameter allows you to apply a policy that might lock you out of the cluster. Use with caution.</p>
            ephemeral (str, optional): <p>The amount of time that the cluster exists before Aurora DSQL deletes it automatically, as an ISO 8601 duration such as <code>PT12H</code> or <code>P3D</code>. The maximum is 7 days (<code>P7D</code>). If you omit this parameter, the cluster isn't ephemeral.</p> <p>If you specify <code>ephemeral</code>, you must also specify at least one feature in <code>earlyAccess</code>. You can't create an ephemeral multi-Region cluster, and you can't change how long an ephemeral cluster exists after you create it.</p> <p>You can't recover an ephemeral cluster to an earlier point in time. Its recovery period is 0, even if you create it from a source cluster that has a recovery period. If you specify <code>ephemeral</code> and a <code>recoveryPeriodInDays</code> greater than 0, the request fails.</p>
            early_access (list[str], optional): <p>The early-access features to enable for the cluster. Each feature can appear only once. For example:</p> <dl> <dt>version-upgrades</dt> <dd> <p>Makes the cluster eligible for a major version upgrade. To upgrade the cluster, specify <code>versions</code> in <i>UpdateCluster</i> or use the Aurora DSQL console. For more information, see <a href="https://docs.aws.amazon.com/aurora-dsql/latest/userguide/version-upgrade.html">Upgrading cluster versions in Aurora DSQL</a> in the <i>Aurora DSQL User Guide</i>.</p> </dd> <dt>preview-versions</dt> <dd> <p>You can create the cluster on a preview major version. You must specify the preview version in <code>versions</code>.</p> </dd> </dl> <p>Both <code>version-upgrades</code> and <code>preview-versions</code> require an ephemeral cluster, so you must also specify <code>ephemeral</code>:</p> <ul> <li> <p>To create an ephemeral cluster on a preview version, specify <code>ephemeral</code>, <code>preview-versions</code> in <code>earlyAccess</code>, and one preview version in <code>versions</code>.</p> </li> <li> <p>To create an ephemeral cluster from a source, specify <code>ephemeral</code> and <code>version-upgrades</code> in <code>earlyAccess</code>, and omit <code>versions</code>. You can't specify <code>preview-versions</code> together with <code>source</code>.</p> </li> </ul> <p>You can't add or remove early-access features after you create the cluster.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/aurora-dsql/latest/userguide/ephemeral-clusters.html">Early-access features and ephemeral clusters in Aurora DSQL</a> in the <i>Aurora DSQL User Guide</i>.</p>
            versions (list[capo_dsql.types.create_cluster_version_entry.CreateClusterVersionEntry], optional): <p>The major version to create the cluster on. Specify one version. If you omit this parameter, Aurora DSQL chooses the version.</p> <p>To create a cluster on a preview version, such as <code>MVR.2026.1</code>, also specify <code>preview-versions</code> in <code>earlyAccess</code> and a duration in <code>ephemeral</code>.</p> <p>You can't specify <code>versions</code> together with <code>source</code>. A cluster that you create from a source uses the source cluster's version.</p>

        Raises:
            capo_dsql.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_dsql.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception or failure.</p>
            capo_dsql.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_dsql.errors.validation_exception.ValidationException: <p>The input failed to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_dsql.errors.conflict_exception.ConflictException: <p>The submitted action has conflicts.</p>
            capo_dsql.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_dsql.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The service limit was exceeded.</p>
            capo_dsql.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create Cluster

            >>> await client.create_cluster(deletion_protection_enabled=False, tags={'MyKey': 'MyValue'})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_dsql.types.create_cluster_input.CreateClusterInput]",
        ) -> AsyncOperationResponse[
            "capo_dsql.types.create_cluster_output.CreateClusterOutput"
        ]:
            import capo_dsql._operations.dsql.create_cluster

            (
                output,
                http_response,
            ) = await capo_dsql._operations.dsql.create_cluster.async_create_cluster(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateCluster")
        )
        input_: capo_dsql.types.create_cluster_input.CreateClusterInput = {}
        if deletion_protection_enabled is not None:
            input_["deletion_protection_enabled"] = deletion_protection_enabled
        if kms_encryption_key is not None:
            input_["kms_encryption_key"] = kms_encryption_key
        if tags is not None:
            input_["tags"] = tags
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if multi_region_properties is not None:
            input_["multi_region_properties"] = multi_region_properties
        if policy is not None:
            input_["policy"] = policy
        if recovery_period_in_days is not None:
            input_["recovery_period_in_days"] = recovery_period_in_days
        if source is not None:
            input_["source"] = source
        if metric_groups is not None:
            input_["metric_groups"] = metric_groups
        if bypass_policy_lockout_safety_check is not None:
            input_["bypass_policy_lockout_safety_check"] = (
                bypass_policy_lockout_safety_check
            )
        if ephemeral is not None:
            input_["ephemeral"] = ephemeral
        if early_access is not None:
            input_["early_access"] = early_access
        if versions is not None:
            input_["versions"] = versions

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_cluster(
        self,
        *,
        identifier: "capo_dsql.types.cluster_id.ClusterId",
        config_overrides: Optional[AsyncDSQLClientConfig] = None,
        include_deleted: Optional[
            "capo_dsql.types.include_deleted.IncludeDeleted"
        ] = None,
    ) -> "capo_dsql.types.get_cluster_output.GetClusterOutput":
        """<p>Retrieves information about a cluster.</p>

        Args:
            identifier (str): <p>The ID of the cluster to retrieve.</p>
            include_deleted (bool, optional): <p>Specifies whether to return a deleted cluster that you can still recover. If <code>true</code>, a deleted cluster is returned with the status <code>DELETED</code> until its <code>recoverableUntil</code> time. If you omit this parameter or specify <code>false</code>, a deleted cluster isn't found.</p>

        Raises:
            capo_dsql.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_dsql.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception or failure.</p>
            capo_dsql.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_dsql.errors.validation_exception.ValidationException: <p>The input failed to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_dsql.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_dsql.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get Cluster

            >>> await client.get_cluster(identifier='kiqenqglxyl2snyvkvnj2c3s2e')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_dsql.types.get_cluster_input.GetClusterInput]",
        ) -> AsyncOperationResponse[
            "capo_dsql.types.get_cluster_output.GetClusterOutput"
        ]:
            import capo_dsql._operations.dsql.get_cluster

            (
                output,
                http_response,
            ) = await capo_dsql._operations.dsql.get_cluster.async_get_cluster(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetCluster")
        )
        input_: capo_dsql.types.get_cluster_input.GetClusterInput = {
            "identifier": identifier
        }
        if include_deleted is not None:
            input_["include_deleted"] = include_deleted

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def wait_until_cluster_active(
        self,
        *,
        identifier: "capo_dsql.types.cluster_id.ClusterId",
        max_wait_time: float,
        min_delay: float = 2,
        max_delay: float = 120,
        config_overrides: Optional[AsyncDSQLClientConfig] = None,
        include_deleted: Optional[
            "capo_dsql.types.include_deleted.IncludeDeleted"
        ] = None,
    ) -> "capo_dsql.types.get_cluster_output.GetClusterOutput":
        """Wait until a Cluster is ACTIVE

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            identifier (str): <p>The ID of the cluster to retrieve.</p>
            include_deleted (bool, optional): <p>Specifies whether to return a deleted cluster that you can still recover. If <code>true</code>, a deleted cluster is returned with the status <code>DELETED</code> until its <code>recoverableUntil</code> time. If you omit this parameter or specify <code>false</code>, a deleted cluster isn't found.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_dsql.types.get_cluster_output.GetClusterOutput | None" = (
                None
            )
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_cluster(  # noqa: F841
                    config_overrides=config_overrides,
                    identifier=identifier,
                    include_deleted=include_deleted,
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "ACTIVE"
            ):
                return op_output
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("cluster_active", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def wait_until_cluster_not_exists(
        self,
        *,
        identifier: "capo_dsql.types.cluster_id.ClusterId",
        max_wait_time: float,
        min_delay: float = 2,
        max_delay: float = 120,
        config_overrides: Optional[AsyncDSQLClientConfig] = None,
        include_deleted: Optional[
            "capo_dsql.types.include_deleted.IncludeDeleted"
        ] = None,
    ) -> ServiceError:
        """Wait until a Cluster is gone

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            identifier (str): <p>The ID of the cluster to retrieve.</p>
            include_deleted (bool, optional): <p>Specifies whether to return a deleted cluster that you can still recover. If <code>true</code>, a deleted cluster is returned with the status <code>DELETED</code> until its <code>recoverableUntil</code> time. If you omit this parameter or specify <code>false</code>, a deleted cluster isn't found.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_dsql.types.get_cluster_output.GetClusterOutput | None" = (
                None
            )
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_cluster(  # noqa: F841
                    config_overrides=config_overrides,
                    identifier=identifier,
                    include_deleted=include_deleted,
                )
            except ServiceError as e:
                op_error = e
            if op_error is not None and op_error.code == "ResourceNotFoundException":
                return op_error
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("cluster_not_exists", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def update_cluster(
        self,
        *,
        identifier: "capo_dsql.types.cluster_id.ClusterId",
        config_overrides: Optional[AsyncDSQLClientConfig] = None,
        deletion_protection_enabled: Optional[
            "capo_dsql.types.deletion_protection_enabled.DeletionProtectionEnabled"
        ] = None,
        kms_encryption_key: Optional[
            "capo_dsql.types.kms_encryption_key.KmsEncryptionKey"
        ] = None,
        client_token: Optional["capo_dsql.types.client_token.ClientToken"] = None,
        multi_region_properties: Optional[
            "capo_dsql.types.multi_region_properties.MultiRegionProperties"
        ] = None,
        recovery_period_in_days: Optional[
            "capo_dsql.types.recovery_period_in_days.RecoveryPeriodInDays"
        ] = None,
        metric_groups: Optional[
            "capo_dsql.types.metric_group_request_list.MetricGroupRequestList"
        ] = None,
        versions: Optional[
            "capo_dsql.types.version_entry_request_list.VersionEntryRequestList"
        ] = None,
    ) -> "capo_dsql.types.update_cluster_output.UpdateClusterOutput":
        """<p>With the <i>UpdateCluster</i> API, you can modify both single-Region and multi-Region cluster configurations. Use the <i>multiRegionProperties</i> parameter to set the peer clusters of a multi-Region cluster. For a cluster that has a witness Region, you can also set the witness Region. Use the <i>versions</i> parameter to start and manage a major version upgrade.</p> <note> <p> <i>UpdateCluster</i> accepts <i>multiRegionProperties</i> when a multi-Region cluster is in the <code>PENDING_SETUP</code> state. After peering completes, <i>UpdateCluster</i> rejects any request that includes <i>multiRegionProperties</i>. To use a different witness Region or peer clusters, create a new multi-Region cluster.</p> <p>Note that updating multi-Region clusters requires additional IAM permissions beyond those needed for standard cluster updates, as detailed in the Permissions section.</p> </note> <p> <b>Required permissions</b> </p> <dl> <dt>dsql:UpdateCluster</dt> <dd> <p>Permission to update a DSQL cluster.</p> <p>Resources: <code>arn:aws:dsql:<i>region</i>:<i>account-id</i>:cluster/<i>cluster-id</i> </code> </p> </dd> </dl> <dl> <dt>dsql:UpdateClusterRecoveryConfiguration</dt> <dd> <p>With this permission, you can set the cluster's recovery period. You need this permission when you specify <code>recoveryPeriodInDays</code>.</p> <p>Resources: <code>arn:aws:dsql:<i>region</i>:<i>account-id</i>:cluster/<i>cluster-id</i> </code> </p> </dd> </dl> <dl> <dt>dsql:UpdateClusterVersions</dt> <dd> <p>To specify <code>versions</code> in <i>UpdateCluster</i>, you must have the <code>dsql:UpdateClusterVersions</code> permission. You specify <code>versions</code> to start and manage a major version upgrade of the cluster.</p> <p>Resources: <code>arn:aws:dsql:<i>region</i>:<i>account-id</i>:cluster/<i>cluster-id</i> </code> </p> </dd> </dl> <dl> <dt>dsql:PutMultiRegionProperties</dt> <dd> <p>Permission to configure multi-Region properties for a cluster.</p> <p>Resources: <code>arn:aws:dsql:<i>region</i>:<i>account-id</i>:cluster/<i>cluster-id</i> </code> </p> </dd> </dl> <dl> <dt>dsql:GetCluster</dt> <dd> <p>Permission to retrieve cluster information.</p> <p>Resources: <code>arn:aws:dsql:<i>region</i>:<i>account-id</i>:cluster/<i>cluster-id</i> </code> </p> </dd> <dt>dsql:AddPeerCluster</dt> <dd> <p>Permission to add peer clusters.</p> <p>Resources:</p> <ul> <li> <p>Local cluster: <code>arn:aws:dsql:<i>region</i>:<i>account-id</i>:cluster/<i>cluster-id</i> </code> </p> </li> <li> <p>Each peer cluster: exact ARN of each specified peer cluster</p> </li> </ul> </dd> <dt>dsql:RemovePeerCluster</dt> <dd> <p>Permission to remove peer clusters. When you list peer clusters in <code>multiRegionProperties.clusters</code>, you need this permission for each current peer cluster that your list omits.</p> <p>Resources:</p> <ul> <li> <p>Each removed peer cluster: exact ARN of each removed peer cluster, in its own Region</p> </li> </ul> </dd> </dl> <dl> <dt>dsql:PutWitnessRegion</dt> <dd> <p>Permission to set a witness Region.</p> <p>Resources: <code>arn:aws:dsql:<i>region</i>:<i>account-id</i>:cluster/<i>cluster-id</i> </code> </p> <p>Condition Keys: dsql:WitnessRegion (matching the specified witness Region)</p> <p> <b>This permission is checked both in the cluster Region and in the witness Region.</b> </p> </dd> </dl> <important> <ul> <li> <p>The witness Region specified in <code>multiRegionProperties.witnessRegion</code> cannot be the same as the cluster's Region.</p> </li> <li> <p>When you list peer clusters in <code>multiRegionProperties.clusters</code>, you need <code>dsql:AddPeerCluster</code> for every peer cluster in your request. You need <code>dsql:RemovePeerCluster</code> only for the peer clusters that the update removes.</p> </li> </ul> </important>

        Args:
            identifier (str): <p>The ID of the cluster you want to update.</p>
            deletion_protection_enabled (bool, optional): <p>Specifies whether to enable deletion protection in your cluster.</p>
            kms_encryption_key (str, optional): <p>The KMS key that encrypts and protects the data on your cluster. You can specify the ARN, ID, or alias of an existing key or have Amazon Web Services create a default key for you.</p> <p>To switch to the key owned by Amazon Web Services, specify the reserved value <code>AWS_OWNED_KMS_KEY</code>.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Idempotency ensures that an API request completes only once. With an idempotent request, if the original request completes successfully. The subsequent retries with the same client token return the result from the original successful request and they have no additional effect.</p> <p>If you don't specify a client token, the Amazon Web Services SDK automatically generates one.</p>
            multi_region_properties (capo_dsql.types.multi_region_properties.MultiRegionProperties, optional): <p>The new multi-Region cluster configuration settings to be applied during an update operation.</p>
            recovery_period_in_days (int, optional): <p>The number of days that you can recover the cluster to an earlier point in time. To opt the cluster out of point-in-time recovery, specify 0. If you omit this parameter, the recovery period doesn't change.</p> <p>You can't specify a value greater than 0 for an ephemeral cluster.</p>
            metric_groups (list[capo_dsql.types.metric_group_request.MetricGroupRequest], optional): <p>The complete set of metric groups to enable for advanced monitoring on the cluster. This list replaces the current set, so any metric group that you don't include is disabled. To disable all metric groups, specify an empty list (<code>[]</code>). If you omit this parameter, the current setting doesn't change.</p> <p>To view the metric groups enabled on a cluster, use <i>GetCluster</i>.</p>
            versions (list[capo_dsql.types.version_entry_request.VersionEntryRequest], optional): <p>The complete list of major versions for the cluster, with the action for each version. This list replaces the current list. If you omit this parameter, the versions don't change.</p> <p>You can specify <code>versions</code> only for a cluster that has the <code>version-upgrades</code> early-access feature. To enable this feature, specify it in <code>earlyAccess</code> when you create the cluster with <i>CreateCluster</i>. You can't add it later. For more information, see <a href="https://docs.aws.amazon.com/aurora-dsql/latest/userguide/ephemeral-clusters.html">Early-access features and ephemeral clusters in Aurora DSQL</a> in the <i>Aurora DSQL User Guide</i>.</p> <p>The list can contain at most two versions. Each version can appear only once, and exactly one version must have the <code>DEFAULT</code> action. Use this parameter to do the following:</p> <ul> <li> <p>To start an upgrade, keep the current version as <code>DEFAULT</code> and add the new version with the <code>ALLOW</code> action. You can't add a new version as <code>DEFAULT</code>.</p> </li> <li> <p>To make the new version the default for new connections, specify <code>DEFAULT</code> for the new version and <code>ALLOW</code> for the previous version.</p> </li> <li> <p>To retire the previous version, specify <code>DRAIN</code> for it. After the drain is complete, specify <code>DECOMMISSION</code>. You can't undo <code>DECOMMISSION</code>. After the decommission is complete, <i>GetCluster</i> continues to return the most recently decommissioned version, with the <code>DECOMMISSION</code> action and the <code>COMPLETE</code> status.</p> </li> <li> <p>To cancel an upgrade, omit the new version from the list. You can't specify <code>CANCEL</code>.</p> </li> </ul> <p> <i>UpdateCluster</i> returns before the change is complete. To view the action and status of each version, use <i>GetCluster</i>.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/aurora-dsql/latest/userguide/version-upgrade.html">Upgrading cluster versions in Aurora DSQL</a> in the <i>Aurora DSQL User Guide</i>.</p>

        Raises:
            capo_dsql.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_dsql.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception or failure.</p>
            capo_dsql.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_dsql.errors.validation_exception.ValidationException: <p>The input failed to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_dsql.errors.conflict_exception.ConflictException: <p>The submitted action has conflicts.</p>
            capo_dsql.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_dsql.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Update Cluster

            >>> await client.update_cluster(identifier='kiqenqglxyl2snyvkvnj2c3s2e', deletion_protection_enabled=False)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_dsql.types.update_cluster_input.UpdateClusterInput]",
        ) -> AsyncOperationResponse[
            "capo_dsql.types.update_cluster_output.UpdateClusterOutput"
        ]:
            import capo_dsql._operations.dsql.update_cluster

            (
                output,
                http_response,
            ) = await capo_dsql._operations.dsql.update_cluster.async_update_cluster(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateCluster")
        )
        input_: capo_dsql.types.update_cluster_input.UpdateClusterInput = {
            "identifier": identifier
        }
        if deletion_protection_enabled is not None:
            input_["deletion_protection_enabled"] = deletion_protection_enabled
        if kms_encryption_key is not None:
            input_["kms_encryption_key"] = kms_encryption_key
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if multi_region_properties is not None:
            input_["multi_region_properties"] = multi_region_properties
        if recovery_period_in_days is not None:
            input_["recovery_period_in_days"] = recovery_period_in_days
        if metric_groups is not None:
            input_["metric_groups"] = metric_groups
        if versions is not None:
            input_["versions"] = versions

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_cluster(
        self,
        *,
        identifier: "capo_dsql.types.cluster_id.ClusterId",
        config_overrides: Optional[AsyncDSQLClientConfig] = None,
        client_token: Optional["capo_dsql.types.client_token.ClientToken"] = None,
    ) -> "capo_dsql.types.delete_cluster_output.DeleteClusterOutput":
        """<p>Deletes a cluster in Amazon Aurora DSQL.</p>

        Args:
            identifier (str): <p>The ID of the cluster to delete.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Idempotency ensures that an API request completes only once. With an idempotent request, if the original request completes successfully. The subsequent retries with the same client token return the result from the original successful request and they have no additional effect.</p> <p>If you don't specify a client token, the Amazon Web Services SDK automatically generates one.</p>

        Raises:
            capo_dsql.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_dsql.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception or failure.</p>
            capo_dsql.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_dsql.errors.validation_exception.ValidationException: <p>The input failed to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_dsql.errors.conflict_exception.ConflictException: <p>The submitted action has conflicts.</p>
            capo_dsql.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_dsql.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete Cluster

            >>> await client.delete_cluster(identifier='kiqenqglxyl2snyvkvnj2c3s2e')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_dsql.types.delete_cluster_input.DeleteClusterInput]",
        ) -> AsyncOperationResponse[
            "capo_dsql.types.delete_cluster_output.DeleteClusterOutput"
        ]:
            import capo_dsql._operations.dsql.delete_cluster

            (
                output,
                http_response,
            ) = await capo_dsql._operations.dsql.delete_cluster.async_delete_cluster(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteCluster")
        )
        input_: capo_dsql.types.delete_cluster_input.DeleteClusterInput = {
            "identifier": identifier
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

    async def list_clusters(
        self,
        *,
        config_overrides: Optional[AsyncDSQLClientConfig] = None,
        max_results: Optional["capo_dsql.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_dsql.types.next_token.NextToken"] = None,
        include_deleted: Optional[
            "capo_dsql.types.include_deleted.IncludeDeleted"
        ] = None,
    ) -> "capo_dsql.types.list_clusters_output.ListClustersOutput":
        """<p>Retrieves information about a list of clusters.</p>

        Args:
            max_results (int, optional): <p>An optional parameter that specifies the maximum number of results to return. You can use nextToken to display the next page of results.</p>
            next_token (str, optional): <p>If your initial ListClusters operation returns a nextToken, you can include the returned nextToken in following ListClusters operations, which returns results in the next page.</p>
            include_deleted (bool, optional): <p>Specifies whether to include deleted clusters that you can still recover. If <code>true</code>, the list includes deleted clusters whose <code>recoverableUntil</code> time hasn't passed. If you omit this parameter or specify <code>false</code>, deleted clusters aren't listed.</p>

        Raises:
            capo_dsql.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_dsql.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception or failure.</p>
            capo_dsql.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_dsql.errors.validation_exception.ValidationException: <p>The input failed to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_dsql.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_dsql.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List Clusters

            >>> await client.list_clusters(max_results=20)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_dsql.types.list_clusters_input.ListClustersInput]",
        ) -> AsyncOperationResponse[
            "capo_dsql.types.list_clusters_output.ListClustersOutput"
        ]:
            import capo_dsql._operations.dsql.list_clusters

            (
                output,
                http_response,
            ) = await capo_dsql._operations.dsql.list_clusters.async_list_clusters(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListClusters")
        )
        input_: capo_dsql.types.list_clusters_input.ListClustersInput = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if include_deleted is not None:
            input_["include_deleted"] = include_deleted

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_clusters(
        self,
        *,
        config_overrides: Optional[AsyncDSQLClientConfig] = None,
        max_results: Optional["capo_dsql.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_dsql.types.next_token.NextToken"] = None,
        include_deleted: Optional[
            "capo_dsql.types.include_deleted.IncludeDeleted"
        ] = None,
    ) -> "AsyncIterator[capo_dsql.types.cluster_summary.ClusterSummary]":
        _token = next_token
        while True:
            _response = await self.list_clusters(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
                include_deleted=include_deleted,
            )
            _page = _resolve_path(_response, ("clusters",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def delete_cluster_policy(
        self,
        *,
        identifier: "capo_dsql.types.cluster_id.ClusterId",
        config_overrides: Optional[AsyncDSQLClientConfig] = None,
        expected_policy_version: Optional[
            "capo_dsql.types.policy_version.PolicyVersion"
        ] = None,
        client_token: Optional["capo_dsql.types.client_token.ClientToken"] = None,
    ) -> "capo_dsql.types.delete_cluster_policy_output.DeleteClusterPolicyOutput":
        """<p>Deletes the resource-based policy attached to a cluster. This removes all access permissions defined by the policy, reverting to default access controls.</p>

        Args:
            expected_policy_version (str, optional): <p>The expected version of the policy to delete. This parameter ensures that you're deleting the correct version of the policy and helps prevent accidental deletions.</p>

        Raises:
            capo_dsql.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_dsql.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception or failure.</p>
            capo_dsql.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_dsql.errors.validation_exception.ValidationException: <p>The input failed to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_dsql.errors.conflict_exception.ConflictException: <p>The submitted action has conflicts.</p>
            capo_dsql.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_dsql.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_dsql.types.delete_cluster_policy_input.DeleteClusterPolicyInput]",
        ) -> AsyncOperationResponse[
            "capo_dsql.types.delete_cluster_policy_output.DeleteClusterPolicyOutput"
        ]:
            import capo_dsql._operations.dsql.delete_cluster_policy

            (
                output,
                http_response,
            ) = await capo_dsql._operations.dsql.delete_cluster_policy.async_delete_cluster_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteClusterPolicy")
        )
        input_: capo_dsql.types.delete_cluster_policy_input.DeleteClusterPolicyInput = {
            "identifier": identifier
        }
        if expected_policy_version is not None:
            input_["expected_policy_version"] = expected_policy_version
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

    async def get_cluster_policy(
        self,
        *,
        identifier: "capo_dsql.types.cluster_id.ClusterId",
        config_overrides: Optional[AsyncDSQLClientConfig] = None,
    ) -> "capo_dsql.types.get_cluster_policy_output.GetClusterPolicyOutput":
        """<p>Retrieves the resource-based policy document attached to a cluster. This policy defines the access permissions and conditions for the cluster.</p>

        Args:
            identifier (str): <p>The ID of the cluster to retrieve the policy from.</p>

        Raises:
            capo_dsql.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_dsql.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception or failure.</p>
            capo_dsql.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_dsql.errors.validation_exception.ValidationException: <p>The input failed to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_dsql.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_dsql.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_dsql.types.get_cluster_policy_input.GetClusterPolicyInput]",
        ) -> AsyncOperationResponse[
            "capo_dsql.types.get_cluster_policy_output.GetClusterPolicyOutput"
        ]:
            import capo_dsql._operations.dsql.get_cluster_policy

            (
                output,
                http_response,
            ) = await capo_dsql._operations.dsql.get_cluster_policy.async_get_cluster_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetClusterPolicy")
        )
        input_: capo_dsql.types.get_cluster_policy_input.GetClusterPolicyInput = {
            "identifier": identifier
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_vpc_endpoint_service_name(
        self,
        *,
        identifier: "capo_dsql.types.cluster_id.ClusterId",
        config_overrides: Optional[AsyncDSQLClientConfig] = None,
    ) -> "capo_dsql.types.get_vpc_endpoint_service_name_output.GetVpcEndpointServiceNameOutput":
        """<p>Retrieves the VPC endpoint service name.</p>

        Args:
            identifier (str): <p>The ID of the cluster to retrieve.</p>

        Raises:
            capo_dsql.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_dsql.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception or failure.</p>
            capo_dsql.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_dsql.errors.validation_exception.ValidationException: <p>The input failed to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_dsql.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_dsql.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get VPC Endpoint Service Name

            >>> await client.get_vpc_endpoint_service_name(identifier='kiqenqglxyl2snyvkvnj2c3s2e')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_dsql.types.get_vpc_endpoint_service_name_input.GetVpcEndpointServiceNameInput]",
        ) -> AsyncOperationResponse[
            "capo_dsql.types.get_vpc_endpoint_service_name_output.GetVpcEndpointServiceNameOutput"
        ]:
            import capo_dsql._operations.dsql.get_vpc_endpoint_service_name

            (
                output,
                http_response,
            ) = await capo_dsql._operations.dsql.get_vpc_endpoint_service_name.async_get_vpc_endpoint_service_name(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetVpcEndpointServiceName")
        )
        input_: capo_dsql.types.get_vpc_endpoint_service_name_input.GetVpcEndpointServiceNameInput = {
            "identifier": identifier
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_cluster_policy(
        self,
        *,
        identifier: "capo_dsql.types.cluster_id.ClusterId",
        policy: "capo_dsql.types.policy_document.PolicyDocument",
        config_overrides: Optional[AsyncDSQLClientConfig] = None,
        bypass_policy_lockout_safety_check: Optional[
            "capo_dsql.types.bypass_policy_lockout_safety_check.BypassPolicyLockoutSafetyCheck"
        ] = None,
        expected_policy_version: Optional[
            "capo_dsql.types.policy_version.PolicyVersion"
        ] = None,
        client_token: Optional["capo_dsql.types.client_token.ClientToken"] = None,
    ) -> "capo_dsql.types.put_cluster_policy_output.PutClusterPolicyOutput":
        """<p>Attaches a resource-based policy to a cluster. This policy defines access permissions and conditions for the cluster, allowing you to control which principals can perform actions on the cluster.</p>

        Args:
            policy (str): <p>The resource-based policy document to attach to the cluster. This should be a valid JSON policy document that defines permissions and conditions.</p>
            bypass_policy_lockout_safety_check (bool, optional): <p>A flag that allows you to bypass the policy lockout safety check. When set to true, this parameter allows you to apply a policy that might lock you out of the cluster. Use with caution.</p>
            expected_policy_version (str, optional): <p>The expected version of the current policy. This parameter ensures that you're updating the correct version of the policy and helps prevent concurrent modification conflicts.</p>

        Raises:
            capo_dsql.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_dsql.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception or failure.</p>
            capo_dsql.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_dsql.errors.validation_exception.ValidationException: <p>The input failed to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_dsql.errors.conflict_exception.ConflictException: <p>The submitted action has conflicts.</p>
            capo_dsql.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_dsql.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_dsql.types.put_cluster_policy_input.PutClusterPolicyInput]",
        ) -> AsyncOperationResponse[
            "capo_dsql.types.put_cluster_policy_output.PutClusterPolicyOutput"
        ]:
            import capo_dsql._operations.dsql.put_cluster_policy

            (
                output,
                http_response,
            ) = await capo_dsql._operations.dsql.put_cluster_policy.async_put_cluster_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutClusterPolicy")
        )
        input_: capo_dsql.types.put_cluster_policy_input.PutClusterPolicyInput = {
            "identifier": identifier,
            "policy": policy,
        }
        if bypass_policy_lockout_safety_check is not None:
            input_["bypass_policy_lockout_safety_check"] = (
                bypass_policy_lockout_safety_check
            )
        if expected_policy_version is not None:
            input_["expected_policy_version"] = expected_policy_version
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

    async def create_stream(
        self,
        *,
        cluster_identifier: "capo_dsql.types.cluster_id.ClusterId",
        target_definition: "capo_dsql.types.target_definition.TargetDefinition",
        ordering: "capo_dsql.types.stream_ordering.StreamOrdering",
        format: "capo_dsql.types.stream_format.StreamFormat",
        config_overrides: Optional[AsyncDSQLClientConfig] = None,
        tags: Optional["capo_dsql.types.tag_map.TagMap"] = None,
        client_token: Optional["capo_dsql.types.client_token.ClientToken"] = None,
    ) -> "capo_dsql.types.create_stream_output.CreateStreamOutput":
        """<p>Creates a new change data capture (CDC) stream for an Aurora DSQL cluster. The stream captures database changes and delivers them to the specified target destination.</p> <p> <b>Required permissions</b> </p> <dl> <dt>dsql:CreateStream</dt> <dd> <p>Permission to create a new stream.</p> <p>Resources: <code>arn:aws:dsql:region:account-id:cluster/cluster-id</code> </p> </dd> <dt>iam:PassRole</dt> <dd> <p>Permission to pass the IAM role specified in the target definition to the Aurora DSQL service.</p> <p>Resources: ARN of the IAM role specified in <code>targetDefinition.kinesis.roleArn</code> </p> </dd> <dt>kms:Decrypt</dt> <dd> <p>Required when the cluster uses a customer managed KMS key (CMK). Permission to decrypt data using the cluster's CMK.</p> <p>Resources: ARN of the KMS key used by the cluster</p> </dd> </dl>

        Args:
            cluster_identifier (str): <p>The ID of the cluster for which to create the stream.</p>
            target_definition (capo_dsql.types.target_definition.TargetDefinition): <p>The target destination configuration for the stream. Contains Kinesis stream configuration including stream ARN and IAM role ARN.</p>
            ordering (capo_dsql.types.stream_ordering.StreamOrdering): <p>The ordering mode for the stream. Determines how change events are ordered when delivered to the target.</p>
            format (capo_dsql.types.stream_format.StreamFormat): <p>The format of the stream records.</p>
            tags (dict[str, str], optional): <p>A map of key and value pairs to use to tag your stream.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Idempotency ensures that an API request completes only once. With an idempotent request, if the original request completes successfully, the subsequent retries with the same client token return the result from the original successful request and they have no additional effect.</p> <p>If you don't specify a client token, the Amazon Web Services SDK automatically generates one.</p>

        Raises:
            capo_dsql.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_dsql.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception or failure.</p>
            capo_dsql.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_dsql.errors.validation_exception.ValidationException: <p>The input failed to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_dsql.errors.conflict_exception.ConflictException: <p>The submitted action has conflicts.</p>
            capo_dsql.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_dsql.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The service limit was exceeded.</p>
            capo_dsql.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_dsql.types.create_stream_input.CreateStreamInput]",
        ) -> AsyncOperationResponse[
            "capo_dsql.types.create_stream_output.CreateStreamOutput"
        ]:
            import capo_dsql._operations.dsql.create_stream

            (
                output,
                http_response,
            ) = await capo_dsql._operations.dsql.create_stream.async_create_stream(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateStream")
        )
        input_: capo_dsql.types.create_stream_input.CreateStreamInput = {
            "cluster_identifier": cluster_identifier,
            "target_definition": target_definition,
            "ordering": ordering,
            "format": format,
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

    async def get_stream(
        self,
        *,
        cluster_identifier: "capo_dsql.types.cluster_id.ClusterId",
        stream_identifier: "capo_dsql.types.stream_id.StreamId",
        config_overrides: Optional[AsyncDSQLClientConfig] = None,
    ) -> "capo_dsql.types.get_stream_output.GetStreamOutput":
        """<p>Retrieves information about a stream.</p>

        Args:
            cluster_identifier (str): <p>The ID of the cluster containing the stream to retrieve.</p>
            stream_identifier (str): <p>The ID of the stream to retrieve.</p>

        Raises:
            capo_dsql.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_dsql.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception or failure.</p>
            capo_dsql.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_dsql.errors.validation_exception.ValidationException: <p>The input failed to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_dsql.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_dsql.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_dsql.types.get_stream_input.GetStreamInput]",
        ) -> AsyncOperationResponse[
            "capo_dsql.types.get_stream_output.GetStreamOutput"
        ]:
            import capo_dsql._operations.dsql.get_stream

            (
                output,
                http_response,
            ) = await capo_dsql._operations.dsql.get_stream.async_get_stream(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetStream")
        )
        input_: capo_dsql.types.get_stream_input.GetStreamInput = {
            "cluster_identifier": cluster_identifier,
            "stream_identifier": stream_identifier,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def wait_until_stream_active(
        self,
        *,
        cluster_identifier: "capo_dsql.types.cluster_id.ClusterId",
        stream_identifier: "capo_dsql.types.stream_id.StreamId",
        max_wait_time: float,
        min_delay: float = 2,
        max_delay: float = 120,
        config_overrides: Optional[AsyncDSQLClientConfig] = None,
    ) -> "capo_dsql.types.get_stream_output.GetStreamOutput":
        """Wait until a Stream is ACTIVE

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            cluster_identifier (str): <p>The ID of the cluster containing the stream to retrieve.</p>
            stream_identifier (str): <p>The ID of the stream to retrieve.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_dsql.types.get_stream_output.GetStreamOutput | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_stream(  # noqa: F841
                    config_overrides=config_overrides,
                    cluster_identifier=cluster_identifier,
                    stream_identifier=stream_identifier,
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "ACTIVE"
            ):
                return op_output
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("stream_active", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def wait_until_stream_not_exists(
        self,
        *,
        cluster_identifier: "capo_dsql.types.cluster_id.ClusterId",
        stream_identifier: "capo_dsql.types.stream_id.StreamId",
        max_wait_time: float,
        min_delay: float = 2,
        max_delay: float = 120,
        config_overrides: Optional[AsyncDSQLClientConfig] = None,
    ) -> ServiceError:
        """Wait until a Stream is gone

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            cluster_identifier (str): <p>The ID of the cluster containing the stream to retrieve.</p>
            stream_identifier (str): <p>The ID of the stream to retrieve.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_dsql.types.get_stream_output.GetStreamOutput | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_stream(  # noqa: F841
                    config_overrides=config_overrides,
                    cluster_identifier=cluster_identifier,
                    stream_identifier=stream_identifier,
                )
            except ServiceError as e:
                op_error = e
            if op_error is not None and op_error.code == "ResourceNotFoundException":
                return op_error
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("stream_not_exists", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def delete_stream(
        self,
        *,
        cluster_identifier: "capo_dsql.types.cluster_id.ClusterId",
        stream_identifier: "capo_dsql.types.stream_id.StreamId",
        config_overrides: Optional[AsyncDSQLClientConfig] = None,
        client_token: Optional["capo_dsql.types.client_token.ClientToken"] = None,
    ) -> "capo_dsql.types.delete_stream_output.DeleteStreamOutput":
        """<p>Deletes a stream from a cluster.</p>

        Args:
            cluster_identifier (str): <p>The ID of the cluster containing the stream to delete.</p>
            stream_identifier (str): <p>The ID of the stream to delete.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Idempotency ensures that an API request completes only once. With an idempotent request, if the original request completes successfully, the subsequent retries with the same client token return the result from the original successful request and they have no additional effect.</p> <p>If you don't specify a client token, the Amazon Web Services SDK automatically generates one.</p>

        Raises:
            capo_dsql.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_dsql.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception or failure.</p>
            capo_dsql.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_dsql.errors.validation_exception.ValidationException: <p>The input failed to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_dsql.errors.conflict_exception.ConflictException: <p>The submitted action has conflicts.</p>
            capo_dsql.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_dsql.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_dsql.types.delete_stream_input.DeleteStreamInput]",
        ) -> AsyncOperationResponse[
            "capo_dsql.types.delete_stream_output.DeleteStreamOutput"
        ]:
            import capo_dsql._operations.dsql.delete_stream

            (
                output,
                http_response,
            ) = await capo_dsql._operations.dsql.delete_stream.async_delete_stream(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteStream")
        )
        input_: capo_dsql.types.delete_stream_input.DeleteStreamInput = {
            "cluster_identifier": cluster_identifier,
            "stream_identifier": stream_identifier,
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

    async def list_streams(
        self,
        *,
        cluster_identifier: "capo_dsql.types.cluster_id.ClusterId",
        config_overrides: Optional[AsyncDSQLClientConfig] = None,
        max_results: Optional["capo_dsql.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_dsql.types.next_token.NextToken"] = None,
    ) -> "capo_dsql.types.list_streams_output.ListStreamsOutput":
        """<p>Retrieves information about a list of streams for a cluster.</p>

        Args:
            cluster_identifier (str): <p>The ID of the cluster for which to list streams.</p>
            max_results (int, optional): <p>An optional parameter that specifies the maximum number of results to return. You can use nextToken to display the next page of results. Default: 10.</p>
            next_token (str, optional): <p>If your initial ListStreams operation returns a nextToken, you can include the returned nextToken in following ListStreams operations, which returns results in the next page.</p>

        Raises:
            capo_dsql.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_dsql.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception or failure.</p>
            capo_dsql.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_dsql.errors.validation_exception.ValidationException: <p>The input failed to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_dsql.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_dsql.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_dsql.types.list_streams_input.ListStreamsInput]",
        ) -> AsyncOperationResponse[
            "capo_dsql.types.list_streams_output.ListStreamsOutput"
        ]:
            import capo_dsql._operations.dsql.list_streams

            (
                output,
                http_response,
            ) = await capo_dsql._operations.dsql.list_streams.async_list_streams(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListStreams")
        )
        input_: capo_dsql.types.list_streams_input.ListStreamsInput = {
            "cluster_identifier": cluster_identifier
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

    async def iter_list_streams(
        self,
        *,
        cluster_identifier: "capo_dsql.types.cluster_id.ClusterId",
        config_overrides: Optional[AsyncDSQLClientConfig] = None,
        max_results: Optional["capo_dsql.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_dsql.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_dsql.types.stream_summary.StreamSummary]":
        _token = next_token
        while True:
            _response = await self.list_streams(
                config_overrides=config_overrides,
                cluster_identifier=cluster_identifier,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("streams",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def generate_db_connect_auth_token(
        self,
        *,
        hostname: str,
        expires_in: int = 900,
        config_overrides: AsyncDSQLClientConfig | None = None,
    ) -> str:
        """An IAM authentication token to connect to an Aurora DSQL cluster as a custom database role: pass it as the password. It is signed locally with the client's credentials and region, so nothing is sent to AWS.

        Args:
            hostname: The cluster's endpoint, such as ``abc123.dsql.us-east-1.on.aws``.
            expires_in: How long the token stays valid, in seconds; at most 604800, a week.
            config_overrides: Client settings for this call only, such as another ``region`` or ``credentials_provider``.
        """
        _, options_ = self._operation_options(config_overrides)
        # Where an API call would take the region from: the client, else AWS_REGION or the profile
        region = options_.region or load_aws_settings().region
        if region is None:
            raise ValueError("an auth token needs a region: pass region= to the client")
        provider = options_.credentials_provider
        if provider is None:
            raise RuntimeError("an auth token needs credentials")
        credentials = await provider.aresolve_identity()
        return presign_auth_token(
            hostname,
            {"Action": "DbConnect"},
            credentials=credentials,
            region=region,
            signing_name="dsql",
            expires_in=expires_in,
        )

    async def generate_db_connect_admin_auth_token(
        self,
        *,
        hostname: str,
        expires_in: int = 900,
        config_overrides: AsyncDSQLClientConfig | None = None,
    ) -> str:
        """An IAM authentication token to connect to an Aurora DSQL cluster as the ``admin`` role: pass it as the password. It is signed locally with the client's credentials and region, so nothing is sent to AWS.

        Args:
            hostname: The cluster's endpoint, such as ``abc123.dsql.us-east-1.on.aws``.
            expires_in: How long the token stays valid, in seconds; at most 604800, a week.
            config_overrides: Client settings for this call only, such as another ``region`` or ``credentials_provider``.
        """
        _, options_ = self._operation_options(config_overrides)
        # Where an API call would take the region from: the client, else AWS_REGION or the profile
        region = options_.region or load_aws_settings().region
        if region is None:
            raise ValueError("an auth token needs a region: pass region= to the client")
        provider = options_.credentials_provider
        if provider is None:
            raise RuntimeError("an auth token needs credentials")
        credentials = await provider.aresolve_identity()
        return presign_auth_token(
            hostname,
            {"Action": "DbConnectAdmin"},
            credentials=credentials,
            region=region,
            signing_name="dsql",
            expires_in=expires_in,
        )

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, exc_type: Any, exc: Any, tb: Any):
        await self._client.aclose()
