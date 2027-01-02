"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#AssociatedApplications``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.associated_application

AssociatedApplications: TypeAlias = list[
    "capo_migrationhubstrategy.types.associated_application.AssociatedApplication"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssociatedApplications:
    import capo_migrationhubstrategy.types.associated_application

    out: AssociatedApplications = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_migrationhubstrategy.types.associated_application._deserialize_json(
                item
            )
        )
    return out
