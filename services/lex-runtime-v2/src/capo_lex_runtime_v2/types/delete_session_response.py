"""Generated from Smithy shape ``com.amazonaws.lexruntimev2#DeleteSessionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_runtime_v2.types.bot_alias_identifier
    import capo_lex_runtime_v2.types.bot_identifier
    import capo_lex_runtime_v2.types.locale_id
    import capo_lex_runtime_v2.types.session_id


class DeleteSessionResponse(TypedDict, closed=True):
    bot_id: NotRequired["capo_lex_runtime_v2.types.bot_identifier.BotIdentifier"]
    """<p>The identifier of the bot that contained the session data.</p>"""
    bot_alias_id: NotRequired[
        "capo_lex_runtime_v2.types.bot_alias_identifier.BotAliasIdentifier"
    ]
    """<p>The alias identifier in use for the bot that contained the session data.</p>"""
    locale_id: NotRequired["capo_lex_runtime_v2.types.locale_id.LocaleId"]
    """<p>The locale where the session was used.</p>"""
    session_id: NotRequired["capo_lex_runtime_v2.types.session_id.SessionId"]
    """<p>The identifier of the deleted session.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteSessionResponse:
    out: DeleteSessionResponse = {}  # type: ignore[typeddict-item]
    if data.get("botId") is not None:
        out["bot_id"] = data["botId"]
    if data.get("botAliasId") is not None:
        out["bot_alias_id"] = data["botAliasId"]
    if data.get("localeId") is not None:
        out["locale_id"] = data["localeId"]
    if data.get("sessionId") is not None:
        out["session_id"] = data["sessionId"]
    return out
