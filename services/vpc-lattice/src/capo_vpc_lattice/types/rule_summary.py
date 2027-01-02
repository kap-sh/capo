"""Generated from Smithy shape ``com.amazonaws.vpclattice#RuleSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_vpc_lattice.types.boolean
    import capo_vpc_lattice.types.rule_arn
    import capo_vpc_lattice.types.rule_id
    import capo_vpc_lattice.types.rule_name
    import capo_vpc_lattice.types.rule_priority
    import capo_vpc_lattice.types.timestamp


class RuleSummary(TypedDict, closed=True):
    arn: NotRequired["capo_vpc_lattice.types.rule_arn.RuleArn"]
    """<p>The Amazon Resource Name (ARN) of the rule.</p>"""
    id: NotRequired["capo_vpc_lattice.types.rule_id.RuleId"]
    """<p>The ID of the rule.</p>"""
    name: NotRequired["capo_vpc_lattice.types.rule_name.RuleName"]
    """<p>The name of the rule.</p>"""
    is_default: NotRequired["capo_vpc_lattice.types.boolean.Boolean"]
    """<p>Indicates whether this is the default listener rule.</p>"""
    priority: NotRequired["capo_vpc_lattice.types.rule_priority.RulePriority"]
    """<p>The priority of the rule.</p>"""
    created_at: NotRequired["capo_vpc_lattice.types.timestamp.Timestamp"]
    """<p>The date and time that the listener rule was created, in ISO-8601 format.</p>"""
    last_updated_at: NotRequired["capo_vpc_lattice.types.timestamp.Timestamp"]
    """<p>The date and time that the listener rule was last updated, in ISO-8601 format.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RuleSummary:
    out: RuleSummary = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("isDefault") is not None:
        out["is_default"] = data["isDefault"]
    if data.get("priority") is not None:
        out["priority"] = data["priority"]
    if data.get("createdAt") is not None:
        import capo_vpc_lattice.types.timestamp

        out["created_at"] = capo_vpc_lattice.types.timestamp._deserialize_json(
            data["createdAt"]
        )
    if data.get("lastUpdatedAt") is not None:
        import capo_vpc_lattice.types.timestamp

        out["last_updated_at"] = capo_vpc_lattice.types.timestamp._deserialize_json(
            data["lastUpdatedAt"]
        )
    return out
