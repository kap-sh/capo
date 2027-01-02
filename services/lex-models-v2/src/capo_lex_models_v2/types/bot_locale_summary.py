"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#BotLocaleSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.bot_locale_status
    import capo_lex_models_v2.types.description
    import capo_lex_models_v2.types.locale_id
    import capo_lex_models_v2.types.locale_name
    import capo_lex_models_v2.types.timestamp


class BotLocaleSummary(TypedDict, closed=True):
    locale_id: NotRequired["capo_lex_models_v2.types.locale_id.LocaleId"]
    """<p>The language and locale of the bot locale.</p>"""
    locale_name: NotRequired["capo_lex_models_v2.types.locale_name.LocaleName"]
    """<p>The name of the bot locale.</p>"""
    description: NotRequired["capo_lex_models_v2.types.description.Description"]
    """<p>The description of the bot locale.</p>"""
    bot_locale_status: NotRequired[
        "capo_lex_models_v2.types.bot_locale_status.BotLocaleStatus"
    ]
    """<p>The current status of the bot locale. When the status is <code>Built</code> the locale is ready for use.</p>"""
    last_updated_date_time: NotRequired["capo_lex_models_v2.types.timestamp.Timestamp"]
    """<p>A timestamp of the date and time that the bot locale was last updated.</p>"""
    last_build_submitted_date_time: NotRequired[
        "capo_lex_models_v2.types.timestamp.Timestamp"
    ]
    """<p>A timestamp of the date and time that the bot locale was last built.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BotLocaleSummary:
    out: BotLocaleSummary = {}  # type: ignore[typeddict-item]
    if data.get("localeId") is not None:
        out["locale_id"] = data["localeId"]
    if data.get("localeName") is not None:
        out["locale_name"] = data["localeName"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("botLocaleStatus") is not None:
        import capo_lex_models_v2.types.bot_locale_status

        out["bot_locale_status"] = (
            capo_lex_models_v2.types.bot_locale_status._deserialize_json(
                data["botLocaleStatus"]
            )
        )
    if data.get("lastUpdatedDateTime") is not None:
        import capo_lex_models_v2.types.timestamp

        out["last_updated_date_time"] = (
            capo_lex_models_v2.types.timestamp._deserialize_json(
                data["lastUpdatedDateTime"]
            )
        )
    if data.get("lastBuildSubmittedDateTime") is not None:
        import capo_lex_models_v2.types.timestamp

        out["last_build_submitted_date_time"] = (
            capo_lex_models_v2.types.timestamp._deserialize_json(
                data["lastBuildSubmittedDateTime"]
            )
        )
    return out
