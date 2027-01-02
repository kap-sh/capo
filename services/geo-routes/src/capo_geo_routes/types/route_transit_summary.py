"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteTransitSummary``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_geo_routes.types.route_transit_overview_summary
    import capo_geo_routes.types.route_transit_travel_only_summary


class RouteTransitSummary(TypedDict, closed=True):
    overview: NotRequired[
        "capo_geo_routes.types.route_transit_overview_summary.RouteTransitOverviewSummary"
    ]
    """<p>Summary including duration and distance for the entire leg.</p>"""
    travel_only: NotRequired[
        "capo_geo_routes.types.route_transit_travel_only_summary.RouteTransitTravelOnlySummary"
    ]
    """<p>Summary including duration and distance for the travel portion of the leg only.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RouteTransitSummary:
    out: RouteTransitSummary = {}  # type: ignore[typeddict-item]
    if data.get("Overview") is not None:
        import capo_geo_routes.types.route_transit_overview_summary

        out["overview"] = (
            capo_geo_routes.types.route_transit_overview_summary._deserialize_json(
                data["Overview"]
            )
        )
    if data.get("TravelOnly") is not None:
        import capo_geo_routes.types.route_transit_travel_only_summary

        out["travel_only"] = (
            capo_geo_routes.types.route_transit_travel_only_summary._deserialize_json(
                data["TravelOnly"]
            )
        )
    return out


def _redact_sensitive(value: RouteTransitSummary) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "overview" in value:
        import capo_geo_routes.types.route_transit_overview_summary

        out["overview"] = (
            capo_geo_routes.types.route_transit_overview_summary._redact_sensitive(
                value["overview"]
            )
        )
    if "travel_only" in value:
        import capo_geo_routes.types.route_transit_travel_only_summary

        out["travel_only"] = (
            capo_geo_routes.types.route_transit_travel_only_summary._redact_sensitive(
                value["travel_only"]
            )
        )
    return out
