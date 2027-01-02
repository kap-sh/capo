"""Generated from Smithy shape ``com.amazonaws.medialive#TransferringInputDeviceSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string
    import capo_medialive.types.input_device_transfer_type


class TransferringInputDeviceSummary(TypedDict, closed=True):
    id: NotRequired["capo_medialive.types.__string.__string"]
    """The unique ID of the input device."""
    message: NotRequired["capo_medialive.types.__string.__string"]
    """The optional message that the sender has attached to the transfer."""
    target_customer_id: NotRequired["capo_medialive.types.__string.__string"]
    """The AWS account ID for the recipient of the input device transfer."""
    transfer_type: NotRequired[
        "capo_medialive.types.input_device_transfer_type.InputDeviceTransferType"
    ]
    """The type (direction) of the input device transfer."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TransferringInputDeviceSummary:
    out: TransferringInputDeviceSummary = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("targetCustomerId") is not None:
        out["target_customer_id"] = data["targetCustomerId"]
    if data.get("transferType") is not None:
        import capo_medialive.types.input_device_transfer_type

        out["transfer_type"] = (
            capo_medialive.types.input_device_transfer_type._deserialize_json(
                data["transferType"]
            )
        )
    return out
