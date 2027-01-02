"""Generated from Smithy shape ``com.amazonaws.customerprofiles#BatchPutProfileObjectResponseList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.batch_put_profile_object_response_item

BatchPutProfileObjectResponseList: TypeAlias = list[
    "capo_customer_profiles.types.batch_put_profile_object_response_item.BatchPutProfileObjectResponseItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchPutProfileObjectResponseList:
    import capo_customer_profiles.types.batch_put_profile_object_response_item

    out: BatchPutProfileObjectResponseList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_customer_profiles.types.batch_put_profile_object_response_item._deserialize_json(
                item
            )
        )
    return out
