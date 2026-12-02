"""Generated from Smithy shape ``com.amazonaws.networkmanager#SseRouteSseDestination``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.external_region_code
    import capo_networkmanager.types.sse_route_type
    import capo_networkmanager.types.sse_vendor


class SseRouteSseDestination(TypedDict, closed=True):
    sse_region: NotRequired[
        "capo_networkmanager.types.external_region_code.ExternalRegionCode"
    ]
    """<p>The Region of the SSE provider destination.</p>"""
    sse_vendor: NotRequired["capo_networkmanager.types.sse_vendor.SseVendor"]
    """<p>The SSE provider.</p>"""
    sse_route_type: NotRequired["capo_networkmanager.types.sse_route_type.SseRouteType"]
    """<p>The type of SSE provider route. Valid values:</p> <ul> <li> <p> <code>DEFAULT</code> – A default route that sends traffic from your network to the SSE provider.</p> </li> <li> <p> <code>SNAT</code> – A route for the source NAT (SNAT) prefixes that the SSE provider assigned to your account.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def serialize_json(value: SseRouteSseDestination) -> dict:
    out: dict = {}
    if "sse_region" in value:
        out["SseRegion"] = value["sse_region"]
    if "sse_vendor" in value:
        out["SseVendor"] = value["sse_vendor"]
    if "sse_route_type" in value:
        import capo_networkmanager.types.sse_route_type

        out["SseRouteType"] = capo_networkmanager.types.sse_route_type.serialize_json(
            value["sse_route_type"]
        )
    return out


def deserialize_json(data: dict) -> SseRouteSseDestination:
    out: SseRouteSseDestination = {}  # type: ignore[typeddict-item]
    if data.get("SseRegion") is not None:
        out["sse_region"] = data["SseRegion"]
    if data.get("SseVendor") is not None:
        out["sse_vendor"] = data["SseVendor"]
    if data.get("SseRouteType") is not None:
        import capo_networkmanager.types.sse_route_type

        out["sse_route_type"] = (
            capo_networkmanager.types.sse_route_type.deserialize_json(
                data["SseRouteType"]
            )
        )
    return out
