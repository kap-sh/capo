"""Generated from Smithy shape ``com.amazonaws.rekognition#CelebrityRecognitions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.celebrity_recognition

CelebrityRecognitions: TypeAlias = list[
    "capo_rekognition.types.celebrity_recognition.CelebrityRecognition"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CelebrityRecognitions:
    import capo_rekognition.types.celebrity_recognition

    out: CelebrityRecognitions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_rekognition.types.celebrity_recognition._deserialize_aws_json_1_1(item)
        )
    return out
