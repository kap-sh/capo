"""Generated from Smithy shape ``com.amazonaws.drs#SourceNetworksList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_drs.types.source_network

SourceNetworksList: TypeAlias = list["capo_drs.types.source_network.SourceNetwork"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SourceNetworksList:
    import capo_drs.types.source_network

    out: SourceNetworksList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_drs.types.source_network._deserialize_json(item))
    return out


def _redact_sensitive(value: SourceNetworksList) -> list[Any]:
    import capo_drs.types.source_network

    return [capo_drs.types.source_network._redact_sensitive(item) for item in value]
