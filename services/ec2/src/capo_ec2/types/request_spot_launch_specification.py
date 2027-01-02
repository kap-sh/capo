"""Generated from Smithy shape ``com.amazonaws.ec2#RequestSpotLaunchSpecification``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.block_device_mapping_list
    import capo_ec2.types.boolean
    import capo_ec2.types.iam_instance_profile_specification
    import capo_ec2.types.image_id
    import capo_ec2.types.instance_network_interface_specification_list
    import capo_ec2.types.instance_type
    import capo_ec2.types.kernel_id
    import capo_ec2.types.key_pair_name_with_resolver
    import capo_ec2.types.ramdisk_id
    import capo_ec2.types.request_spot_launch_specification_security_group_id_list
    import capo_ec2.types.request_spot_launch_specification_security_group_list
    import capo_ec2.types.run_instances_monitoring_enabled
    import capo_ec2.types.sensitive_user_data
    import capo_ec2.types.spot_placement
    import capo_ec2.types.string
    import capo_ec2.types.subnet_id


class RequestSpotLaunchSpecification(TypedDict, closed=True):
    security_group_ids: NotRequired[
        "capo_ec2.types.request_spot_launch_specification_security_group_id_list.RequestSpotLaunchSpecificationSecurityGroupIdList"
    ]
    """<p>The IDs of the security groups.</p>"""
    security_groups: NotRequired[
        "capo_ec2.types.request_spot_launch_specification_security_group_list.RequestSpotLaunchSpecificationSecurityGroupList"
    ]
    """<p>Not supported.</p>"""
    addressing_type: NotRequired["capo_ec2.types.string.String"]
    """<p>Deprecated.</p>"""
    block_device_mappings: NotRequired[
        "capo_ec2.types.block_device_mapping_list.BlockDeviceMappingList"
    ]
    """<p>The block device mapping entries. You can't specify both a snapshot ID and an encryption value. This is because only blank volumes can be encrypted on creation. If a snapshot is the basis for a volume, it is not blank and its encryption status is used for the volume encryption status.</p>"""
    ebs_optimized: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether the instance is optimized for EBS I/O. This optimization provides dedicated throughput to Amazon EBS and an optimized configuration stack to provide optimal EBS I/O performance. This optimization isn't available with all instance types. Additional usage charges apply when using an EBS Optimized instance.</p> <p>Default: <code>false</code> </p>"""
    iam_instance_profile: NotRequired[
        "capo_ec2.types.iam_instance_profile_specification.IamInstanceProfileSpecification"
    ]
    """<p>The IAM instance profile.</p>"""
    image_id: NotRequired["capo_ec2.types.image_id.ImageId"]
    """<p>The ID of the AMI.</p>"""
    instance_type: NotRequired["capo_ec2.types.instance_type.InstanceType"]
    """<p>The instance type. Only one instance type can be specified.</p>"""
    kernel_id: NotRequired["capo_ec2.types.kernel_id.KernelId"]
    """<p>The ID of the kernel.</p>"""
    key_name: NotRequired[
        "capo_ec2.types.key_pair_name_with_resolver.KeyPairNameWithResolver"
    ]
    """<p>The name of the key pair.</p>"""
    monitoring: NotRequired[
        "capo_ec2.types.run_instances_monitoring_enabled.RunInstancesMonitoringEnabled"
    ]
    """<p>Indicates whether basic or detailed monitoring is enabled for the instance.</p> <p>Default: Disabled</p>"""
    network_interfaces: NotRequired[
        "capo_ec2.types.instance_network_interface_specification_list.InstanceNetworkInterfaceSpecificationList"
    ]
    """<p>The network interfaces. If you specify a network interface, you must specify subnet IDs and security group IDs using the network interface.</p>"""
    placement: NotRequired["capo_ec2.types.spot_placement.SpotPlacement"]
    """<p>The placement information for the instance.</p>"""
    ramdisk_id: NotRequired["capo_ec2.types.ramdisk_id.RamdiskId"]
    """<p>The ID of the RAM disk.</p>"""
    subnet_id: NotRequired["capo_ec2.types.subnet_id.SubnetId"]
    """<p>The ID of the subnet in which to launch the instance.</p>"""
    user_data: NotRequired["capo_ec2.types.sensitive_user_data.SensitiveUserData"]
    """<p>The base64-encoded user data that instances use when starting up. User data is limited to 16 KB.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: RequestSpotLaunchSpecification, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "security_group_ids" in value:
        import capo_ec2.types.request_spot_launch_specification_security_group_id_list

        capo_ec2.types.request_spot_launch_specification_security_group_id_list._serialize_ec2_query(
            value["security_group_ids"], pairs, f"{key_prefix}SecurityGroupId"
        )
    if "security_groups" in value:
        import capo_ec2.types.request_spot_launch_specification_security_group_list

        capo_ec2.types.request_spot_launch_specification_security_group_list._serialize_ec2_query(
            value["security_groups"], pairs, f"{key_prefix}SecurityGroup"
        )
    if "addressing_type" in value:
        pairs.append((f"{key_prefix}AddressingType", str(value["addressing_type"])))
    if "block_device_mappings" in value:
        import capo_ec2.types.block_device_mapping_list

        capo_ec2.types.block_device_mapping_list._serialize_ec2_query(
            value["block_device_mappings"], pairs, f"{key_prefix}BlockDeviceMapping"
        )
    if "ebs_optimized" in value:
        pairs.append(
            (f"{key_prefix}EbsOptimized", "true" if value["ebs_optimized"] else "false")
        )
    if "iam_instance_profile" in value:
        import capo_ec2.types.iam_instance_profile_specification

        capo_ec2.types.iam_instance_profile_specification._serialize_ec2_query(
            value["iam_instance_profile"], pairs, f"{key_prefix}IamInstanceProfile"
        )
    if "image_id" in value:
        pairs.append((f"{key_prefix}ImageId", str(value["image_id"])))
    if "instance_type" in value:
        import capo_ec2.types.instance_type

        capo_ec2.types.instance_type._serialize_ec2_query(
            value["instance_type"], pairs, f"{key_prefix}InstanceType"
        )
    if "kernel_id" in value:
        pairs.append((f"{key_prefix}KernelId", str(value["kernel_id"])))
    if "key_name" in value:
        pairs.append((f"{key_prefix}KeyName", str(value["key_name"])))
    if "monitoring" in value:
        import capo_ec2.types.run_instances_monitoring_enabled

        capo_ec2.types.run_instances_monitoring_enabled._serialize_ec2_query(
            value["monitoring"], pairs, f"{key_prefix}Monitoring"
        )
    if "network_interfaces" in value:
        import capo_ec2.types.instance_network_interface_specification_list

        capo_ec2.types.instance_network_interface_specification_list._serialize_ec2_query(
            value["network_interfaces"], pairs, f"{key_prefix}NetworkInterface"
        )
    if "placement" in value:
        import capo_ec2.types.spot_placement

        capo_ec2.types.spot_placement._serialize_ec2_query(
            value["placement"], pairs, f"{key_prefix}Placement"
        )
    if "ramdisk_id" in value:
        pairs.append((f"{key_prefix}RamdiskId", str(value["ramdisk_id"])))
    if "subnet_id" in value:
        pairs.append((f"{key_prefix}SubnetId", str(value["subnet_id"])))
    if "user_data" in value:
        pairs.append((f"{key_prefix}UserData", str(value["user_data"])))


def _redact_sensitive(value: RequestSpotLaunchSpecification) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "user_data" in value:
        out["user_data"] = "*** Sensitive Data Redacted ***"
    return out
