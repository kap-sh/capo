"""Generated from Smithy shape ``com.amazonaws.rekognition#TechnicalCueSegment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.segment_confidence
    import capo_rekognition.types.technical_cue_type


class TechnicalCueSegment(TypedDict, closed=True):
    type: NotRequired["capo_rekognition.types.technical_cue_type.TechnicalCueType"]
    """<p>The type of the technical cue.</p>"""
    confidence: NotRequired[
        "capo_rekognition.types.segment_confidence.SegmentConfidence"
    ]
    """<p>The confidence that Amazon Rekognition Video has in the accuracy of the detected segment.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TechnicalCueSegment:
    out: TechnicalCueSegment = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_rekognition.types.technical_cue_type

        out["type"] = (
            capo_rekognition.types.technical_cue_type._deserialize_aws_json_1_1(
                data["Type"]
            )
        )
    if data.get("Confidence") is not None:
        out["confidence"] = float(data["Confidence"])
    return out
