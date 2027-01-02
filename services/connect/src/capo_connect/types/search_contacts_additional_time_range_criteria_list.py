"""Generated from Smithy shape ``com.amazonaws.connect#SearchContactsAdditionalTimeRangeCriteriaList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.search_contacts_additional_time_range_criteria

SearchContactsAdditionalTimeRangeCriteriaList: TypeAlias = list[
    "capo_connect.types.search_contacts_additional_time_range_criteria.SearchContactsAdditionalTimeRangeCriteria"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SearchContactsAdditionalTimeRangeCriteriaList) -> list:
    import capo_connect.types.search_contacts_additional_time_range_criteria

    out: list = []
    for item in value:
        out.append(
            capo_connect.types.search_contacts_additional_time_range_criteria._serialize_json(
                item
            )
        )
    return out
