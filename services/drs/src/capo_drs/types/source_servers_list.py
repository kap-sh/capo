"""Generated from Smithy shape ``com.amazonaws.drs#SourceServersList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_drs.types.source_server

SourceServersList: TypeAlias = list["capo_drs.types.source_server.SourceServer"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SourceServersList:
    import capo_drs.types.source_server

    out: SourceServersList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_drs.types.source_server._deserialize_json(item))
    return out


def _redact_sensitive(value: SourceServersList) -> list[Any]:
    import capo_drs.types.source_server

    return [capo_drs.types.source_server._redact_sensitive(item) for item in value]
