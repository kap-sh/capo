"""Generated from Smithy shape ``com.amazonaws.launchwizard#DeploymentEventDataSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_launch_wizard.types.deployment_event_data_summary

DeploymentEventDataSummaryList: TypeAlias = list[
    "capo_launch_wizard.types.deployment_event_data_summary.DeploymentEventDataSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DeploymentEventDataSummaryList:
    import capo_launch_wizard.types.deployment_event_data_summary

    out: DeploymentEventDataSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_launch_wizard.types.deployment_event_data_summary._deserialize_json(
                item
            )
        )
    return out
