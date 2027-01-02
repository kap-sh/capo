"""Generated from Smithy shape ``com.amazonaws.connect#EmailAddressSearchConditionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.email_address_search_criteria

EmailAddressSearchConditionList: TypeAlias = list[
    "capo_connect.types.email_address_search_criteria.EmailAddressSearchCriteria"
]


# --- restJson1 ser/de ---
def _serialize_json(value: EmailAddressSearchConditionList) -> list:
    import capo_connect.types.email_address_search_criteria

    out: list = []
    for item in value:
        out.append(
            capo_connect.types.email_address_search_criteria._serialize_json(item)
        )
    return out
