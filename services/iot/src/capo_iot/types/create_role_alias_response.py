"""Generated from Smithy shape ``com.amazonaws.iot#CreateRoleAliasResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.role_alias
    import capo_iot.types.role_alias_arn


class CreateRoleAliasResponse(TypedDict, closed=True):
    role_alias: NotRequired["capo_iot.types.role_alias.RoleAlias"]
    """<p>The role alias.</p>"""
    role_alias_arn: NotRequired["capo_iot.types.role_alias_arn.RoleAliasArn"]
    """<p>The role alias ARN.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateRoleAliasResponse:
    out: CreateRoleAliasResponse = {}  # type: ignore[typeddict-item]
    if data.get("roleAlias") is not None:
        out["role_alias"] = data["roleAlias"]
    if data.get("roleAliasArn") is not None:
        out["role_alias_arn"] = data["roleAliasArn"]
    return out
