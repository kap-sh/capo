"""Generated from Smithy shape ``com.amazonaws.location#RouteMatrixRow``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_location.types.route_matrix_entry

RouteMatrixRow: TypeAlias = list[
    "capo_location.types.route_matrix_entry.RouteMatrixEntry"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RouteMatrixRow:
    import capo_location.types.route_matrix_entry

    out: RouteMatrixRow = []
    for item in data:
        if item is None:
            continue
        out.append(capo_location.types.route_matrix_entry._deserialize_json(item))
    return out


def _redact_sensitive(value: RouteMatrixRow) -> list[Any]:
    import capo_location.types.route_matrix_entry

    return [
        capo_location.types.route_matrix_entry._redact_sensitive(item) for item in value
    ]
