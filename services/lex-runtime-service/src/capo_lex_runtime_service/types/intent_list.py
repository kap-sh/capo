"""Generated from Smithy shape ``com.amazonaws.lexruntimeservice#IntentList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_lex_runtime_service.types.predicted_intent

IntentList: TypeAlias = list[
    "capo_lex_runtime_service.types.predicted_intent.PredictedIntent"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IntentList:
    import capo_lex_runtime_service.types.predicted_intent

    out: IntentList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_runtime_service.types.predicted_intent._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: IntentList) -> list[Any]:
    import capo_lex_runtime_service.types.predicted_intent

    return [
        capo_lex_runtime_service.types.predicted_intent._redact_sensitive(item)
        for item in value
    ]
