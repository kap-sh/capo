"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DeploymentSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.deployment_summary

DeploymentSummaryList: TypeAlias = list[
    "capo_amplifygen3.types.deployment_summary.DeploymentSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DeploymentSummaryList:
    import capo_amplifygen3.types.deployment_summary

    out: DeploymentSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplifygen3.types.deployment_summary._deserialize_json(item))
    return out
