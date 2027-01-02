"""Generated from Smithy shape ``com.amazonaws.customerprofiles#ProfileObjectTypeTemplateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.list_profile_object_type_template_item

ProfileObjectTypeTemplateList: TypeAlias = list[
    "capo_customer_profiles.types.list_profile_object_type_template_item.ListProfileObjectTypeTemplateItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProfileObjectTypeTemplateList:
    import capo_customer_profiles.types.list_profile_object_type_template_item

    out: ProfileObjectTypeTemplateList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_customer_profiles.types.list_profile_object_type_template_item._deserialize_json(
                item
            )
        )
    return out
