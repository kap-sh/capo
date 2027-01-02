"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#UtteranceList``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.list_of_utterance
    import capo_lex_model_building_service.types.version


class UtteranceList(TypedDict, closed=True):
    bot_version: NotRequired["capo_lex_model_building_service.types.version.Version"]
    """<p>The version of the bot that processed the list.</p>"""
    utterances: NotRequired[
        "capo_lex_model_building_service.types.list_of_utterance.ListOfUtterance"
    ]
    """<p>One or more <a>UtteranceData</a> objects that contain information about the utterances that have been made to a bot. The maximum number of object is 100.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UtteranceList:
    out: UtteranceList = {}  # type: ignore[typeddict-item]
    if data.get("botVersion") is not None:
        out["bot_version"] = data["botVersion"]
    if data.get("utterances") is not None:
        import capo_lex_model_building_service.types.list_of_utterance

        out["utterances"] = (
            capo_lex_model_building_service.types.list_of_utterance._deserialize_json(
                data["utterances"]
            )
        )
    return out
