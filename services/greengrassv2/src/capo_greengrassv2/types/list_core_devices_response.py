"""Generated from Smithy shape ``com.amazonaws.greengrassv2#ListCoreDevicesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrassv2.types.core_devices_list
    import capo_greengrassv2.types.next_token_string


class ListCoreDevicesResponse(TypedDict, closed=True):
    core_devices: NotRequired[
        "capo_greengrassv2.types.core_devices_list.CoreDevicesList"
    ]
    """<p>A list that summarizes each core device.</p>"""
    next_token: NotRequired["capo_greengrassv2.types.next_token_string.NextTokenString"]
    """<p>The token for the next set of results, or null if there are no additional results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListCoreDevicesResponse:
    out: ListCoreDevicesResponse = {}  # type: ignore[typeddict-item]
    if data.get("coreDevices") is not None:
        import capo_greengrassv2.types.core_devices_list

        out["core_devices"] = (
            capo_greengrassv2.types.core_devices_list._deserialize_json(
                data["coreDevices"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
