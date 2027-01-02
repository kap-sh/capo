"""Generated from Smithy shape ``com.amazonaws.fis#ResolvedTargetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fis.types.resolved_target

ResolvedTargetList: TypeAlias = list["capo_fis.types.resolved_target.ResolvedTarget"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ResolvedTargetList:
    import capo_fis.types.resolved_target

    out: ResolvedTargetList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fis.types.resolved_target._deserialize_json(item))
    return out
