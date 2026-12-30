"""Generated from Smithy shape ``com.amazonaws.connect#WorkspacePageList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.workspace_page

WorkspacePageList: TypeAlias = list["capo_connect.types.workspace_page.WorkspacePage"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> WorkspacePageList:
    import capo_connect.types.workspace_page

    out: WorkspacePageList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.workspace_page.deserialize_json(item))
    return out
