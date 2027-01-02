"""Generated from Smithy shape ``com.amazonaws.lexruntimeservice#DeleteSessionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_runtime_service.types.bot_alias
    import capo_lex_runtime_service.types.bot_name
    import capo_lex_runtime_service.types.string
    import capo_lex_runtime_service.types.user_id


class DeleteSessionResponse(TypedDict, closed=True):
    bot_name: NotRequired["capo_lex_runtime_service.types.bot_name.BotName"]
    """<p>The name of the bot associated with the session data.</p>"""
    bot_alias: NotRequired["capo_lex_runtime_service.types.bot_alias.BotAlias"]
    """<p>The alias in use for the bot associated with the session data.</p>"""
    user_id: NotRequired["capo_lex_runtime_service.types.user_id.UserId"]
    """<p>The ID of the client application user.</p>"""
    session_id: NotRequired["capo_lex_runtime_service.types.string.String"]
    """<p>The unique identifier for the session.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteSessionResponse:
    out: DeleteSessionResponse = {}  # type: ignore[typeddict-item]
    if data.get("botName") is not None:
        out["bot_name"] = data["botName"]
    if data.get("botAlias") is not None:
        out["bot_alias"] = data["botAlias"]
    if data.get("userId") is not None:
        out["user_id"] = data["userId"]
    if data.get("sessionId") is not None:
        out["session_id"] = data["sessionId"]
    return out
