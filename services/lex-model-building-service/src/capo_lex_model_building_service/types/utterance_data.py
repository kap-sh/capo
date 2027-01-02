"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#UtteranceData``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.count
    import capo_lex_model_building_service.types.timestamp
    import capo_lex_model_building_service.types.utterance_string


class UtteranceData(TypedDict, closed=True):
    utterance_string: NotRequired[
        "capo_lex_model_building_service.types.utterance_string.UtteranceString"
    ]
    """<p>The text that was entered by the user or the text representation of an audio clip.</p>"""
    count: NotRequired["capo_lex_model_building_service.types.count.Count"]
    """<p>The number of times that the utterance was processed.</p>"""
    distinct_users: NotRequired["capo_lex_model_building_service.types.count.Count"]
    """<p>The total number of individuals that used the utterance.</p>"""
    first_uttered_date: NotRequired[
        "capo_lex_model_building_service.types.timestamp.Timestamp"
    ]
    """<p>The date that the utterance was first recorded.</p>"""
    last_uttered_date: NotRequired[
        "capo_lex_model_building_service.types.timestamp.Timestamp"
    ]
    """<p>The date that the utterance was last recorded.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UtteranceData:
    out: UtteranceData = {}  # type: ignore[typeddict-item]
    if data.get("utteranceString") is not None:
        out["utterance_string"] = data["utteranceString"]
    if data.get("count") is not None:
        out["count"] = data["count"]
    if data.get("distinctUsers") is not None:
        out["distinct_users"] = data["distinctUsers"]
    if data.get("firstUtteredDate") is not None:
        import capo_lex_model_building_service.types.timestamp

        out["first_uttered_date"] = (
            capo_lex_model_building_service.types.timestamp._deserialize_json(
                data["firstUtteredDate"]
            )
        )
    if data.get("lastUtteredDate") is not None:
        import capo_lex_model_building_service.types.timestamp

        out["last_uttered_date"] = (
            capo_lex_model_building_service.types.timestamp._deserialize_json(
                data["lastUtteredDate"]
            )
        )
    return out
