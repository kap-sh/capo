"""Generated from Smithy shape ``com.amazonaws.outposts#StatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_outposts.types.asset_state

StatusList: TypeAlias = list["capo_outposts.types.asset_state.AssetState"]


# --- restJson1 ser/de ---
def _serialize_json(value: StatusList) -> list:
    import capo_outposts.types.asset_state

    out: list = []
    for item in value:
        out.append(capo_outposts.types.asset_state._serialize_json(item))
    return out
