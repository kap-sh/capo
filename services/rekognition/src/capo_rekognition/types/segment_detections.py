"""Generated from Smithy shape ``com.amazonaws.rekognition#SegmentDetections``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.segment_detection

SegmentDetections: TypeAlias = list[
    "capo_rekognition.types.segment_detection.SegmentDetection"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SegmentDetections:
    import capo_rekognition.types.segment_detection

    out: SegmentDetections = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_rekognition.types.segment_detection._deserialize_aws_json_1_1(item)
        )
    return out
