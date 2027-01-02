"""Generated from Smithy shape ``com.amazonaws.georoutes#RoutePedestrianPlace``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_geo_routes.types.position23
    import capo_geo_routes.types.route_access_point_details
    import capo_geo_routes.types.route_pedestrian_place_type
    import capo_geo_routes.types.route_side_of_street
    import capo_geo_routes.types.route_station_details
    import capo_geo_routes.types.sensitive_integer
    import capo_geo_routes.types.sensitive_string


class RoutePedestrianPlace(TypedDict, closed=True):
    access_point_details: NotRequired[
        "capo_geo_routes.types.route_access_point_details.RouteAccessPointDetails"
    ]
    """<p>Details of the access point.</p>"""
    name: NotRequired["capo_geo_routes.types.sensitive_string.SensitiveString"]
    """<p>The name of the place.</p>"""
    original_position: NotRequired["capo_geo_routes.types.position23.Position23"]
    """<p>Position provided in the request.</p>"""
    position: "capo_geo_routes.types.position23.Position23"
    """<p>Position in World Geodetic System (WGS 84) format: [longitude, latitude].</p>"""
    side_of_street: NotRequired[
        "capo_geo_routes.types.route_side_of_street.RouteSideOfStreet"
    ]
    """<p>Options to configure matching the provided position to a side of the street.</p>"""
    station_details: NotRequired[
        "capo_geo_routes.types.route_station_details.RouteStationDetails"
    ]
    """<p>Details about the station.</p>"""
    type: NotRequired[
        "capo_geo_routes.types.route_pedestrian_place_type.RoutePedestrianPlaceType"
    ]
    """<p>The type of the place.</p>"""
    waypoint_index: NotRequired[
        "capo_geo_routes.types.sensitive_integer.SensitiveInteger"
    ]
    """<p>Index of the waypoint in the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RoutePedestrianPlace:
    out: RoutePedestrianPlace = {}  # type: ignore[typeddict-item]
    if data.get("AccessPointDetails") is not None:
        import capo_geo_routes.types.route_access_point_details

        out["access_point_details"] = (
            capo_geo_routes.types.route_access_point_details._deserialize_json(
                data["AccessPointDetails"]
            )
        )
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("OriginalPosition") is not None:
        import capo_geo_routes.types.position23

        out["original_position"] = capo_geo_routes.types.position23._deserialize_json(
            data["OriginalPosition"]
        )
    if data.get("Position") is not None:
        import capo_geo_routes.types.position23

        out["position"] = capo_geo_routes.types.position23._deserialize_json(
            data["Position"]
        )
    else:
        out["position"] = []
    if data.get("SideOfStreet") is not None:
        import capo_geo_routes.types.route_side_of_street

        out["side_of_street"] = (
            capo_geo_routes.types.route_side_of_street._deserialize_json(
                data["SideOfStreet"]
            )
        )
    if data.get("StationDetails") is not None:
        import capo_geo_routes.types.route_station_details

        out["station_details"] = (
            capo_geo_routes.types.route_station_details._deserialize_json(
                data["StationDetails"]
            )
        )
    if data.get("Type") is not None:
        import capo_geo_routes.types.route_pedestrian_place_type

        out["type"] = (
            capo_geo_routes.types.route_pedestrian_place_type._deserialize_json(
                data["Type"]
            )
        )
    if data.get("WaypointIndex") is not None:
        out["waypoint_index"] = data["WaypointIndex"]
    return out


def _redact_sensitive(value: RoutePedestrianPlace) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "name" in value:
        out["name"] = "*** Sensitive Data Redacted ***"
    if "original_position" in value:
        out["original_position"] = "*** Sensitive Data Redacted ***"
    if "position" in value:
        out["position"] = "*** Sensitive Data Redacted ***"
    if "side_of_street" in value:
        out["side_of_street"] = "*** Sensitive Data Redacted ***"
    if "station_details" in value:
        import capo_geo_routes.types.route_station_details

        out["station_details"] = (
            capo_geo_routes.types.route_station_details._redact_sensitive(
                value["station_details"]
            )
        )
    if "type" in value:
        out["type"] = "*** Sensitive Data Redacted ***"
    if "waypoint_index" in value:
        out["waypoint_index"] = "*** Sensitive Data Redacted ***"
    return out
