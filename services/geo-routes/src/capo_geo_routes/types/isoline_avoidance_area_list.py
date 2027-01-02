"""Generated from Smithy shape ``com.amazonaws.georoutes#IsolineAvoidanceAreaList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.isoline_avoidance_area

IsolineAvoidanceAreaList: TypeAlias = list[
    "capo_geo_routes.types.isoline_avoidance_area.IsolineAvoidanceArea"
]


# --- restJson1 ser/de ---
def _serialize_json(value: IsolineAvoidanceAreaList) -> list:
    import capo_geo_routes.types.isoline_avoidance_area

    out: list = []
    for item in value:
        out.append(capo_geo_routes.types.isoline_avoidance_area._serialize_json(item))
    return out


def _redact_sensitive(value: IsolineAvoidanceAreaList) -> list[Any]:
    import capo_geo_routes.types.isoline_avoidance_area

    return [
        capo_geo_routes.types.isoline_avoidance_area._redact_sensitive(item)
        for item in value
    ]
