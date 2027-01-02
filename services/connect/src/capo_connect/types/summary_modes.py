"""Generated from Smithy shape ``com.amazonaws.connect#SummaryModes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.summary_mode

SummaryModes: TypeAlias = list["capo_connect.types.summary_mode.SummaryMode"]


# --- restJson1 ser/de ---
def _serialize_json(value: SummaryModes) -> list:
    import capo_connect.types.summary_mode

    out: list = []
    for item in value:
        out.append(capo_connect.types.summary_mode._serialize_json(item))
    return out
