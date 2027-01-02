"""Generated from Smithy shape ``com.amazonaws.greengrass#DeviceDefinitionVersion``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__list_of_device


class DeviceDefinitionVersion(TypedDict, closed=True):
    devices: NotRequired["capo_greengrass.types.__list_of_device.__listOfDevice"]
    """A list of devices in the definition version."""


# --- restJson1 ser/de ---
def _serialize_json(value: DeviceDefinitionVersion) -> dict:
    out: dict = {}
    if "devices" in value:
        import capo_greengrass.types.__list_of_device

        out["Devices"] = capo_greengrass.types.__list_of_device._serialize_json(
            value["devices"]
        )
    return out


def _deserialize_json(data: dict) -> DeviceDefinitionVersion:
    out: DeviceDefinitionVersion = {}  # type: ignore[typeddict-item]
    if data.get("Devices") is not None:
        import capo_greengrass.types.__list_of_device

        out["devices"] = capo_greengrass.types.__list_of_device._deserialize_json(
            data["Devices"]
        )
    return out
