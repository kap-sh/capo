"""Generated from Smithy shape ``com.amazonaws.snowdevicemanagement#DescribeDeviceEc2Input``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_snow_device_management.types.instance_ids_list
    import capo_snow_device_management.types.managed_device_id


class DescribeDeviceEc2Input(TypedDict, closed=True):
    managed_device_id: (
        "capo_snow_device_management.types.managed_device_id.ManagedDeviceId"
    )
    """<p>The ID of the managed device.</p>"""
    instance_ids: "capo_snow_device_management.types.instance_ids_list.InstanceIdsList"
    """<p>A list of instance IDs associated with the managed device.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeDeviceEc2Input) -> dict:
    out: dict = {}
    import capo_snow_device_management.types.instance_ids_list

    out["instanceIds"] = (
        capo_snow_device_management.types.instance_ids_list._serialize_json(
            value["instance_ids"]
        )
    )
    return out
