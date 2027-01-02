"""Generated from Smithy shape ``com.amazonaws.connect#ParticipantTimerConfigList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.participant_timer_configuration

ParticipantTimerConfigList: TypeAlias = list[
    "capo_connect.types.participant_timer_configuration.ParticipantTimerConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ParticipantTimerConfigList) -> list:
    import capo_connect.types.participant_timer_configuration

    out: list = []
    for item in value:
        out.append(
            capo_connect.types.participant_timer_configuration._serialize_json(item)
        )
    return out
