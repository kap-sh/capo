"""Generated from Smithy shape ``com.amazonaws.iotthingsgraph#StringList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotthingsgraph.types.string

StringList: TypeAlias = list["capo_iotthingsgraph.types.string.String"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> StringList:
    return [item for item in data if item is not None]
