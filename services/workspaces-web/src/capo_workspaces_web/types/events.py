"""Generated from Smithy shape ``com.amazonaws.workspacesweb#Events``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces_web.types.event

Events: TypeAlias = list["capo_workspaces_web.types.event.Event"]


# --- restJson1 ser/de ---
def _serialize_json(value: Events) -> list:
    import capo_workspaces_web.types.event

    out: list = []
    for item in value:
        out.append(capo_workspaces_web.types.event._serialize_json(item))
    return out


def _deserialize_json(data: list) -> Events:
    import capo_workspaces_web.types.event

    out: Events = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workspaces_web.types.event._deserialize_json(item))
    return out
