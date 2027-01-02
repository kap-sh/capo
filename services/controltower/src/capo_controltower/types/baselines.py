"""Generated from Smithy shape ``com.amazonaws.controltower#Baselines``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_controltower.types.baseline_summary

Baselines: TypeAlias = list["capo_controltower.types.baseline_summary.BaselineSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Baselines:
    import capo_controltower.types.baseline_summary

    out: Baselines = []
    for item in data:
        if item is None:
            continue
        out.append(capo_controltower.types.baseline_summary._deserialize_json(item))
    return out
