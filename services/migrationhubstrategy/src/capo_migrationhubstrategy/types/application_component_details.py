"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#ApplicationComponentDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.application_component_detail

ApplicationComponentDetails: TypeAlias = list[
    "capo_migrationhubstrategy.types.application_component_detail.ApplicationComponentDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ApplicationComponentDetails:
    import capo_migrationhubstrategy.types.application_component_detail

    out: ApplicationComponentDetails = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_migrationhubstrategy.types.application_component_detail._deserialize_json(
                item
            )
        )
    return out
