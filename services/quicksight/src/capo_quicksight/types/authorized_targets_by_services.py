"""Generated from Smithy shape ``com.amazonaws.quicksight#AuthorizedTargetsByServices``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.authorized_targets_by_service

AuthorizedTargetsByServices: TypeAlias = list[
    "capo_quicksight.types.authorized_targets_by_service.AuthorizedTargetsByService"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AuthorizedTargetsByServices:
    import capo_quicksight.types.authorized_targets_by_service

    out: AuthorizedTargetsByServices = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.authorized_targets_by_service._deserialize_json(item)
        )
    return out
