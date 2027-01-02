"""Generated from Smithy shape ``com.amazonaws.networkmanager#UpdateAttachmentNatConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.attachment_id
    import capo_networkmanager.types.boxed_boolean
    import capo_networkmanager.types.nat_gateway_support_state
    import capo_networkmanager.types.nat_rule_list


class UpdateAttachmentNatConfigurationResponse(TypedDict, closed=True):
    attachment_id: NotRequired["capo_networkmanager.types.attachment_id.AttachmentId"]
    """<p>The ID of the attachment.</p>"""
    nat_gateway_support: NotRequired[
        "capo_networkmanager.types.nat_gateway_support_state.NatGatewaySupportState"
    ]
    """<p>The state of NAT gateway support on the attachment. The transitional states <code>ENABLING</code> and <code>DISABLING</code> change to <code>ENABLED</code> or <code>DISABLED</code> after the update is applied. The state is <code>PENDING_ATTACHMENT_ACCEPTANCE</code> when NAT gateway support is enabled on an attachment that is pending acceptance.</p>"""
    nat_system_route_support: NotRequired[
        "capo_networkmanager.types.boxed_boolean.BoxedBoolean"
    ]
    """<p>Indicates whether the core network installs system routes for the NAT CIDR blocks of the attachment's NAT rules.</p>"""
    nat_gateway_rules: NotRequired[
        "capo_networkmanager.types.nat_rule_list.NatRuleList"
    ]
    """<p>The NAT rules of the attachment, including rules that are being deleted.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateAttachmentNatConfigurationResponse:
    out: UpdateAttachmentNatConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("AttachmentId") is not None:
        out["attachment_id"] = data["AttachmentId"]
    if data.get("NatGatewaySupport") is not None:
        import capo_networkmanager.types.nat_gateway_support_state

        out["nat_gateway_support"] = (
            capo_networkmanager.types.nat_gateway_support_state._deserialize_json(
                data["NatGatewaySupport"]
            )
        )
    if data.get("NatSystemRouteSupport") is not None:
        out["nat_system_route_support"] = data["NatSystemRouteSupport"]
    if data.get("NatGatewayRules") is not None:
        import capo_networkmanager.types.nat_rule_list

        out["nat_gateway_rules"] = (
            capo_networkmanager.types.nat_rule_list._deserialize_json(
                data["NatGatewayRules"]
            )
        )
    return out
