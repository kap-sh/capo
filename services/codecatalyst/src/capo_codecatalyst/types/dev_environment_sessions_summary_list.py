"""Generated from Smithy shape ``com.amazonaws.codecatalyst#DevEnvironmentSessionsSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecatalyst.types.dev_environment_session_summary

DevEnvironmentSessionsSummaryList: TypeAlias = list[
    "capo_codecatalyst.types.dev_environment_session_summary.DevEnvironmentSessionSummary"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> DevEnvironmentSessionsSummaryList:
    import capo_codecatalyst.types.dev_environment_session_summary

    out: DevEnvironmentSessionsSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codecatalyst.types.dev_environment_session_summary.deserialize_json(
                item
            )
        )
    return out
