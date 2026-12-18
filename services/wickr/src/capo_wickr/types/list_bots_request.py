"""Generated from Smithy shape ``com.amazonaws.wickr#ListBotsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wickr.types.bot_status
    import capo_wickr.types.generic_string
    import capo_wickr.types.network_id
    import capo_wickr.types.sort_direction


class ListBotsRequest(TypedDict, closed=True):
    network_id: "capo_wickr.types.network_id.NetworkId"
    """<p>The ID of the Wickr network from which to list bots.</p>"""
    next_token: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>The token for retrieving the next page of results. This is returned from a previous request when there are more results available.</p>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of bots to return in a single page. Valid range is 1-100. Default is 10.</p>"""
    sort_fields: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>The fields to sort bots by. Multiple fields can be specified by separating them with '+'. Accepted values include 'username', 'firstName', 'displayName', 'status', and 'groupId'.</p>"""
    sort_direction: NotRequired["capo_wickr.types.sort_direction.SortDirection"]
    """<p>The direction to sort results. Valid values are 'ASC' (ascending) or 'DESC' (descending). Default is 'DESC'.</p>"""
    display_name: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>Filter results to only include bots with display names matching this value.</p>"""
    username: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>Filter results to only include bots with usernames matching this value.</p>"""
    status: NotRequired["capo_wickr.types.bot_status.BotStatus"]
    """<p>Filter results to only include bots with this status (1 for pending, 2 for active).</p>"""
    group_id: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>Filter results to only include bots belonging to this security group.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListBotsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListBotsRequest:
    out: ListBotsRequest = {}  # type: ignore[typeddict-item]
    if data.get("networkId") is not None:
        out["network_id"] = data["networkId"]
    else:
        out["network_id"] = ""
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("sortFields") is not None:
        out["sort_fields"] = data["sortFields"]
    if data.get("sortDirection") is not None:
        import capo_wickr.types.sort_direction

        out["sort_direction"] = capo_wickr.types.sort_direction.deserialize_json(
            data["sortDirection"]
        )
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    if data.get("username") is not None:
        out["username"] = data["username"]
    if data.get("status") is not None:
        import capo_wickr.types.bot_status

        out["status"] = capo_wickr.types.bot_status.deserialize_json(data["status"])
    if data.get("groupId") is not None:
        out["group_id"] = data["groupId"]
    return out
