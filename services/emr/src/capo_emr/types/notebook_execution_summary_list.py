"""Generated from Smithy shape ``com.amazonaws.emr#NotebookExecutionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr.types.notebook_execution_summary

NotebookExecutionSummaryList: TypeAlias = list[
    "capo_emr.types.notebook_execution_summary.NotebookExecutionSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> NotebookExecutionSummaryList:
    import capo_emr.types.notebook_execution_summary

    out: NotebookExecutionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_emr.types.notebook_execution_summary._deserialize_aws_json_1_1(item)
        )
    return out
