"""Generated from Smithy shape ``com.amazonaws.chatbot#ListMicrosoftTeamsUserIdentitiesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chatbot.types.pagination_token
    import capo_chatbot.types.teams_user_identities_list


class ListMicrosoftTeamsUserIdentitiesResult(TypedDict, closed=True):
    teams_user_identities: NotRequired[
        "capo_chatbot.types.teams_user_identities_list.TeamsUserIdentitiesList"
    ]
    """<p>User level permissions associated to a channel configuration.</p>"""
    next_token: NotRequired["capo_chatbot.types.pagination_token.PaginationToken"]
    """<p>An optional token returned from a prior request. Use this token for pagination of results from this action. If this parameter is specified, the response includes only results beyond the token, up to the value specified by MaxResults. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListMicrosoftTeamsUserIdentitiesResult:
    out: ListMicrosoftTeamsUserIdentitiesResult = {}  # type: ignore[typeddict-item]
    if data.get("TeamsUserIdentities") is not None:
        import capo_chatbot.types.teams_user_identities_list

        out["teams_user_identities"] = (
            capo_chatbot.types.teams_user_identities_list._deserialize_json(
                data["TeamsUserIdentities"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
