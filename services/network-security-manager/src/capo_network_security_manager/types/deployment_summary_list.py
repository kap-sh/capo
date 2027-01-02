"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#DeploymentSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_network_security_manager.types.deployment_summary

DeploymentSummaryList: TypeAlias = list[
    "capo_network_security_manager.types.deployment_summary.DeploymentSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DeploymentSummaryList:
    import capo_network_security_manager.types.deployment_summary

    out: DeploymentSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_network_security_manager.types.deployment_summary._deserialize_json(
                item
            )
        )
    return out
