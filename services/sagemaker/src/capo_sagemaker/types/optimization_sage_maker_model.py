"""Generated from Smithy shape ``com.amazonaws.sagemaker#OptimizationSageMakerModel``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.model_name


class OptimizationSageMakerModel(TypedDict, closed=True):
    model_name: NotRequired["capo_sagemaker.types.model_name.ModelName"]
    """<p>The name of a SageMaker model.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OptimizationSageMakerModel) -> dict:
    out: dict = {}
    if "model_name" in value:
        out["ModelName"] = value["model_name"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> OptimizationSageMakerModel:
    out: OptimizationSageMakerModel = {}  # type: ignore[typeddict-item]
    if data.get("ModelName") is not None:
        out["model_name"] = data["ModelName"]
    return out
