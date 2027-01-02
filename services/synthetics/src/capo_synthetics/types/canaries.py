"""Generated from Smithy shape ``com.amazonaws.synthetics#Canaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_synthetics.types.canary

Canaries: TypeAlias = list["capo_synthetics.types.canary.Canary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Canaries:
    import capo_synthetics.types.canary

    out: Canaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_synthetics.types.canary._deserialize_json(item))
    return out
