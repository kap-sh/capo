"""Generated from Smithy shape ``com.amazonaws.lookoutequipment#UpdateActiveModelVersionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lookoutequipment.types.model_arn
    import capo_lookoutequipment.types.model_name
    import capo_lookoutequipment.types.model_version
    import capo_lookoutequipment.types.model_version_arn


class UpdateActiveModelVersionResponse(TypedDict, closed=True):
    model_name: NotRequired["capo_lookoutequipment.types.model_name.ModelName"]
    """<p>The name of the machine learning model for which the active model version was set.</p>"""
    model_arn: NotRequired["capo_lookoutequipment.types.model_arn.ModelArn"]
    """<p>The Amazon Resource Name (ARN) of the machine learning model for which the active model version was set.</p>"""
    current_active_version: NotRequired[
        "capo_lookoutequipment.types.model_version.ModelVersion"
    ]
    """<p>The version that is currently active of the machine learning model for which the active model version was set.</p>"""
    previous_active_version: NotRequired[
        "capo_lookoutequipment.types.model_version.ModelVersion"
    ]
    """<p>The previous version that was active of the machine learning model for which the active model version was set.</p>"""
    current_active_version_arn: NotRequired[
        "capo_lookoutequipment.types.model_version_arn.ModelVersionArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the machine learning model version that is the current active model version.</p>"""
    previous_active_version_arn: NotRequired[
        "capo_lookoutequipment.types.model_version_arn.ModelVersionArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the machine learning model version that was the previous active model version.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> UpdateActiveModelVersionResponse:
    out: UpdateActiveModelVersionResponse = {}  # type: ignore[typeddict-item]
    if data.get("ModelName") is not None:
        out["model_name"] = data["ModelName"]
    if data.get("ModelArn") is not None:
        out["model_arn"] = data["ModelArn"]
    if data.get("CurrentActiveVersion") is not None:
        out["current_active_version"] = data["CurrentActiveVersion"]
    if data.get("PreviousActiveVersion") is not None:
        out["previous_active_version"] = data["PreviousActiveVersion"]
    if data.get("CurrentActiveVersionArn") is not None:
        out["current_active_version_arn"] = data["CurrentActiveVersionArn"]
    if data.get("PreviousActiveVersionArn") is not None:
        out["previous_active_version_arn"] = data["PreviousActiveVersionArn"]
    return out
