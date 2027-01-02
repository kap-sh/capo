"""Generated from Smithy shape ``com.amazonaws.customerprofiles#BatchPutProfileObjectErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.batch_put_profile_object_error_item

BatchPutProfileObjectErrorList: TypeAlias = list[
    "capo_customer_profiles.types.batch_put_profile_object_error_item.BatchPutProfileObjectErrorItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchPutProfileObjectErrorList:
    import capo_customer_profiles.types.batch_put_profile_object_error_item

    out: BatchPutProfileObjectErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_customer_profiles.types.batch_put_profile_object_error_item._deserialize_json(
                item
            )
        )
    return out
