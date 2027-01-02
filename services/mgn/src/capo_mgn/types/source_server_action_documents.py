"""Generated from Smithy shape ``com.amazonaws.mgn#SourceServerActionDocuments``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.source_server_action_document

SourceServerActionDocuments: TypeAlias = list[
    "capo_mgn.types.source_server_action_document.SourceServerActionDocument"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SourceServerActionDocuments:
    import capo_mgn.types.source_server_action_document

    out: SourceServerActionDocuments = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mgn.types.source_server_action_document._deserialize_json(item))
    return out
