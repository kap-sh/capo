"""Generated from Smithy shape ``com.amazonaws.networkmanager#CreateConnectAttachmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.attachment_id
    import capo_networkmanager.types.client_token
    import capo_networkmanager.types.connect_attachment_options
    import capo_networkmanager.types.constrained_string
    import capo_networkmanager.types.core_network_id
    import capo_networkmanager.types.external_region_code
    import capo_networkmanager.types.nat_gateway_support_value
    import capo_networkmanager.types.nat_rule_request_list
    import capo_networkmanager.types.tag_list


class CreateConnectAttachmentRequest(TypedDict, closed=True):
    core_network_id: "capo_networkmanager.types.core_network_id.CoreNetworkId"
    """<p>The ID of a core network where you want to create the attachment. </p>"""
    edge_location: "capo_networkmanager.types.external_region_code.ExternalRegionCode"
    """<p>The Region where the edge is located.</p>"""
    transport_attachment_id: "capo_networkmanager.types.attachment_id.AttachmentId"
    """<p>The ID of the attachment between the two connections.</p>"""
    routing_policy_label: NotRequired[
        "capo_networkmanager.types.constrained_string.ConstrainedString"
    ]
    """<p>The routing policy label to apply to the Connect attachment for traffic routing decisions.</p>"""
    nat_gateway_support: NotRequired[
        "capo_networkmanager.types.nat_gateway_support_value.NatGatewaySupportValue"
    ]
    """<p>Specifies whether to enable NAT gateway support on the Connect attachment. NAT is supported only on Connect attachments that use the GRE tunnel protocol. Tunnel-less Connect attachments aren't supported. To enable NAT gateway support, you must also specify at least one NAT rule. If you don't specify a value, NAT gateway support is disabled. Only the core network owner can configure NAT on an attachment.</p>"""
    nat_gateway_rules: NotRequired[
        "capo_networkmanager.types.nat_rule_request_list.NatRuleRequestList"
    ]
    """<p>The NAT rules for the Connect attachment, up to 50 rules.</p>"""
    options: (
        "capo_networkmanager.types.connect_attachment_options.ConnectAttachmentOptions"
    )
    """<p>Options for creating an attachment.</p>"""
    tags: NotRequired["capo_networkmanager.types.tag_list.TagList"]
    """<p>The list of key-value tags associated with the request.</p>"""
    client_token: NotRequired["capo_networkmanager.types.client_token.ClientToken"]
    """<p>The client token associated with the request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateConnectAttachmentRequest) -> dict:
    out: dict = {}
    out["CoreNetworkId"] = value["core_network_id"]
    out["EdgeLocation"] = value["edge_location"]
    out["TransportAttachmentId"] = value["transport_attachment_id"]
    if "routing_policy_label" in value:
        out["RoutingPolicyLabel"] = value["routing_policy_label"]
    if "nat_gateway_support" in value:
        import capo_networkmanager.types.nat_gateway_support_value

        out["NatGatewaySupport"] = (
            capo_networkmanager.types.nat_gateway_support_value._serialize_json(
                value["nat_gateway_support"]
            )
        )
    if "nat_gateway_rules" in value:
        import capo_networkmanager.types.nat_rule_request_list

        out["NatGatewayRules"] = (
            capo_networkmanager.types.nat_rule_request_list._serialize_json(
                value["nat_gateway_rules"]
            )
        )
    import capo_networkmanager.types.connect_attachment_options

    out["Options"] = (
        capo_networkmanager.types.connect_attachment_options._serialize_json(
            value["options"]
        )
    )
    if "tags" in value:
        import capo_networkmanager.types.tag_list

        out["Tags"] = capo_networkmanager.types.tag_list._serialize_json(value["tags"])
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    return out
