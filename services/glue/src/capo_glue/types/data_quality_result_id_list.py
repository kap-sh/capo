"""Generated from Smithy shape ``com.amazonaws.glue#DataQualityResultIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.hash_string

DataQualityResultIdList: TypeAlias = list["capo_glue.types.hash_string.HashString"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DataQualityResultIdList:
    return [item for item in data if item is not None]
