"""Generated from Smithy shape ``com.amazonaws.inspector2#CisSessionMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.cis_rule_details
    import capo_inspector2.types.cis_rule_status
    import capo_inspector2.types.rule_id


class CisSessionMessage(TypedDict, closed=True):
    rule_id: "capo_inspector2.types.rule_id.RuleId"
    """<p>The rule ID for the CIS session message.</p>"""
    status: "capo_inspector2.types.cis_rule_status.CisRuleStatus"
    """<p>The status of the CIS session message.</p>"""
    cis_rule_details: "capo_inspector2.types.cis_rule_details.CisRuleDetails"
    """<p>The CIS rule details for the CIS session message.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CisSessionMessage) -> dict:
    out: dict = {}
    out["ruleId"] = value["rule_id"]
    import capo_inspector2.types.cis_rule_status

    out["status"] = capo_inspector2.types.cis_rule_status._serialize_json(
        value["status"]
    )
    import capo_inspector2.types.cis_rule_details

    out["cisRuleDetails"] = capo_inspector2.types.cis_rule_details._serialize_json(
        value["cis_rule_details"]
    )
    return out
