"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#ListDeploymentsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_network_security_manager.types.deployment_summary_list
    import capo_network_security_manager.types.next_token


class ListDeploymentsOutput(TypedDict, closed=True):
    next_token: NotRequired["capo_network_security_manager.types.next_token.NextToken"]
    """<p>The token for the next page of results. To retrieve the next page, call the operation again and provide this value. When there are no more results, this value is null.</p>"""
    deployments: "capo_network_security_manager.types.deployment_summary_list.DeploymentSummaryList"
    """<p>The list of deployments.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDeploymentsOutput:
    out: ListDeploymentsOutput = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("deployments") is not None:
        import capo_network_security_manager.types.deployment_summary_list

        out["deployments"] = (
            capo_network_security_manager.types.deployment_summary_list._deserialize_json(
                data["deployments"]
            )
        )
    else:
        out["deployments"] = []
    return out
