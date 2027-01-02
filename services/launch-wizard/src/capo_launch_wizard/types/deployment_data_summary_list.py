"""Generated from Smithy shape ``com.amazonaws.launchwizard#DeploymentDataSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_launch_wizard.types.deployment_data_summary

DeploymentDataSummaryList: TypeAlias = list[
    "capo_launch_wizard.types.deployment_data_summary.DeploymentDataSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DeploymentDataSummaryList:
    import capo_launch_wizard.types.deployment_data_summary

    out: DeploymentDataSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_launch_wizard.types.deployment_data_summary._deserialize_json(item)
        )
    return out
