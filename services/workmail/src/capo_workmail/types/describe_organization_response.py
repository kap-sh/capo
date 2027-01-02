"""Generated from Smithy shape ``com.amazonaws.workmail#DescribeOrganizationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.amazon_resource_name
    import capo_workmail.types.boolean
    import capo_workmail.types.organization_id
    import capo_workmail.types.organization_name
    import capo_workmail.types.string
    import capo_workmail.types.timestamp
    import capo_workmail.types.work_mail_identifier


class DescribeOrganizationResponse(TypedDict, closed=True):
    organization_id: NotRequired["capo_workmail.types.organization_id.OrganizationId"]
    """<p>The identifier of an organization.</p>"""
    alias: NotRequired["capo_workmail.types.organization_name.OrganizationName"]
    """<p>The alias for an organization.</p>"""
    state: NotRequired["capo_workmail.types.string.String"]
    """<p>The state of an organization.</p>"""
    directory_id: NotRequired["capo_workmail.types.string.String"]
    """<p>The identifier for the directory associated with an WorkMail organization.</p>"""
    directory_type: NotRequired["capo_workmail.types.string.String"]
    """<p>The type of directory associated with the WorkMail organization.</p>"""
    default_mail_domain: NotRequired["capo_workmail.types.string.String"]
    """<p>The default mail domain associated with the organization.</p>"""
    completed_date: NotRequired["capo_workmail.types.timestamp.Timestamp"]
    """<p>The date at which the organization became usable in the WorkMail context, in UNIX epoch time format.</p>"""
    error_message: NotRequired["capo_workmail.types.string.String"]
    """<p>(Optional) The error message indicating if unexpected behavior was encountered with regards to the organization.</p>"""
    arn: NotRequired["capo_workmail.types.amazon_resource_name.AmazonResourceName"]
    """<p>The Amazon Resource Name (ARN) of the organization.</p>"""
    migration_admin: NotRequired[
        "capo_workmail.types.work_mail_identifier.WorkMailIdentifier"
    ]
    """<p>The user ID of the migration admin if migration is enabled for the organization.</p>"""
    interoperability_enabled: "capo_workmail.types.boolean.Boolean"
    """<p>Indicates if interoperability is enabled for this organization.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeOrganizationResponse:
    out: DescribeOrganizationResponse = {}  # type: ignore[typeddict-item]
    if data.get("OrganizationId") is not None:
        out["organization_id"] = data["OrganizationId"]
    if data.get("Alias") is not None:
        out["alias"] = data["Alias"]
    if data.get("State") is not None:
        out["state"] = data["State"]
    if data.get("DirectoryId") is not None:
        out["directory_id"] = data["DirectoryId"]
    if data.get("DirectoryType") is not None:
        out["directory_type"] = data["DirectoryType"]
    if data.get("DefaultMailDomain") is not None:
        out["default_mail_domain"] = data["DefaultMailDomain"]
    if data.get("CompletedDate") is not None:
        import capo_workmail.types.timestamp

        out["completed_date"] = capo_workmail.types.timestamp._deserialize_aws_json_1_1(
            data["CompletedDate"]
        )
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    if data.get("ARN") is not None:
        out["arn"] = data["ARN"]
    if data.get("MigrationAdmin") is not None:
        out["migration_admin"] = data["MigrationAdmin"]
    if data.get("InteroperabilityEnabled") is not None:
        out["interoperability_enabled"] = data["InteroperabilityEnabled"]
    else:
        out["interoperability_enabled"] = False
    return out
