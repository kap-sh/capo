"""Generated from Smithy shape ``com.amazonaws.rekognition#ContentType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.percent
    import capo_rekognition.types.string


class ContentType(TypedDict, closed=True):
    confidence: NotRequired["capo_rekognition.types.percent.Percent"]
    """<p>The confidence level of the label given</p>"""
    name: NotRequired["capo_rekognition.types.string.String"]
    """<p>The name of the label</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ContentType:
    out: ContentType = {}  # type: ignore[typeddict-item]
    if data.get("Confidence") is not None:
        out["confidence"] = float(data["Confidence"])
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    return out
