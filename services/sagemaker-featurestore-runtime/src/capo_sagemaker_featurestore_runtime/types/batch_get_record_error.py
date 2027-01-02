"""Generated from Smithy shape ``com.amazonaws.sagemakerfeaturestoreruntime#BatchGetRecordError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker_featurestore_runtime.types.message
    import capo_sagemaker_featurestore_runtime.types.value_as_string


class BatchGetRecordError(TypedDict, closed=True):
    feature_group_name: NotRequired[
        "capo_sagemaker_featurestore_runtime.types.value_as_string.ValueAsString"
    ]
    """<p>The name of the feature group that the record belongs to.</p>"""
    record_identifier_value_as_string: NotRequired[
        "capo_sagemaker_featurestore_runtime.types.value_as_string.ValueAsString"
    ]
    """<p>The value for the <code>RecordIdentifier</code> in string format of a Record from a <code>FeatureGroup</code> that is causing an error when attempting to be retrieved.</p>"""
    error_code: NotRequired[
        "capo_sagemaker_featurestore_runtime.types.value_as_string.ValueAsString"
    ]
    """<p>The error code of an error that has occurred when attempting to retrieve a batch of Records. For more information on errors, see <a href="https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_feature_store_GetRecord.html#API_feature_store_GetRecord_Errors">Errors</a>.</p>"""
    error_message: NotRequired[
        "capo_sagemaker_featurestore_runtime.types.message.Message"
    ]
    """<p>The error message of an error that has occurred when attempting to retrieve a record in the batch.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchGetRecordError:
    out: BatchGetRecordError = {}  # type: ignore[typeddict-item]
    if data.get("FeatureGroupName") is not None:
        out["feature_group_name"] = data["FeatureGroupName"]
    if data.get("RecordIdentifierValueAsString") is not None:
        out["record_identifier_value_as_string"] = data["RecordIdentifierValueAsString"]
    if data.get("ErrorCode") is not None:
        out["error_code"] = data["ErrorCode"]
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    return out
