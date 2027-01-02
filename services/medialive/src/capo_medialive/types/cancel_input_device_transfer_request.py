"""Generated from Smithy shape ``com.amazonaws.medialive#CancelInputDeviceTransferRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string


class CancelInputDeviceTransferRequest(TypedDict, closed=True):
    input_device_id: "capo_medialive.types.__string.__string"
    """The unique ID of the input device to cancel. For example, hd-123456789abcdef."""


# --- restJson1 ser/de ---
def _serialize_json(value: CancelInputDeviceTransferRequest) -> dict:
    out: dict = {}
    return out
