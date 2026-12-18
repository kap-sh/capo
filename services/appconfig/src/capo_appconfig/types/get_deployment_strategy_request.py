"""Generated from Smithy shape ``com.amazonaws.appconfig#GetDeploymentStrategyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appconfig.types.deployment_strategy_id


class GetDeploymentStrategyRequest(TypedDict, closed=True):
    deployment_strategy_id: (
        "capo_appconfig.types.deployment_strategy_id.DeploymentStrategyId"
    )
    """<p>The ID of the deployment strategy to get.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetDeploymentStrategyRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetDeploymentStrategyRequest:
    out: GetDeploymentStrategyRequest = {}  # type: ignore[typeddict-item]
    if data.get("DeploymentStrategyId") is not None:
        out["deployment_strategy_id"] = data["DeploymentStrategyId"]
    else:
        out["deployment_strategy_id"] = ""
    return out
