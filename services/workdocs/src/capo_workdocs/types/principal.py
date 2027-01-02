"""Generated from Smithy shape ``com.amazonaws.workdocs#Principal``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workdocs.types.id_type
    import capo_workdocs.types.permission_info_list
    import capo_workdocs.types.principal_type


class Principal(TypedDict, closed=True):
    id: NotRequired["capo_workdocs.types.id_type.IdType"]
    """<p>The ID of the resource.</p>"""
    type: NotRequired["capo_workdocs.types.principal_type.PrincipalType"]
    """<p>The type of resource.</p>"""
    roles: NotRequired["capo_workdocs.types.permission_info_list.PermissionInfoList"]
    """<p>The permission information for the resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Principal:
    out: Principal = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Type") is not None:
        import capo_workdocs.types.principal_type

        out["type"] = capo_workdocs.types.principal_type._deserialize_json(data["Type"])
    if data.get("Roles") is not None:
        import capo_workdocs.types.permission_info_list

        out["roles"] = capo_workdocs.types.permission_info_list._deserialize_json(
            data["Roles"]
        )
    return out
