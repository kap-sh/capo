"""Generated from Smithy shape ``com.amazonaws.rds#DBClusterAssociatedRole``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rds.types.iam_role_arn
    import capo_rds.types.string


class DBClusterAssociatedRole(TypedDict, closed=True):
    role_arn: "capo_rds.types.iam_role_arn.IAMRoleArn"
    """<p>The Amazon Resource Name (ARN) of the IAM role to associate with the DB cluster.</p>"""
    feature_name: NotRequired["capo_rds.types.string.String"]
    """<p>The name of the feature associated with the IAM role. For information about supported feature names, see <a>DBEngineVersion</a>.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DBClusterAssociatedRole, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}RoleArn", str(value["role_arn"])))
    if "feature_name" in value:
        pairs.append((f"{key_prefix}FeatureName", str(value["feature_name"])))
