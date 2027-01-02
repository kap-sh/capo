"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelLifeCycle``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.entity_name
    import capo_sagemaker.types.stage_description


class ModelLifeCycle(TypedDict, closed=True):
    stage: NotRequired["capo_sagemaker.types.entity_name.EntityName"]
    """<p> The current stage in the model life cycle. </p>"""
    stage_status: NotRequired["capo_sagemaker.types.entity_name.EntityName"]
    """<p> The current status of a stage in model life cycle. </p>"""
    stage_description: NotRequired[
        "capo_sagemaker.types.stage_description.StageDescription"
    ]
    """<p> Describes the stage related details. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ModelLifeCycle) -> dict:
    out: dict = {}
    if "stage" in value:
        out["Stage"] = value["stage"]
    if "stage_status" in value:
        out["StageStatus"] = value["stage_status"]
    if "stage_description" in value:
        out["StageDescription"] = value["stage_description"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> ModelLifeCycle:
    out: ModelLifeCycle = {}  # type: ignore[typeddict-item]
    if data.get("Stage") is not None:
        out["stage"] = data["Stage"]
    if data.get("StageStatus") is not None:
        out["stage_status"] = data["StageStatus"]
    if data.get("StageDescription") is not None:
        out["stage_description"] = data["StageDescription"]
    return out
