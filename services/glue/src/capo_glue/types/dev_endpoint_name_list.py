"""Generated from Smithy shape ``com.amazonaws.glue#DevEndpointNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.name_string

DevEndpointNameList: TypeAlias = list["capo_glue.types.name_string.NameString"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DevEndpointNameList:
    return [item for item in data if item is not None]
