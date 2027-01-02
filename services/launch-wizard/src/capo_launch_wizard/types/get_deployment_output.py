"""Generated from Smithy shape ``com.amazonaws.launchwizard#GetDeploymentOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_launch_wizard.types.deployment_data


class GetDeploymentOutput(TypedDict, closed=True):
    deployment: NotRequired["capo_launch_wizard.types.deployment_data.DeploymentData"]
    """<p>An object that details the deployment.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDeploymentOutput:
    out: GetDeploymentOutput = {}  # type: ignore[typeddict-item]
    if data.get("deployment") is not None:
        import capo_launch_wizard.types.deployment_data

        out["deployment"] = capo_launch_wizard.types.deployment_data._deserialize_json(
            data["deployment"]
        )
    return out


def _redact_sensitive(value: GetDeploymentOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "deployment" in value:
        import capo_launch_wizard.types.deployment_data

        out["deployment"] = capo_launch_wizard.types.deployment_data._redact_sensitive(
            value["deployment"]
        )
    return out
