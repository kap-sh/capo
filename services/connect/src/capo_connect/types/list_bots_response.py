"""Generated from Smithy shape ``com.amazonaws.connect#ListBotsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.lex_bot_config_list
    import capo_connect.types.next_token


class ListBotsResponse(TypedDict, closed=True):
    lex_bots: NotRequired["capo_connect.types.lex_bot_config_list.LexBotConfigList"]
    """<p>The names and Amazon Web Services Regions of the Amazon Lex or Amazon Lex V2 bots associated with the specified instance.</p>"""
    next_token: NotRequired["capo_connect.types.next_token.NextToken"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListBotsResponse:
    out: ListBotsResponse = {}  # type: ignore[typeddict-item]
    if data.get("LexBots") is not None:
        import capo_connect.types.lex_bot_config_list

        out["lex_bots"] = capo_connect.types.lex_bot_config_list._deserialize_json(
            data["LexBots"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
