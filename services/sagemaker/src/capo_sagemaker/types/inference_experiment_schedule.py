"""Generated from Smithy shape ``com.amazonaws.sagemaker#InferenceExperimentSchedule``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.timestamp


class InferenceExperimentSchedule(TypedDict, closed=True):
    start_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The timestamp at which the inference experiment started or will start.</p>"""
    end_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The timestamp at which the inference experiment ended or will end.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InferenceExperimentSchedule) -> dict:
    out: dict = {}
    if "start_time" in value:
        import capo_sagemaker.types.timestamp

        out["StartTime"] = capo_sagemaker.types.timestamp._serialize_aws_json_1_1(
            value["start_time"]
        )
    if "end_time" in value:
        import capo_sagemaker.types.timestamp

        out["EndTime"] = capo_sagemaker.types.timestamp._serialize_aws_json_1_1(
            value["end_time"]
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> InferenceExperimentSchedule:
    out: InferenceExperimentSchedule = {}  # type: ignore[typeddict-item]
    if data.get("StartTime") is not None:
        import capo_sagemaker.types.timestamp

        out["start_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["StartTime"]
        )
    if data.get("EndTime") is not None:
        import capo_sagemaker.types.timestamp

        out["end_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["EndTime"]
        )
    return out
