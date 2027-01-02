"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#FailedCustomVocabularyItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.error_code
    import capo_lex_models_v2.types.error_message
    import capo_lex_models_v2.types.item_id


class FailedCustomVocabularyItem(TypedDict, closed=True):
    item_id: NotRequired["capo_lex_models_v2.types.item_id.ItemId"]
    """<p>The unique item identifer for the failed custom vocabulary item from the custom vocabulary list.</p>"""
    error_message: NotRequired["capo_lex_models_v2.types.error_message.ErrorMessage"]
    """<p>The error message for the failed custom vocabulary item from the custom vocabulary list.</p>"""
    error_code: NotRequired["capo_lex_models_v2.types.error_code.ErrorCode"]
    """<p>The unique error code for the failed custom vocabulary item from the custom vocabulary list.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FailedCustomVocabularyItem:
    out: FailedCustomVocabularyItem = {}  # type: ignore[typeddict-item]
    if data.get("itemId") is not None:
        out["item_id"] = data["itemId"]
    if data.get("errorMessage") is not None:
        out["error_message"] = data["errorMessage"]
    if data.get("errorCode") is not None:
        import capo_lex_models_v2.types.error_code

        out["error_code"] = capo_lex_models_v2.types.error_code._deserialize_json(
            data["errorCode"]
        )
    return out
