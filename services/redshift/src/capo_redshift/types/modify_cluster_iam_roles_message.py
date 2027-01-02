"""Generated from Smithy shape ``com.amazonaws.redshift#ModifyClusterIamRolesMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.iam_role_arn_list
    import capo_redshift.types.string


class ModifyClusterIamRolesMessage(TypedDict, closed=True):
    cluster_identifier: NotRequired["capo_redshift.types.string.String"]
    """<p>The unique identifier of the cluster for which you want to associate or disassociate IAM roles.</p>"""
    add_iam_roles: NotRequired["capo_redshift.types.iam_role_arn_list.IamRoleArnList"]
    """<p>Zero or more IAM roles to associate with the cluster. The roles must be in their Amazon Resource Name (ARN) format. </p>"""
    remove_iam_roles: NotRequired[
        "capo_redshift.types.iam_role_arn_list.IamRoleArnList"
    ]
    """<p>Zero or more IAM roles in ARN format to disassociate from the cluster. </p>"""
    default_iam_role_arn: NotRequired["capo_redshift.types.string.String"]
    """<p>The Amazon Resource Name (ARN) for the IAM role that was set as default for the cluster when the cluster was last modified.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ModifyClusterIamRolesMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "cluster_identifier" in value:
        pairs.append(
            (f"{key_prefix}ClusterIdentifier", str(value["cluster_identifier"]))
        )
    if "add_iam_roles" in value:
        import capo_redshift.types.iam_role_arn_list

        capo_redshift.types.iam_role_arn_list._serialize_query(
            value["add_iam_roles"], pairs, f"{key_prefix}AddIamRoles"
        )
    if "remove_iam_roles" in value:
        import capo_redshift.types.iam_role_arn_list

        capo_redshift.types.iam_role_arn_list._serialize_query(
            value["remove_iam_roles"], pairs, f"{key_prefix}RemoveIamRoles"
        )
    if "default_iam_role_arn" in value:
        pairs.append(
            (f"{key_prefix}DefaultIamRoleArn", str(value["default_iam_role_arn"]))
        )
