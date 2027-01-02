"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#IntentUtteranceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.utterance

IntentUtteranceList: TypeAlias = list[
    "capo_lex_model_building_service.types.utterance.Utterance"
]


# --- restJson1 ser/de ---
def _serialize_json(value: IntentUtteranceList) -> list:
    return list(value)


def _deserialize_json(data: list) -> IntentUtteranceList:
    return [item for item in data if item is not None]
