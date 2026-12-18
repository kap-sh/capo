"""Generated from Smithy shape ``com.amazonaws.snowdevicemanagement#ListDeviceResourcesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_snow_device_management.types.managed_device_id
    import capo_snow_device_management.types.max_results
    import capo_snow_device_management.types.next_token


class ListDeviceResourcesInput(TypedDict, closed=True):
    managed_device_id: (
        "capo_snow_device_management.types.managed_device_id.ManagedDeviceId"
    )
    """<p>The ID of the managed device that you are listing the resources of.</p>"""
    type: NotRequired["str"]
    """<p>A structure used to filter the results by type of resource.</p>"""
    max_results: NotRequired["capo_snow_device_management.types.max_results.MaxResults"]
    """<p>The maximum number of resources per page.</p>"""
    next_token: NotRequired["capo_snow_device_management.types.next_token.NextToken"]
    """<p>A pagination token to continue to the next page of results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListDeviceResourcesInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListDeviceResourcesInput:
    out: ListDeviceResourcesInput = {}  # type: ignore[typeddict-item]
    if data.get("managedDeviceId") is not None:
        out["managed_device_id"] = data["managedDeviceId"]
    else:
        out["managed_device_id"] = ""
    if data.get("type") is not None:
        out["type"] = data["type"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
