"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteAvoidanceArea``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_geo_routes.types.route_avoidance_area_geometry
    import capo_geo_routes.types.route_avoidance_area_geometry_list

RouteAvoidanceArea = TypedDict(
    "RouteAvoidanceArea",
    {
        "except": NotRequired[
            "capo_geo_routes.types.route_avoidance_area_geometry_list.RouteAvoidanceAreaGeometryList"
        ],
        "geometry": "capo_geo_routes.types.route_avoidance_area_geometry.RouteAvoidanceAreaGeometry",
    },
    closed=True,
)


# --- restJson1 ser/de ---
def _serialize_json(value: RouteAvoidanceArea) -> dict:
    out: dict = {}
    if "except" in value:
        import capo_geo_routes.types.route_avoidance_area_geometry_list

        out["Except"] = (
            capo_geo_routes.types.route_avoidance_area_geometry_list._serialize_json(
                value["except"]
            )
        )
    import capo_geo_routes.types.route_avoidance_area_geometry

    out["Geometry"] = (
        capo_geo_routes.types.route_avoidance_area_geometry._serialize_json(
            value["geometry"]
        )
    )
    return out


def _redact_sensitive(value: RouteAvoidanceArea) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "except" in value:
        import capo_geo_routes.types.route_avoidance_area_geometry_list

        out["except"] = (
            capo_geo_routes.types.route_avoidance_area_geometry_list._redact_sensitive(
                value["except"]
            )
        )
    if "geometry" in value:
        import capo_geo_routes.types.route_avoidance_area_geometry

        out["geometry"] = (
            capo_geo_routes.types.route_avoidance_area_geometry._redact_sensitive(
                value["geometry"]
            )
        )
    return out
