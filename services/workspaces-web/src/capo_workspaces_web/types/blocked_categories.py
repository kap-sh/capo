"""Generated from Smithy shape ``com.amazonaws.workspacesweb#BlockedCategories``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces_web.types.category

BlockedCategories: TypeAlias = list["capo_workspaces_web.types.category.Category"]


# --- restJson1 ser/de ---
def _serialize_json(value: BlockedCategories) -> list:
    import capo_workspaces_web.types.category

    out: list = []
    for item in value:
        out.append(capo_workspaces_web.types.category._serialize_json(item))
    return out


def _deserialize_json(data: list) -> BlockedCategories:
    import capo_workspaces_web.types.category

    out: BlockedCategories = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workspaces_web.types.category._deserialize_json(item))
    return out
