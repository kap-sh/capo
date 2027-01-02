"""Generated from Smithy shape ``com.amazonaws.controltower#DriftStatuses``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_controltower.types.drift_status

DriftStatuses: TypeAlias = list["capo_controltower.types.drift_status.DriftStatus"]


# --- restJson1 ser/de ---
def _serialize_json(value: DriftStatuses) -> list:
    import capo_controltower.types.drift_status

    out: list = []
    for item in value:
        out.append(capo_controltower.types.drift_status._serialize_json(item))
    return out
