"""Generated from Smithy shape ``com.amazonaws.wickr#ListDevicesForUserRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wickr.types.generic_string
    import capo_wickr.types.network_id
    import capo_wickr.types.sort_direction
    import capo_wickr.types.user_id


class ListDevicesForUserRequest(TypedDict, closed=True):
    network_id: "capo_wickr.types.network_id.NetworkId"
    """<p>The ID of the Wickr network containing the user.</p>"""
    user_id: "capo_wickr.types.user_id.UserId"
    """<p>The unique identifier of the user whose devices will be listed.</p>"""
    next_token: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>The token for retrieving the next page of results. This is returned from a previous request when there are more results available.</p>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of devices to return in a single page. Valid range is 1-100. Default is 10.</p>"""
    sort_fields: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>The fields to sort devices by. Multiple fields can be specified by separating them with '+'. Accepted values include 'lastlogin', 'type', 'suspend', and 'created'.</p>"""
    sort_direction: NotRequired["capo_wickr.types.sort_direction.SortDirection"]
    """<p>The direction to sort results. Valid values are 'ASC' (ascending) or 'DESC' (descending). Default is 'DESC'.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListDevicesForUserRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListDevicesForUserRequest:
    out: ListDevicesForUserRequest = {}  # type: ignore[typeddict-item]
    if data.get("networkId") is not None:
        out["network_id"] = data["networkId"]
    else:
        out["network_id"] = ""
    if data.get("userId") is not None:
        out["user_id"] = data["userId"]
    else:
        out["user_id"] = ""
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
    return out
