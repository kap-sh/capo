"""Generated from Smithy shape ``com.amazonaws.greengrassv2#GetConnectivityInfoRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_greengrassv2.types.core_device_thing_name


class GetConnectivityInfoRequest(TypedDict, closed=True):
    thing_name: "capo_greengrassv2.types.core_device_thing_name.CoreDeviceThingName"
    """<p>The name of the core device. This is also the name of the IoT thing.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetConnectivityInfoRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetConnectivityInfoRequest:
    out: GetConnectivityInfoRequest = {}  # type: ignore[typeddict-item]
    if data.get("thingName") is not None:
        out["thing_name"] = data["thingName"]
    else:
        out["thing_name"] = ""
    return out
