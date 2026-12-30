"""Generated from Smithy shape ``com.amazonaws.backup#FrameworkList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup.types.framework

FrameworkList: TypeAlias = list["capo_backup.types.framework.Framework"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> FrameworkList:
    import capo_backup.types.framework

    out: FrameworkList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_backup.types.framework.deserialize_json(item))
    return out
