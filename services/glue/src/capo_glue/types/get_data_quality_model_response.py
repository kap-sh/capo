"""Generated from Smithy shape ``com.amazonaws.glue#GetDataQualityModelResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.data_quality_model_status
    import capo_glue.types.hash_string
    import capo_glue.types.timestamp


class GetDataQualityModelResponse(TypedDict, closed=True):
    status: NotRequired[
        "capo_glue.types.data_quality_model_status.DataQualityModelStatus"
    ]
    """<p>The training status of the data quality model.</p>"""
    started_on: NotRequired["capo_glue.types.timestamp.Timestamp"]
    """<p>The timestamp when the data quality model training started.</p>"""
    completed_on: NotRequired["capo_glue.types.timestamp.Timestamp"]
    """<p>The timestamp when the data quality model training completed.</p>"""
    failure_reason: NotRequired["capo_glue.types.hash_string.HashString"]
    """<p>The training failure reason.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetDataQualityModelResponse:
    out: GetDataQualityModelResponse = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_glue.types.data_quality_model_status

        out["status"] = (
            capo_glue.types.data_quality_model_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("StartedOn") is not None:
        import capo_glue.types.timestamp

        out["started_on"] = capo_glue.types.timestamp._deserialize_aws_json_1_1(
            data["StartedOn"]
        )
    if data.get("CompletedOn") is not None:
        import capo_glue.types.timestamp

        out["completed_on"] = capo_glue.types.timestamp._deserialize_aws_json_1_1(
            data["CompletedOn"]
        )
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    return out
