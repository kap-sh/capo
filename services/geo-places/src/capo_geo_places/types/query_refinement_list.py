"""Generated from Smithy shape ``com.amazonaws.geoplaces#QueryRefinementList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_places.types.query_refinement

QueryRefinementList: TypeAlias = list[
    "capo_geo_places.types.query_refinement.QueryRefinement"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> QueryRefinementList:
    import capo_geo_places.types.query_refinement

    out: QueryRefinementList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_geo_places.types.query_refinement._deserialize_json(item))
    return out


def _redact_sensitive(value: QueryRefinementList) -> list[Any]:
    import capo_geo_places.types.query_refinement

    return [
        capo_geo_places.types.query_refinement._redact_sensitive(item) for item in value
    ]
