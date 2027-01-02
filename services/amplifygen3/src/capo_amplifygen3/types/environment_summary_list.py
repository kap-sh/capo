"""Generated from Smithy shape ``com.amazonaws.amplifygen3#EnvironmentSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.environment_summary

EnvironmentSummaryList: TypeAlias = list[
    "capo_amplifygen3.types.environment_summary.EnvironmentSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EnvironmentSummaryList:
    import capo_amplifygen3.types.environment_summary

    out: EnvironmentSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplifygen3.types.environment_summary._deserialize_json(item))
    return out
