"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#ListUtteranceAnalyticsDataResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.id
    import capo_lex_models_v2.types.next_token
    import capo_lex_models_v2.types.utterance_specifications


class ListUtteranceAnalyticsDataResponse(TypedDict, closed=True):
    bot_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>The unique identifier of the bot that the utterances belong to.</p>"""
    next_token: NotRequired["capo_lex_models_v2.types.next_token.NextToken"]
    """<p>If the response from the ListUtteranceAnalyticsData operation contains more results than specified in the maxResults parameter, a token is returned in the response.</p> <p>Use the returned token in the nextToken parameter of a ListUtteranceAnalyticsData request to return the next page of results. For a complete set of results, call the ListUtteranceAnalyticsData operation until the nextToken returned in the response is null.</p>"""
    utterances: NotRequired[
        "capo_lex_models_v2.types.utterance_specifications.UtteranceSpecifications"
    ]
    """<p>A list of objects, each of which contains information about an utterance in a user session with your bot.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListUtteranceAnalyticsDataResponse:
    out: ListUtteranceAnalyticsDataResponse = {}  # type: ignore[typeddict-item]
    if data.get("botId") is not None:
        out["bot_id"] = data["botId"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("utterances") is not None:
        import capo_lex_models_v2.types.utterance_specifications

        out["utterances"] = (
            capo_lex_models_v2.types.utterance_specifications._deserialize_json(
                data["utterances"]
            )
        )
    return out
