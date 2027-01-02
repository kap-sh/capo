"""Generated from Smithy shape ``com.amazonaws.amplifygen3#RoutingConfigEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.deployment_id


class RoutingConfigEntry(TypedDict, closed=True):
    deployment_id: "capo_amplifygen3.types.deployment_id.DeploymentId"
    """<p>The ID of the deployment that receives the traffic.</p>"""
    weight: "int"
    """<p>The percentage of traffic to route to the deployment.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RoutingConfigEntry) -> dict:
    out: dict = {}
    out["DeploymentId"] = value["deployment_id"]
    out["Weight"] = value["weight"]
    return out


def _deserialize_json(data: dict) -> RoutingConfigEntry:
    out: RoutingConfigEntry = {}  # type: ignore[typeddict-item]
    if data.get("DeploymentId") is not None:
        out["deployment_id"] = data["DeploymentId"]
    else:
        out["deployment_id"] = ""
    if data.get("Weight") is not None:
        out["weight"] = data["Weight"]
    else:
        out["weight"] = 0
    return out
