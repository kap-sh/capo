"""Generated from Smithy shape ``com.amazonaws.ec2#RevokeSecurityGroupEgressRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.integer
    import capo_ec2.types.ip_permission_list
    import capo_ec2.types.security_group_id
    import capo_ec2.types.security_group_rule_id_list
    import capo_ec2.types.string


class RevokeSecurityGroupEgressRequest(TypedDict, closed=True):
    security_group_rule_ids: NotRequired[
        "capo_ec2.types.security_group_rule_id_list.SecurityGroupRuleIdList"
    ]
    """<p>The IDs of the security group rules.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    group_id: NotRequired["capo_ec2.types.security_group_id.SecurityGroupId"]
    """<p>The ID of the security group.</p>"""
    source_security_group_name: NotRequired["capo_ec2.types.string.String"]
    """<p>Not supported. Use a set of IP permissions to specify a destination security group.</p>"""
    source_security_group_owner_id: NotRequired["capo_ec2.types.string.String"]
    """<p>Not supported. Use a set of IP permissions to specify a destination security group.</p>"""
    ip_protocol: NotRequired["capo_ec2.types.string.String"]
    """<p>Not supported. Use a set of IP permissions to specify the protocol name or number.</p>"""
    from_port: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>Not supported. Use a set of IP permissions to specify the port.</p>"""
    to_port: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>Not supported. Use a set of IP permissions to specify the port.</p>"""
    cidr_ip: NotRequired["capo_ec2.types.string.String"]
    """<p>Not supported. Use a set of IP permissions to specify the CIDR.</p>"""
    ip_permissions: NotRequired["capo_ec2.types.ip_permission_list.IpPermissionList"]
    """<p>The sets of IP permissions. You can't specify a destination security group and a CIDR IP address range in the same set of permissions.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: RevokeSecurityGroupEgressRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "security_group_rule_ids" in value:
        import capo_ec2.types.security_group_rule_id_list

        capo_ec2.types.security_group_rule_id_list._serialize_ec2_query(
            value["security_group_rule_ids"], pairs, f"{key_prefix}SecurityGroupRuleId"
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "group_id" in value:
        pairs.append((f"{key_prefix}GroupId", str(value["group_id"])))
    if "source_security_group_name" in value:
        pairs.append(
            (
                f"{key_prefix}SourceSecurityGroupName",
                str(value["source_security_group_name"]),
            )
        )
    if "source_security_group_owner_id" in value:
        pairs.append(
            (
                f"{key_prefix}SourceSecurityGroupOwnerId",
                str(value["source_security_group_owner_id"]),
            )
        )
    if "ip_protocol" in value:
        pairs.append((f"{key_prefix}IpProtocol", str(value["ip_protocol"])))
    if "from_port" in value:
        pairs.append((f"{key_prefix}FromPort", str(value["from_port"])))
    if "to_port" in value:
        pairs.append((f"{key_prefix}ToPort", str(value["to_port"])))
    if "cidr_ip" in value:
        pairs.append((f"{key_prefix}CidrIp", str(value["cidr_ip"])))
    if "ip_permissions" in value:
        import capo_ec2.types.ip_permission_list

        capo_ec2.types.ip_permission_list._serialize_ec2_query(
            value["ip_permissions"], pairs, f"{key_prefix}IpPermissions"
        )
