"""Generated from Smithy shape ``com.amazonaws.ec2#LaunchTemplateBlockDeviceMapping``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.launch_template_ebs_block_device
    import capo_ec2.types.string


class LaunchTemplateBlockDeviceMapping(TypedDict, closed=True):
    device_name: NotRequired["capo_ec2.types.string.String"]
    """<p>The device name.</p>"""
    virtual_name: NotRequired["capo_ec2.types.string.String"]
    """<p>The virtual device name (ephemeralN).</p>"""
    ebs: NotRequired[
        "capo_ec2.types.launch_template_ebs_block_device.LaunchTemplateEbsBlockDevice"
    ]
    """<p>Information about the block device for an EBS volume.</p>"""
    no_device: NotRequired["capo_ec2.types.string.String"]
    """<p>To omit the device from the block device mapping, specify an empty string.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> LaunchTemplateBlockDeviceMapping:
    out: LaunchTemplateBlockDeviceMapping = {}  # type: ignore[typeddict-item]
    child_device_name = el.find("deviceName")
    if child_device_name is not None:
        out["device_name"] = str(child_device_name.text or "")
    child_virtual_name = el.find("virtualName")
    if child_virtual_name is not None:
        out["virtual_name"] = str(child_virtual_name.text or "")
    child_ebs = el.find("ebs")
    if child_ebs is not None:
        import capo_ec2.types.launch_template_ebs_block_device

        out["ebs"] = (
            capo_ec2.types.launch_template_ebs_block_device._deserialize_ec2_query(
                child_ebs
            )
        )
    child_no_device = el.find("noDevice")
    if child_no_device is not None:
        out["no_device"] = str(child_no_device.text or "")
    return out
