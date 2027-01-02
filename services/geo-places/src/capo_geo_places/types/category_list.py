"""Generated from Smithy shape ``com.amazonaws.geoplaces#CategoryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_places.types.category

CategoryList: TypeAlias = list["capo_geo_places.types.category.Category"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CategoryList:
    import capo_geo_places.types.category

    out: CategoryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_geo_places.types.category._deserialize_json(item))
    return out


def _redact_sensitive(value: CategoryList) -> list[Any]:
    import capo_geo_places.types.category

    return [capo_geo_places.types.category._redact_sensitive(item) for item in value]
