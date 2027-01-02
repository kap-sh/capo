"""Generated from Smithy shape ``com.amazonaws.ssm#StringList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.string

StringList: TypeAlias = list["capo_ssm.types.string.String"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StringList) -> list:
    return list(value)
