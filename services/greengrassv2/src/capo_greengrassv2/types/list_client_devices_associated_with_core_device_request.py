"""Generated from Smithy shape ``com.amazonaws.greengrassv2#ListClientDevicesAssociatedWithCoreDeviceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrassv2.types.default_max_results
    import capo_greengrassv2.types.io_t_thing_name
    import capo_greengrassv2.types.next_token_string


class ListClientDevicesAssociatedWithCoreDeviceRequest(TypedDict, closed=True):
    core_device_thing_name: "capo_greengrassv2.types.io_t_thing_name.IoTThingName"
    """<p>The name of the core device. This is also the name of the IoT thing.</p>"""
    max_results: NotRequired[
        "capo_greengrassv2.types.default_max_results.DefaultMaxResults"
    ]
    """<p>The maximum number of results to be returned per paginated request.</p>"""
    next_token: NotRequired["capo_greengrassv2.types.next_token_string.NextTokenString"]
    """<p>The token to be used for the next set of paginated results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListClientDevicesAssociatedWithCoreDeviceRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListClientDevicesAssociatedWithCoreDeviceRequest:
    out: ListClientDevicesAssociatedWithCoreDeviceRequest = {}  # type: ignore[typeddict-item]
    if data.get("coreDeviceThingName") is not None:
        out["core_device_thing_name"] = data["coreDeviceThingName"]
    else:
        out["core_device_thing_name"] = ""
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
