"""Generated from Smithy shape ``com.amazonaws.controltower#EnablementStatuses``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_controltower.types.enablement_status

EnablementStatuses: TypeAlias = list[
    "capo_controltower.types.enablement_status.EnablementStatus"
]


# --- restJson1 ser/de ---
def _serialize_json(value: EnablementStatuses) -> list:
    import capo_controltower.types.enablement_status

    out: list = []
    for item in value:
        out.append(capo_controltower.types.enablement_status._serialize_json(item))
    return out
