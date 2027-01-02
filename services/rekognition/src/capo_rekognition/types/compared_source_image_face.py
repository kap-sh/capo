"""Generated from Smithy shape ``com.amazonaws.rekognition#ComparedSourceImageFace``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.bounding_box
    import capo_rekognition.types.percent


class ComparedSourceImageFace(TypedDict, closed=True):
    bounding_box: NotRequired["capo_rekognition.types.bounding_box.BoundingBox"]
    """<p>Bounding box of the face.</p>"""
    confidence: NotRequired["capo_rekognition.types.percent.Percent"]
    """<p>Confidence level that the selected bounding box contains a face.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ComparedSourceImageFace:
    out: ComparedSourceImageFace = {}  # type: ignore[typeddict-item]
    if data.get("BoundingBox") is not None:
        import capo_rekognition.types.bounding_box

        out["bounding_box"] = (
            capo_rekognition.types.bounding_box._deserialize_aws_json_1_1(
                data["BoundingBox"]
            )
        )
    if data.get("Confidence") is not None:
        out["confidence"] = float(data["Confidence"])
    return out
