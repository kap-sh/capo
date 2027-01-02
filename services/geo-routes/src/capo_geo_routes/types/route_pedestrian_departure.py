"""Generated from Smithy shape ``com.amazonaws.georoutes#RoutePedestrianDeparture``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_geo_routes.errors import DeserializationError

if TYPE_CHECKING:
    import capo_geo_routes.types.route_pedestrian_place
    import capo_geo_routes.types.timestamp_with_timezone_offset


class RoutePedestrianDeparture(TypedDict, closed=True):
    place: "capo_geo_routes.types.route_pedestrian_place.RoutePedestrianPlace"
    """<p>Place details corresponding to the departure.</p>"""
    time: NotRequired[
        "capo_geo_routes.types.timestamp_with_timezone_offset.TimestampWithTimezoneOffset"
    ]
    """<p>The departure time.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RoutePedestrianDeparture:
    out: RoutePedestrianDeparture = {}  # type: ignore[typeddict-item]
    if data.get("Place") is not None:
        import capo_geo_routes.types.route_pedestrian_place

        out["place"] = capo_geo_routes.types.route_pedestrian_place._deserialize_json(
            data["Place"]
        )
    else:
        raise DeserializationError("RoutePedestrianDeparture.place required")
    if data.get("Time") is not None:
        out["time"] = data["Time"]
    return out


def _redact_sensitive(value: RoutePedestrianDeparture) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "place" in value:
        import capo_geo_routes.types.route_pedestrian_place

        out["place"] = capo_geo_routes.types.route_pedestrian_place._redact_sensitive(
            value["place"]
        )
    if "time" in value:
        out["time"] = "*** Sensitive Data Redacted ***"
    return out
