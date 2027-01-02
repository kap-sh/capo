"""Generated from Smithy shape ``com.amazonaws.rekognition#CollectionIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.collection_id

CollectionIdList: TypeAlias = list["capo_rekognition.types.collection_id.CollectionId"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CollectionIdList:
    return [item for item in data if item is not None]
