"""Generated from Smithy shape ``com.amazonaws.iam#GetRoleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_iam._protocol.xml import Element
from capo_iam.errors import DeserializationError

if TYPE_CHECKING:
    import capo_iam.types.role


class GetRoleResponse(TypedDict, closed=True):
    role: "capo_iam.types.role.Role"
    """<p>A structure containing details about the IAM role.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> GetRoleResponse:
    out: GetRoleResponse = {}  # type: ignore[typeddict-item]
    child_role = el.find("Role")
    if child_role is not None:
        import capo_iam.types.role

        out["role"] = capo_iam.types.role._deserialize_query(child_role)
    else:
        raise DeserializationError("GetRoleResponse.role required")
    return out
