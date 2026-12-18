"""Generated from Smithy shape ``com.amazonaws.networkmanager#GetSseConnectRoutesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.external_region_code
    import capo_networkmanager.types.max_results
    import capo_networkmanager.types.next_token
    import capo_networkmanager.types.sse_connect_id
    import capo_networkmanager.types.sse_connect_route_cidr_match_list
    import capo_networkmanager.types.sse_connect_route_destination_filter_map


class GetSseConnectRoutesRequest(TypedDict, closed=True):
    sse_connect_id: "capo_networkmanager.types.sse_connect_id.SseConnectId"
    """<p>The ID of the SSE connect.</p>"""
    region_name: "capo_networkmanager.types.external_region_code.ExternalRegionCode"
    """<p>The Region to return routes for. The Region must be one of the Regions of the SSE connect or a Region where the SSE connect has an attachment.</p>"""
    max_results: NotRequired["capo_networkmanager.types.max_results.MaxResults"]
    """<p>The maximum number of results to return.</p>"""
    next_token: NotRequired["capo_networkmanager.types.next_token.NextToken"]
    """<p>The token for the next page of results.</p>"""
    destination_filters: NotRequired[
        "capo_networkmanager.types.sse_connect_route_destination_filter_map.SseConnectRouteDestinationFilterMap"
    ]
    """<p>Filters the routes by route destination. A route matches a filter if any of its destinations has one of the filter values. If you specify more than one filter, a route must match all of them. The following filters are supported:</p> <ul> <li> <p> <code>sse-connect-transit-gateway-attachment-id</code> – The ID of an SSE connect transit gateway attachment.</p> </li> <li> <p> <code>sse-connect-core-network-attachment-id</code> – The ID of an SSE connect core network attachment.</p> </li> <li> <p> <code>sse-region</code> – The Region of the SSE provider destination.</p> </li> <li> <p> <code>sse-vendor</code> – The SSE provider of the destination.</p> </li> <li> <p> <code>sse-route-type</code> – The type of SSE provider route, <code>DEFAULT</code> or <code>SNAT</code>.</p> </li> </ul>"""
    exact_cidr_matches: NotRequired[
        "capo_networkmanager.types.sse_connect_route_cidr_match_list.SseConnectRouteCidrMatchList"
    ]
    """<p>Returns only the routes whose destination CIDR block exactly matches one of these CIDR blocks.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetSseConnectRoutesRequest) -> dict:
    out: dict = {}
    out["RegionName"] = value["region_name"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "destination_filters" in value:
        import capo_networkmanager.types.sse_connect_route_destination_filter_map

        out["DestinationFilters"] = (
            capo_networkmanager.types.sse_connect_route_destination_filter_map.serialize_json(
                value["destination_filters"]
            )
        )
    if "exact_cidr_matches" in value:
        import capo_networkmanager.types.sse_connect_route_cidr_match_list

        out["ExactCidrMatches"] = (
            capo_networkmanager.types.sse_connect_route_cidr_match_list.serialize_json(
                value["exact_cidr_matches"]
            )
        )
    return out


def deserialize_json(data: dict) -> GetSseConnectRoutesRequest:
    out: GetSseConnectRoutesRequest = {}  # type: ignore[typeddict-item]
    if data.get("SseConnectId") is not None:
        out["sse_connect_id"] = data["SseConnectId"]
    else:
        out["sse_connect_id"] = ""
    if data.get("RegionName") is not None:
        out["region_name"] = data["RegionName"]
    else:
        out["region_name"] = ""
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("DestinationFilters") is not None:
        import capo_networkmanager.types.sse_connect_route_destination_filter_map

        out["destination_filters"] = (
            capo_networkmanager.types.sse_connect_route_destination_filter_map.deserialize_json(
                data["DestinationFilters"]
            )
        )
    if data.get("ExactCidrMatches") is not None:
        import capo_networkmanager.types.sse_connect_route_cidr_match_list

        out["exact_cidr_matches"] = (
            capo_networkmanager.types.sse_connect_route_cidr_match_list.deserialize_json(
                data["ExactCidrMatches"]
            )
        )
    return out
