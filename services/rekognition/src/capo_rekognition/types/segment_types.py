"""Generated from Smithy shape ``com.amazonaws.rekognition#SegmentTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.segment_type

SegmentTypes: TypeAlias = list["capo_rekognition.types.segment_type.SegmentType"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SegmentTypes) -> list:
    import capo_rekognition.types.segment_type

    out: list = []
    for item in value:
        out.append(capo_rekognition.types.segment_type._serialize_aws_json_1_1(item))
    return out
