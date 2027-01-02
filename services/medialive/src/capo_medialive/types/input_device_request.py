"""Generated from Smithy shape ``com.amazonaws.medialive#InputDeviceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string


class InputDeviceRequest(TypedDict, closed=True):
    id: NotRequired["capo_medialive.types.__string.__string"]
    """The unique ID for the device."""


# --- restJson1 ser/de ---
def _serialize_json(value: InputDeviceRequest) -> dict:
    out: dict = {}
    if "id" in value:
        out["id"] = value["id"]
    return out
