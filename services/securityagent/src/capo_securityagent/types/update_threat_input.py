"""Generated from Smithy shape ``com.amazonaws.securityagent#UpdateThreatInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.string_list
    import capo_securityagent.types.threat_anchor_shape
    import capo_securityagent.types.threat_evidence_list
    import capo_securityagent.types.threat_severity
    import capo_securityagent.types.threat_status


class UpdateThreatInput(TypedDict, closed=True):
    threat_id: "str"
    """<p>The unique identifier of the threat to update.</p>"""
    agent_space_id: "str"
    """<p>The unique identifier of the agent space.</p>"""
    title: NotRequired["str"]
    """<p>A short title summarizing the threat.</p>"""
    status: NotRequired["capo_securityagent.types.threat_status.ThreatStatus"]
    """<p>The updated status of the threat.</p>"""
    comments: NotRequired["str"]
    """<p>Optional customer comment.</p>"""
    statement: NotRequired["str"]
    """<p>The updated natural-language threat statement.</p>"""
    severity: NotRequired["capo_securityagent.types.threat_severity.ThreatSeverity"]
    """<p>The updated severity level of the threat.</p>"""
    threat_source: NotRequired["str"]
    """<p>The updated actor or origin of the threat.</p>"""
    prerequisites: NotRequired["str"]
    """<p>The updated conditions required for the threat to be exploitable.</p>"""
    threat_action: NotRequired["str"]
    """<p>The updated description of what the threat source can do.</p>"""
    threat_impact: NotRequired["str"]
    """<p>The updated direct consequence of the threat action.</p>"""
    impacted_goal: NotRequired["capo_securityagent.types.string_list.StringList"]
    """<p>The updated security goals affected by the threat.</p>"""
    impacted_assets: NotRequired["capo_securityagent.types.string_list.StringList"]
    """<p>The updated list of specific assets affected by the threat.</p>"""
    anchor: NotRequired[
        "capo_securityagent.types.threat_anchor_shape.ThreatAnchorShape"
    ]
    """<p>The updated DFD element this threat is anchored to.</p>"""
    evidence: NotRequired[
        "capo_securityagent.types.threat_evidence_list.ThreatEvidenceList"
    ]
    """<p>The updated source code files supporting the threat.</p>"""
    recommendation: NotRequired["str"]
    """<p>The updated recommended mitigation guidance for this threat.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateThreatInput) -> dict:
    out: dict = {}
    out["threatId"] = value["threat_id"]
    out["agentSpaceId"] = value["agent_space_id"]
    if "title" in value:
        out["title"] = value["title"]
    if "status" in value:
        import capo_securityagent.types.threat_status

        out["status"] = capo_securityagent.types.threat_status._serialize_json(
            value["status"]
        )
    if "comments" in value:
        out["comments"] = value["comments"]
    if "statement" in value:
        out["statement"] = value["statement"]
    if "severity" in value:
        import capo_securityagent.types.threat_severity

        out["severity"] = capo_securityagent.types.threat_severity._serialize_json(
            value["severity"]
        )
    if "threat_source" in value:
        out["threatSource"] = value["threat_source"]
    if "prerequisites" in value:
        out["prerequisites"] = value["prerequisites"]
    if "threat_action" in value:
        out["threatAction"] = value["threat_action"]
    if "threat_impact" in value:
        out["threatImpact"] = value["threat_impact"]
    if "impacted_goal" in value:
        import capo_securityagent.types.string_list

        out["impactedGoal"] = capo_securityagent.types.string_list._serialize_json(
            value["impacted_goal"]
        )
    if "impacted_assets" in value:
        import capo_securityagent.types.string_list

        out["impactedAssets"] = capo_securityagent.types.string_list._serialize_json(
            value["impacted_assets"]
        )
    if "anchor" in value:
        import capo_securityagent.types.threat_anchor_shape

        out["anchor"] = capo_securityagent.types.threat_anchor_shape._serialize_json(
            value["anchor"]
        )
    if "evidence" in value:
        import capo_securityagent.types.threat_evidence_list

        out["evidence"] = capo_securityagent.types.threat_evidence_list._serialize_json(
            value["evidence"]
        )
    if "recommendation" in value:
        out["recommendation"] = value["recommendation"]
    return out
