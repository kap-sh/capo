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
def _serialize_json(value: UpdateDeviceDefinitionRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    return out
