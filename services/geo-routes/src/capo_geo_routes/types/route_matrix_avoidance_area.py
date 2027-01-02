"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteMatrixAvoidanceArea``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_geo_routes.types.route_matrix_avoidance_area_geometry


class RouteMatrixAvoidanceArea(TypedDict, closed=True):
    geometry: "capo_geo_routes.types.route_matrix_avoidance_area_geometry.RouteMatrixAvoidanceAreaGeometry"
    """<p>Geometry of the area to be avoided.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RouteMatrixAvoidanceArea) -> dict:
    out: dict = {}
    import capo_geo_routes.types.route_matrix_avoidance_area_geometry

    out["Geometry"] = (
        capo_geo_routes.types.route_matrix_avoidance_area_geometry._serialize_json(
            value["geometry"]
        )
    )
    return out


def _redact_sensitive(value: RouteMatrixAvoidanceArea) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "geometry" in value:
        import capo_geo_routes.types.route_matrix_avoidance_area_geometry

        out["geometry"] = (
            capo_geo_routes.types.route_matrix_avoidance_area_geometry._redact_sensitive(
                value["geometry"]
            )
        )
    return out
