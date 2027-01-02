"""Generated from Smithy shape ``com.amazonaws.inspector2#FindingDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.cisa_data
    import capo_inspector2.types.cwes
    import capo_inspector2.types.evidence_list
    import capo_inspector2.types.exploit_observed
    import capo_inspector2.types.finding_arn
    import capo_inspector2.types.risk_score
    import capo_inspector2.types.tools
    import capo_inspector2.types.ttps
    import capo_inspector2.types.vulnerability_reference_urls


class FindingDetail(TypedDict, closed=True):
    finding_arn: NotRequired["capo_inspector2.types.finding_arn.FindingArn"]
    """<p>The finding ARN that the vulnerability details are associated with.</p>"""
    cisa_data: NotRequired["capo_inspector2.types.cisa_data.CisaData"]
    """<p>The Cybersecurity and Infrastructure Security Agency (CISA) details for a specific vulnerability.</p>"""
    risk_score: NotRequired["capo_inspector2.types.risk_score.RiskScore"]
    """<p>The risk score of the vulnerability.</p>"""
    evidences: NotRequired["capo_inspector2.types.evidence_list.EvidenceList"]
    """<p>Information on the evidence of the vulnerability.</p>"""
    ttps: NotRequired["capo_inspector2.types.ttps.Ttps"]
    """<p>The MITRE adversary tactics, techniques, or procedures (TTPs) associated with the vulnerability.</p>"""
    tools: NotRequired["capo_inspector2.types.tools.Tools"]
    """<p>The known malware tools or kits that can exploit the vulnerability.</p>"""
    exploit_observed: NotRequired[
        "capo_inspector2.types.exploit_observed.ExploitObserved"
    ]
    """<p>Contains information on when this exploit was observed.</p>"""
    reference_urls: NotRequired[
        "capo_inspector2.types.vulnerability_reference_urls.VulnerabilityReferenceUrls"
    ]
    """<p>The reference URLs for the vulnerability data.</p>"""
    cwes: NotRequired["capo_inspector2.types.cwes.Cwes"]
    """<p>The Common Weakness Enumerations (CWEs) associated with the vulnerability.</p>"""
    epss_score: NotRequired["float"]
    """<p>The Exploit Prediction Scoring System (EPSS) score of the vulnerability.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FindingDetail:
    out: FindingDetail = {}  # type: ignore[typeddict-item]
    if data.get("findingArn") is not None:
        out["finding_arn"] = data["findingArn"]
    if data.get("cisaData") is not None:
        import capo_inspector2.types.cisa_data

        out["cisa_data"] = capo_inspector2.types.cisa_data._deserialize_json(
            data["cisaData"]
        )
    if data.get("riskScore") is not None:
        out["risk_score"] = data["riskScore"]
    if data.get("evidences") is not None:
        import capo_inspector2.types.evidence_list

        out["evidences"] = capo_inspector2.types.evidence_list._deserialize_json(
            data["evidences"]
        )
    if data.get("ttps") is not None:
        import capo_inspector2.types.ttps

        out["ttps"] = capo_inspector2.types.ttps._deserialize_json(data["ttps"])
    if data.get("tools") is not None:
        import capo_inspector2.types.tools

        out["tools"] = capo_inspector2.types.tools._deserialize_json(data["tools"])
    if data.get("exploitObserved") is not None:
        import capo_inspector2.types.exploit_observed

        out["exploit_observed"] = (
            capo_inspector2.types.exploit_observed._deserialize_json(
                data["exploitObserved"]
            )
        )
    if data.get("referenceUrls") is not None:
        import capo_inspector2.types.vulnerability_reference_urls

        out["reference_urls"] = (
            capo_inspector2.types.vulnerability_reference_urls._deserialize_json(
                data["referenceUrls"]
            )
        )
    if data.get("cwes") is not None:
        import capo_inspector2.types.cwes

        out["cwes"] = capo_inspector2.types.cwes._deserialize_json(data["cwes"])
    if data.get("epssScore") is not None:
        out["epss_score"] = float(data["epssScore"])
    return out
