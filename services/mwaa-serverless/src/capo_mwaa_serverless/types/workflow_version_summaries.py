"""Generated from Smithy shape ``com.amazonaws.mwaaserverless#WorkflowVersionSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mwaa_serverless.types.workflow_version_summary

WorkflowVersionSummaries: TypeAlias = list[
    "capo_mwaa_serverless.types.workflow_version_summary.WorkflowVersionSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> WorkflowVersionSummaries:
    import capo_mwaa_serverless.types.workflow_version_summary

    out: WorkflowVersionSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mwaa_serverless.types.workflow_version_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
