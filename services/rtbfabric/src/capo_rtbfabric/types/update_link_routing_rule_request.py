"""Generated from Smithy shape ``com.amazonaws.rtbfabric#UpdateLinkRoutingRuleRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rtbfabric.types.gateway_id
    import capo_rtbfabric.types.link_id
    import capo_rtbfabric.types.rule_condition
    import capo_rtbfabric.types.rule_id
    import capo_rtbfabric.types.rule_priority


class UpdateLinkRoutingRuleRequest(TypedDict, closed=True):
    gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId"
    """<p>The unique identifier of the gateway.</p>"""
    link_id: "capo_rtbfabric.types.link_id.LinkId"
    """<p>The unique identifier of the link.</p>"""
    rule_id: "capo_rtbfabric.types.rule_id.RuleId"
    """<p>The unique identifier of the routing rule.</p>"""
    priority: "capo_rtbfabric.types.rule_priority.RulePriority"
    """<p>The updated priority of the routing rule. Lower numbers are evaluated first. Valid values are 1 to 1000. Priority must be unique among non-deleted rules within a link.</p>"""
    conditions: "capo_rtbfabric.types.rule_condition.RuleCondition"
    """<p>The updated conditions for the routing rule. All specified fields must match for the rule to apply. At least one condition field must be set.</p>"""
    client_token: NotRequired["str"]
    """<p>A unique, case-sensitive identifier for the request. The SDK generates one when you don't.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateLinkRoutingRuleRequest) -> dict:
    out: dict = {}
    out["priority"] = value["priority"]
    import capo_rtbfabric.types.rule_condition

    out["conditions"] = capo_rtbfabric.types.rule_condition._serialize_json(
        value["conditions"]
    )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out
