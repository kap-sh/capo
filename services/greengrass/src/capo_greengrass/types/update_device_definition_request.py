"""Generated from Smithy shape ``com.amazonaws.greengrass#UpdateDeviceDefinitionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string


class UpdateDeviceDefinitionRequest(TypedDict, closed=True):
    device_definition_id: "capo_greengrass.types.__string.__string"
    """The ID of the device definition."""
    name: NotRequired["capo_greengrass.types.__string.__string"]
    """The name of the definition."""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateDeviceDefinitionRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    return out


def deserialize_json(data: dict) -> UpdateDeviceDefinitionRequest:
    out: UpdateDeviceDefinitionRequest = {}  # type: ignore[typeddict-item]
    if data.get("DeviceDefinitionId") is not None:
        out["device_definition_id"] = data["DeviceDefinitionId"]
    else:
        out["device_definition_id"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    return out
