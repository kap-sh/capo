"""Generated from Smithy shape ``com.amazonaws.controlcatalog#Controls``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_controlcatalog.types.control_summary

Controls: TypeAlias = list["capo_controlcatalog.types.control_summary.ControlSummary"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> Controls:
    import capo_controlcatalog.types.control_summary

    out: Controls = []
    for item in data:
        if item is None:
            continue
        out.append(capo_controlcatalog.types.control_summary.deserialize_json(item))
    return out
