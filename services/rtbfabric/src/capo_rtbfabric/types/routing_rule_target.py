"""Generated from Smithy shape ``com.amazonaws.rtbfabric#RoutingRuleTarget``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_rtbfabric.types.link_id
    import capo_rtbfabric.types.rule_id


class RoutingRuleTarget(TypedDict, closed=True):
    link_id: "capo_rtbfabric.types.link_id.LinkId"
    """<p>The unique identifier of the rule's link.</p>"""
    rule_id: "capo_rtbfabric.types.rule_id.RuleId"


# --- restJson1 ser/de ---
def serialize_json(value: RoutingRuleTarget) -> dict:
    out: dict = {}
    out["linkId"] = value["link_id"]
    out["ruleId"] = value["rule_id"]
    return out


def deserialize_json(data: dict) -> RoutingRuleTarget:
    out: RoutingRuleTarget = {}  # type: ignore[typeddict-item]
    if data.get("linkId") is not None:
        out["link_id"] = data["linkId"]
    else:
        out["link_id"] = ""
    if data.get("ruleId") is not None:
        out["rule_id"] = data["ruleId"]
    else:
        out["rule_id"] = ""
    return out
