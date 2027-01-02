"""Generated from Smithy shape ``com.amazonaws.codecatalyst#DevEnvironmentSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecatalyst.types.dev_environment_summary

DevEnvironmentSummaryList: TypeAlias = list[
    "capo_codecatalyst.types.dev_environment_summary.DevEnvironmentSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DevEnvironmentSummaryList:
    import capo_codecatalyst.types.dev_environment_summary

    out: DevEnvironmentSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codecatalyst.types.dev_environment_summary._deserialize_json(item)
        )
    return out
