"""Generated from Smithy shape ``com.amazonaws.guardduty#SignalGroups``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.signal_group

SignalGroups: TypeAlias = list["capo_guardduty.types.signal_group.SignalGroup"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SignalGroups:
    import capo_guardduty.types.signal_group

    out: SignalGroups = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.signal_group._deserialize_json(item))
    return out
