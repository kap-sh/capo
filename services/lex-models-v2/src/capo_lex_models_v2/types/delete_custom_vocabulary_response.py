"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#DeleteCustomVocabularyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.custom_vocabulary_status
    import capo_lex_models_v2.types.draft_bot_version
    import capo_lex_models_v2.types.id
    import capo_lex_models_v2.types.locale_id


class DeleteCustomVocabularyResponse(TypedDict, closed=True):
    bot_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>The identifier of the bot that the custom vocabulary was removed from.</p>"""
    bot_version: NotRequired[
        "capo_lex_models_v2.types.draft_bot_version.DraftBotVersion"
    ]
    """<p>The version of the bot that the custom vocabulary was removed from.</p>"""
    locale_id: NotRequired["capo_lex_models_v2.types.locale_id.LocaleId"]
    """<p>The locale identifier for the locale that the custom vocabulary was removed from.</p>"""
    custom_vocabulary_status: NotRequired[
        "capo_lex_models_v2.types.custom_vocabulary_status.CustomVocabularyStatus"
    ]
    """<p>The status of removing the custom vocabulary.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteCustomVocabularyResponse:
    out: DeleteCustomVocabularyResponse = {}  # type: ignore[typeddict-item]
    if data.get("botId") is not None:
        out["bot_id"] = data["botId"]
    if data.get("botVersion") is not None:
        out["bot_version"] = data["botVersion"]
    if data.get("localeId") is not None:
        out["locale_id"] = data["localeId"]
    if data.get("customVocabularyStatus") is not None:
        import capo_lex_models_v2.types.custom_vocabulary_status

        out["custom_vocabulary_status"] = (
            capo_lex_models_v2.types.custom_vocabulary_status._deserialize_json(
                data["customVocabularyStatus"]
            )
        )
    return out
