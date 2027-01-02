"""Generated from Smithy shape ``com.amazonaws.rekognition#ImageQuality``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.float


class ImageQuality(TypedDict, closed=True):
    brightness: NotRequired["capo_rekognition.types.float.Float"]
    """<p>Value representing brightness of the face. The service returns a value between 0 and 100 (inclusive). A higher value indicates a brighter face image.</p>"""
    sharpness: NotRequired["capo_rekognition.types.float.Float"]
    """<p>Value representing sharpness of the face. The service returns a value between 0 and 100 (inclusive). A higher value indicates a sharper face image.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ImageQuality:
    out: ImageQuality = {}  # type: ignore[typeddict-item]
    if data.get("Brightness") is not None:
        out["brightness"] = float(data["Brightness"])
    if data.get("Sharpness") is not None:
        out["sharpness"] = float(data["Sharpness"])
    return out
