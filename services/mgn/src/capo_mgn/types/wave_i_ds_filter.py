"""Generated from Smithy shape ``com.amazonaws.mgn#WaveIDsFilter``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.wave_id

WaveIDsFilter: TypeAlias = list["capo_mgn.types.wave_id.WaveID"]


# --- restJson1 ser/de ---
def _serialize_json(value: WaveIDsFilter) -> list:
    return list(value)
