"""Generated from Smithy shape ``com.amazonaws.launchwizard#ListWorkloadDeploymentPatternsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_launch_wizard.types.next_token
    import capo_launch_wizard.types.workload_deployment_pattern_data_summary_list


class ListWorkloadDeploymentPatternsOutput(TypedDict, closed=True):
    workload_deployment_patterns: NotRequired[
        "capo_launch_wizard.types.workload_deployment_pattern_data_summary_list.WorkloadDeploymentPatternDataSummaryList"
    ]
    """<p>Describes the workload deployment patterns.</p>"""
    next_token: NotRequired["capo_launch_wizard.types.next_token.NextToken"]
    """<p>The token to include in another request to get the next page of items. This value is <code>null</code> when there are no more items to return.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListWorkloadDeploymentPatternsOutput:
    out: ListWorkloadDeploymentPatternsOutput = {}  # type: ignore[typeddict-item]
    if data.get("workloadDeploymentPatterns") is not None:
        import capo_launch_wizard.types.workload_deployment_pattern_data_summary_list

        out["workload_deployment_patterns"] = (
            capo_launch_wizard.types.workload_deployment_pattern_data_summary_list._deserialize_json(
                data["workloadDeploymentPatterns"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
