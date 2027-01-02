"""Generated from Smithy shape ``com.amazonaws.ec2#LaunchTemplateSecondaryInterfaceIpv6AddressRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.string


class LaunchTemplateSecondaryInterfaceIpv6AddressRequest(TypedDict, closed=True):
    ipv6_address: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv6 address.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: LaunchTemplateSecondaryInterfaceIpv6AddressRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "ipv6_address" in value:
        pairs.append((f"{key_prefix}Ipv6Address", str(value["ipv6_address"])))
