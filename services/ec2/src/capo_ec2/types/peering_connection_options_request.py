"""Generated from Smithy shape ``com.amazonaws.ec2#PeeringConnectionOptionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.multipath_resilience_mode


class PeeringConnectionOptionsRequest(TypedDict, closed=True):
    allow_dns_resolution_from_remote_vpc: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>If true, enables a local VPC to resolve public DNS hostnames to private IP addresses when queried from instances in the peer VPC.</p>"""
    allow_egress_from_local_classic_link_to_remote_vpc: NotRequired[
        "capo_ec2.types.boolean.Boolean"
    ]
    """<p>Deprecated.</p>"""
    allow_egress_from_local_vpc_to_remote_classic_link: NotRequired[
        "capo_ec2.types.boolean.Boolean"
    ]
    """<p>Deprecated.</p>"""
    allow_multipath_resilience: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Specifies whether you allow multipath resilience for this side of the VPC peering connection. Multipath resilience is supported only for inter-Region VPC peering connections between supported Regions. It takes effect only when both the requester and the accepter allow it. If you don't specify this parameter, the current setting doesn't change.</p>"""
    multipath_resilience_mode: NotRequired[
        "capo_ec2.types.multipath_resilience_mode.MultipathResilienceMode"
    ]
    """<p>The multipath resilience mode. You can specify this parameter only if <code>AllowMultipathResilience</code> is <code>true</code>.</p> <p>The following value is valid:</p> <ul> <li> <p> <code>always-on</code> – Replicates traffic across multiple network paths while multipath resilience is in effect.</p> </li> </ul> <p>If <code>AllowMultipathResilience</code> is <code>true</code> and you don't specify a mode, the default is <code>always-on</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: PeeringConnectionOptionsRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "allow_dns_resolution_from_remote_vpc" in value:
        pairs.append(
            (
                f"{key_prefix}AllowDnsResolutionFromRemoteVpc",
                "true" if value["allow_dns_resolution_from_remote_vpc"] else "false",
            )
        )
    if "allow_egress_from_local_classic_link_to_remote_vpc" in value:
        pairs.append(
            (
                f"{key_prefix}AllowEgressFromLocalClassicLinkToRemoteVpc",
                "true"
                if value["allow_egress_from_local_classic_link_to_remote_vpc"]
                else "false",
            )
        )
    if "allow_egress_from_local_vpc_to_remote_classic_link" in value:
        pairs.append(
            (
                f"{key_prefix}AllowEgressFromLocalVpcToRemoteClassicLink",
                "true"
                if value["allow_egress_from_local_vpc_to_remote_classic_link"]
                else "false",
            )
        )
    if "allow_multipath_resilience" in value:
        pairs.append(
            (
                f"{key_prefix}AllowMultipathResilience",
                "true" if value["allow_multipath_resilience"] else "false",
            )
        )
    if "multipath_resilience_mode" in value:
        import capo_ec2.types.multipath_resilience_mode

        capo_ec2.types.multipath_resilience_mode._serialize_ec2_query(
            value["multipath_resilience_mode"],
            pairs,
            f"{key_prefix}MultipathResilienceMode",
        )
