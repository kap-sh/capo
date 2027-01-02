"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#StopBotAnalyzerResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.bot_analyzer_status
    import capo_lex_models_v2.types.draft_bot_version
    import capo_lex_models_v2.types.id
    import capo_lex_models_v2.types.locale_id
    import capo_lex_models_v2.types.uuid


class StopBotAnalyzerResponse(TypedDict, closed=True):
    bot_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>The unique identifier of the bot.</p>"""
    bot_version: NotRequired[
        "capo_lex_models_v2.types.draft_bot_version.DraftBotVersion"
    ]
    """<p>The version of the bot.</p>"""
    locale_id: NotRequired["capo_lex_models_v2.types.locale_id.LocaleId"]
    """<p>The locale identifier of the bot locale.</p>"""
    bot_analyzer_status: NotRequired[
        "capo_lex_models_v2.types.bot_analyzer_status.BotAnalyzerStatus"
    ]
    """<p>The updated status of the analysis. The status will be <code>Stopping</code> and will eventually transition to <code>Stopped</code>.</p> <p>Valid Values: <code>Processing | Available | Failed | Stopping | Stopped</code> </p>"""
    bot_analyzer_request_id: NotRequired["capo_lex_models_v2.types.uuid.UUID"]
    """<p>The unique identifier of the analysis request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StopBotAnalyzerResponse:
    out: StopBotAnalyzerResponse = {}  # type: ignore[typeddict-item]
    if data.get("botId") is not None:
        out["bot_id"] = data["botId"]
    if data.get("botVersion") is not None:
        out["bot_version"] = data["botVersion"]
    if data.get("localeId") is not None:
        out["locale_id"] = data["localeId"]
    if data.get("botAnalyzerStatus") is not None:
        import capo_lex_models_v2.types.bot_analyzer_status

        out["bot_analyzer_status"] = (
            capo_lex_models_v2.types.bot_analyzer_status._deserialize_json(
                data["botAnalyzerStatus"]
            )
        )
    if data.get("botAnalyzerRequestId") is not None:
        out["bot_analyzer_request_id"] = data["botAnalyzerRequestId"]
    return out
