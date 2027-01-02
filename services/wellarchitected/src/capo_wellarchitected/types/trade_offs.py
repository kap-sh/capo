"""Generated from Smithy shape ``com.amazonaws.wellarchitected#TradeOffs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.trade_off

TradeOffs: TypeAlias = list["capo_wellarchitected.types.trade_off.TradeOff"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TradeOffs:
    import capo_wellarchitected.types.trade_off

    out: TradeOffs = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wellarchitected.types.trade_off._deserialize_json(item))
    return out
