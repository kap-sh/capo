"""Generated from Smithy shape ``com.amazonaws.georoutes#IsolineAvoidanceAreaGeometryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.isoline_avoidance_area_geometry

IsolineAvoidanceAreaGeometryList: TypeAlias = list[
    "capo_geo_routes.types.isoline_avoidance_area_geometry.IsolineAvoidanceAreaGeometry"
]


# --- restJson1 ser/de ---
def _serialize_json(value: IsolineAvoidanceAreaGeometryList) -> list:
    import capo_geo_routes.types.isoline_avoidance_area_geometry

    out: list = []
    for item in value:
        out.append(
            capo_geo_routes.types.isoline_avoidance_area_geometry._serialize_json(item)
        )
    return out


def _redact_sensitive(value: IsolineAvoidanceAreaGeometryList) -> list[Any]:
    import capo_geo_routes.types.isoline_avoidance_area_geometry

    return [
        capo_geo_routes.types.isoline_avoidance_area_geometry._redact_sensitive(item)
        for item in value
    ]
