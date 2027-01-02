"""Generated from Smithy shape ``com.amazonaws.drs#ParticipatingServers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_drs.types.participating_server

ParticipatingServers: TypeAlias = list[
    "capo_drs.types.participating_server.ParticipatingServer"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ParticipatingServers:
    import capo_drs.types.participating_server

    out: ParticipatingServers = []
    for item in data:
        if item is None:
            continue
        out.append(capo_drs.types.participating_server._deserialize_json(item))
    return out
