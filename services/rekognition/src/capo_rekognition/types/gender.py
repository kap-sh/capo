"""Generated from Smithy shape ``com.amazonaws.rekognition#Gender``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.gender_type
    import capo_rekognition.types.percent


class Gender(TypedDict, closed=True):
    value: NotRequired["capo_rekognition.types.gender_type.GenderType"]
    """<p>The predicted gender of the face.</p>"""
    confidence: NotRequired["capo_rekognition.types.percent.Percent"]
    """<p>Level of confidence in the prediction.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Gender:
    out: Gender = {}  # type: ignore[typeddict-item]
    if data.get("Value") is not None:
        import capo_rekognition.types.gender_type

        out["value"] = capo_rekognition.types.gender_type._deserialize_aws_json_1_1(
            data["Value"]
        )
    if data.get("Confidence") is not None:
        out["confidence"] = float(data["Confidence"])
    return out
