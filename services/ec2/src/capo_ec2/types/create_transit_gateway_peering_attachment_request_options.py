"""Generated from Smithy shape ``com.amazonaws.ec2#CreateTransitGatewayPeeringAttachmentRequestOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.dynamic_routing_value
    import capo_ec2.types.transit_gateway_peering_attachment_multipath_resilience_mode


class CreateTransitGatewayPeeringAttachmentRequestOptions(TypedDict, closed=True):
    dynamic_routing: NotRequired[
        "capo_ec2.types.dynamic_routing_value.DynamicRoutingValue"
    ]
    """<p>Indicates whether dynamic routing is enabled or disabled.</p>"""
    allow_multipath_resilience: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Specifies whether you allow multipath resilience for the requester side of the transit gateway peering attachment. Multipath resilience is supported only for inter-Region transit gateway peering attachments between supported Regions. It takes effect only when both the requester and the accepter allow it. If you don't specify this parameter, the default is <code>false</code>.</p>"""
    multipath_resilience_mode: NotRequired[
        "capo_ec2.types.transit_gateway_peering_attachment_multipath_resilience_mode.TransitGatewayPeeringAttachmentMultipathResilienceMode"
    ]
    """<p>The multipath resilience mode. You can specify this parameter only if <code>AllowMultipathResilience</code> is <code>true</code>.</p> <p>The following value is valid:</p> <ul> <li> <p> <code>always-on</code> – Replicates traffic across multiple network paths while multipath resilience is in effect.</p> </li> </ul> <p>If <code>AllowMultipathResilience</code> is <code>true</code> and you don't specify a mode, the default is <code>always-on</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: CreateTransitGatewayPeeringAttachmentRequestOptions,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dynamic_routing" in value:
        import capo_ec2.types.dynamic_routing_value

        capo_ec2.types.dynamic_routing_value._serialize_ec2_query(
            value["dynamic_routing"], pairs, f"{key_prefix}DynamicRouting"
        )
    if "allow_multipath_resilience" in value:
        pairs.append(
            (
                f"{key_prefix}AllowMultipathResilience",
                "true" if value["allow_multipath_resilience"] else "false",
            )
        )
    if "multipath_resilience_mode" in value:
        import capo_ec2.types.transit_gateway_peering_attachment_multipath_resilience_mode

        capo_ec2.types.transit_gateway_peering_attachment_multipath_resilience_mode._serialize_ec2_query(
            value["multipath_resilience_mode"],
            pairs,
            f"{key_prefix}MultipathResilienceMode",
        )
