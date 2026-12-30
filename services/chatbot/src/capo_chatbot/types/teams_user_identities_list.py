"""Generated from Smithy shape ``com.amazonaws.chatbot#TeamsUserIdentitiesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_chatbot.types.teams_user_identity

TeamsUserIdentitiesList: TypeAlias = list[
    "capo_chatbot.types.teams_user_identity.TeamsUserIdentity"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> TeamsUserIdentitiesList:
    import capo_chatbot.types.teams_user_identity

    out: TeamsUserIdentitiesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_chatbot.types.teams_user_identity.deserialize_json(item))
    return out
