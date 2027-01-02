"""Generated from Smithy shape ``com.amazonaws.groundstation#CapabilityArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_groundstation.types.capability_arn

CapabilityArnList: TypeAlias = list[
    "capo_groundstation.types.capability_arn.CapabilityArn"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CapabilityArnList) -> list:
    return list(value)
