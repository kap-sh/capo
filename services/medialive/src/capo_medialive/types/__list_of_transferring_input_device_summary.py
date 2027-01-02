"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfTransferringInputDeviceSummary``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.transferring_input_device_summary

__listOfTransferringInputDeviceSummary: TypeAlias = list[
    "capo_medialive.types.transferring_input_device_summary.TransferringInputDeviceSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfTransferringInputDeviceSummary:
    import capo_medialive.types.transferring_input_device_summary

    out: __listOfTransferringInputDeviceSummary = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_medialive.types.transferring_input_device_summary._deserialize_json(
                item
            )
        )
    return out
