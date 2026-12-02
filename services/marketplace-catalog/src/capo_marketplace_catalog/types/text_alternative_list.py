"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#TextAlternativeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.text_alternative

TextAlternativeList: TypeAlias = list[
    "capo_marketplace_catalog.types.text_alternative.TextAlternative"
]


# --- restJson1 ser/de ---
def serialize_json(value: TextAlternativeList) -> list:
    import capo_marketplace_catalog.types.text_alternative

    out: list = []
    for item in value:
        out.append(capo_marketplace_catalog.types.text_alternative.serialize_json(item))
    return out


def deserialize_json(data: list) -> TextAlternativeList:
    import capo_marketplace_catalog.types.text_alternative

    out: TextAlternativeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_catalog.types.text_alternative.deserialize_json(item)
        )
    return out
