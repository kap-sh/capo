"""Generated from Smithy shape ``com.amazonaws.greengrassv2#ListDeploymentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrassv2.types.deployment_list
    import capo_greengrassv2.types.next_token_string


class ListDeploymentsResponse(TypedDict, closed=True):
    deployments: NotRequired["capo_greengrassv2.types.deployment_list.DeploymentList"]
    """<p>A list that summarizes each deployment.</p>"""
    next_token: NotRequired["capo_greengrassv2.types.next_token_string.NextTokenString"]
    """<p>The token for the next set of results, or null if there are no additional results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDeploymentsResponse:
    out: ListDeploymentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("deployments") is not None:
        import capo_greengrassv2.types.deployment_list

        out["deployments"] = capo_greengrassv2.types.deployment_list._deserialize_json(
            data["deployments"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
