"""Generated from Smithy shape ``com.amazonaws.cloudcontrol#Operations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudcontrol.types.operation

Operations: TypeAlias = list["capo_cloudcontrol.types.operation.Operation"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Operations) -> list:
    return list(value)
