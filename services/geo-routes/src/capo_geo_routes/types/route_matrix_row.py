"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteMatrixRow``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.route_matrix_entry

RouteMatrixRow: TypeAlias = list[
    "capo_geo_routes.types.route_matrix_entry.RouteMatrixEntry"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> RouteMatrixRow:
    import capo_geo_routes.types.route_matrix_entry

    out: RouteMatrixRow = []
    for item in data:
        if item is None:
            continue
        out.append(capo_geo_routes.types.route_matrix_entry.deserialize_json(item))
    return out


def redact_sensitive(value: RouteMatrixRow) -> list[Any]:
    import capo_geo_routes.types.route_matrix_entry

    return [
        capo_geo_routes.types.route_matrix_entry.redact_sensitive(item)
        for item in value
    ]
