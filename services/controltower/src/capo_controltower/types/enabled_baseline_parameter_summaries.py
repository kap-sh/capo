"""Generated from Smithy shape ``com.amazonaws.controltower#EnabledBaselineParameterSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_controltower.types.enabled_baseline_parameter_summary

EnabledBaselineParameterSummaries: TypeAlias = list[
    "capo_controltower.types.enabled_baseline_parameter_summary.EnabledBaselineParameterSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EnabledBaselineParameterSummaries:
    import capo_controltower.types.enabled_baseline_parameter_summary

    out: EnabledBaselineParameterSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_controltower.types.enabled_baseline_parameter_summary._deserialize_json(
                item
            )
        )
    return out
