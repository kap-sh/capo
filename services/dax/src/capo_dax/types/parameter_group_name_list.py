"""Generated from Smithy shape ``com.amazonaws.dax#ParameterGroupNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dax.types.string

ParameterGroupNameList: TypeAlias = list["capo_dax.types.string.String"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ParameterGroupNameList) -> list:
    return list(value)
