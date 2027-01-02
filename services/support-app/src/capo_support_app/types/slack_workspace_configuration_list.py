"""Generated from Smithy shape ``com.amazonaws.supportapp#SlackWorkspaceConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_support_app.types.slack_workspace_configuration

SlackWorkspaceConfigurationList: TypeAlias = list[
    "capo_support_app.types.slack_workspace_configuration.SlackWorkspaceConfiguration"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SlackWorkspaceConfigurationList:
    import capo_support_app.types.slack_workspace_configuration

    out: SlackWorkspaceConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_support_app.types.slack_workspace_configuration._deserialize_json(item)
        )
    return out
