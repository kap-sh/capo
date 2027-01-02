"""Generated from Smithy shape ``com.amazonaws.rekognition#DetectLabelsImageQuality``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.float


class DetectLabelsImageQuality(TypedDict, closed=True):
    brightness: NotRequired["capo_rekognition.types.float.Float"]
    """<p>The brightness of an image provided for label detection.</p>"""
    sharpness: NotRequired["capo_rekognition.types.float.Float"]
    """<p>The sharpness of an image provided for label detection.</p>"""
    contrast: NotRequired["capo_rekognition.types.float.Float"]
    """<p>The contrast of an image provided for label detection.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DetectLabelsImageQuality:
    out: DetectLabelsImageQuality = {}  # type: ignore[typeddict-item]
    if data.get("Brightness") is not None:
        out["brightness"] = float(data["Brightness"])
    if data.get("Sharpness") is not None:
        out["sharpness"] = float(data["Sharpness"])
    if data.get("Contrast") is not None:
        out["contrast"] = float(data["Contrast"])
    return out
