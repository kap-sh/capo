"""Generated from Smithy shape ``com.amazonaws.connectcases#RelatedItemFilterList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_connectcases.types.related_item_type_filter

RelatedItemFilterList: TypeAlias = list[
    "capo_connectcases.types.related_item_type_filter.RelatedItemTypeFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RelatedItemFilterList) -> list:
    import capo_connectcases.types.related_item_type_filter

    out: list = []
    for item in value:
        out.append(
            capo_connectcases.types.related_item_type_filter._serialize_json(item)
        )
    return out


def _redact_sensitive(value: RelatedItemFilterList) -> list[Any]:
    import capo_connectcases.types.related_item_type_filter

    return [
        capo_connectcases.types.related_item_type_filter._redact_sensitive(item)
        for item in value
    ]
