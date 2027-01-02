"""Generated from Smithy shape ``com.amazonaws.launchwizard#ListDeploymentsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_launch_wizard.types.deployment_data_summary_list
    import capo_launch_wizard.types.next_token


class ListDeploymentsOutput(TypedDict, closed=True):
    deployments: NotRequired[
        "capo_launch_wizard.types.deployment_data_summary_list.DeploymentDataSummaryList"
    ]
    """<p>Lists the deployments.</p>"""
    next_token: NotRequired["capo_launch_wizard.types.next_token.NextToken"]
    """<p>The token to include in another request to get the next page of items. This value is <code>null</code> when there are no more items to return.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDeploymentsOutput:
    out: ListDeploymentsOutput = {}  # type: ignore[typeddict-item]
    if data.get("deployments") is not None:
        import capo_launch_wizard.types.deployment_data_summary_list

        out["deployments"] = (
            capo_launch_wizard.types.deployment_data_summary_list._deserialize_json(
                data["deployments"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
