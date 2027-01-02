"""Generated from Smithy shape ``com.amazonaws.datazone#ListEnvironmentActionSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.environment_action_summary

ListEnvironmentActionSummaries: TypeAlias = list[
    "capo_datazone.types.environment_action_summary.EnvironmentActionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListEnvironmentActionSummaries:
    import capo_datazone.types.environment_action_summary

    out: ListEnvironmentActionSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_datazone.types.environment_action_summary._deserialize_json(item)
        )
    return out
