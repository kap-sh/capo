"""Generated from Smithy shape ``com.amazonaws.rekognition#StreamProcessorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.stream_processor

StreamProcessorList: TypeAlias = list[
    "capo_rekognition.types.stream_processor.StreamProcessor"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> StreamProcessorList:
    import capo_rekognition.types.stream_processor

    out: StreamProcessorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_rekognition.types.stream_processor._deserialize_aws_json_1_1(item)
        )
    return out
