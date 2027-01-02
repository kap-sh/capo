"""Generated from Smithy shape ``com.amazonaws.georoutes#RoutePassThroughWaypoint``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_geo_routes.errors import DeserializationError

if TYPE_CHECKING:
    import capo_geo_routes.types.route_pass_through_place


class RoutePassThroughWaypoint(TypedDict, closed=True):
    geometry_offset: NotRequired["int"]
    """<p>Offset in the leg geometry corresponding to the start of this step.</p>"""
    place: "capo_geo_routes.types.route_pass_through_place.RoutePassThroughPlace"
    """<p>Place details corresponding to the pass-through waypoint.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RoutePassThroughWaypoint:
    out: RoutePassThroughWaypoint = {}  # type: ignore[typeddict-item]
    if data.get("GeometryOffset") is not None:
        out["geometry_offset"] = data["GeometryOffset"]
    if data.get("Place") is not None:
        import capo_geo_routes.types.route_pass_through_place

        out["place"] = capo_geo_routes.types.route_pass_through_place._deserialize_json(
            data["Place"]
        )
    else:
        raise DeserializationError("RoutePassThroughWaypoint.place required")
    return out


def _redact_sensitive(value: RoutePassThroughWaypoint) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "place" in value:
        import capo_geo_routes.types.route_pass_through_place

        out["place"] = capo_geo_routes.types.route_pass_through_place._redact_sensitive(
            value["place"]
        )
    return out
