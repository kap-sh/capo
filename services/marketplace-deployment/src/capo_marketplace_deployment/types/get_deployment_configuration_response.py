"""Generated from Smithy shape ``com.amazonaws.marketplacedeployment#GetDeploymentConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_deployment.types.deployment_configuration_detail


class GetDeploymentConfigurationResponse(TypedDict, closed=True):
    configuration: "capo_marketplace_deployment.types.deployment_configuration_detail.DeploymentConfigurationDetail"
    """<p>The active deployment configuration.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetDeploymentConfigurationResponse) -> dict:
    out: dict = {}
    import capo_marketplace_deployment.types.deployment_configuration_detail

    out["configuration"] = (
        capo_marketplace_deployment.types.deployment_configuration_detail.serialize_json(
            value["configuration"]
        )
    )
    return out


def deserialize_json(data: dict) -> GetDeploymentConfigurationResponse:
    out: GetDeploymentConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("configuration") is not None:
        import capo_marketplace_deployment.types.deployment_configuration_detail

        out["configuration"] = (
            capo_marketplace_deployment.types.deployment_configuration_detail.deserialize_json(
                data["configuration"]
            )
        )
    else:
        out["configuration"] = {"$unknown": {"name": ""}}
    return out
