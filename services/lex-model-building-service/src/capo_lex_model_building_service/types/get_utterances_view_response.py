"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#GetUtterancesViewResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.bot_name
    import capo_lex_model_building_service.types.lists_of_utterances


class GetUtterancesViewResponse(TypedDict, closed=True):
    bot_name: NotRequired["capo_lex_model_building_service.types.bot_name.BotName"]
    """<p>The name of the bot for which utterance information was returned.</p>"""
    utterances: NotRequired[
        "capo_lex_model_building_service.types.lists_of_utterances.ListsOfUtterances"
    ]
    """<p>An array of <a>UtteranceList</a> objects, each containing a list of <a>UtteranceData</a> objects describing the utterances that were processed by your bot. The response contains a maximum of 100 <code>UtteranceData</code> objects for each version. Amazon Lex returns the most frequent utterances received by the bot in the last 15 days.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetUtterancesViewResponse:
    out: GetUtterancesViewResponse = {}  # type: ignore[typeddict-item]
    if data.get("botName") is not None:
        out["bot_name"] = data["botName"]
    if data.get("utterances") is not None:
        import capo_lex_model_building_service.types.lists_of_utterances

        out["utterances"] = (
            capo_lex_model_building_service.types.lists_of_utterances._deserialize_json(
                data["utterances"]
            )
        )
    return out
