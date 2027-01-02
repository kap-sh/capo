"""Generated from Smithy shape ``com.amazonaws.guardduty#Signals``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.signal

Signals: TypeAlias = list["capo_guardduty.types.signal.Signal"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Signals:
    import capo_guardduty.types.signal

    out: Signals = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.signal._deserialize_json(item))
    return out
