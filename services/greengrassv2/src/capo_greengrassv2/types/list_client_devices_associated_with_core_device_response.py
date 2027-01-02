"""Generated from Smithy shape ``com.amazonaws.greengrassv2#ListClientDevicesAssociatedWithCoreDeviceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrassv2.types.associated_client_device_list
    import capo_greengrassv2.types.next_token_string


class ListClientDevicesAssociatedWithCoreDeviceResponse(TypedDict, closed=True):
    associated_client_devices: NotRequired[
        "capo_greengrassv2.types.associated_client_device_list.AssociatedClientDeviceList"
    ]
    """<p>A list that describes the client devices that are associated with the core device.</p>"""
    next_token: NotRequired["capo_greengrassv2.types.next_token_string.NextTokenString"]
    """<p>The token for the next set of results, or null if there are no additional results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListClientDevicesAssociatedWithCoreDeviceResponse:
    out: ListClientDevicesAssociatedWithCoreDeviceResponse = {}  # type: ignore[typeddict-item]
    if data.get("associatedClientDevices") is not None:
        import capo_greengrassv2.types.associated_client_device_list

        out["associated_client_devices"] = (
            capo_greengrassv2.types.associated_client_device_list._deserialize_json(
                data["associatedClientDevices"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
