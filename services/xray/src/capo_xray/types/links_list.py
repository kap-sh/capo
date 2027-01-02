"""Generated from Smithy shape ``com.amazonaws.xray#LinksList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_xray.types.graph_link

LinksList: TypeAlias = list["capo_xray.types.graph_link.GraphLink"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LinksList:
    import capo_xray.types.graph_link

    out: LinksList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_xray.types.graph_link._deserialize_json(item))
    return out
