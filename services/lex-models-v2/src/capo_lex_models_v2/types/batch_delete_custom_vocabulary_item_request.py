"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#BatchDeleteCustomVocabularyItemRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.bot_version
    import capo_lex_models_v2.types.delete_custom_vocabulary_items_list
    import capo_lex_models_v2.types.id
    import capo_lex_models_v2.types.locale_id


class BatchDeleteCustomVocabularyItemRequest(TypedDict, closed=True):
    bot_id: "capo_lex_models_v2.types.id.Id"
    """<p>The identifier of the bot associated with this custom vocabulary.</p>"""
    bot_version: "capo_lex_models_v2.types.bot_version.BotVersion"
    """<p>The identifier of the version of the bot associated with this custom vocabulary.</p>"""
    locale_id: "capo_lex_models_v2.types.locale_id.LocaleId"
    """<p>The identifier of the language and locale where this custom vocabulary is used. The string must match one of the supported locales. For more information, see <a href="https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html"> Supported Languages </a>.</p>"""
    custom_vocabulary_item_list: "capo_lex_models_v2.types.delete_custom_vocabulary_items_list.DeleteCustomVocabularyItemsList"
    """<p>A list of custom vocabulary items requested to be deleted. Each entry must contain the unique custom vocabulary entry identifier.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: BatchDeleteCustomVocabularyItemRequest) -> dict:
    out: dict = {}
    import capo_lex_models_v2.types.delete_custom_vocabulary_items_list

    out["customVocabularyItemList"] = (
        capo_lex_models_v2.types.delete_custom_vocabulary_items_list.serialize_json(
            value["custom_vocabulary_item_list"]
        )
    )
    return out


def deserialize_json(data: dict) -> BatchDeleteCustomVocabularyItemRequest:
    out: BatchDeleteCustomVocabularyItemRequest = {}  # type: ignore[typeddict-item]
    if data.get("botId") is not None:
        out["bot_id"] = data["botId"]
    else:
        out["bot_id"] = ""
    if data.get("botVersion") is not None:
        out["bot_version"] = data["botVersion"]
    else:
        out["bot_version"] = ""
    if data.get("localeId") is not None:
        out["locale_id"] = data["localeId"]
    else:
        out["locale_id"] = ""
    if data.get("customVocabularyItemList") is not None:
        import capo_lex_models_v2.types.delete_custom_vocabulary_items_list

        out["custom_vocabulary_item_list"] = (
            capo_lex_models_v2.types.delete_custom_vocabulary_items_list.deserialize_json(
                data["customVocabularyItemList"]
            )
        )
    else:
        out["custom_vocabulary_item_list"] = []
    return out
