"""Generated from Smithy shape ``com.amazonaws.securityagent#UpdateFindingInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.finding_status
    import capo_securityagent.types.risk_level


class UpdateFindingInput(TypedDict, closed=True):
    finding_id: "str"
    """<p>The unique identifier of the finding to update.</p>"""
    agent_space_id: "str"
    """<p>The unique identifier of the agent space that contains the finding.</p>"""
    name: NotRequired["str"]
    """<p>The updated name for the finding.</p>"""
    description: NotRequired["str"]
    """<p>The updated description for the finding.</p>"""
    risk_type: NotRequired["str"]
    """<p>The updated risk type for the finding.</p>"""
    risk_level: NotRequired["capo_securityagent.types.risk_level.RiskLevel"]
    """<p>The updated risk level for the finding.</p>"""
    risk_score: NotRequired["str"]
    """<p>The updated numerical risk score for the finding.</p>"""
    attack_script: NotRequired["str"]
    """<p>The updated attack script for the finding.</p>"""
    reasoning: NotRequired["str"]
    """<p>The updated reasoning for the finding.</p>"""
    status: NotRequired["capo_securityagent.types.finding_status.FindingStatus"]
    """<p>The updated status for the finding.</p>"""
    customer_note: NotRequired["str"]
    """<p>A customer-provided note on the finding.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateFindingInput) -> dict:
    out: dict = {}
    out["findingId"] = value["finding_id"]
    out["agentSpaceId"] = value["agent_space_id"]
    if "name" in value:
        out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    if "risk_type" in value:
        out["riskType"] = value["risk_type"]
    if "risk_level" in value:
        import capo_securityagent.types.risk_level

        out["riskLevel"] = capo_securityagent.types.risk_level._serialize_json(
            value["risk_level"]
        )
    if "risk_score" in value:
        out["riskScore"] = value["risk_score"]
    if "attack_script" in value:
        out["attackScript"] = value["attack_script"]
    if "reasoning" in value:
        out["reasoning"] = value["reasoning"]
    if "status" in value:
        import capo_securityagent.types.finding_status

        out["status"] = capo_securityagent.types.finding_status._serialize_json(
            value["status"]
        )
    if "customer_note" in value:
        out["customerNote"] = value["customer_note"]
    return out
