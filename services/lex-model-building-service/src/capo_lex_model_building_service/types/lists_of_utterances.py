"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#ListsOfUtterances``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.utterance_list

ListsOfUtterances: TypeAlias = list[
    "capo_lex_model_building_service.types.utterance_list.UtteranceList"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListsOfUtterances:
    import capo_lex_model_building_service.types.utterance_list

    out: ListsOfUtterances = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_model_building_service.types.utterance_list._deserialize_json(item)
        )
    return out
