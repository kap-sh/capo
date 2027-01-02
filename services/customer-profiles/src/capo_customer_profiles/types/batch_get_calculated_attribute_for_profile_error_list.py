"""Generated from Smithy shape ``com.amazonaws.customerprofiles#BatchGetCalculatedAttributeForProfileErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.batch_get_calculated_attribute_for_profile_error

BatchGetCalculatedAttributeForProfileErrorList: TypeAlias = list[
    "capo_customer_profiles.types.batch_get_calculated_attribute_for_profile_error.BatchGetCalculatedAttributeForProfileError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchGetCalculatedAttributeForProfileErrorList:
    import capo_customer_profiles.types.batch_get_calculated_attribute_for_profile_error

    out: BatchGetCalculatedAttributeForProfileErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_customer_profiles.types.batch_get_calculated_attribute_for_profile_error._deserialize_json(
                item
            )
        )
    return out
