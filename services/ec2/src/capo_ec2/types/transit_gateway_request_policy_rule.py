"""Generated from Smithy shape ``com.amazonaws.ec2#TransitGatewayRequestPolicyRule``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.transit_gateway_request_policy_rule_meta_data


class TransitGatewayRequestPolicyRule(TypedDict, closed=True):
    source_cidr_block: NotRequired["capo_ec2.types.string.String"]
    """<p>The source CIDR block for the policy rule.</p>"""
    source_port_range: NotRequired["capo_ec2.types.string.String"]
    """<p>The source port or port range for the policy rule. You can specify a port range only when <code>Protocol</code> is <code>6</code> (TCP) or <code>17</code> (UDP); for all other protocols, this value must be <code>*</code>.</p>"""
    destination_cidr_block: NotRequired["capo_ec2.types.string.String"]
    """<p>The destination CIDR block for the policy rule.</p>"""
    destination_port_range: NotRequired["capo_ec2.types.string.String"]
    """<p>The destination port or port range for the policy rule. You can specify a port range only when <code>Protocol</code> is <code>6</code> (TCP) or <code>17</code> (UDP); for all other protocols, this value must be <code>*</code>.</p>"""
    protocol: NotRequired["capo_ec2.types.string.String"]
    """<p>The protocol for the policy rule. Valid values are <code>1</code> (ICMP), <code>6</code> (TCP), <code>17</code> (UDP), <code>47</code> (GRE), or <code>*</code> for all protocols.</p>"""
    meta_data: NotRequired[
        "capo_ec2.types.transit_gateway_request_policy_rule_meta_data.TransitGatewayRequestPolicyRuleMetaData"
    ]
    """<p>The metadata key-value pair for the policy rule.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: TransitGatewayRequestPolicyRule, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "source_cidr_block" in value:
        pairs.append((f"{key_prefix}SourceCidrBlock", str(value["source_cidr_block"])))
    if "source_port_range" in value:
        pairs.append((f"{key_prefix}SourcePortRange", str(value["source_port_range"])))
    if "destination_cidr_block" in value:
        pairs.append(
            (f"{key_prefix}DestinationCidrBlock", str(value["destination_cidr_block"]))
        )
    if "destination_port_range" in value:
        pairs.append(
            (f"{key_prefix}DestinationPortRange", str(value["destination_port_range"]))
        )
    if "protocol" in value:
        pairs.append((f"{key_prefix}Protocol", str(value["protocol"])))
    if "meta_data" in value:
        import capo_ec2.types.transit_gateway_request_policy_rule_meta_data

        capo_ec2.types.transit_gateway_request_policy_rule_meta_data._serialize_ec2_query(
            value["meta_data"], pairs, f"{key_prefix}MetaData"
        )
