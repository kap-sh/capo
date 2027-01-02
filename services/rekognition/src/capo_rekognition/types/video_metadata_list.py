"""Generated from Smithy shape ``com.amazonaws.rekognition#VideoMetadataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.video_metadata

VideoMetadataList: TypeAlias = list[
    "capo_rekognition.types.video_metadata.VideoMetadata"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> VideoMetadataList:
    import capo_rekognition.types.video_metadata

    out: VideoMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_rekognition.types.video_metadata._deserialize_aws_json_1_1(item)
        )
    return out
