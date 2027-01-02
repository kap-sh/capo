"""Generated from Smithy shape ``com.amazonaws.customerprofiles#ProfileObjectTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.list_profile_object_type_item

ProfileObjectTypeList: TypeAlias = list[
    "capo_customer_profiles.types.list_profile_object_type_item.ListProfileObjectTypeItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProfileObjectTypeList:
    import capo_customer_profiles.types.list_profile_object_type_item

    out: ProfileObjectTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_customer_profiles.types.list_profile_object_type_item._deserialize_json(
                item
            )
        )
    return out
