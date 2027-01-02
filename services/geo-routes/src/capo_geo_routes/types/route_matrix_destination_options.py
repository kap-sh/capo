"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteMatrixDestinationOptions``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_geo_routes.types.distance_meters
    import capo_geo_routes.types.heading
    import capo_geo_routes.types.route_matrix_matching_options
    import capo_geo_routes.types.route_matrix_side_of_street_options


class RouteMatrixDestinationOptions(TypedDict, closed=True):
    avoid_actions_for_distance: "capo_geo_routes.types.distance_meters.DistanceMeters"
    """<p>Avoids actions for the provided distance. This is typically to consider for users in moving vehicles who may not have sufficient time to make an action at an origin or a destination.</p>"""
    heading: "capo_geo_routes.types.heading.Heading"
    """<p>GPS Heading at the position.</p>"""
    matching: NotRequired[
        "capo_geo_routes.types.route_matrix_matching_options.RouteMatrixMatchingOptions"
    ]
    """<p>Options to configure matching the provided position to the road network.</p>"""
    side_of_street: NotRequired[
        "capo_geo_routes.types.route_matrix_side_of_street_options.RouteMatrixSideOfStreetOptions"
    ]
    """<p>Options to configure matching the provided position to a side of the street.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RouteMatrixDestinationOptions) -> dict:
    out: dict = {}
    out["AvoidActionsForDistance"] = value.get("avoid_actions_for_distance", 0)
    out["Heading"] = (
        "NaN"
        if value.get("heading", 0) != value.get("heading", 0)
        else "Infinity"
        if value.get("heading", 0) == float("inf")
        else "-Infinity"
        if value.get("heading", 0) == float("-inf")
        else value.get("heading", 0)
    )
    if "matching" in value:
        import capo_geo_routes.types.route_matrix_matching_options

        out["Matching"] = (
            capo_geo_routes.types.route_matrix_matching_options._serialize_json(
                value["matching"]
            )
        )
    if "side_of_street" in value:
        import capo_geo_routes.types.route_matrix_side_of_street_options

        out["SideOfStreet"] = (
            capo_geo_routes.types.route_matrix_side_of_street_options._serialize_json(
                value["side_of_street"]
            )
        )
    return out


def _redact_sensitive(value: RouteMatrixDestinationOptions) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "avoid_actions_for_distance" in value:
        out["avoid_actions_for_distance"] = "*** Sensitive Data Redacted ***"
    if "heading" in value:
        out["heading"] = "*** Sensitive Data Redacted ***"
    if "matching" in value:
        import capo_geo_routes.types.route_matrix_matching_options

        out["matching"] = (
            capo_geo_routes.types.route_matrix_matching_options._redact_sensitive(
                value["matching"]
            )
        )
    if "side_of_street" in value:
        import capo_geo_routes.types.route_matrix_side_of_street_options

        out["side_of_street"] = (
            capo_geo_routes.types.route_matrix_side_of_street_options._redact_sensitive(
                value["side_of_street"]
            )
        )
    return out
