"""Generated from Smithy shape ``com.amazonaws.sagemakerfeaturestoreruntime#BatchGetRecordResultDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker_featurestore_runtime.types.expires_at
    import capo_sagemaker_featurestore_runtime.types.record
    import capo_sagemaker_featurestore_runtime.types.value_as_string


class BatchGetRecordResultDetail(TypedDict, closed=True):
    feature_group_name: NotRequired[
        "capo_sagemaker_featurestore_runtime.types.value_as_string.ValueAsString"
    ]
    """<p>The <code>FeatureGroupName</code> containing Records you retrieved in a batch.</p>"""
    record_identifier_value_as_string: NotRequired[
        "capo_sagemaker_featurestore_runtime.types.value_as_string.ValueAsString"
    ]
    """<p>The value of the record identifier in string format.</p>"""
    record: NotRequired["capo_sagemaker_featurestore_runtime.types.record.Record"]
    """<p>The <code>Record</code> retrieved.</p>"""
    expires_at: NotRequired[
        "capo_sagemaker_featurestore_runtime.types.expires_at.ExpiresAt"
    ]
    """<p>The <code>ExpiresAt</code> ISO string of the requested record.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchGetRecordResultDetail:
    out: BatchGetRecordResultDetail = {}  # type: ignore[typeddict-item]
    if data.get("FeatureGroupName") is not None:
        out["feature_group_name"] = data["FeatureGroupName"]
    if data.get("RecordIdentifierValueAsString") is not None:
        out["record_identifier_value_as_string"] = data["RecordIdentifierValueAsString"]
    if data.get("Record") is not None:
        import capo_sagemaker_featurestore_runtime.types.record

        out["record"] = (
            capo_sagemaker_featurestore_runtime.types.record._deserialize_json(
                data["Record"]
            )
        )
    if data.get("ExpiresAt") is not None:
        out["expires_at"] = data["ExpiresAt"]
    return out
