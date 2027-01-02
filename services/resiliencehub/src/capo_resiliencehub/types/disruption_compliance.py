"""Generated from Smithy shape ``com.amazonaws.resiliencehub#DisruptionCompliance``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehub.types.compliance_status
    import capo_resiliencehub.types.seconds
    import capo_resiliencehub.types.string500


class DisruptionCompliance(TypedDict, closed=True):
    achievable_rto_in_secs: "capo_resiliencehub.types.seconds.Seconds"
    """<p>The Recovery Time Objective (RTO) that is achievable, in seconds</p>"""
    current_rto_in_secs: "capo_resiliencehub.types.seconds.Seconds"
    """<p>The current RTO, in seconds.</p>"""
    rto_reference_id: NotRequired["capo_resiliencehub.types.string500.String500"]
    """<p>Reference identifier of the RTO.</p>"""
    rto_description: NotRequired["capo_resiliencehub.types.string500.String500"]
    """<p>The RTO description.</p>"""
    current_rpo_in_secs: "capo_resiliencehub.types.seconds.Seconds"
    """<p>The current RPO, in seconds.</p>"""
    rpo_reference_id: NotRequired["capo_resiliencehub.types.string500.String500"]
    """<p>Reference identifier of the RPO .</p>"""
    rpo_description: NotRequired["capo_resiliencehub.types.string500.String500"]
    """<p>The RPO description.</p>"""
    compliance_status: "capo_resiliencehub.types.compliance_status.ComplianceStatus"
    """<p>The current status of compliance for the resiliency policy.</p>"""
    achievable_rpo_in_secs: "capo_resiliencehub.types.seconds.Seconds"
    """<p>The Recovery Point Objective (RPO) that is achievable, in seconds.</p>"""
    message: NotRequired["capo_resiliencehub.types.string500.String500"]
    """<p>The disruption compliance message.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DisruptionCompliance:
    out: DisruptionCompliance = {}  # type: ignore[typeddict-item]
    if data.get("achievableRtoInSecs") is not None:
        out["achievable_rto_in_secs"] = data["achievableRtoInSecs"]
    else:
        out["achievable_rto_in_secs"] = 0
    if data.get("currentRtoInSecs") is not None:
        out["current_rto_in_secs"] = data["currentRtoInSecs"]
    else:
        out["current_rto_in_secs"] = 0
    if data.get("rtoReferenceId") is not None:
        out["rto_reference_id"] = data["rtoReferenceId"]
    if data.get("rtoDescription") is not None:
        out["rto_description"] = data["rtoDescription"]
    if data.get("currentRpoInSecs") is not None:
        out["current_rpo_in_secs"] = data["currentRpoInSecs"]
    else:
        out["current_rpo_in_secs"] = 0
    if data.get("rpoReferenceId") is not None:
        out["rpo_reference_id"] = data["rpoReferenceId"]
    if data.get("rpoDescription") is not None:
        out["rpo_description"] = data["rpoDescription"]
    if data.get("complianceStatus") is not None:
        import capo_resiliencehub.types.compliance_status

        out["compliance_status"] = (
            capo_resiliencehub.types.compliance_status._deserialize_json(
                data["complianceStatus"]
            )
        )
    else:
        import typing

        out["compliance_status"] = typing.cast(
            "capo_resiliencehub.types.compliance_status.ComplianceStatus", ""
        )
    if data.get("achievableRpoInSecs") is not None:
        out["achievable_rpo_in_secs"] = data["achievableRpoInSecs"]
    else:
        out["achievable_rpo_in_secs"] = 0
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
