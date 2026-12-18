"""Generated from Smithy shape ``com.amazonaws.sagemakerfeaturestoreruntime#DeleteRecordRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker_featurestore_runtime.types.deletion_mode
    import capo_sagemaker_featurestore_runtime.types.feature_group_name_or_arn
    import capo_sagemaker_featurestore_runtime.types.target_stores
    import capo_sagemaker_featurestore_runtime.types.value_as_string


class DeleteRecordRequest(TypedDict, closed=True):
    feature_group_name: "capo_sagemaker_featurestore_runtime.types.feature_group_name_or_arn.FeatureGroupNameOrArn"
    """<p>The name or Amazon Resource Name (ARN) of the feature group to delete the record from. </p>"""
    record_identifier_value_as_string: NotRequired[
        "capo_sagemaker_featurestore_runtime.types.value_as_string.ValueAsString"
    ]
    """<p>The value for the <code>RecordIdentifier</code> that uniquely identifies the record, in string format. </p>"""
    event_time: NotRequired[
        "capo_sagemaker_featurestore_runtime.types.value_as_string.ValueAsString"
    ]
    """<p>Timestamp indicating when the deletion event occurred. <code>EventTime</code> can be used to query data at a certain point in time.</p>"""
    target_stores: NotRequired[
        "capo_sagemaker_featurestore_runtime.types.target_stores.TargetStores"
    ]
    """<p>A list of stores from which you're deleting the record. By default, Feature Store deletes the record from all of the stores that you're using for the <code>FeatureGroup</code>.</p>"""
    deletion_mode: NotRequired[
        "capo_sagemaker_featurestore_runtime.types.deletion_mode.DeletionMode"
    ]
    """<p>The name of the deletion mode for deleting the record. By default, the deletion mode is set to <code>SoftDelete</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteRecordRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteRecordRequest:
    out: DeleteRecordRequest = {}  # type: ignore[typeddict-item]
    if data.get("FeatureGroupName") is not None:
        out["feature_group_name"] = data["FeatureGroupName"]
    else:
        out["feature_group_name"] = ""
    if data.get("RecordIdentifierValueAsString") is not None:
        out["record_identifier_value_as_string"] = data["RecordIdentifierValueAsString"]
    if data.get("EventTime") is not None:
        out["event_time"] = data["EventTime"]
    if data.get("TargetStores") is not None:
        import capo_sagemaker_featurestore_runtime.types.target_stores

        out["target_stores"] = (
            capo_sagemaker_featurestore_runtime.types.target_stores.deserialize_json(
                data["TargetStores"]
            )
        )
    if data.get("DeletionMode") is not None:
        import capo_sagemaker_featurestore_runtime.types.deletion_mode

        out["deletion_mode"] = (
            capo_sagemaker_featurestore_runtime.types.deletion_mode.deserialize_json(
                data["DeletionMode"]
            )
        )
    return out
