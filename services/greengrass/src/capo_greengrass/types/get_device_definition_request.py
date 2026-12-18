"""Generated from Smithy shape ``com.amazonaws.greengrass#GetDeviceDefinitionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string


class GetDeviceDefinitionRequest(TypedDict, closed=True):
    device_definition_id: "capo_greengrass.types.__string.__string"
    """The ID of the device definition."""


# --- restJson1 ser/de ---
def serialize_json(value: GetDeviceDefinitionRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetDeviceDefinitionRequest:
    out: GetDeviceDefinitionRequest = {}  # type: ignore[typeddict-item]
    if data.get("DeviceDefinitionId") is not None:
        out["device_definition_id"] = data["DeviceDefinitionId"]
    else:
        out["device_definition_id"] = ""
    return out
