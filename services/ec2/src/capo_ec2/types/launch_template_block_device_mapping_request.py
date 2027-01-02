"""Generated from Smithy shape ``com.amazonaws.ec2#LaunchTemplateBlockDeviceMappingRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.launch_template_ebs_block_device_request
    import capo_ec2.types.string


class LaunchTemplateBlockDeviceMappingRequest(TypedDict, closed=True):
    device_name: NotRequired["capo_ec2.types.string.String"]
    """<p>The device name (for example, /dev/sdh or xvdh).</p>"""
    virtual_name: NotRequired["capo_ec2.types.string.String"]
    """<p>The virtual device name (ephemeralN). Instance store volumes are numbered starting from 0. An instance type with 2 available instance store volumes can specify mappings for ephemeral0 and ephemeral1. The number of available instance store volumes depends on the instance type. After you connect to the instance, you must mount the volume.</p>"""
    ebs: NotRequired[
        "capo_ec2.types.launch_template_ebs_block_device_request.LaunchTemplateEbsBlockDeviceRequest"
    ]
    """<p>Parameters used to automatically set up EBS volumes when the instance is launched.</p>"""
    no_device: NotRequired["capo_ec2.types.string.String"]
    """<p>To omit the device from the block device mapping, specify an empty string.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: LaunchTemplateBlockDeviceMappingRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "device_name" in value:
        pairs.append((f"{key_prefix}DeviceName", str(value["device_name"])))
    if "virtual_name" in value:
        pairs.append((f"{key_prefix}VirtualName", str(value["virtual_name"])))
    if "ebs" in value:
        import capo_ec2.types.launch_template_ebs_block_device_request

        capo_ec2.types.launch_template_ebs_block_device_request._serialize_ec2_query(
            value["ebs"], pairs, f"{key_prefix}Ebs"
        )
    if "no_device" in value:
        pairs.append((f"{key_prefix}NoDevice", str(value["no_device"])))
