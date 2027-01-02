"""Generated from Smithy shape ``com.amazonaws.devicefarm#ListDevicePoolsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.device_pools
    import capo_device_farm.types.pagination_token


class ListDevicePoolsResult(TypedDict, closed=True):
    device_pools: NotRequired["capo_device_farm.types.device_pools.DevicePools"]
    """<p>Information about the device pools.</p>"""
    next_token: NotRequired["capo_device_farm.types.pagination_token.PaginationToken"]
    """<p>If the number of items that are returned is significantly large, this is an identifier that is also returned. It can be used in a subsequent call to this operation to return the next set of items in the list.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListDevicePoolsResult:
    out: ListDevicePoolsResult = {}  # type: ignore[typeddict-item]
    if data.get("devicePools") is not None:
        import capo_device_farm.types.device_pools

        out["device_pools"] = (
            capo_device_farm.types.device_pools._deserialize_aws_json_1_1(
                data["devicePools"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
