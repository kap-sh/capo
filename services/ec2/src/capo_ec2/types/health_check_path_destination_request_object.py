"""Generated from Smithy shape ``com.amazonaws.ec2#HealthCheckPathDestinationRequestObject``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.security_group_id
    import capo_ec2.types.subnet_id


class HealthCheckPathDestinationRequestObject(TypedDict, closed=True):
    subnet_id: NotRequired["capo_ec2.types.subnet_id.SubnetId"]
    """<p>The ID of the subnet for the destination.</p>"""
    security_group_id: NotRequired["capo_ec2.types.security_group_id.SecurityGroupId"]
    """<p>The ID of the security group for the destination.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: HealthCheckPathDestinationRequestObject,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "subnet_id" in value:
        pairs.append((f"{key_prefix}SubnetId", str(value["subnet_id"])))
    if "security_group_id" in value:
        pairs.append((f"{key_prefix}SecurityGroupId", str(value["security_group_id"])))
