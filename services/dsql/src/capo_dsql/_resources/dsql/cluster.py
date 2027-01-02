from __future__ import annotations

import uuid
from typing import TYPE_CHECKING, Optional

import capo_dsql._auth._signers
import capo_dsql._auth._sigv4
from capo_dsql._services._pipeline import (
    AsyncOperationRequest,
    AsyncOperationResponse,
    OperationLogging,
    OperationRequest,
    OperationResponse,
    aexecute_pipeline,
    execute_pipeline,
)

if TYPE_CHECKING:
    import capo_dsql.types.bypass_policy_lockout_safety_check
    import capo_dsql.types.client_token
    import capo_dsql.types.cluster_id
    import capo_dsql.types.cluster_source
    import capo_dsql.types.cluster_summary
    import capo_dsql.types.create_cluster_input
    import capo_dsql.types.create_cluster_output
    import capo_dsql.types.delete_cluster_input
    import capo_dsql.types.delete_cluster_output
    import capo_dsql.types.delete_cluster_policy_input
    import capo_dsql.types.delete_cluster_policy_output
    import capo_dsql.types.deletion_protection_enabled
    import capo_dsql.types.early_access_feature_list
    import capo_dsql.types.ephemeral_duration
    import capo_dsql.types.get_cluster_input
    import capo_dsql.types.get_cluster_output
    import capo_dsql.types.get_cluster_policy_input
    import capo_dsql.types.get_cluster_policy_output
    import capo_dsql.types.get_vpc_endpoint_service_name_input
    import capo_dsql.types.get_vpc_endpoint_service_name_output
    import capo_dsql.types.include_deleted
    import capo_dsql.types.kms_encryption_key
    import capo_dsql.types.list_clusters_input
    import capo_dsql.types.list_clusters_output
    import capo_dsql.types.max_results
    import capo_dsql.types.metric_group_request_list
    import capo_dsql.types.multi_region_properties
    import capo_dsql.types.next_token
    import capo_dsql.types.policy_document
    import capo_dsql.types.policy_version
    import capo_dsql.types.put_cluster_policy_input
    import capo_dsql.types.put_cluster_policy_output
    import capo_dsql.types.recovery_period_in_days
    import capo_dsql.types.tag_map
    import capo_dsql.types.update_cluster_input
    import capo_dsql.types.update_cluster_output
    import capo_dsql.types.version_entry_request_list
    import capo_dsql.types.version_list
    from capo_dsql._services.async_dsql import AsyncDSQLClient, AsyncDSQLClientConfig
    from capo_dsql._services.dsql import DSQLClient, DSQLClientConfig


class Cluster:
    def __init__(self, service: DSQLClient) -> None:
        self._service = service

    def create(
        self,
        *,
        config_overrides: Optional[DSQLClientConfig] = None,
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

            >>> client.create(deletion_protection_enabled=False, tags={'MyKey': 'MyValue'})
        """

        def _handler(
            req: "OperationRequest[capo_dsql.types.create_cluster_input.CreateClusterInput]",
        ) -> OperationResponse[
            "capo_dsql.types.create_cluster_output.CreateClusterOutput"
        ]:
            import capo_dsql._operations.dsql.create_cluster

            output, http_response = (
                capo_dsql._operations.dsql.create_cluster.create_cluster(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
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

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def read(
        self,
        *,
        identifier: "capo_dsql.types.cluster_id.ClusterId",
        config_overrides: Optional[DSQLClientConfig] = None,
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

            >>> client.read(identifier='kiqenqglxyl2snyvkvnj2c3s2e')
        """

        def _handler(
            req: "OperationRequest[capo_dsql.types.get_cluster_input.GetClusterInput]",
        ) -> OperationResponse["capo_dsql.types.get_cluster_output.GetClusterOutput"]:
            import capo_dsql._operations.dsql.get_cluster

            output, http_response = capo_dsql._operations.dsql.get_cluster.get_cluster(
                req.options, req.input
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetCluster")
        )
        input_: capo_dsql.types.get_cluster_input.GetClusterInput = {
            "identifier": identifier
        }
        if include_deleted is not None:
            input_["include_deleted"] = include_deleted

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def update(
        self,
        *,
        identifier: "capo_dsql.types.cluster_id.ClusterId",
        config_overrides: Optional[DSQLClientConfig] = None,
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

            >>> client.update(identifier='kiqenqglxyl2snyvkvnj2c3s2e', deletion_protection_enabled=False)
        """

        def _handler(
            req: "OperationRequest[capo_dsql.types.update_cluster_input.UpdateClusterInput]",
        ) -> OperationResponse[
            "capo_dsql.types.update_cluster_output.UpdateClusterOutput"
        ]:
            import capo_dsql._operations.dsql.update_cluster

            output, http_response = (
                capo_dsql._operations.dsql.update_cluster.update_cluster(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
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

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def delete(
        self,
        *,
        identifier: "capo_dsql.types.cluster_id.ClusterId",
        config_overrides: Optional[DSQLClientConfig] = None,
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

            >>> client.delete(identifier='kiqenqglxyl2snyvkvnj2c3s2e')
        """

        def _handler(
            req: "OperationRequest[capo_dsql.types.delete_cluster_input.DeleteClusterInput]",
        ) -> OperationResponse[
            "capo_dsql.types.delete_cluster_output.DeleteClusterOutput"
        ]:
            import capo_dsql._operations.dsql.delete_cluster

            output, http_response = (
                capo_dsql._operations.dsql.delete_cluster.delete_cluster(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteCluster")
        )
        input_: capo_dsql.types.delete_cluster_input.DeleteClusterInput = {
            "identifier": identifier
        }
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

    def list(
        self,
        *,
        config_overrides: Optional[DSQLClientConfig] = None,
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

            >>> client.list(max_results=20)
        """

        def _handler(
            req: "OperationRequest[capo_dsql.types.list_clusters_input.ListClustersInput]",
        ) -> OperationResponse[
            "capo_dsql.types.list_clusters_output.ListClustersOutput"
        ]:
            import capo_dsql._operations.dsql.list_clusters

            output, http_response = (
                capo_dsql._operations.dsql.list_clusters.list_clusters(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListClusters")
        )
        input_: capo_dsql.types.list_clusters_input.ListClustersInput = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if include_deleted is not None:
            input_["include_deleted"] = include_deleted

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def delete_cluster_policy(
        self,
        *,
        identifier: "capo_dsql.types.cluster_id.ClusterId",
        config_overrides: Optional[DSQLClientConfig] = None,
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

        def _handler(
            req: "OperationRequest[capo_dsql.types.delete_cluster_policy_input.DeleteClusterPolicyInput]",
        ) -> OperationResponse[
            "capo_dsql.types.delete_cluster_policy_output.DeleteClusterPolicyOutput"
        ]:
            import capo_dsql._operations.dsql.delete_cluster_policy

            output, http_response = (
                capo_dsql._operations.dsql.delete_cluster_policy.delete_cluster_policy(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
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

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def get_cluster_policy(
        self,
        *,
        identifier: "capo_dsql.types.cluster_id.ClusterId",
        config_overrides: Optional[DSQLClientConfig] = None,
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

        def _handler(
            req: "OperationRequest[capo_dsql.types.get_cluster_policy_input.GetClusterPolicyInput]",
        ) -> OperationResponse[
            "capo_dsql.types.get_cluster_policy_output.GetClusterPolicyOutput"
        ]:
            import capo_dsql._operations.dsql.get_cluster_policy

            output, http_response = (
                capo_dsql._operations.dsql.get_cluster_policy.get_cluster_policy(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetClusterPolicy")
        )
        input_: capo_dsql.types.get_cluster_policy_input.GetClusterPolicyInput = {
            "identifier": identifier
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def get_vpc_endpoint_service_name(
        self,
        *,
        identifier: "capo_dsql.types.cluster_id.ClusterId",
        config_overrides: Optional[DSQLClientConfig] = None,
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

            >>> client.get_vpc_endpoint_service_name(identifier='kiqenqglxyl2snyvkvnj2c3s2e')
        """

        def _handler(
            req: "OperationRequest[capo_dsql.types.get_vpc_endpoint_service_name_input.GetVpcEndpointServiceNameInput]",
        ) -> OperationResponse[
            "capo_dsql.types.get_vpc_endpoint_service_name_output.GetVpcEndpointServiceNameOutput"
        ]:
            import capo_dsql._operations.dsql.get_vpc_endpoint_service_name

            output, http_response = (
                capo_dsql._operations.dsql.get_vpc_endpoint_service_name.get_vpc_endpoint_service_name(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetVpcEndpointServiceName")
        )
        input_: capo_dsql.types.get_vpc_endpoint_service_name_input.GetVpcEndpointServiceNameInput = {
            "identifier": identifier
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def put_cluster_policy(
        self,
        *,
        identifier: "capo_dsql.types.cluster_id.ClusterId",
        policy: "capo_dsql.types.policy_document.PolicyDocument",
        config_overrides: Optional[DSQLClientConfig] = None,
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

        def _handler(
            req: "OperationRequest[capo_dsql.types.put_cluster_policy_input.PutClusterPolicyInput]",
        ) -> OperationResponse[
            "capo_dsql.types.put_cluster_policy_output.PutClusterPolicyOutput"
        ]:
            import capo_dsql._operations.dsql.put_cluster_policy

            output, http_response = (
                capo_dsql._operations.dsql.put_cluster_policy.put_cluster_policy(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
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

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output


class AsyncCluster:
    def __init__(self, service: AsyncDSQLClient) -> None:
        self._service = service

    async def create(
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

            >>> await client.create(deletion_protection_enabled=False, tags={'MyKey': 'MyValue'})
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

        interceptors_, options_ = self._service._operation_options(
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

    async def read(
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

            >>> await client.read(identifier='kiqenqglxyl2snyvkvnj2c3s2e')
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

        interceptors_, options_ = self._service._operation_options(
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

    async def update(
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

            >>> await client.update(identifier='kiqenqglxyl2snyvkvnj2c3s2e', deletion_protection_enabled=False)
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

        interceptors_, options_ = self._service._operation_options(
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

    async def delete(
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

            >>> await client.delete(identifier='kiqenqglxyl2snyvkvnj2c3s2e')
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

        interceptors_, options_ = self._service._operation_options(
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

    async def list(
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

            >>> await client.list(max_results=20)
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

        interceptors_, options_ = self._service._operation_options(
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

        interceptors_, options_ = self._service._operation_options(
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

        interceptors_, options_ = self._service._operation_options(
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

        interceptors_, options_ = self._service._operation_options(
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

        interceptors_, options_ = self._service._operation_options(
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
