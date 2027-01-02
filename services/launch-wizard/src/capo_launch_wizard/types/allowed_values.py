"""Generated from Smithy shape ``com.amazonaws.launchwizard#AllowedValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_launch_wizard.types.value_string

AllowedValues: TypeAlias = list["capo_launch_wizard.types.value_string.ValueString"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AllowedValues:
    return [item for item in data if item is not None]
