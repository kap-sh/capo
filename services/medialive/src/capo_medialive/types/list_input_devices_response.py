"""Generated from Smithy shape ``com.amazonaws.medialive#ListInputDevicesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of_input_device_summary
    import capo_medialive.types.__string


class ListInputDevicesResponse(TypedDict, closed=True):
    input_devices: NotRequired[
        "capo_medialive.types.__list_of_input_device_summary.__listOfInputDeviceSummary"
    ]
    """The list of input devices."""
    next_token: NotRequired["capo_medialive.types.__string.__string"]
    """A token to get additional list results."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListInputDevicesResponse:
    out: ListInputDevicesResponse = {}  # type: ignore[typeddict-item]
    if data.get("inputDevices") is not None:
        import capo_medialive.types.__list_of_input_device_summary

        out["input_devices"] = (
            capo_medialive.types.__list_of_input_device_summary._deserialize_json(
                data["inputDevices"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
