"""Generated from Smithy shape ``com.amazonaws.chatbot#ListMicrosoftTeamsConfiguredTeamsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chatbot.types.configured_teams_list
    import capo_chatbot.types.pagination_token


class ListMicrosoftTeamsConfiguredTeamsResult(TypedDict, closed=True):
    configured_teams: NotRequired[
        "capo_chatbot.types.configured_teams_list.ConfiguredTeamsList"
    ]
    """<p>A list of teams in Microsoft Teams that are configured with AWS Chatbot.</p>"""
    next_token: NotRequired["capo_chatbot.types.pagination_token.PaginationToken"]
    """<p>An optional token returned from a prior request. Use this token for pagination of results from this action. If this parameter is specified, the response includes only results beyond the token, up to the value specified by MaxResults.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListMicrosoftTeamsConfiguredTeamsResult:
    out: ListMicrosoftTeamsConfiguredTeamsResult = {}  # type: ignore[typeddict-item]
    if data.get("ConfiguredTeams") is not None:
        import capo_chatbot.types.configured_teams_list

        out["configured_teams"] = (
            capo_chatbot.types.configured_teams_list._deserialize_json(
                data["ConfiguredTeams"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
