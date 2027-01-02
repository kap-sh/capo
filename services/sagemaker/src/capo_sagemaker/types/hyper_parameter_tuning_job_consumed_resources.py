"""Generated from Smithy shape ``com.amazonaws.sagemaker#HyperParameterTuningJobConsumedResources``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.integer


class HyperParameterTuningJobConsumedResources(TypedDict, closed=True):
    runtime_in_seconds: NotRequired["capo_sagemaker.types.integer.Integer"]
    """<p>The wall clock runtime in seconds used by your hyperparameter tuning job.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> HyperParameterTuningJobConsumedResources:
    out: HyperParameterTuningJobConsumedResources = {}  # type: ignore[typeddict-item]
    if data.get("RuntimeInSeconds") is not None:
        out["runtime_in_seconds"] = data["RuntimeInSeconds"]
    return out
