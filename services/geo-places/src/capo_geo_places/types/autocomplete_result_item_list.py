"""Generated from Smithy shape ``com.amazonaws.geoplaces#AutocompleteResultItemList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_places.types.autocomplete_result_item

AutocompleteResultItemList: TypeAlias = list[
    "capo_geo_places.types.autocomplete_result_item.AutocompleteResultItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AutocompleteResultItemList:
    import capo_geo_places.types.autocomplete_result_item

    out: AutocompleteResultItemList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_geo_places.types.autocomplete_result_item._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: AutocompleteResultItemList) -> list[Any]:
    import capo_geo_places.types.autocomplete_result_item

    return [
        capo_geo_places.types.autocomplete_result_item._redact_sensitive(item)
        for item in value
    ]
