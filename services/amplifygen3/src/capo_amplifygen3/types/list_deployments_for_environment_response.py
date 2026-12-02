"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ListDeploymentsForEnvironmentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.deployment_summary_list
    import capo_amplifygen3.types.next_token


class ListDeploymentsForEnvironmentResponse(TypedDict, closed=True):
    deployments: "capo_amplifygen3.types.deployment_summary_list.DeploymentSummaryList"
    """<p>The deployments.</p>"""
    next_token: NotRequired["capo_amplifygen3.types.next_token.NextToken"]
    """<p>The pagination token returned in a previous response, used to retrieve the next page of results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListDeploymentsForEnvironmentResponse) -> dict:
    out: dict = {}
    import capo_amplifygen3.types.deployment_summary_list

    out["Deployments"] = capo_amplifygen3.types.deployment_summary_list.serialize_json(
        value["deployments"]
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListDeploymentsForEnvironmentResponse:
    out: ListDeploymentsForEnvironmentResponse = {}  # type: ignore[typeddict-item]
    if data.get("Deployments") is not None:
        import capo_amplifygen3.types.deployment_summary_list

        out["deployments"] = (
            capo_amplifygen3.types.deployment_summary_list.deserialize_json(
                data["Deployments"]
            )
        )
    else:
        out["deployments"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
