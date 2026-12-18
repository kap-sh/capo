"""Generated from Smithy shape ``com.amazonaws.devopsagent#ListAssetsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_devops_agent.types.agent_space_identifier
    import capo_devops_agent.types.asset_type
    import capo_devops_agent.types.next_token


class ListAssetsRequest(TypedDict, closed=True):
    agent_space_id: (
        "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier"
    )
    """<p>The unique identifier for the agent space to list assets from</p>"""
    asset_type: NotRequired["capo_devops_agent.types.asset_type.AssetType"]
    """<p>Filter results to only assets of this type</p>"""
    updated_after: NotRequired["datetime.datetime"]
    """<p>Filter results to only assets updated after this timestamp</p>"""
    updated_before: NotRequired["datetime.datetime"]
    """<p>Filter results to only assets updated before this timestamp</p>"""
    next_token: NotRequired["capo_devops_agent.types.next_token.NextToken"]
    """<p>Pagination token from a previous response to retrieve the next page of results</p>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of results to return in a single response</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListAssetsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListAssetsRequest:
    out: ListAssetsRequest = {}  # type: ignore[typeddict-item]
    if data.get("agentSpaceId") is not None:
        out["agent_space_id"] = data["agentSpaceId"]
    else:
        out["agent_space_id"] = ""
    if data.get("assetType") is not None:
        out["asset_type"] = data["assetType"]
    if data.get("updatedAfter") is not None:
        import capo_devops_agent.types._prelude.timestamp

        out["updated_after"] = (
            capo_devops_agent.types._prelude.timestamp.deserialize_json(
                data["updatedAfter"]
            )
        )
    if data.get("updatedBefore") is not None:
        import capo_devops_agent.types._prelude.timestamp

        out["updated_before"] = (
            capo_devops_agent.types._prelude.timestamp.deserialize_json(
                data["updatedBefore"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    return out
