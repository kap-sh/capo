"""Generated from Smithy shape ``com.amazonaws.glue#KeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.name_string

KeyList: TypeAlias = list["capo_glue.types.name_string.NameString"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: KeyList) -> list:
    return list(value)
