"""Generated from Smithy shape ``com.amazonaws.guardduty#InvestigationSummaryData``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.account_analysis
    import capo_guardduty.types.countermeasures
    import capo_guardduty.types.key_observations
    import capo_guardduty.types.organization_analysis
    import capo_guardduty.types.recommendations
    import capo_guardduty.types.string
    import capo_guardduty.types.threat_assessment


class InvestigationSummaryData(TypedDict, closed=True):
    finding_type: NotRequired["capo_guardduty.types.string.String"]
    """<p>For a <code>FINDING</code> investigation, the type of the finding that the investigation analyzed.</p>"""
    threat_assessment: NotRequired[
        "capo_guardduty.types.threat_assessment.ThreatAssessment"
    ]
    """<p>For a <code>FINDING</code> investigation, an assessment of the threat, including how the attack progressed.</p>"""
    countermeasures: NotRequired["capo_guardduty.types.countermeasures.Countermeasures"]
    """<p>For a <code>FINDING</code> investigation, actions that you can take to respond to the threat, grouped by defensive tactic.</p>"""
    account_analysis: NotRequired[
        "capo_guardduty.types.account_analysis.AccountAnalysis"
    ]
    """<p>For an <code>ACCOUNT</code> investigation, an analysis of the findings in the investigated account.</p>"""
    organization_analysis: NotRequired[
        "capo_guardduty.types.organization_analysis.OrganizationAnalysis"
    ]
    """<p>For an <code>ORGANIZATION</code> investigation, an analysis of the findings across the organization.</p>"""
    key_observations: NotRequired[
        "capo_guardduty.types.key_observations.KeyObservations"
    ]
    """<p>The key observations of the investigation.</p>"""
    recommendations: NotRequired["capo_guardduty.types.recommendations.Recommendations"]
    """<p>For an <code>ACCOUNT</code> or <code>ORGANIZATION</code> investigation, the recommended actions.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InvestigationSummaryData:
    out: InvestigationSummaryData = {}  # type: ignore[typeddict-item]
    if data.get("findingType") is not None:
        out["finding_type"] = data["findingType"]
    if data.get("threatAssessment") is not None:
        import capo_guardduty.types.threat_assessment

        out["threat_assessment"] = (
            capo_guardduty.types.threat_assessment._deserialize_json(
                data["threatAssessment"]
            )
        )
    if data.get("countermeasures") is not None:
        import capo_guardduty.types.countermeasures

        out["countermeasures"] = capo_guardduty.types.countermeasures._deserialize_json(
            data["countermeasures"]
        )
    if data.get("accountAnalysis") is not None:
        import capo_guardduty.types.account_analysis

        out["account_analysis"] = (
            capo_guardduty.types.account_analysis._deserialize_json(
                data["accountAnalysis"]
            )
        )
    if data.get("organizationAnalysis") is not None:
        import capo_guardduty.types.organization_analysis

        out["organization_analysis"] = (
            capo_guardduty.types.organization_analysis._deserialize_json(
                data["organizationAnalysis"]
            )
        )
    if data.get("keyObservations") is not None:
        import capo_guardduty.types.key_observations

        out["key_observations"] = (
            capo_guardduty.types.key_observations._deserialize_json(
                data["keyObservations"]
            )
        )
    if data.get("recommendations") is not None:
        import capo_guardduty.types.recommendations

        out["recommendations"] = capo_guardduty.types.recommendations._deserialize_json(
            data["recommendations"]
        )
    return out
