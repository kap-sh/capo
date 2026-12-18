"""Generated from Smithy shape ``com.amazonaws.wickr#ListBlockedGuestUsersRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wickr.types.generic_string
    import capo_wickr.types.network_id
    import capo_wickr.types.sort_direction


class ListBlockedGuestUsersRequest(TypedDict, closed=True):
    network_id: "capo_wickr.types.network_id.NetworkId"
    """<p>The ID of the Wickr network from which to list blocked guest users.</p>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of blocked guest users to return in a single page. Valid range is 1-100. Default is 10.</p>"""
    sort_direction: NotRequired["capo_wickr.types.sort_direction.SortDirection"]
    """<p>The direction to sort results. Valid values are 'ASC' (ascending) or 'DESC' (descending). Default is 'DESC'.</p>"""
    sort_fields: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>The field to sort blocked guest users by. Accepted values include 'username', 'admin', and 'modified'.</p>"""
    username: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>Filter results to only include blocked guest users with usernames matching this value.</p>"""
    admin: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>Filter results to only include blocked guest users that were blocked by this administrator.</p>"""
    next_token: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>The token for retrieving the next page of results. This is returned from a previous request when there are more results available.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListBlockedGuestUsersRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListBlockedGuestUsersRequest:
    out: ListBlockedGuestUsersRequest = {}  # type: ignore[typeddict-item]
    if data.get("networkId") is not None:
        out["network_id"] = data["networkId"]
    else:
        out["network_id"] = ""
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("sortDirection") is not None:
        import capo_wickr.types.sort_direction

        out["sort_direction"] = capo_wickr.types.sort_direction.deserialize_json(
            data["sortDirection"]
        )
    if data.get("sortFields") is not None:
        out["sort_fields"] = data["sortFields"]
    if data.get("username") is not None:
        out["username"] = data["username"]
    if data.get("admin") is not None:
        out["admin"] = data["admin"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
