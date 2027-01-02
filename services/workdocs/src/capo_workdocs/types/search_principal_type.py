"""Generated from Smithy shape ``com.amazonaws.workdocs#SearchPrincipalType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workdocs.types.id_type
    import capo_workdocs.types.search_principal_role_list


class SearchPrincipalType(TypedDict, closed=True):
    id: "capo_workdocs.types.id_type.IdType"
    """<p>UserIds or GroupIds.</p>"""
    roles: NotRequired[
        "capo_workdocs.types.search_principal_role_list.SearchPrincipalRoleList"
    ]
    """<p>The Role of a User or Group.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SearchPrincipalType) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    if "roles" in value:
        import capo_workdocs.types.search_principal_role_list

        out["Roles"] = capo_workdocs.types.search_principal_role_list._serialize_json(
            value["roles"]
        )
    return out
