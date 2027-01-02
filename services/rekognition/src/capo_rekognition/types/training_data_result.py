"""Generated from Smithy shape ``com.amazonaws.rekognition#TrainingDataResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.training_data
    import capo_rekognition.types.validation_data


class TrainingDataResult(TypedDict, closed=True):
    input: NotRequired["capo_rekognition.types.training_data.TrainingData"]
    """<p>The training data that you supplied.</p>"""
    output: NotRequired["capo_rekognition.types.training_data.TrainingData"]
    """<p>Reference to images (assets) that were actually used during training with trained model predictions.</p>"""
    validation: NotRequired["capo_rekognition.types.validation_data.ValidationData"]
    """<p>A manifest that you supplied for training, with validation results for each line.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TrainingDataResult:
    out: TrainingDataResult = {}  # type: ignore[typeddict-item]
    if data.get("Input") is not None:
        import capo_rekognition.types.training_data

        out["input"] = capo_rekognition.types.training_data._deserialize_aws_json_1_1(
            data["Input"]
        )
    if data.get("Output") is not None:
        import capo_rekognition.types.training_data

        out["output"] = capo_rekognition.types.training_data._deserialize_aws_json_1_1(
            data["Output"]
        )
    if data.get("Validation") is not None:
        import capo_rekognition.types.validation_data

        out["validation"] = (
            capo_rekognition.types.validation_data._deserialize_aws_json_1_1(
                data["Validation"]
            )
        )
    return out
