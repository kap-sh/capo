"""Generated from Smithy shape ``com.amazonaws.mgn#WavesList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.wave

WavesList: TypeAlias = list["capo_mgn.types.wave.Wave"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> WavesList:
    import capo_mgn.types.wave

    out: WavesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mgn.types.wave._deserialize_json(item))
    return out


def _redact_sensitive(value: WavesList) -> list[Any]:
    import capo_mgn.types.wave

    return [capo_mgn.types.wave._redact_sensitive(item) for item in value]
