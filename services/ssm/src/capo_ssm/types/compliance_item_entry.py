"""Generated from Smithy shape ``com.amazonaws.ssm#ComplianceItemEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.compliance_item_details
    import capo_ssm.types.compliance_item_id
    import capo_ssm.types.compliance_item_title
    import capo_ssm.types.compliance_severity
    import capo_ssm.types.compliance_status


class ComplianceItemEntry(TypedDict, closed=True):
    id: NotRequired["capo_ssm.types.compliance_item_id.ComplianceItemId"]
    """<p>The compliance item ID. For example, if the compliance item is a Windows patch, the ID could be the number of the KB article.</p>"""
    title: NotRequired["capo_ssm.types.compliance_item_title.ComplianceItemTitle"]
    """<p>The title of the compliance item. For example, if the compliance item is a Windows patch, the title could be the title of the KB article for the patch; for example: Security Update for Active Directory Federation Services. </p>"""
    severity: "capo_ssm.types.compliance_severity.ComplianceSeverity"
    """<p>The severity of the compliance status. Severity can be one of the following: Critical, High, Medium, Low, Informational, Unspecified.</p>"""
    status: "capo_ssm.types.compliance_status.ComplianceStatus"
    """<p>The status of the compliance item. An item is either COMPLIANT or NON_COMPLIANT.</p>"""
    details: NotRequired["capo_ssm.types.compliance_item_details.ComplianceItemDetails"]
    """<p>A "Key": "Value" tag combination for the compliance item.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ComplianceItemEntry) -> dict:
    out: dict = {}
    if "id" in value:
        out["Id"] = value["id"]
    if "title" in value:
        out["Title"] = value["title"]
    import capo_ssm.types.compliance_severity

    out["Severity"] = capo_ssm.types.compliance_severity._serialize_aws_json_1_1(
        value["severity"]
    )
    import capo_ssm.types.compliance_status

    out["Status"] = capo_ssm.types.compliance_status._serialize_aws_json_1_1(
        value["status"]
    )
    if "details" in value:
        import capo_ssm.types.compliance_item_details

        out["Details"] = capo_ssm.types.compliance_item_details._serialize_aws_json_1_1(
            value["details"]
        )
    return out
