"""Generated from Smithy shape ``com.amazonaws.ec2#ImportInstanceLaunchSpecification``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.architecture_values
    import capo_ec2.types.boolean
    import capo_ec2.types.instance_type
    import capo_ec2.types.placement
    import capo_ec2.types.security_group_id_string_list
    import capo_ec2.types.security_group_string_list
    import capo_ec2.types.shutdown_behavior
    import capo_ec2.types.string
    import capo_ec2.types.subnet_id
    import capo_ec2.types.user_data


class ImportInstanceLaunchSpecification(TypedDict, closed=True):
    architecture: NotRequired["capo_ec2.types.architecture_values.ArchitectureValues"]
    """<p>The architecture of the instance.</p>"""
    group_names: NotRequired[
        "capo_ec2.types.security_group_string_list.SecurityGroupStringList"
    ]
    """<p>The security group names.</p>"""
    group_ids: NotRequired[
        "capo_ec2.types.security_group_id_string_list.SecurityGroupIdStringList"
    ]
    """<p>The security group IDs.</p>"""
    additional_info: NotRequired["capo_ec2.types.string.String"]
    """<p>Reserved.</p>"""
    user_data: NotRequired["capo_ec2.types.user_data.UserData"]
    """<p>The Base64-encoded user data to make available to the instance.</p>"""
    instance_type: NotRequired["capo_ec2.types.instance_type.InstanceType"]
    """<p>The instance type. For more information about the instance types that you can import, see <a href="https://docs.aws.amazon.com/vm-import/latest/userguide/vmie_prereqs.html#vmimport-instance-types">Instance Types</a> in the VM Import/Export User Guide.</p>"""
    placement: NotRequired["capo_ec2.types.placement.Placement"]
    """<p>The placement information for the instance.</p>"""
    monitoring: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether monitoring is enabled.</p>"""
    subnet_id: NotRequired["capo_ec2.types.subnet_id.SubnetId"]
    """<p>[EC2-VPC] The ID of the subnet in which to launch the instance.</p>"""
    instance_initiated_shutdown_behavior: NotRequired[
        "capo_ec2.types.shutdown_behavior.ShutdownBehavior"
    ]
    """<p>Indicates whether an instance stops or terminates when you initiate shutdown from the instance (using the operating system command for system shutdown).</p>"""
    private_ip_address: NotRequired["capo_ec2.types.string.String"]
    """<p>[EC2-VPC] An available IP address from the IP address range of the subnet.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ImportInstanceLaunchSpecification, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "architecture" in value:
        import capo_ec2.types.architecture_values

        capo_ec2.types.architecture_values._serialize_ec2_query(
            value["architecture"], pairs, f"{key_prefix}Architecture"
        )
    if "group_names" in value:
        import capo_ec2.types.security_group_string_list

        capo_ec2.types.security_group_string_list._serialize_ec2_query(
            value["group_names"], pairs, f"{key_prefix}GroupName"
        )
    if "group_ids" in value:
        import capo_ec2.types.security_group_id_string_list

        capo_ec2.types.security_group_id_string_list._serialize_ec2_query(
            value["group_ids"], pairs, f"{key_prefix}GroupId"
        )
    if "additional_info" in value:
        pairs.append((f"{key_prefix}AdditionalInfo", str(value["additional_info"])))
    if "user_data" in value:
        import capo_ec2.types.user_data

        capo_ec2.types.user_data._serialize_ec2_query(
            value["user_data"], pairs, f"{key_prefix}UserData"
        )
    if "instance_type" in value:
        import capo_ec2.types.instance_type

        capo_ec2.types.instance_type._serialize_ec2_query(
            value["instance_type"], pairs, f"{key_prefix}InstanceType"
        )
    if "placement" in value:
        import capo_ec2.types.placement

        capo_ec2.types.placement._serialize_ec2_query(
            value["placement"], pairs, f"{key_prefix}Placement"
        )
    if "monitoring" in value:
        pairs.append(
            (f"{key_prefix}Monitoring", "true" if value["monitoring"] else "false")
        )
    if "subnet_id" in value:
        pairs.append((f"{key_prefix}SubnetId", str(value["subnet_id"])))
    if "instance_initiated_shutdown_behavior" in value:
        import capo_ec2.types.shutdown_behavior

        capo_ec2.types.shutdown_behavior._serialize_ec2_query(
            value["instance_initiated_shutdown_behavior"],
            pairs,
            f"{key_prefix}InstanceInitiatedShutdownBehavior",
        )
    if "private_ip_address" in value:
        pairs.append(
            (f"{key_prefix}PrivateIpAddress", str(value["private_ip_address"]))
        )


def _redact_sensitive(value: ImportInstanceLaunchSpecification) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "user_data" in value:
        out["user_data"] = "*** Sensitive Data Redacted ***"
    return out
