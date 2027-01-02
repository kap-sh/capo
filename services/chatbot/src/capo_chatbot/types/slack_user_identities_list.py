"""Generated from Smithy shape ``com.amazonaws.chatbot#SlackUserIdentitiesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_chatbot.types.slack_user_identity

SlackUserIdentitiesList: TypeAlias = list[
    "capo_chatbot.types.slack_user_identity.SlackUserIdentity"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SlackUserIdentitiesList:
    import capo_chatbot.types.slack_user_identity

    out: SlackUserIdentitiesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_chatbot.types.slack_user_identity._deserialize_json(item))
    return out
