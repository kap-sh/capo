"""Generated from Smithy shape ``com.amazonaws.glue#BatchDeleteTableNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.name_string

BatchDeleteTableNameList: TypeAlias = list["capo_glue.types.name_string.NameString"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BatchDeleteTableNameList) -> list:
    return list(value)
