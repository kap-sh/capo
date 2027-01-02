"""Generated from Smithy shape ``com.amazonaws.iot#ListRoleAliasesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.marker
    import capo_iot.types.role_aliases


class ListRoleAliasesResponse(TypedDict, closed=True):
    role_aliases: NotRequired["capo_iot.types.role_aliases.RoleAliases"]
    """<p>The role aliases.</p>"""
    next_marker: NotRequired["capo_iot.types.marker.Marker"]
    """<p>A marker used to get the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListRoleAliasesResponse:
    out: ListRoleAliasesResponse = {}  # type: ignore[typeddict-item]
    if data.get("roleAliases") is not None:
        import capo_iot.types.role_aliases

        out["role_aliases"] = capo_iot.types.role_aliases._deserialize_json(
            data["roleAliases"]
        )
    if data.get("nextMarker") is not None:
        out["next_marker"] = data["nextMarker"]
    return out
