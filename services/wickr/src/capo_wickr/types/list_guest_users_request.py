"""Generated from Smithy shape ``com.amazonaws.wickr#ListGuestUsersRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wickr.types.generic_string
    import capo_wickr.types.network_id
    import capo_wickr.types.sort_direction


class ListGuestUsersRequest(TypedDict, closed=True):
    network_id: "capo_wickr.types.network_id.NetworkId"
    """<p>The ID of the Wickr network from which to list guest users.</p>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of guest users to return in a single page. Valid range is 1-100. Default is 10.</p>"""
    sort_direction: NotRequired["capo_wickr.types.sort_direction.SortDirection"]
    """<p>The direction to sort results. Valid values are 'ASC' (ascending) or 'DESC' (descending). Default is 'DESC'.</p>"""
    sort_fields: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>The field to sort guest users by. Accepted values include 'username' and 'billingPeriod'.</p>"""
    username: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>Filter results to only include guest users with usernames matching this value.</p>"""
    billing_period: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>Filter results to only include guest users from this billing period (e.g., '2024-01').</p>"""
    next_token: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>The token for retrieving the next page of results. This is returned from a previous request when there are more results available.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListGuestUsersRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListGuestUsersRequest:
    out: ListGuestUsersRequest = {}  # type: ignore[typeddict-item]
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
    if data.get("billingPeriod") is not None:
        out["billing_period"] = data["billingPeriod"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
