"""Generated from Smithy shape ``com.amazonaws.rekognition#AudioMetadataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.audio_metadata

AudioMetadataList: TypeAlias = list[
    "capo_rekognition.types.audio_metadata.AudioMetadata"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AudioMetadataList:
    import capo_rekognition.types.audio_metadata

    out: AudioMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_rekognition.types.audio_metadata._deserialize_aws_json_1_1(item)
        )
    return out
