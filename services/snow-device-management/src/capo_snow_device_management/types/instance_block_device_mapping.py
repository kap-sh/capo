"""Generated from Smithy shape ``com.amazonaws.snowdevicemanagement#InstanceBlockDeviceMapping``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_snow_device_management.types.ebs_instance_block_device


class InstanceBlockDeviceMapping(TypedDict, closed=True):
    device_name: NotRequired["str"]
    """<p>The block device name.</p>"""
    ebs: NotRequired[
        "capo_snow_device_management.types.ebs_instance_block_device.EbsInstanceBlockDevice"
    ]
    """<p>The parameters used to automatically set up Amazon Elastic Block Store (Amazon EBS) volumes when the instance is launched. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InstanceBlockDeviceMapping:
    out: InstanceBlockDeviceMapping = {}  # type: ignore[typeddict-item]
    if data.get("deviceName") is not None:
        out["device_name"] = data["deviceName"]
    if data.get("ebs") is not None:
        import capo_snow_device_management.types.ebs_instance_block_device

        out["ebs"] = (
            capo_snow_device_management.types.ebs_instance_block_device._deserialize_json(
                data["ebs"]
            )
        )
    return out
