"""Generated from Smithy shape ``com.amazonaws.launchwizard#DeploymentPatternVersionDataSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_launch_wizard.types.deployment_pattern_version_data_summary

DeploymentPatternVersionDataSummaryList: TypeAlias = list[
    "capo_launch_wizard.types.deployment_pattern_version_data_summary.DeploymentPatternVersionDataSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DeploymentPatternVersionDataSummaryList:
    import capo_launch_wizard.types.deployment_pattern_version_data_summary

    out: DeploymentPatternVersionDataSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_launch_wizard.types.deployment_pattern_version_data_summary._deserialize_json(
                item
            )
        )
    return out
