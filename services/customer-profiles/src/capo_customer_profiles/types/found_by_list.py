"""Generated from Smithy shape ``com.amazonaws.customerprofiles#foundByList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.found_by_key_value

foundByList: TypeAlias = list[
    "capo_customer_profiles.types.found_by_key_value.FoundByKeyValue"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> foundByList:
    import capo_customer_profiles.types.found_by_key_value

    out: foundByList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_customer_profiles.types.found_by_key_value._deserialize_json(item)
        )
    return out
