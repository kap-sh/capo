"""Generated from Smithy shape ``com.amazonaws.snowdevicemanagement#Instance``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_snow_device_management.types.cpu_options
    import capo_snow_device_management.types.instance_block_device_mapping_list
    import capo_snow_device_management.types.instance_state
    import capo_snow_device_management.types.security_group_identifier_list


class Instance(TypedDict, closed=True):
    image_id: NotRequired["str"]
    """<p>The ID of the AMI used to launch the instance.</p>"""
    ami_launch_index: NotRequired["int"]
    """<p>The Amazon Machine Image (AMI) launch index, which you can use to find this instance in the launch group. </p>"""
    instance_id: NotRequired["str"]
    """<p>The ID of the instance.</p>"""
    state: NotRequired["capo_snow_device_management.types.instance_state.InstanceState"]
    instance_type: NotRequired["str"]
    """<p>The instance type.</p>"""
    private_ip_address: NotRequired["str"]
    """<p>The private IPv4 address assigned to the instance.</p>"""
    public_ip_address: NotRequired["str"]
    """<p>The public IPv4 address assigned to the instance.</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>When the instance was created.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>When the instance was last updated.</p>"""
    block_device_mappings: NotRequired[
        "capo_snow_device_management.types.instance_block_device_mapping_list.InstanceBlockDeviceMappingList"
    ]
    """<p>Any block device mapping entries for the instance.</p>"""
    security_groups: NotRequired[
        "capo_snow_device_management.types.security_group_identifier_list.SecurityGroupIdentifierList"
    ]
    """<p>The security groups for the instance.</p>"""
    cpu_options: NotRequired["capo_snow_device_management.types.cpu_options.CpuOptions"]
    """<p>The CPU options for the instance.</p>"""
    root_device_name: NotRequired["str"]
    """<p>The device name of the root device volume (for example, <code>/dev/sda1</code>). </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Instance:
    out: Instance = {}  # type: ignore[typeddict-item]
    if data.get("imageId") is not None:
        out["image_id"] = data["imageId"]
    if data.get("amiLaunchIndex") is not None:
        out["ami_launch_index"] = data["amiLaunchIndex"]
    if data.get("instanceId") is not None:
        out["instance_id"] = data["instanceId"]
    if data.get("state") is not None:
        import capo_snow_device_management.types.instance_state

        out["state"] = (
            capo_snow_device_management.types.instance_state._deserialize_json(
                data["state"]
            )
        )
    if data.get("instanceType") is not None:
        out["instance_type"] = data["instanceType"]
    if data.get("privateIpAddress") is not None:
        out["private_ip_address"] = data["privateIpAddress"]
    if data.get("publicIpAddress") is not None:
        out["public_ip_address"] = data["publicIpAddress"]
    if data.get("createdAt") is not None:
        import capo_snow_device_management.types._prelude.timestamp

        out["created_at"] = (
            capo_snow_device_management.types._prelude.timestamp._deserialize_json(
                data["createdAt"]
            )
        )
    if data.get("updatedAt") is not None:
        import capo_snow_device_management.types._prelude.timestamp

        out["updated_at"] = (
            capo_snow_device_management.types._prelude.timestamp._deserialize_json(
                data["updatedAt"]
            )
        )
    if data.get("blockDeviceMappings") is not None:
        import capo_snow_device_management.types.instance_block_device_mapping_list

        out["block_device_mappings"] = (
            capo_snow_device_management.types.instance_block_device_mapping_list._deserialize_json(
                data["blockDeviceMappings"]
            )
        )
    if data.get("securityGroups") is not None:
        import capo_snow_device_management.types.security_group_identifier_list

        out["security_groups"] = (
            capo_snow_device_management.types.security_group_identifier_list._deserialize_json(
                data["securityGroups"]
            )
        )
    if data.get("cpuOptions") is not None:
        import capo_snow_device_management.types.cpu_options

        out["cpu_options"] = (
            capo_snow_device_management.types.cpu_options._deserialize_json(
                data["cpuOptions"]
            )
        )
    if data.get("rootDeviceName") is not None:
        out["root_device_name"] = data["rootDeviceName"]
    return out
