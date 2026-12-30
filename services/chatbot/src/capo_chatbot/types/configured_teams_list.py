"""Generated from Smithy shape ``com.amazonaws.chatbot#ConfiguredTeamsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_chatbot.types.configured_team

ConfiguredTeamsList: TypeAlias = list[
    "capo_chatbot.types.configured_team.ConfiguredTeam"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ConfiguredTeamsList:
    import capo_chatbot.types.configured_team

    out: ConfiguredTeamsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_chatbot.types.configured_team.deserialize_json(item))
    return out
