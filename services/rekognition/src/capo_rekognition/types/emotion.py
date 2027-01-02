"""Generated from Smithy shape ``com.amazonaws.rekognition#Emotion``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.emotion_name
    import capo_rekognition.types.percent


class Emotion(TypedDict, closed=True):
    type: NotRequired["capo_rekognition.types.emotion_name.EmotionName"]
    """<p>Type of emotion detected.</p>"""
    confidence: NotRequired["capo_rekognition.types.percent.Percent"]
    """<p>Level of confidence in the determination.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Emotion:
    out: Emotion = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_rekognition.types.emotion_name

        out["type"] = capo_rekognition.types.emotion_name._deserialize_aws_json_1_1(
            data["Type"]
        )
    if data.get("Confidence") is not None:
        out["confidence"] = float(data["Confidence"])
    return out
