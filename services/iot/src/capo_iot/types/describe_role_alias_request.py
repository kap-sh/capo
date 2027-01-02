"""Generated from Smithy shape ``com.amazonaws.iot#DescribeRoleAliasRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.role_alias


class DescribeRoleAliasRequest(TypedDict, closed=True):
    role_alias: "capo_iot.types.role_alias.RoleAlias"
    """<p>The role alias to describe.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeRoleAliasRequest) -> dict:
    out: dict = {}
    return out
