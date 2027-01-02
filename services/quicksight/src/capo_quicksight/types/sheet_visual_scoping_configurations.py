"""Generated from Smithy shape ``com.amazonaws.quicksight#SheetVisualScopingConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.sheet_visual_scoping_configuration

SheetVisualScopingConfigurations: TypeAlias = list[
    "capo_quicksight.types.sheet_visual_scoping_configuration.SheetVisualScopingConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SheetVisualScopingConfigurations) -> list:
    import capo_quicksight.types.sheet_visual_scoping_configuration

    out: list = []
    for item in value:
        out.append(
            capo_quicksight.types.sheet_visual_scoping_configuration._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> SheetVisualScopingConfigurations:
    import capo_quicksight.types.sheet_visual_scoping_configuration

    out: SheetVisualScopingConfigurations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.sheet_visual_scoping_configuration._deserialize_json(
                item
            )
        )
    return out
