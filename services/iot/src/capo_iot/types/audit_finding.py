"""Generated from Smithy shape ``com.amazonaws.iot#AuditFinding``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.audit_check_name
    import capo_iot.types.audit_finding_severity
    import capo_iot.types.audit_task_id
    import capo_iot.types.finding_id
    import capo_iot.types.is_suppressed
    import capo_iot.types.non_compliant_resource
    import capo_iot.types.reason_for_non_compliance
    import capo_iot.types.reason_for_non_compliance_code
    import capo_iot.types.related_resources
    import capo_iot.types.timestamp


class AuditFinding(TypedDict, closed=True):
    finding_id: NotRequired["capo_iot.types.finding_id.FindingId"]
    """<p>A unique identifier for this set of audit findings. This identifier is used to apply mitigation tasks to one or more sets of findings.</p>"""
    task_id: NotRequired["capo_iot.types.audit_task_id.AuditTaskId"]
    """<p>The ID of the audit that generated this result (finding).</p>"""
    check_name: NotRequired["capo_iot.types.audit_check_name.AuditCheckName"]
    """<p>The audit check that generated this result.</p>"""
    task_start_time: NotRequired["capo_iot.types.timestamp.Timestamp"]
    """<p>The time the audit started.</p>"""
    finding_time: NotRequired["capo_iot.types.timestamp.Timestamp"]
    """<p>The time the result (finding) was discovered.</p>"""
    severity: NotRequired["capo_iot.types.audit_finding_severity.AuditFindingSeverity"]
    """<p>The severity of the result (finding).</p>"""
    non_compliant_resource: NotRequired[
        "capo_iot.types.non_compliant_resource.NonCompliantResource"
    ]
    """<p>The resource that was found to be noncompliant with the audit check.</p>"""
    related_resources: NotRequired["capo_iot.types.related_resources.RelatedResources"]
    """<p>The list of related resources.</p>"""
    reason_for_non_compliance: NotRequired[
        "capo_iot.types.reason_for_non_compliance.ReasonForNonCompliance"
    ]
    """<p>The reason the resource was noncompliant.</p>"""
    reason_for_non_compliance_code: NotRequired[
        "capo_iot.types.reason_for_non_compliance_code.ReasonForNonComplianceCode"
    ]
    """<p>A code that indicates the reason that the resource was noncompliant.</p>"""
    is_suppressed: NotRequired["capo_iot.types.is_suppressed.IsSuppressed"]
    """<p> Indicates whether the audit finding was suppressed or not during reporting. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AuditFinding:
    out: AuditFinding = {}  # type: ignore[typeddict-item]
    if data.get("findingId") is not None:
        out["finding_id"] = data["findingId"]
    if data.get("taskId") is not None:
        out["task_id"] = data["taskId"]
    if data.get("checkName") is not None:
        out["check_name"] = data["checkName"]
    if data.get("taskStartTime") is not None:
        import capo_iot.types.timestamp

        out["task_start_time"] = capo_iot.types.timestamp._deserialize_json(
            data["taskStartTime"]
        )
    if data.get("findingTime") is not None:
        import capo_iot.types.timestamp

        out["finding_time"] = capo_iot.types.timestamp._deserialize_json(
            data["findingTime"]
        )
    if data.get("severity") is not None:
        import capo_iot.types.audit_finding_severity

        out["severity"] = capo_iot.types.audit_finding_severity._deserialize_json(
            data["severity"]
        )
    if data.get("nonCompliantResource") is not None:
        import capo_iot.types.non_compliant_resource

        out["non_compliant_resource"] = (
            capo_iot.types.non_compliant_resource._deserialize_json(
                data["nonCompliantResource"]
            )
        )
    if data.get("relatedResources") is not None:
        import capo_iot.types.related_resources

        out["related_resources"] = capo_iot.types.related_resources._deserialize_json(
            data["relatedResources"]
        )
    if data.get("reasonForNonCompliance") is not None:
        out["reason_for_non_compliance"] = data["reasonForNonCompliance"]
    if data.get("reasonForNonComplianceCode") is not None:
        out["reason_for_non_compliance_code"] = data["reasonForNonComplianceCode"]
    if data.get("isSuppressed") is not None:
        out["is_suppressed"] = data["isSuppressed"]
    return out
