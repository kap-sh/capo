"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteMatrixAvoidanceZoneCategoryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.route_matrix_avoidance_zone_category

RouteMatrixAvoidanceZoneCategoryList: TypeAlias = list[
    "capo_geo_routes.types.route_matrix_avoidance_zone_category.RouteMatrixAvoidanceZoneCategory"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RouteMatrixAvoidanceZoneCategoryList) -> list:
    import capo_geo_routes.types.route_matrix_avoidance_zone_category

    out: list = []
    for item in value:
        out.append(
            capo_geo_routes.types.route_matrix_avoidance_zone_category._serialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: RouteMatrixAvoidanceZoneCategoryList) -> list[Any]:
    import capo_geo_routes.types.route_matrix_avoidance_zone_category

    return [
        capo_geo_routes.types.route_matrix_avoidance_zone_category._redact_sensitive(
            item
        )
        for item in value
    ]
