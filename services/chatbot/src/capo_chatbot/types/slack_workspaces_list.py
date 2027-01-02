"""Generated from Smithy shape ``com.amazonaws.chatbot#SlackWorkspacesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_chatbot.types.slack_workspace

SlackWorkspacesList: TypeAlias = list[
    "capo_chatbot.types.slack_workspace.SlackWorkspace"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SlackWorkspacesList:
    import capo_chatbot.types.slack_workspace

    out: SlackWorkspacesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_chatbot.types.slack_workspace._deserialize_json(item))
    return out
