"""Generated from Smithy shape ``com.amazonaws.launchwizard#GetWorkloadDeploymentPatternOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_launch_wizard.types.workload_deployment_pattern_data


class GetWorkloadDeploymentPatternOutput(TypedDict, closed=True):
    workload_deployment_pattern: NotRequired[
        "capo_launch_wizard.types.workload_deployment_pattern_data.WorkloadDeploymentPatternData"
    ]
    """<p>Details about the workload deployment pattern.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetWorkloadDeploymentPatternOutput:
    out: GetWorkloadDeploymentPatternOutput = {}  # type: ignore[typeddict-item]
    if data.get("workloadDeploymentPattern") is not None:
        import capo_launch_wizard.types.workload_deployment_pattern_data

        out["workload_deployment_pattern"] = (
            capo_launch_wizard.types.workload_deployment_pattern_data._deserialize_json(
                data["workloadDeploymentPattern"]
            )
        )
    return out
