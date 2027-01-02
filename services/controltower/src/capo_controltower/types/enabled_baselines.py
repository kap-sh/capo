"""Generated from Smithy shape ``com.amazonaws.controltower#EnabledBaselines``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_controltower.types.enabled_baseline_summary

EnabledBaselines: TypeAlias = list[
    "capo_controltower.types.enabled_baseline_summary.EnabledBaselineSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EnabledBaselines:
    import capo_controltower.types.enabled_baseline_summary

    out: EnabledBaselines = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_controltower.types.enabled_baseline_summary._deserialize_json(item)
        )
    return out
