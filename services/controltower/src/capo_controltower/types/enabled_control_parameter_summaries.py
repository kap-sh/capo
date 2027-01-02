"""Generated from Smithy shape ``com.amazonaws.controltower#EnabledControlParameterSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_controltower.types.enabled_control_parameter_summary

EnabledControlParameterSummaries: TypeAlias = list[
    "capo_controltower.types.enabled_control_parameter_summary.EnabledControlParameterSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EnabledControlParameterSummaries:
    import capo_controltower.types.enabled_control_parameter_summary

    out: EnabledControlParameterSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_controltower.types.enabled_control_parameter_summary._deserialize_json(
                item
            )
        )
    return out
