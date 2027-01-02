"""Generated from Smithy shape ``com.amazonaws.proton#DeploymentSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_proton.types.deployment_summary

DeploymentSummaryList: TypeAlias = list[
    "capo_proton.types.deployment_summary.DeploymentSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> DeploymentSummaryList:
    import capo_proton.types.deployment_summary

    out: DeploymentSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_proton.types.deployment_summary._deserialize_aws_json_1_0(item))
    return out
