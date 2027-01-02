"""Generated from Smithy shape ``com.amazonaws.sso#RoleInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sso.types.account_id_type
    import capo_sso.types.role_name_type


class RoleInfo(TypedDict, closed=True):
    role_name: NotRequired["capo_sso.types.role_name_type.RoleNameType"]
    """<p>The friendly name of the role that is assigned to the user.</p>"""
    account_id: NotRequired["capo_sso.types.account_id_type.AccountIdType"]
    """<p>The identifier of the AWS account assigned to the user.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RoleInfo:
    out: RoleInfo = {}  # type: ignore[typeddict-item]
    if data.get("roleName") is not None:
        out["role_name"] = data["roleName"]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    return out
