"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#ListBrowserProfilesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.browser_profile_name
    import capo_bedrock_agentcore_control.types.max_results
    import capo_bedrock_agentcore_control.types.next_token


class ListBrowserProfilesRequest(TypedDict, closed=True):
    max_results: NotRequired[
        "capo_bedrock_agentcore_control.types.max_results.MaxResults"
    ]
    """<p>The maximum number of results to return in the response.</p>"""
    next_token: NotRequired["capo_bedrock_agentcore_control.types.next_token.NextToken"]
    """<p>A token to retrieve the next page of results.</p>"""
    name: NotRequired[
        "capo_bedrock_agentcore_control.types.browser_profile_name.BrowserProfileName"
    ]
    """<p>The name of the browser profile to filter results by.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListBrowserProfilesRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["name"] = value["name"]
    return out


def deserialize_json(data: dict) -> ListBrowserProfilesRequest:
    out: ListBrowserProfilesRequest = {}  # type: ignore[typeddict-item]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    return out
