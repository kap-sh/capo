"""Generated from Smithy shape ``com.amazonaws.workspaces#ModifyWorkspaceIamPropertiesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.arn
    import capo_workspaces.types.deletable_iam_properties_list
    import capo_workspaces.types.workspace_iam_resource_id


class ModifyWorkspaceIamPropertiesRequest(TypedDict, closed=True):
    resource_id: (
        "capo_workspaces.types.workspace_iam_resource_id.WorkspaceIamResourceId"
    )
    """<p>The identifier of the WorkSpace or of the WorkSpace directory.</p>"""
    workspace_iam_role_arn: NotRequired["capo_workspaces.types.arn.ARN"]
    """<p>The ARN of the IAM role to associate. Omit this member when you are removing the role with <code>PropertiesToDelete</code>.</p>"""
    properties_to_delete: NotRequired[
        "capo_workspaces.types.deletable_iam_properties_list.DeletableIamPropertiesList"
    ]
    """<p>The IAM properties to remove.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ModifyWorkspaceIamPropertiesRequest) -> dict:
    out: dict = {}
    out["ResourceId"] = value["resource_id"]
    if "workspace_iam_role_arn" in value:
        out["WorkspaceIamRoleArn"] = value["workspace_iam_role_arn"]
    if "properties_to_delete" in value:
        import capo_workspaces.types.deletable_iam_properties_list

        out["PropertiesToDelete"] = (
            capo_workspaces.types.deletable_iam_properties_list._serialize_aws_json_1_1(
                value["properties_to_delete"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ModifyWorkspaceIamPropertiesRequest) -> dict:
    out: dict = {}
    out["ResourceId"] = value["resource_id"]
    if "workspace_iam_role_arn" in value:
        out["WorkspaceIamRoleArn"] = value["workspace_iam_role_arn"]
    if "properties_to_delete" in value:
        import capo_workspaces.types.deletable_iam_properties_list

        out["PropertiesToDelete"] = (
            capo_workspaces.types.deletable_iam_properties_list._serialize_cbor(
                value["properties_to_delete"]
            )
        )
    return out
