"""Generated from Smithy shape ``com.amazonaws.frauddetector#NameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_frauddetector.types.string

NameList: TypeAlias = list["capo_frauddetector.types.string.string"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: NameList) -> list:
    return list(value)
