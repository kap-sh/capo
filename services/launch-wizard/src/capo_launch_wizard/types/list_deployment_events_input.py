"""Generated from Smithy shape ``com.amazonaws.launchwizard#ListDeploymentEventsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_launch_wizard.types.deployment_id
    import capo_launch_wizard.types.max_deployment_event_results
    import capo_launch_wizard.types.next_token


class ListDeploymentEventsInput(TypedDict, closed=True):
    deployment_id: "capo_launch_wizard.types.deployment_id.DeploymentId"
    """<p>The ID of the deployment.</p>"""
    max_results: NotRequired[
        "capo_launch_wizard.types.max_deployment_event_results.MaxDeploymentEventResults"
    ]
    """<p>The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output.</p>"""
    next_token: NotRequired["capo_launch_wizard.types.next_token.NextToken"]
    """<p>The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListDeploymentEventsInput) -> dict:
    out: dict = {}
    out["deploymentId"] = value["deployment_id"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out
