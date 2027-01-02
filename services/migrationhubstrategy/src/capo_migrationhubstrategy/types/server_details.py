"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#ServerDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.server_detail

ServerDetails: TypeAlias = list[
    "capo_migrationhubstrategy.types.server_detail.ServerDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ServerDetails:
    import capo_migrationhubstrategy.types.server_detail

    out: ServerDetails = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_migrationhubstrategy.types.server_detail._deserialize_json(item)
        )
    return out
