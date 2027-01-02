"""Generated from Smithy shape ``com.amazonaws.fsx#ActiveDirectoryBackupAttributes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.active_directory_fully_qualified_name
    import capo_fsx.types.directory_id
    import capo_fsx.types.resource_arn


class ActiveDirectoryBackupAttributes(TypedDict, closed=True):
    domain_name: NotRequired[
        "capo_fsx.types.active_directory_fully_qualified_name.ActiveDirectoryFullyQualifiedName"
    ]
    """<p>The fully qualified domain name of the self-managed Active Directory directory.</p>"""
    active_directory_id: NotRequired["capo_fsx.types.directory_id.DirectoryId"]
    """<p>The ID of the Amazon Web Services Managed Microsoft Active Directory instance to which the file system is joined.</p>"""
    resource_arn: NotRequired["capo_fsx.types.resource_arn.ResourceARN"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ActiveDirectoryBackupAttributes:
    out: ActiveDirectoryBackupAttributes = {}  # type: ignore[typeddict-item]
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    if data.get("ActiveDirectoryId") is not None:
        out["active_directory_id"] = data["ActiveDirectoryId"]
    if data.get("ResourceARN") is not None:
        out["resource_arn"] = data["ResourceARN"]
    return out
