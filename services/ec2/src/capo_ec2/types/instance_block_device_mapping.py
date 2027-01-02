"""Generated from Smithy shape ``com.amazonaws.ec2#InstanceBlockDeviceMapping``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ebs_instance_block_device
    import capo_ec2.types.string


class InstanceBlockDeviceMapping(TypedDict, closed=True):
    device_name: NotRequired["capo_ec2.types.string.String"]
    """<p>The device name.</p>"""
    ebs: NotRequired["capo_ec2.types.ebs_instance_block_device.EbsInstanceBlockDevice"]
    """<p>Parameters used to automatically set up EBS volumes when the instance is launched.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> InstanceBlockDeviceMapping:
    out: InstanceBlockDeviceMapping = {}  # type: ignore[typeddict-item]
    child_device_name = el.find("deviceName")
    if child_device_name is not None:
        out["device_name"] = str(child_device_name.text or "")
    child_ebs = el.find("ebs")
    if child_ebs is not None:
        import capo_ec2.types.ebs_instance_block_device

        out["ebs"] = capo_ec2.types.ebs_instance_block_device._deserialize_ec2_query(
            child_ebs
        )
    return out
