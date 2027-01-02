"""Generated from Smithy shape ``com.amazonaws.lexruntimev2#Interpretation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_runtime_v2.types.confidence_score
    import capo_lex_runtime_v2.types.intent
    import capo_lex_runtime_v2.types.interpretation_source
    import capo_lex_runtime_v2.types.sentiment_response


class Interpretation(TypedDict, closed=True):
    nlu_confidence: NotRequired[
        "capo_lex_runtime_v2.types.confidence_score.ConfidenceScore"
    ]
    """<p>Determines the threshold where Amazon Lex V2 will insert the <code>AMAZON.FallbackIntent</code>, <code>AMAZON.KendraSearchIntent</code>, or both when returning alternative intents in a response. <code>AMAZON.FallbackIntent</code> and <code>AMAZON.KendraSearchIntent</code> are only inserted if they are configured for the bot.</p>"""
    sentiment_response: NotRequired[
        "capo_lex_runtime_v2.types.sentiment_response.SentimentResponse"
    ]
    """<p>The sentiment expressed in an utterance. </p> <p>When the bot is configured to send utterances to Amazon Comprehend for sentiment analysis, this field contains the result of the analysis.</p>"""
    intent: NotRequired["capo_lex_runtime_v2.types.intent.Intent"]
    """<p>A list of intents that might satisfy the user's utterance. The intents are ordered by the confidence score.</p>"""
    interpretation_source: NotRequired[
        "capo_lex_runtime_v2.types.interpretation_source.InterpretationSource"
    ]
    """<p>Specifies the service that interpreted the input.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Interpretation:
    out: Interpretation = {}  # type: ignore[typeddict-item]
    if data.get("nluConfidence") is not None:
        import capo_lex_runtime_v2.types.confidence_score

        out["nlu_confidence"] = (
            capo_lex_runtime_v2.types.confidence_score._deserialize_json(
                data["nluConfidence"]
            )
        )
    if data.get("sentimentResponse") is not None:
        import capo_lex_runtime_v2.types.sentiment_response

        out["sentiment_response"] = (
            capo_lex_runtime_v2.types.sentiment_response._deserialize_json(
                data["sentimentResponse"]
            )
        )
    if data.get("intent") is not None:
        import capo_lex_runtime_v2.types.intent

        out["intent"] = capo_lex_runtime_v2.types.intent._deserialize_json(
            data["intent"]
        )
    if data.get("interpretationSource") is not None:
        import capo_lex_runtime_v2.types.interpretation_source

        out["interpretation_source"] = (
            capo_lex_runtime_v2.types.interpretation_source._deserialize_json(
                data["interpretationSource"]
            )
        )
    return out
