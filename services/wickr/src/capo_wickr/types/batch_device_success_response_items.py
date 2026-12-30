"""Generated from Smithy shape ``com.amazonaws.wickr#BatchDeviceSuccessResponseItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wickr.types.batch_device_success_response_item

BatchDeviceSuccessResponseItems: TypeAlias = list[
    "capo_wickr.types.batch_device_success_response_item.BatchDeviceSuccessResponseItem"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> BatchDeviceSuccessResponseItems:
    import capo_wickr.types.batch_device_success_response_item

    out: BatchDeviceSuccessResponseItems = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_wickr.types.batch_device_success_response_item.deserialize_json(item)
        )
    return out
