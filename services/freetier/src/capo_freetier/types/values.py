"""Generated from Smithy shape ``com.amazonaws.freetier#Values``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_freetier.types.value

Values: TypeAlias = list["capo_freetier.types.value.Value"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Values) -> list:
    return list(value)
