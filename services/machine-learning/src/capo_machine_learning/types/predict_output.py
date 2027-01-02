"""Generated from Smithy shape ``com.amazonaws.machinelearning#PredictOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_machine_learning.types.prediction


class PredictOutput(TypedDict, closed=True):
    prediction: NotRequired["capo_machine_learning.types.prediction.Prediction"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PredictOutput:
    out: PredictOutput = {}  # type: ignore[typeddict-item]
    if data.get("Prediction") is not None:
        import capo_machine_learning.types.prediction

        out["prediction"] = (
            capo_machine_learning.types.prediction._deserialize_aws_json_1_1(
                data["Prediction"]
            )
        )
    return out
