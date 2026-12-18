"""Generated from Smithy shape ``com.amazonaws.mediaconnect#ListRouterNetworkInterfacesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.router_network_interface_filter_list


class ListRouterNetworkInterfacesRequest(TypedDict, closed=True):
    max_results: NotRequired["int"]
    """<p>The maximum number of router network interfaces to return in the response.</p>"""
    next_token: NotRequired["str"]
    """<p>A token used to retrieve the next page of results.</p>"""
    filters: NotRequired[
        "capo_mediaconnect.types.router_network_interface_filter_list.RouterNetworkInterfaceFilterList"
    ]
    """<p>The filters to apply when retrieving the list of router network interfaces.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListRouterNetworkInterfacesRequest) -> dict:
    out: dict = {}
    if "filters" in value:
        import capo_mediaconnect.types.router_network_interface_filter_list

        out["filters"] = (
            capo_mediaconnect.types.router_network_interface_filter_list.serialize_json(
                value["filters"]
            )
        )
    return out


def deserialize_json(data: dict) -> ListRouterNetworkInterfacesRequest:
    out: ListRouterNetworkInterfacesRequest = {}  # type: ignore[typeddict-item]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("filters") is not None:
        import capo_mediaconnect.types.router_network_interface_filter_list

        out["filters"] = (
            capo_mediaconnect.types.router_network_interface_filter_list.deserialize_json(
                data["filters"]
            )
        )
    return out
