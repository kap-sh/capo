"""Generated from Smithy shape ``com.amazonaws.launchwizard#GetDeploymentPatternVersionOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_launch_wizard.types.deployment_pattern_version_data_summary


class GetDeploymentPatternVersionOutput(TypedDict, closed=True):
    deployment_pattern_version: NotRequired[
        "capo_launch_wizard.types.deployment_pattern_version_data_summary.DeploymentPatternVersionDataSummary"
    ]
    """<p>The deployment pattern version.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDeploymentPatternVersionOutput:
    out: GetDeploymentPatternVersionOutput = {}  # type: ignore[typeddict-item]
    if data.get("deploymentPatternVersion") is not None:
        import capo_launch_wizard.types.deployment_pattern_version_data_summary

        out["deployment_pattern_version"] = (
            capo_launch_wizard.types.deployment_pattern_version_data_summary._deserialize_json(
                data["deploymentPatternVersion"]
            )
        )
    return out
