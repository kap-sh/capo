"""Generated from Smithy shape ``com.amazonaws.greengrassv2#DisassociateClientDeviceFromCoreDeviceErrorEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrassv2.types.io_t_thing_name
    import capo_greengrassv2.types.non_empty_string


class DisassociateClientDeviceFromCoreDeviceErrorEntry(TypedDict, closed=True):
    thing_name: NotRequired["capo_greengrassv2.types.io_t_thing_name.IoTThingName"]
    """<p>The name of the IoT thing whose disassociate request failed.</p>"""
    code: NotRequired["capo_greengrassv2.types.non_empty_string.NonEmptyString"]
    """<p>The error code for the request.</p>"""
    message: NotRequired["capo_greengrassv2.types.non_empty_string.NonEmptyString"]
    """<p>A message that provides additional information about the error.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DisassociateClientDeviceFromCoreDeviceErrorEntry:
    out: DisassociateClientDeviceFromCoreDeviceErrorEntry = {}  # type: ignore[typeddict-item]
    if data.get("thingName") is not None:
        out["thing_name"] = data["thingName"]
    if data.get("code") is not None:
        out["code"] = data["code"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
