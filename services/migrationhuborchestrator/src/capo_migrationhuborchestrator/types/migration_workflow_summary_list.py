"""Generated from Smithy shape ``com.amazonaws.migrationhuborchestrator#MigrationWorkflowSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migrationhuborchestrator.types.migration_workflow_summary

MigrationWorkflowSummaryList: TypeAlias = list[
    "capo_migrationhuborchestrator.types.migration_workflow_summary.MigrationWorkflowSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MigrationWorkflowSummaryList:
    import capo_migrationhuborchestrator.types.migration_workflow_summary

    out: MigrationWorkflowSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_migrationhuborchestrator.types.migration_workflow_summary._deserialize_json(
                item
            )
        )
    return out
