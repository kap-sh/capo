"""Generated from Smithy shape ``com.amazonaws.customerprofiles#MatchingAttributesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.matching_attributes

MatchingAttributesList: TypeAlias = list[
    "capo_customer_profiles.types.matching_attributes.MatchingAttributes"
]


# --- restJson1 ser/de ---
def _serialize_json(value: MatchingAttributesList) -> list:
    import capo_customer_profiles.types.matching_attributes

    out: list = []
    for item in value:
        out.append(
            capo_customer_profiles.types.matching_attributes._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> MatchingAttributesList:
    import capo_customer_profiles.types.matching_attributes

    out: MatchingAttributesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_customer_profiles.types.matching_attributes._deserialize_json(item)
        )
    return out
