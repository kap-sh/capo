"""Generated from Smithy shape ``com.amazonaws.devicefarm#ListDeviceInstancesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.device_instances
    import capo_device_farm.types.pagination_token


class ListDeviceInstancesResult(TypedDict, closed=True):
    device_instances: NotRequired[
        "capo_device_farm.types.device_instances.DeviceInstances"
    ]
    """<p>An object that contains information about your device instances.</p>"""
    next_token: NotRequired["capo_device_farm.types.pagination_token.PaginationToken"]
    """<p>An identifier that can be used in the next call to this operation to return the next set of items in the list.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListDeviceInstancesResult:
    out: ListDeviceInstancesResult = {}  # type: ignore[typeddict-item]
    if data.get("deviceInstances") is not None:
        import capo_device_farm.types.device_instances

        out["device_instances"] = (
            capo_device_farm.types.device_instances._deserialize_aws_json_1_1(
                data["deviceInstances"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
