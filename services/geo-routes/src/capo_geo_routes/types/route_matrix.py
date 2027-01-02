"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteMatrix``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.route_matrix_row

RouteMatrix: TypeAlias = list["capo_geo_routes.types.route_matrix_row.RouteMatrixRow"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RouteMatrix:
    import capo_geo_routes.types.route_matrix_row

    out: RouteMatrix = []
    for item in data:
        if item is None:
            continue
        out.append(capo_geo_routes.types.route_matrix_row._deserialize_json(item))
    return out


def _redact_sensitive(value: RouteMatrix) -> list[Any]:
    import capo_geo_routes.types.route_matrix_row

    return [
        capo_geo_routes.types.route_matrix_row._redact_sensitive(item) for item in value
    ]
