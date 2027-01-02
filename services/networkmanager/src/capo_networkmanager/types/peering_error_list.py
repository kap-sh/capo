"""Generated from Smithy shape ``com.amazonaws.networkmanager#PeeringErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.peering_error

PeeringErrorList: TypeAlias = list[
    "capo_networkmanager.types.peering_error.PeeringError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PeeringErrorList:
    import capo_networkmanager.types.peering_error

    out: PeeringErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_networkmanager.types.peering_error._deserialize_json(item))
    return out
