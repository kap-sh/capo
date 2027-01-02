"""Generated from Smithy shape ``com.amazonaws.ivsrealtime#ParticipantList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ivs_realtime.types.participant_summary

ParticipantList: TypeAlias = list[
    "capo_ivs_realtime.types.participant_summary.ParticipantSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ParticipantList:
    import capo_ivs_realtime.types.participant_summary

    out: ParticipantList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ivs_realtime.types.participant_summary._deserialize_json(item))
    return out
