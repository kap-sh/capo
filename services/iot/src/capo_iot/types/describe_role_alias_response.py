"""Generated from Smithy shape ``com.amazonaws.iot#DescribeRoleAliasResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.role_alias_description


class DescribeRoleAliasResponse(TypedDict, closed=True):
    role_alias_description: NotRequired[
        "capo_iot.types.role_alias_description.RoleAliasDescription"
    ]
    """<p>The role alias description.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeRoleAliasResponse:
    out: DescribeRoleAliasResponse = {}  # type: ignore[typeddict-item]
    if data.get("roleAliasDescription") is not None:
        import capo_iot.types.role_alias_description

        out["role_alias_description"] = (
            capo_iot.types.role_alias_description._deserialize_json(
                data["roleAliasDescription"]
            )
        )
    return out
