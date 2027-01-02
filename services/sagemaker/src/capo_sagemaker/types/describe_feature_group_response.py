"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeFeatureGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.creation_time
    import capo_sagemaker.types.description
    import capo_sagemaker.types.failure_reason
    import capo_sagemaker.types.feature_definitions
    import capo_sagemaker.types.feature_group_arn
    import capo_sagemaker.types.feature_group_name
    import capo_sagemaker.types.feature_group_status
    import capo_sagemaker.types.feature_name
    import capo_sagemaker.types.last_modified_time
    import capo_sagemaker.types.last_update_status
    import capo_sagemaker.types.next_token
    import capo_sagemaker.types.offline_store_config
    import capo_sagemaker.types.offline_store_status
    import capo_sagemaker.types.online_store_config
    import capo_sagemaker.types.online_store_total_size_bytes
    import capo_sagemaker.types.role_arn
    import capo_sagemaker.types.throughput_config_description


class DescribeFeatureGroupResponse(TypedDict, closed=True):
    feature_group_arn: NotRequired[
        "capo_sagemaker.types.feature_group_arn.FeatureGroupArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the <code>FeatureGroup</code>. </p>"""
    feature_group_name: NotRequired[
        "capo_sagemaker.types.feature_group_name.FeatureGroupName"
    ]
    """<p>he name of the <code>FeatureGroup</code>.</p>"""
    record_identifier_feature_name: NotRequired[
        "capo_sagemaker.types.feature_name.FeatureName"
    ]
    """<p>The name of the <code>Feature</code> used for <code>RecordIdentifier</code>, whose value uniquely identifies a record stored in the feature store.</p>"""
    event_time_feature_name: NotRequired[
        "capo_sagemaker.types.feature_name.FeatureName"
    ]
    """<p>The name of the feature that stores the <code>EventTime</code> of a Record in a <code>FeatureGroup</code>.</p> <p> An <code>EventTime</code> is a point in time when a new event occurs that corresponds to the creation or update of a <code>Record</code> in a <code>FeatureGroup</code>. All <code>Records</code> in the <code>FeatureGroup</code> have a corresponding <code>EventTime</code>.</p>"""
    feature_definitions: NotRequired[
        "capo_sagemaker.types.feature_definitions.FeatureDefinitions"
    ]
    """<p>A list of the <code>Features</code> in the <code>FeatureGroup</code>. Each feature is defined by a <code>FeatureName</code> and <code>FeatureType</code>.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.creation_time.CreationTime"]
    """<p>A timestamp indicating when SageMaker created the <code>FeatureGroup</code>.</p>"""
    last_modified_time: NotRequired[
        "capo_sagemaker.types.last_modified_time.LastModifiedTime"
    ]
    """<p>A timestamp indicating when the feature group was last updated.</p>"""
    online_store_config: NotRequired[
        "capo_sagemaker.types.online_store_config.OnlineStoreConfig"
    ]
    """<p>The configuration for the <code>OnlineStore</code>.</p>"""
    offline_store_config: NotRequired[
        "capo_sagemaker.types.offline_store_config.OfflineStoreConfig"
    ]
    """<p>The configuration of the offline store. It includes the following configurations:</p> <ul> <li> <p>Amazon S3 location of the offline store.</p> </li> <li> <p>Configuration of the Glue data catalog.</p> </li> <li> <p>Table format of the offline store.</p> </li> <li> <p>Option to disable the automatic creation of a Glue table for the offline store.</p> </li> <li> <p>Encryption configuration.</p> </li> </ul>"""
    throughput_config: NotRequired[
        "capo_sagemaker.types.throughput_config_description.ThroughputConfigDescription"
    ]
    role_arn: NotRequired["capo_sagemaker.types.role_arn.RoleArn"]
    """<p>The Amazon Resource Name (ARN) of the IAM execution role used to persist data into the OfflineStore if an OfflineStoreConfig is provided.</p>"""
    feature_group_status: NotRequired[
        "capo_sagemaker.types.feature_group_status.FeatureGroupStatus"
    ]
    """<p>The status of the feature group.</p>"""
    offline_store_status: NotRequired[
        "capo_sagemaker.types.offline_store_status.OfflineStoreStatus"
    ]
    """<p>The status of the <code>OfflineStore</code>. Notifies you if replicating data into the <code>OfflineStore</code> has failed. Returns either: <code>Active</code> or <code>Blocked</code> </p>"""
    last_update_status: NotRequired[
        "capo_sagemaker.types.last_update_status.LastUpdateStatus"
    ]
    """<p>A value indicating whether the update made to the feature group was successful.</p>"""
    failure_reason: NotRequired["capo_sagemaker.types.failure_reason.FailureReason"]
    """<p>The reason that the <code>FeatureGroup</code> failed to be replicated in the <code>OfflineStore</code>. This is failure can occur because:</p> <ul> <li> <p>The <code>FeatureGroup</code> could not be created in the <code>OfflineStore</code>.</p> </li> <li> <p>The <code>FeatureGroup</code> could not be deleted from the <code>OfflineStore</code>.</p> </li> </ul>"""
    description: NotRequired["capo_sagemaker.types.description.Description"]
    """<p>A free form description of the feature group.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>A token to resume pagination of the list of <code>Features</code> (<code>FeatureDefinitions</code>).</p>"""
    online_store_total_size_bytes: NotRequired[
        "capo_sagemaker.types.online_store_total_size_bytes.OnlineStoreTotalSizeBytes"
    ]
    """<p>The size of the <code>OnlineStore</code> in bytes.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeFeatureGroupResponse:
    out: DescribeFeatureGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("FeatureGroupArn") is not None:
        out["feature_group_arn"] = data["FeatureGroupArn"]
    if data.get("FeatureGroupName") is not None:
        out["feature_group_name"] = data["FeatureGroupName"]
    if data.get("RecordIdentifierFeatureName") is not None:
        out["record_identifier_feature_name"] = data["RecordIdentifierFeatureName"]
    if data.get("EventTimeFeatureName") is not None:
        out["event_time_feature_name"] = data["EventTimeFeatureName"]
    if data.get("FeatureDefinitions") is not None:
        import capo_sagemaker.types.feature_definitions

        out["feature_definitions"] = (
            capo_sagemaker.types.feature_definitions._deserialize_aws_json_1_1(
                data["FeatureDefinitions"]
            )
        )
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.creation_time

        out["creation_time"] = (
            capo_sagemaker.types.creation_time._deserialize_aws_json_1_1(
                data["CreationTime"]
            )
        )
    if data.get("LastModifiedTime") is not None:
        import capo_sagemaker.types.last_modified_time

        out["last_modified_time"] = (
            capo_sagemaker.types.last_modified_time._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    if data.get("OnlineStoreConfig") is not None:
        import capo_sagemaker.types.online_store_config

        out["online_store_config"] = (
            capo_sagemaker.types.online_store_config._deserialize_aws_json_1_1(
                data["OnlineStoreConfig"]
            )
        )
    if data.get("OfflineStoreConfig") is not None:
        import capo_sagemaker.types.offline_store_config

        out["offline_store_config"] = (
            capo_sagemaker.types.offline_store_config._deserialize_aws_json_1_1(
                data["OfflineStoreConfig"]
            )
        )
    if data.get("ThroughputConfig") is not None:
        import capo_sagemaker.types.throughput_config_description

        out["throughput_config"] = (
            capo_sagemaker.types.throughput_config_description._deserialize_aws_json_1_1(
                data["ThroughputConfig"]
            )
        )
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    if data.get("FeatureGroupStatus") is not None:
        import capo_sagemaker.types.feature_group_status

        out["feature_group_status"] = (
            capo_sagemaker.types.feature_group_status._deserialize_aws_json_1_1(
                data["FeatureGroupStatus"]
            )
        )
    if data.get("OfflineStoreStatus") is not None:
        import capo_sagemaker.types.offline_store_status

        out["offline_store_status"] = (
            capo_sagemaker.types.offline_store_status._deserialize_aws_json_1_1(
                data["OfflineStoreStatus"]
            )
        )
    if data.get("LastUpdateStatus") is not None:
        import capo_sagemaker.types.last_update_status

        out["last_update_status"] = (
            capo_sagemaker.types.last_update_status._deserialize_aws_json_1_1(
                data["LastUpdateStatus"]
            )
        )
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("OnlineStoreTotalSizeBytes") is not None:
        out["online_store_total_size_bytes"] = data["OnlineStoreTotalSizeBytes"]
    return out
