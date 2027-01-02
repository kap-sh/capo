"""Generated from Smithy shape ``com.amazonaws.auditmanager#AssessmentEvidenceFolder``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.assessment_evidence_folder_name
    import capo_auditmanager.types.control_name
    import capo_auditmanager.types.control_set_id
    import capo_auditmanager.types.integer
    import capo_auditmanager.types.string
    import capo_auditmanager.types.timestamp
    import capo_auditmanager.types.uuid


class AssessmentEvidenceFolder(TypedDict, closed=True):
    name: NotRequired[
        "capo_auditmanager.types.assessment_evidence_folder_name.AssessmentEvidenceFolderName"
    ]
    """<p> The name of the evidence folder. </p>"""
    date: NotRequired["capo_auditmanager.types.timestamp.Timestamp"]
    """<p> The date when the first evidence was added to the evidence folder. </p>"""
    assessment_id: NotRequired["capo_auditmanager.types.uuid.UUID"]
    """<p> The identifier for the assessment. </p>"""
    control_set_id: NotRequired["capo_auditmanager.types.control_set_id.ControlSetId"]
    """<p> The identifier for the control set. </p>"""
    control_id: NotRequired["capo_auditmanager.types.uuid.UUID"]
    """<p> The unique identifier for the control. </p>"""
    id: NotRequired["capo_auditmanager.types.uuid.UUID"]
    """<p> The identifier for the folder that the evidence is stored in. </p>"""
    data_source: NotRequired["capo_auditmanager.types.string.String"]
    """<p> The Amazon Web Services service that the evidence was collected from. </p>"""
    author: NotRequired["capo_auditmanager.types.string.String"]
    """<p> The name of the user who created the evidence folder. </p>"""
    total_evidence: "capo_auditmanager.types.integer.Integer"
    """<p> The total amount of evidence in the evidence folder. </p>"""
    assessment_report_selection_count: "capo_auditmanager.types.integer.Integer"
    """<p> The total count of evidence that's included in the assessment report. </p>"""
    control_name: NotRequired["capo_auditmanager.types.control_name.ControlName"]
    """<p> The name of the control. </p>"""
    evidence_resources_included_count: "capo_auditmanager.types.integer.Integer"
    """<p> The amount of evidence that's included in the evidence folder. </p>"""
    evidence_by_type_configuration_data_count: "capo_auditmanager.types.integer.Integer"
    """<p> The number of evidence that falls under the configuration data category. This evidence is collected from configuration snapshots of other Amazon Web Services services such as Amazon EC2, Amazon S3, or IAM. </p>"""
    evidence_by_type_manual_count: "capo_auditmanager.types.integer.Integer"
    """<p> The number of evidence that falls under the manual category. This evidence is imported manually. </p>"""
    evidence_by_type_compliance_check_count: "capo_auditmanager.types.integer.Integer"
    """<p> The number of evidence that falls under the compliance check category. This evidence is collected from Config or Security Hub CSPM. </p>"""
    evidence_by_type_compliance_check_issues_count: (
        "capo_auditmanager.types.integer.Integer"
    )
    """<p> The total number of issues that were reported directly from Security Hub CSPM, Config, or both. </p>"""
    evidence_by_type_user_activity_count: "capo_auditmanager.types.integer.Integer"
    """<p> The number of evidence that falls under the user activity category. This evidence is collected from CloudTrail logs. </p>"""
    evidence_aws_service_source_count: "capo_auditmanager.types.integer.Integer"
    """<p> The total number of Amazon Web Services resources that were assessed to generate the evidence. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssessmentEvidenceFolder:
    out: AssessmentEvidenceFolder = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("date") is not None:
        import capo_auditmanager.types.timestamp

        out["date"] = capo_auditmanager.types.timestamp._deserialize_json(data["date"])
    if data.get("assessmentId") is not None:
        out["assessment_id"] = data["assessmentId"]
    if data.get("controlSetId") is not None:
        out["control_set_id"] = data["controlSetId"]
    if data.get("controlId") is not None:
        out["control_id"] = data["controlId"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("dataSource") is not None:
        out["data_source"] = data["dataSource"]
    if data.get("author") is not None:
        out["author"] = data["author"]
    if data.get("totalEvidence") is not None:
        out["total_evidence"] = data["totalEvidence"]
    else:
        out["total_evidence"] = 0
    if data.get("assessmentReportSelectionCount") is not None:
        out["assessment_report_selection_count"] = data[
            "assessmentReportSelectionCount"
        ]
    else:
        out["assessment_report_selection_count"] = 0
    if data.get("controlName") is not None:
        out["control_name"] = data["controlName"]
    if data.get("evidenceResourcesIncludedCount") is not None:
        out["evidence_resources_included_count"] = data[
            "evidenceResourcesIncludedCount"
        ]
    else:
        out["evidence_resources_included_count"] = 0
    if data.get("evidenceByTypeConfigurationDataCount") is not None:
        out["evidence_by_type_configuration_data_count"] = data[
            "evidenceByTypeConfigurationDataCount"
        ]
    else:
        out["evidence_by_type_configuration_data_count"] = 0
    if data.get("evidenceByTypeManualCount") is not None:
        out["evidence_by_type_manual_count"] = data["evidenceByTypeManualCount"]
    else:
        out["evidence_by_type_manual_count"] = 0
    if data.get("evidenceByTypeComplianceCheckCount") is not None:
        out["evidence_by_type_compliance_check_count"] = data[
            "evidenceByTypeComplianceCheckCount"
        ]
    else:
        out["evidence_by_type_compliance_check_count"] = 0
    if data.get("evidenceByTypeComplianceCheckIssuesCount") is not None:
        out["evidence_by_type_compliance_check_issues_count"] = data[
            "evidenceByTypeComplianceCheckIssuesCount"
        ]
    else:
        out["evidence_by_type_compliance_check_issues_count"] = 0
    if data.get("evidenceByTypeUserActivityCount") is not None:
        out["evidence_by_type_user_activity_count"] = data[
            "evidenceByTypeUserActivityCount"
        ]
    else:
        out["evidence_by_type_user_activity_count"] = 0
    if data.get("evidenceAwsServiceSourceCount") is not None:
        out["evidence_aws_service_source_count"] = data["evidenceAwsServiceSourceCount"]
    else:
        out["evidence_aws_service_source_count"] = 0
    return out
