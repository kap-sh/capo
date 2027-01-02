"""Generated from Smithy shape ``com.amazonaws.rolesanywhere#TrustAnchorDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rolesanywhere.types.trust_anchor_detail

TrustAnchorDetails: TypeAlias = list[
    "capo_rolesanywhere.types.trust_anchor_detail.TrustAnchorDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TrustAnchorDetails:
    import capo_rolesanywhere.types.trust_anchor_detail

    out: TrustAnchorDetails = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rolesanywhere.types.trust_anchor_detail._deserialize_json(item))
    return out
