"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#TextListAlternativeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.text_list_alternative

TextListAlternativeList: TypeAlias = list[
    "capo_marketplace_catalog.types.text_list_alternative.TextListAlternative"
]


# --- restJson1 ser/de ---
def serialize_json(value: TextListAlternativeList) -> list:
    import capo_marketplace_catalog.types.text_list_alternative

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_catalog.types.text_list_alternative.serialize_json(item)
        )
    return out


def deserialize_json(data: list) -> TextListAlternativeList:
    import capo_marketplace_catalog.types.text_list_alternative

    out: TextListAlternativeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_catalog.types.text_list_alternative.deserialize_json(item)
        )
    return out
