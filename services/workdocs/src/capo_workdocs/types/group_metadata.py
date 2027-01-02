"""Generated from Smithy shape ``com.amazonaws.workdocs#GroupMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workdocs.types.group_name_type
    import capo_workdocs.types.id_type


class GroupMetadata(TypedDict, closed=True):
    id: NotRequired["capo_workdocs.types.id_type.IdType"]
    """<p>The ID of the user group.</p>"""
    name: NotRequired["capo_workdocs.types.group_name_type.GroupNameType"]
    """<p>The name of the group.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GroupMetadata:
    out: GroupMetadata = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    return out
