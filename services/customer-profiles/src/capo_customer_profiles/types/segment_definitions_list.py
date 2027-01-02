"""Generated from Smithy shape ``com.amazonaws.customerprofiles#SegmentDefinitionsList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.segment_definition_item

SegmentDefinitionsList: TypeAlias = list[
    "capo_customer_profiles.types.segment_definition_item.SegmentDefinitionItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SegmentDefinitionsList:
    import capo_customer_profiles.types.segment_definition_item

    out: SegmentDefinitionsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_customer_profiles.types.segment_definition_item._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: SegmentDefinitionsList) -> list[Any]:
    import capo_customer_profiles.types.segment_definition_item

    return [
        capo_customer_profiles.types.segment_definition_item._redact_sensitive(item)
        for item in value
    ]
