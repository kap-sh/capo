"""Generated from Smithy shape ``com.amazonaws.eks#ClientStats``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_eks.types.client_stat

ClientStats: TypeAlias = list["capo_eks.types.client_stat.ClientStat"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ClientStats:
    import capo_eks.types.client_stat

    out: ClientStats = []
    for item in data:
        if item is None:
            continue
        out.append(capo_eks.types.client_stat._deserialize_json(item))
    return out
