"""Generated from Smithy shape ``com.amazonaws.ec2#AttachClassicLinkVpcRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.group_id_string_list
    import capo_ec2.types.instance_id
    import capo_ec2.types.vpc_id


class AttachClassicLinkVpcRequest(TypedDict, closed=True):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    instance_id: NotRequired["capo_ec2.types.instance_id.InstanceId"]
    """<p>The ID of the EC2-Classic instance.</p>"""
    vpc_id: NotRequired["capo_ec2.types.vpc_id.VpcId"]
    """<p>The ID of the ClassicLink-enabled VPC.</p>"""
    groups: NotRequired["capo_ec2.types.group_id_string_list.GroupIdStringList"]
    """<p>The IDs of the security groups. You cannot specify security groups from a different VPC.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: AttachClassicLinkVpcRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "instance_id" in value:
        pairs.append((f"{key_prefix}InstanceId", str(value["instance_id"])))
    if "vpc_id" in value:
        pairs.append((f"{key_prefix}VpcId", str(value["vpc_id"])))
    if "groups" in value:
        import capo_ec2.types.group_id_string_list

        capo_ec2.types.group_id_string_list._serialize_ec2_query(
            value["groups"], pairs, f"{key_prefix}SecurityGroupId"
        )
