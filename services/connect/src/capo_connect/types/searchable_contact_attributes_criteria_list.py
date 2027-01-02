"""Generated from Smithy shape ``com.amazonaws.connect#SearchableContactAttributesCriteriaList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.searchable_contact_attributes_criteria

SearchableContactAttributesCriteriaList: TypeAlias = list[
    "capo_connect.types.searchable_contact_attributes_criteria.SearchableContactAttributesCriteria"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SearchableContactAttributesCriteriaList) -> list:
    import capo_connect.types.searchable_contact_attributes_criteria

    out: list = []
    for item in value:
        out.append(
            capo_connect.types.searchable_contact_attributes_criteria._serialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: SearchableContactAttributesCriteriaList) -> list[Any]:
    import capo_connect.types.searchable_contact_attributes_criteria

    return [
        capo_connect.types.searchable_contact_attributes_criteria._redact_sensitive(
            item
        )
        for item in value
    ]
