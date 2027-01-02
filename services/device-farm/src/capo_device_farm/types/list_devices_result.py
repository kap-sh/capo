"""Generated from Smithy shape ``com.amazonaws.devicefarm#ListDevicesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.devices
    import capo_device_farm.types.pagination_token


class ListDevicesResult(TypedDict, closed=True):
    devices: NotRequired["capo_device_farm.types.devices.Devices"]
    """<p>Information about the devices.</p>"""
    next_token: NotRequired["capo_device_farm.types.pagination_token.PaginationToken"]
    """<p>If the number of items that are returned is significantly large, this is an identifier that is also returned. It can be used in a subsequent call to this operation to return the next set of items in the list.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListDevicesResult:
    out: ListDevicesResult = {}  # type: ignore[typeddict-item]
    if data.get("devices") is not None:
        import capo_device_farm.types.devices

        out["devices"] = capo_device_farm.types.devices._deserialize_aws_json_1_1(
            data["devices"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
