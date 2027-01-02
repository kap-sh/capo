"""Generated from Smithy shape ``com.amazonaws.rekognition#EyeOpen``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.boolean
    import capo_rekognition.types.percent


class EyeOpen(TypedDict, closed=True):
    value: "capo_rekognition.types.boolean.Boolean"
    """<p>Boolean value that indicates whether the eyes on the face are open.</p>"""
    confidence: NotRequired["capo_rekognition.types.percent.Percent"]
    """<p>Level of confidence in the determination.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EyeOpen:
    out: EyeOpen = {}  # type: ignore[typeddict-item]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    else:
        out["value"] = False
    if data.get("Confidence") is not None:
        out["confidence"] = float(data["Confidence"])
    return out
