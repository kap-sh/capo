"""Generated from Smithy shape ``com.amazonaws.iot#MissingContextValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.missing_context_value

MissingContextValues: TypeAlias = list[
    "capo_iot.types.missing_context_value.MissingContextValue"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MissingContextValues:
    return [item for item in data if item is not None]
