"""Generated from Smithy shape ``com.amazonaws.glue#SessionIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.name_string

SessionIdList: TypeAlias = list["capo_glue.types.name_string.NameString"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SessionIdList:
    return [item for item in data if item is not None]
