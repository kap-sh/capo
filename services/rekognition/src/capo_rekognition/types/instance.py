"""Generated from Smithy shape ``com.amazonaws.rekognition#Instance``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.bounding_box
    import capo_rekognition.types.dominant_colors
    import capo_rekognition.types.percent


class Instance(TypedDict, closed=True):
    bounding_box: NotRequired["capo_rekognition.types.bounding_box.BoundingBox"]
    """<p>The position of the label instance on the image.</p>"""
    confidence: NotRequired["capo_rekognition.types.percent.Percent"]
    """<p>The confidence that Amazon Rekognition has in the accuracy of the bounding box.</p>"""
    dominant_colors: NotRequired[
        "capo_rekognition.types.dominant_colors.DominantColors"
    ]
    """<p>The dominant colors found in an individual instance of a label.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Instance:
    out: Instance = {}  # type: ignore[typeddict-item]
    if data.get("BoundingBox") is not None:
        import capo_rekognition.types.bounding_box

        out["bounding_box"] = (
            capo_rekognition.types.bounding_box._deserialize_aws_json_1_1(
                data["BoundingBox"]
            )
        )
    if data.get("Confidence") is not None:
        out["confidence"] = float(data["Confidence"])
    if data.get("DominantColors") is not None:
        import capo_rekognition.types.dominant_colors

        out["dominant_colors"] = (
            capo_rekognition.types.dominant_colors._deserialize_aws_json_1_1(
                data["DominantColors"]
            )
        )
    return out
