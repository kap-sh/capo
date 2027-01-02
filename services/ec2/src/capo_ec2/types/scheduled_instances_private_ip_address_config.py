"""Generated from Smithy shape ``com.amazonaws.ec2#ScheduledInstancesPrivateIpAddressConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.string


class ScheduledInstancesPrivateIpAddressConfig(TypedDict, closed=True):
    primary: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether this is a primary IPv4 address. Otherwise, this is a secondary IPv4 address.</p>"""
    private_ip_address: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv4 address.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ScheduledInstancesPrivateIpAddressConfig,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "primary" in value:
        pairs.append((f"{key_prefix}Primary", "true" if value["primary"] else "false"))
    if "private_ip_address" in value:
        pairs.append(
            (f"{key_prefix}PrivateIpAddress", str(value["private_ip_address"]))
        )
