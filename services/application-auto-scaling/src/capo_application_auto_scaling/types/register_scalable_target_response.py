"""Generated from Smithy shape ``com.amazonaws.applicationautoscaling#RegisterScalableTargetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_auto_scaling.types.xml_string


class RegisterScalableTargetResponse(TypedDict, closed=True):
    scalable_target_arn: NotRequired[
        "capo_application_auto_scaling.types.xml_string.XmlString"
    ]
    """<p>The ARN of the scalable target.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RegisterScalableTargetResponse:
    out: RegisterScalableTargetResponse = {}  # type: ignore[typeddict-item]
    if data.get("ScalableTargetARN") is not None:
        out["scalable_target_arn"] = data["ScalableTargetARN"]
    return out
