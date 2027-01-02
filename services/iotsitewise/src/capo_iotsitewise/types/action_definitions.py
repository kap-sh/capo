"""Generated from Smithy shape ``com.amazonaws.iotsitewise#ActionDefinitions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.action_definition

ActionDefinitions: TypeAlias = list[
    "capo_iotsitewise.types.action_definition.ActionDefinition"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ActionDefinitions:
    import capo_iotsitewise.types.action_definition

    out: ActionDefinitions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iotsitewise.types.action_definition._deserialize_json(item))
    return out
