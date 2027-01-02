"""Generated from Smithy shape ``com.amazonaws.iam#DeleteServiceLinkedRoleRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iam.types.role_name_type


class DeleteServiceLinkedRoleRequest(TypedDict, closed=True):
    role_name: "capo_iam.types.role_name_type.roleNameType"
    """<p>The name of the service-linked role to be deleted.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteServiceLinkedRoleRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}RoleName", str(value["role_name"])))
