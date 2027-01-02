"""Generated from Smithy shape ``com.amazonaws.appconfig#DeploymentStrategyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appconfig.types.deployment_strategy

DeploymentStrategyList: TypeAlias = list[
    "capo_appconfig.types.deployment_strategy.DeploymentStrategy"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DeploymentStrategyList:
    import capo_appconfig.types.deployment_strategy

    out: DeploymentStrategyList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appconfig.types.deployment_strategy._deserialize_json(item))
    return out
