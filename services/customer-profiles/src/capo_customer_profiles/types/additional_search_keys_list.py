"""Generated from Smithy shape ``com.amazonaws.customerprofiles#additionalSearchKeysList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.additional_search_key

additionalSearchKeysList: TypeAlias = list[
    "capo_customer_profiles.types.additional_search_key.AdditionalSearchKey"
]


# --- restJson1 ser/de ---
def _serialize_json(value: additionalSearchKeysList) -> list:
    import capo_customer_profiles.types.additional_search_key

    out: list = []
    for item in value:
        out.append(
            capo_customer_profiles.types.additional_search_key._serialize_json(item)
        )
    return out
