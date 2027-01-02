"""Generated from Smithy shape ``com.amazonaws.supportapp#ListSlackWorkspaceConfigurationsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_support_app.types.pagination_token
    import capo_support_app.types.slack_workspace_configuration_list


class ListSlackWorkspaceConfigurationsResult(TypedDict, closed=True):
    next_token: NotRequired["capo_support_app.types.pagination_token.paginationToken"]
    """<p>The point where pagination should resume when the response returns only partial results.</p>"""
    slack_workspace_configurations: NotRequired[
        "capo_support_app.types.slack_workspace_configuration_list.SlackWorkspaceConfigurationList"
    ]
    """<p>The configurations for a Slack workspace.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSlackWorkspaceConfigurationsResult:
    out: ListSlackWorkspaceConfigurationsResult = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("slackWorkspaceConfigurations") is not None:
        import capo_support_app.types.slack_workspace_configuration_list

        out["slack_workspace_configurations"] = (
            capo_support_app.types.slack_workspace_configuration_list._deserialize_json(
                data["slackWorkspaceConfigurations"]
            )
        )
    return out
