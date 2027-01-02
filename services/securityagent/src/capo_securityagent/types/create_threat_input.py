"""Generated from Smithy shape ``com.amazonaws.securityagent#CreateThreatInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.stride_category_list
    import capo_securityagent.types.string_list
    import capo_securityagent.types.threat_anchor_shape
    import capo_securityagent.types.threat_evidence_list
    import capo_securityagent.types.threat_severity


class CreateThreatInput(TypedDict, closed=True):
    agent_space_id: "str"
    """<p>The unique identifier of the agent space.</p>"""
    threat_job_id: "str"
    """<p>The unique identifier of the threat model job the threat belongs to.</p>"""
    title: NotRequired["str"]
    """<p>A short title summarizing the threat.</p>"""
    statement: NotRequired["str"]
    """<p>The natural-language threat statement.</p>"""
    severity: NotRequired["capo_securityagent.types.threat_severity.ThreatSeverity"]
    """<p>The severity level of the threat.</p>"""
    comments: NotRequired["str"]
    """<p>Optional customer comment on the threat.</p>"""
    stride: NotRequired[
        "capo_securityagent.types.stride_category_list.StrideCategoryList"
    ]
    """<p>The STRIDE categories applicable to this threat.</p>"""
    threat_source: NotRequired["str"]
    """<p>The actor or origin of the threat.</p>"""
    prerequisites: NotRequired["str"]
    """<p>The conditions required for the threat to be exploitable.</p>"""
    threat_action: NotRequired["str"]
    """<p>What the threat source can do.</p>"""
    threat_impact: NotRequired["str"]
    """<p>The direct consequence of the threat action.</p>"""
    impacted_goal: NotRequired["capo_securityagent.types.string_list.StringList"]
    """<p>The security goals affected by the threat.</p>"""
    impacted_assets: NotRequired["capo_securityagent.types.string_list.StringList"]
    """<p>The specific assets affected by the threat.</p>"""
    anchor: NotRequired[
        "capo_securityagent.types.threat_anchor_shape.ThreatAnchorShape"
    ]
    """<p>The DFD element this threat is anchored to.</p>"""
    evidence: NotRequired[
        "capo_securityagent.types.threat_evidence_list.ThreatEvidenceList"
    ]
    """<p>The source code files supporting the threat.</p>"""
    recommendation: NotRequired["str"]
    """<p>The recommended mitigation guidance for this threat.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateThreatInput) -> dict:
    out: dict = {}
    out["agentSpaceId"] = value["agent_space_id"]
    out["threatJobId"] = value["threat_job_id"]
    if "title" in value:
        out["title"] = value["title"]
    if "statement" in value:
        out["statement"] = value["statement"]
    if "severity" in value:
        import capo_securityagent.types.threat_severity

        out["severity"] = capo_securityagent.types.threat_severity._serialize_json(
            value["severity"]
        )
    if "comments" in value:
        out["comments"] = value["comments"]
    if "stride" in value:
        import capo_securityagent.types.stride_category_list

        out["stride"] = capo_securityagent.types.stride_category_list._serialize_json(
            value["stride"]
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
