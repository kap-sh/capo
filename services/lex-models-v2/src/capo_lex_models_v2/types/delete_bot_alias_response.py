"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#DeleteBotAliasResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.bot_alias_id
    import capo_lex_models_v2.types.bot_alias_status
    import capo_lex_models_v2.types.id


class DeleteBotAliasResponse(TypedDict, closed=True):
    bot_alias_id: NotRequired["capo_lex_models_v2.types.bot_alias_id.BotAliasId"]
    """<p>The unique identifier of the bot alias to delete.</p>"""
    bot_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>The unique identifier of the bot that contains the alias to delete.</p>"""
    bot_alias_status: NotRequired[
        "capo_lex_models_v2.types.bot_alias_status.BotAliasStatus"
    ]
    """<p>The current status of the alias. The status is <code>Deleting</code> while the alias is in the process of being deleted. Once the alias is deleted, it will no longer appear in the list of aliases returned by the <code>ListBotAliases</code> operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteBotAliasResponse:
    out: DeleteBotAliasResponse = {}  # type: ignore[typeddict-item]
    if data.get("botAliasId") is not None:
        out["bot_alias_id"] = data["botAliasId"]
    if data.get("botId") is not None:
        out["bot_id"] = data["botId"]
    if data.get("botAliasStatus") is not None:
        import capo_lex_models_v2.types.bot_alias_status

        out["bot_alias_status"] = (
            capo_lex_models_v2.types.bot_alias_status._deserialize_json(
                data["botAliasStatus"]
            )
        )
    return out
