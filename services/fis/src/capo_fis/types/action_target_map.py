"""Generated from Smithy shape ``com.amazonaws.fis#ActionTargetMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fis.types.action_target
    import capo_fis.types.action_target_name

ActionTargetMap: TypeAlias = dict[
    "capo_fis.types.action_target_name.ActionTargetName",
    "capo_fis.types.action_target.ActionTarget",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ActionTargetMap:
    out: ActionTargetMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_fis.types.action_target

        out[key] = capo_fis.types.action_target._deserialize_json(value)
    return out
