"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#AssociatedServerIDs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.string

AssociatedServerIDs: TypeAlias = list["capo_migrationhubstrategy.types.string.String"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssociatedServerIDs:
    return [item for item in data if item is not None]
