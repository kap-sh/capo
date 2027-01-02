"""Generated from Smithy shape ``com.amazonaws.rekognition#FaceModelVersionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.string

FaceModelVersionList: TypeAlias = list["capo_rekognition.types.string.String"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FaceModelVersionList:
    return [item for item in data if item is not None]
