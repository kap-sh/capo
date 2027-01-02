"""Generated from Smithy shape ``com.amazonaws.drs#LaunchActions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_drs.types.launch_action

LaunchActions: TypeAlias = list["capo_drs.types.launch_action.LaunchAction"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LaunchActions:
    import capo_drs.types.launch_action

    out: LaunchActions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_drs.types.launch_action._deserialize_json(item))
    return out
