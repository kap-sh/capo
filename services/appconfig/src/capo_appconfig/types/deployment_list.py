"""Generated from Smithy shape ``com.amazonaws.appconfig#DeploymentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appconfig.types.deployment_summary

DeploymentList: TypeAlias = list[
    "capo_appconfig.types.deployment_summary.DeploymentSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DeploymentList:
    import capo_appconfig.types.deployment_summary

    out: DeploymentList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appconfig.types.deployment_summary._deserialize_json(item))
    return out
