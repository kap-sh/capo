"""Generated from Smithy shape ``com.amazonaws.rekognition#MouthOpen``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.boolean
    import capo_rekognition.types.percent


class MouthOpen(TypedDict, closed=True):
    value: "capo_rekognition.types.boolean.Boolean"
    """<p>Boolean value that indicates whether the mouth on the face is open or not.</p>"""
    confidence: NotRequired["capo_rekognition.types.percent.Percent"]
    """<p>Level of confidence in the determination.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MouthOpen:
    out: MouthOpen = {}  # type: ignore[typeddict-item]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    else:
        out["value"] = False
    if data.get("Confidence") is not None:
        out["confidence"] = float(data["Confidence"])
    return out
