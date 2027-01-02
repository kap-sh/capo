"""Generated from Smithy shape ``com.amazonaws.controltower#EnabledControls``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_controltower.types.enabled_control_summary

EnabledControls: TypeAlias = list[
    "capo_controltower.types.enabled_control_summary.EnabledControlSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EnabledControls:
    import capo_controltower.types.enabled_control_summary

    out: EnabledControls = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_controltower.types.enabled_control_summary._deserialize_json(item)
        )
    return out
