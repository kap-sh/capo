"""Generated from Smithy shape ``com.amazonaws.launchwizard#ListDeploymentPatternVersionsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_launch_wizard.types.deployment_pattern_version_data_summary_list
    import capo_launch_wizard.types.next_token


class ListDeploymentPatternVersionsOutput(TypedDict, closed=True):
    deployment_pattern_versions: NotRequired[
        "capo_launch_wizard.types.deployment_pattern_version_data_summary_list.DeploymentPatternVersionDataSummaryList"
    ]
    """<p>The deployment pattern versions.</p>"""
    next_token: NotRequired["capo_launch_wizard.types.next_token.NextToken"]
    """<p>The token for the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDeploymentPatternVersionsOutput:
    out: ListDeploymentPatternVersionsOutput = {}  # type: ignore[typeddict-item]
    if data.get("deploymentPatternVersions") is not None:
        import capo_launch_wizard.types.deployment_pattern_version_data_summary_list

        out["deployment_pattern_versions"] = (
            capo_launch_wizard.types.deployment_pattern_version_data_summary_list._deserialize_json(
                data["deploymentPatternVersions"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
