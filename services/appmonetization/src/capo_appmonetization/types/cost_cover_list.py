"""Generated from Smithy shape ``com.amazonaws.appmonetization#CostCoverList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.cost_cover

CostCoverList: TypeAlias = list["capo_appmonetization.types.cost_cover.CostCover"]


# --- restJson1 ser/de ---
def serialize_json(value: CostCoverList) -> list:
    import capo_appmonetization.types.cost_cover

    out: list = []
    for item in value:
        out.append(capo_appmonetization.types.cost_cover.serialize_json(item))
    return out


def deserialize_json(data: list) -> CostCoverList:
    import capo_appmonetization.types.cost_cover

    out: CostCoverList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appmonetization.types.cost_cover.deserialize_json(item))
    return out
