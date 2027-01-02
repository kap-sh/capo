"""Generated from Smithy shape ``com.amazonaws.auditmanager#Evidence``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.account_id
    import capo_auditmanager.types.aws_service_name
    import capo_auditmanager.types.event_name
    import capo_auditmanager.types.evidence_attributes
    import capo_auditmanager.types.iam_arn
    import capo_auditmanager.types.resources
    import capo_auditmanager.types.string
    import capo_auditmanager.types.timestamp
    import capo_auditmanager.types.uuid


class Evidence(TypedDict, closed=True):
    data_source: NotRequired["capo_auditmanager.types.string.String"]
    """<p> The data source where the evidence was collected from. </p>"""
    evidence_aws_account_id: NotRequired["capo_auditmanager.types.account_id.AccountId"]
    """<p> The identifier for the Amazon Web Services account. </p>"""
    time: NotRequired["capo_auditmanager.types.timestamp.Timestamp"]
    """<p> The timestamp that represents when the evidence was collected. </p>"""
    event_source: NotRequired["capo_auditmanager.types.aws_service_name.AWSServiceName"]
    """<p> The Amazon Web Services service that the evidence is collected from. </p>"""
    event_name: NotRequired["capo_auditmanager.types.event_name.EventName"]
    """<p> The name of the evidence event. </p>"""
    evidence_by_type: NotRequired["capo_auditmanager.types.string.String"]
    """<p> The type of automated evidence. </p>"""
    resources_included: NotRequired["capo_auditmanager.types.resources.Resources"]
    """<p> The list of resources that are assessed to generate the evidence. </p>"""
    attributes: NotRequired[
        "capo_auditmanager.types.evidence_attributes.EvidenceAttributes"
    ]
    """<p> The names and values that are used by the evidence event. This includes an attribute name (such as <code>allowUsersToChangePassword</code>) and value (such as <code>true</code> or <code>false</code>). </p>"""
    iam_id: NotRequired["capo_auditmanager.types.iam_arn.IamArn"]
    """<p> The unique identifier for the user or role that's associated with the evidence. </p>"""
    compliance_check: NotRequired["capo_auditmanager.types.string.String"]
    """<p>The evaluation status for automated evidence that falls under the compliance check category.</p> <ul> <li> <p>Audit Manager classes evidence as non-compliant if Security Hub CSPM reports a <i>Fail</i> result, or if Config reports a <i>Non-compliant</i> result.</p> </li> <li> <p>Audit Manager classes evidence as compliant if Security Hub CSPM reports a <i>Pass</i> result, or if Config reports a <i>Compliant</i> result.</p> </li> <li> <p>If a compliance check isn't available or applicable, then no compliance evaluation can be made for that evidence. This is the case if the evidence uses Config or Security Hub CSPM as the underlying data source type, but those services aren't enabled. This is also the case if the evidence uses an underlying data source type that doesn't support compliance checks (such as manual evidence, Amazon Web Services API calls, or CloudTrail). </p> </li> </ul>"""
    aws_organization: NotRequired["capo_auditmanager.types.string.String"]
    """<p> The Amazon Web Services account that the evidence is collected from, and its organization path. </p>"""
    aws_account_id: NotRequired["capo_auditmanager.types.account_id.AccountId"]
    """<p> The identifier for the Amazon Web Services account. </p>"""
    evidence_folder_id: NotRequired["capo_auditmanager.types.uuid.UUID"]
    """<p> The identifier for the folder that the evidence is stored in. </p>"""
    id: NotRequired["capo_auditmanager.types.uuid.UUID"]
    """<p> The identifier for the evidence. </p>"""
    assessment_report_selection: NotRequired["capo_auditmanager.types.string.String"]
    """<p> Specifies whether the evidence is included in the assessment report. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Evidence:
    out: Evidence = {}  # type: ignore[typeddict-item]
    if data.get("dataSource") is not None:
        out["data_source"] = data["dataSource"]
    if data.get("evidenceAwsAccountId") is not None:
        out["evidence_aws_account_id"] = data["evidenceAwsAccountId"]
    if data.get("time") is not None:
        import capo_auditmanager.types.timestamp

        out["time"] = capo_auditmanager.types.timestamp._deserialize_json(data["time"])
    if data.get("eventSource") is not None:
        out["event_source"] = data["eventSource"]
    if data.get("eventName") is not None:
        out["event_name"] = data["eventName"]
    if data.get("evidenceByType") is not None:
        out["evidence_by_type"] = data["evidenceByType"]
    if data.get("resourcesIncluded") is not None:
        import capo_auditmanager.types.resources

        out["resources_included"] = capo_auditmanager.types.resources._deserialize_json(
            data["resourcesIncluded"]
        )
    if data.get("attributes") is not None:
        import capo_auditmanager.types.evidence_attributes

        out["attributes"] = (
            capo_auditmanager.types.evidence_attributes._deserialize_json(
                data["attributes"]
            )
        )
    if data.get("iamId") is not None:
        out["iam_id"] = data["iamId"]
    if data.get("complianceCheck") is not None:
        out["compliance_check"] = data["complianceCheck"]
    if data.get("awsOrganization") is not None:
        out["aws_organization"] = data["awsOrganization"]
    if data.get("awsAccountId") is not None:
        out["aws_account_id"] = data["awsAccountId"]
    if data.get("evidenceFolderId") is not None:
        out["evidence_folder_id"] = data["evidenceFolderId"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("assessmentReportSelection") is not None:
        out["assessment_report_selection"] = data["assessmentReportSelection"]
    return out
