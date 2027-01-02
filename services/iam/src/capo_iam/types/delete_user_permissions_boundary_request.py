"""Generated from Smithy shape ``com.amazonaws.iam#DeleteUserPermissionsBoundaryRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iam.types.user_name_type


class DeleteUserPermissionsBoundaryRequest(TypedDict, closed=True):
    user_name: "capo_iam.types.user_name_type.userNameType"
    """<p>The name (friendly name, not ARN) of the IAM user from which you want to remove the permissions boundary.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteUserPermissionsBoundaryRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}UserName", str(value["user_name"])))
