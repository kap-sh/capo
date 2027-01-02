"""Generated from Smithy shape ``com.amazonaws.rekognition#SegmentTypeInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.segment_type
    import capo_rekognition.types.string


class SegmentTypeInfo(TypedDict, closed=True):
    type: NotRequired["capo_rekognition.types.segment_type.SegmentType"]
    """<p>The type of a segment (technical cue or shot detection).</p>"""
    model_version: NotRequired["capo_rekognition.types.string.String"]
    """<p>The version of the model used to detect segments.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SegmentTypeInfo:
    out: SegmentTypeInfo = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_rekognition.types.segment_type

        out["type"] = capo_rekognition.types.segment_type._deserialize_aws_json_1_1(
            data["Type"]
        )
    if data.get("ModelVersion") is not None:
        out["model_version"] = data["ModelVersion"]
    return out
