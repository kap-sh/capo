"""Generated from Smithy shape ``com.amazonaws.controlcatalog#ControlArnFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_controlcatalog.types.control_arn

ControlArnFilterList: TypeAlias = list[
    "capo_controlcatalog.types.control_arn.ControlArn"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ControlArnFilterList) -> list:
    return list(value)
