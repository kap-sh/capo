"""Generated from Smithy shape ``com.amazonaws.rolesanywhere#CrlDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rolesanywhere.types.crl_detail

CrlDetails: TypeAlias = list["capo_rolesanywhere.types.crl_detail.CrlDetail"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CrlDetails:
    import capo_rolesanywhere.types.crl_detail

    out: CrlDetails = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rolesanywhere.types.crl_detail._deserialize_json(item))
    return out
