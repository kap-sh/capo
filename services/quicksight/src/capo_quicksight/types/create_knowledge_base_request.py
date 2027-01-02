"""Generated from Smithy shape ``com.amazonaws.quicksight#CreateKnowledgeBaseRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.access_control_configuration
    import capo_quicksight.types.data_source_arn
    import capo_quicksight.types.kb_aws_account_id
    import capo_quicksight.types.knowledge_base_configuration
    import capo_quicksight.types.knowledge_base_description
    import capo_quicksight.types.knowledge_base_id
    import capo_quicksight.types.knowledge_base_name
    import capo_quicksight.types.media_extraction_configuration
    import capo_quicksight.types.resource_permission_list
    import capo_quicksight.types.string
    import capo_quicksight.types.tag_list


class CreateKnowledgeBaseRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.kb_aws_account_id.KbAwsAccountId"
    """<p>The ID of the Amazon Web Services account that contains the knowledge base.</p>"""
    knowledge_base_id: "capo_quicksight.types.knowledge_base_id.KnowledgeBaseId"
    """<p>The unique identifier for the knowledge base.</p>"""
    name: "capo_quicksight.types.knowledge_base_name.KnowledgeBaseName"
    """<p>The name of the knowledge base.</p>"""
    data_source_arn: "capo_quicksight.types.data_source_arn.DataSourceArn"
    """<p>The Amazon Resource Name (ARN) of the data source for the knowledge base.</p>"""
    knowledge_base_configuration: (
        "capo_quicksight.types.knowledge_base_configuration.KnowledgeBaseConfiguration"
    )
    description: NotRequired[
        "capo_quicksight.types.knowledge_base_description.KnowledgeBaseDescription"
    ]
    """<p>A description for the knowledge base. If you don't specify a description, the knowledge base is created without one.</p>"""
    permissions: NotRequired[
        "capo_quicksight.types.resource_permission_list.ResourcePermissionList"
    ]
    """<p>A list of resource permissions on the knowledge base. Each entry grants a specified Amazon QuickSight principal either owner or viewer access. If you don't specify permissions, only the primary owner (if provided) receives owner access.</p>"""
    media_extraction_configuration: NotRequired[
        "capo_quicksight.types.media_extraction_configuration.MediaExtractionConfiguration"
    ]
    access_control_configuration: NotRequired[
        "capo_quicksight.types.access_control_configuration.AccessControlConfiguration"
    ]
    """<p>The access control configuration for the knowledge base. If you don't specify this parameter, document-level ACLs are disabled.</p>"""
    primary_owner_arn: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the Amazon QuickSight user or group to set as the primary owner of the knowledge base. The specified principal is always granted owner access, regardless of what is specified in the <code>Permissions</code> field.</p> <p>This must be an Amazon QuickSight principal ARN, not an IAM user or role ARN. The API caller is never assigned as the owner automatically. If you don't specify a primary owner and don't grant owner access in <code>Permissions</code>, the knowledge base is created without an owner, even when you call the operation as an Amazon QuickSight user.</p> <p>When you call <code>CreateKnowledgeBase</code> as an IAM user or an assumed IAM role, specify <code>PrimaryOwnerArn</code> (as an Amazon QuickSight principal ARN) or an owner entry in <code>Permissions</code> so that the knowledge base has an owner. Although optional, specifying a primary owner is recommended.</p>"""
    tags: NotRequired["capo_quicksight.types.tag_list.TagList"]
    """<p>The tags to assign to the knowledge base. If you don't specify tags, the knowledge base is created without tags.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateKnowledgeBaseRequest) -> dict:
    out: dict = {}
    out["KnowledgeBaseId"] = value["knowledge_base_id"]
    out["Name"] = value["name"]
    out["DataSourceArn"] = value["data_source_arn"]
    import capo_quicksight.types.knowledge_base_configuration

    out["KnowledgeBaseConfiguration"] = (
        capo_quicksight.types.knowledge_base_configuration._serialize_json(
            value["knowledge_base_configuration"]
        )
    )
    if "description" in value:
        out["Description"] = value["description"]
    if "permissions" in value:
        import capo_quicksight.types.resource_permission_list

        out["Permissions"] = (
            capo_quicksight.types.resource_permission_list._serialize_json(
                value["permissions"]
            )
        )
    if "media_extraction_configuration" in value:
        import capo_quicksight.types.media_extraction_configuration

        out["MediaExtractionConfiguration"] = (
            capo_quicksight.types.media_extraction_configuration._serialize_json(
                value["media_extraction_configuration"]
            )
        )
    if "access_control_configuration" in value:
        import capo_quicksight.types.access_control_configuration

        out["AccessControlConfiguration"] = (
            capo_quicksight.types.access_control_configuration._serialize_json(
                value["access_control_configuration"]
            )
        )
    if "primary_owner_arn" in value:
        out["PrimaryOwnerArn"] = value["primary_owner_arn"]
    if "tags" in value:
        import capo_quicksight.types.tag_list

        out["Tags"] = capo_quicksight.types.tag_list._serialize_json(value["tags"])
    return out


def _redact_sensitive(value: CreateKnowledgeBaseRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "knowledge_base_configuration" in value:
        out["knowledge_base_configuration"] = "*** Sensitive Data Redacted ***"
    return out
