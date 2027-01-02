"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteMatrixOriginList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.route_matrix_origin

RouteMatrixOriginList: TypeAlias = list[
    "capo_geo_routes.types.route_matrix_origin.RouteMatrixOrigin"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RouteMatrixOriginList) -> list:
    import capo_geo_routes.types.route_matrix_origin

    out: list = []
    for item in value:
        out.append(capo_geo_routes.types.route_matrix_origin._serialize_json(item))
    return out


def _redact_sensitive(value: RouteMatrixOriginList) -> list[Any]:
    import capo_geo_routes.types.route_matrix_origin

    return [
        capo_geo_routes.types.route_matrix_origin._redact_sensitive(item)
        for item in value
    ]
