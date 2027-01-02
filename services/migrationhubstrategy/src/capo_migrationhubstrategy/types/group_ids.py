"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#GroupIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.group

GroupIds: TypeAlias = list["capo_migrationhubstrategy.types.group.Group"]


# --- restJson1 ser/de ---
def _serialize_json(value: GroupIds) -> list:
    import capo_migrationhubstrategy.types.group

    out: list = []
    for item in value:
        out.append(capo_migrationhubstrategy.types.group._serialize_json(item))
    return out
