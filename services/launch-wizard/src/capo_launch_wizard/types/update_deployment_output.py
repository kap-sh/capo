"""Generated from Smithy shape ``com.amazonaws.launchwizard#UpdateDeploymentOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_launch_wizard.types.deployment_data_summary


class UpdateDeploymentOutput(TypedDict, closed=True):
    deployment: NotRequired[
        "capo_launch_wizard.types.deployment_data_summary.DeploymentDataSummary"
    ]
    """<p>The deployment.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateDeploymentOutput:
    out: UpdateDeploymentOutput = {}  # type: ignore[typeddict-item]
    if data.get("deployment") is not None:
        import capo_launch_wizard.types.deployment_data_summary

        out["deployment"] = (
            capo_launch_wizard.types.deployment_data_summary._deserialize_json(
                data["deployment"]
            )
        )
    return out
