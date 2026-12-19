"""Generated from Smithy shape ``com.amazonaws.connectcases#CaseRuleIdentifier``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcases.types.case_rule_id
    import capo_connectcases.types.case_rule_name


class CaseRuleIdentifier(TypedDict, closed=True):
    id: "capo_connectcases.types.case_rule_id.CaseRuleId"
    """<p>Unique identifier of a case rule. Provide <code>id</code> or <code>name</code>, not both.</p>"""
    name: NotRequired["capo_connectcases.types.case_rule_name.CaseRuleName"]
    """<p>The name of the case rule. You can provide <code>name</code> instead of <code>id</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CaseRuleIdentifier) -> dict:
    out: dict = {}
    out["id"] = value.get("id", "NULL")
    if "name" in value:
        out["name"] = value["name"]
    return out


def deserialize_json(data: dict) -> CaseRuleIdentifier:
    out: CaseRuleIdentifier = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = "NULL"
    if data.get("name") is not None:
        out["name"] = data["name"]
    return out
