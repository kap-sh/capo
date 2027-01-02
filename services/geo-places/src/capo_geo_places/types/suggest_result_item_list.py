"""Generated from Smithy shape ``com.amazonaws.geoplaces#SuggestResultItemList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_places.types.suggest_result_item

SuggestResultItemList: TypeAlias = list[
    "capo_geo_places.types.suggest_result_item.SuggestResultItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SuggestResultItemList:
    import capo_geo_places.types.suggest_result_item

    out: SuggestResultItemList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_geo_places.types.suggest_result_item._deserialize_json(item))
    return out


def _redact_sensitive(value: SuggestResultItemList) -> list[Any]:
    import capo_geo_places.types.suggest_result_item

    return [
        capo_geo_places.types.suggest_result_item._redact_sensitive(item)
        for item in value
    ]
