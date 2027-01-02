"""Generated from Smithy shape ``com.amazonaws.entityresolution#MatchingWorkflowList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_entityresolution.types.matching_workflow_summary

MatchingWorkflowList: TypeAlias = list[
    "capo_entityresolution.types.matching_workflow_summary.MatchingWorkflowSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MatchingWorkflowList:
    import capo_entityresolution.types.matching_workflow_summary

    out: MatchingWorkflowList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_entityresolution.types.matching_workflow_summary._deserialize_json(
                item
            )
        )
    return out
