"""Generated from Smithy shape ``com.amazonaws.ivsrealtime#ParticipantReplicaList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ivs_realtime.types.participant_replica

ParticipantReplicaList: TypeAlias = list[
    "capo_ivs_realtime.types.participant_replica.ParticipantReplica"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ParticipantReplicaList:
    import capo_ivs_realtime.types.participant_replica

    out: ParticipantReplicaList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ivs_realtime.types.participant_replica._deserialize_json(item))
    return out
