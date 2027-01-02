"""Generated from Smithy shape ``com.amazonaws.connect#SearchableSegmentAttributesCriteriaList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.searchable_segment_attributes_criteria

SearchableSegmentAttributesCriteriaList: TypeAlias = list[
    "capo_connect.types.searchable_segment_attributes_criteria.SearchableSegmentAttributesCriteria"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SearchableSegmentAttributesCriteriaList) -> list:
    import capo_connect.types.searchable_segment_attributes_criteria

    out: list = []
    for item in value:
        out.append(
            capo_connect.types.searchable_segment_attributes_criteria._serialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: SearchableSegmentAttributesCriteriaList) -> list[Any]:
    import capo_connect.types.searchable_segment_attributes_criteria

    return [
        capo_connect.types.searchable_segment_attributes_criteria._redact_sensitive(
            item
        )
        for item in value
    ]
