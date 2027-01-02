"""Generated from Smithy shape ``com.amazonaws.novaact#WorkflowDefinitionSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_nova_act.types.workflow_definition_summary

WorkflowDefinitionSummaries: TypeAlias = list[
    "capo_nova_act.types.workflow_definition_summary.WorkflowDefinitionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> WorkflowDefinitionSummaries:
    import capo_nova_act.types.workflow_definition_summary

    out: WorkflowDefinitionSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_nova_act.types.workflow_definition_summary._deserialize_json(item)
        )
    return out
