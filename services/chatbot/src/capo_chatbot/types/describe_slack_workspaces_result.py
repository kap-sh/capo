"""Generated from Smithy shape ``com.amazonaws.chatbot#DescribeSlackWorkspacesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chatbot.types.pagination_token
    import capo_chatbot.types.slack_workspaces_list


class DescribeSlackWorkspacesResult(TypedDict, closed=True):
    slack_workspaces: NotRequired[
        "capo_chatbot.types.slack_workspaces_list.SlackWorkspacesList"
    ]
    """<p>A list of Slack workspaces registered with AWS Chatbot.</p>"""
    next_token: NotRequired["capo_chatbot.types.pagination_token.PaginationToken"]
    """<p> An optional token returned from a prior request. Use this token for pagination of results from this action. If this parameter is specified, the response includes only results beyond the token, up to the value specified by MaxResults. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeSlackWorkspacesResult:
    out: DescribeSlackWorkspacesResult = {}  # type: ignore[typeddict-item]
    if data.get("SlackWorkspaces") is not None:
        import capo_chatbot.types.slack_workspaces_list

        out["slack_workspaces"] = (
            capo_chatbot.types.slack_workspaces_list._deserialize_json(
                data["SlackWorkspaces"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
