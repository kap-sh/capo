"""Generated from Smithy shape ``com.amazonaws.medialive#ListInputDeviceTransfersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of_transferring_input_device_summary
    import capo_medialive.types.__string


class ListInputDeviceTransfersResponse(TypedDict, closed=True):
    input_device_transfers: NotRequired[
        "capo_medialive.types.__list_of_transferring_input_device_summary.__listOfTransferringInputDeviceSummary"
    ]
    """The list of devices that you are transferring or are being transferred to you."""
    next_token: NotRequired["capo_medialive.types.__string.__string"]
    """A token to get additional list results."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListInputDeviceTransfersResponse:
    out: ListInputDeviceTransfersResponse = {}  # type: ignore[typeddict-item]
    if data.get("inputDeviceTransfers") is not None:
        import capo_medialive.types.__list_of_transferring_input_device_summary

        out["input_device_transfers"] = (
            capo_medialive.types.__list_of_transferring_input_device_summary._deserialize_json(
                data["inputDeviceTransfers"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
