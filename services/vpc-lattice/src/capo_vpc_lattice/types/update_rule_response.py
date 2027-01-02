"""Generated from Smithy shape ``com.amazonaws.vpclattice#UpdateRuleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_vpc_lattice.types.boolean
    import capo_vpc_lattice.types.rule_action
    import capo_vpc_lattice.types.rule_arn
    import capo_vpc_lattice.types.rule_id
    import capo_vpc_lattice.types.rule_match
    import capo_vpc_lattice.types.rule_name
    import capo_vpc_lattice.types.rule_priority


class UpdateRuleResponse(TypedDict, closed=True):
    arn: NotRequired["capo_vpc_lattice.types.rule_arn.RuleArn"]
    """<p>The Amazon Resource Name (ARN) of the listener.</p>"""
    id: NotRequired["capo_vpc_lattice.types.rule_id.RuleId"]
    """<p>The ID of the listener.</p>"""
    name: NotRequired["capo_vpc_lattice.types.rule_name.RuleName"]
    """<p>The name of the listener.</p>"""
    is_default: NotRequired["capo_vpc_lattice.types.boolean.Boolean"]
    """<p>Indicates whether this is the default rule.</p>"""
    match: NotRequired["capo_vpc_lattice.types.rule_match.RuleMatch"]
    """<p>The rule match.</p>"""
    priority: NotRequired["capo_vpc_lattice.types.rule_priority.RulePriority"]
    """<p>The rule priority.</p>"""
    action: NotRequired["capo_vpc_lattice.types.rule_action.RuleAction"]
    """<p>Information about the action for the specified listener rule.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateRuleResponse:
    out: UpdateRuleResponse = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("isDefault") is not None:
        out["is_default"] = data["isDefault"]
    if data.get("match") is not None:
        import capo_vpc_lattice.types.rule_match

        out["match"] = capo_vpc_lattice.types.rule_match._deserialize_json(
            data["match"]
        )
    if data.get("priority") is not None:
        out["priority"] = data["priority"]
    if data.get("action") is not None:
        import capo_vpc_lattice.types.rule_action

        out["action"] = capo_vpc_lattice.types.rule_action._deserialize_json(
            data["action"]
        )
    return out
