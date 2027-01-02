"""Generated from Smithy shape ``com.amazonaws.wellarchitected#CheckDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.check_detail

CheckDetails: TypeAlias = list["capo_wellarchitected.types.check_detail.CheckDetail"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CheckDetails:
    import capo_wellarchitected.types.check_detail

    out: CheckDetails = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wellarchitected.types.check_detail._deserialize_json(item))
    return out
