"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#BotVersionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.bot_status
    import capo_lex_models_v2.types.bot_version
    import capo_lex_models_v2.types.description
    import capo_lex_models_v2.types.name
    import capo_lex_models_v2.types.timestamp


class BotVersionSummary(TypedDict, closed=True):
    bot_name: NotRequired["capo_lex_models_v2.types.name.Name"]
    """<p>The name of the bot associated with the version.</p>"""
    bot_version: NotRequired["capo_lex_models_v2.types.bot_version.BotVersion"]
    """<p>The numeric version of the bot, or <code>DRAFT</code> to indicate that this is the version of the bot that can be updated..</p>"""
    description: NotRequired["capo_lex_models_v2.types.description.Description"]
    """<p>The description of the version.</p>"""
    bot_status: NotRequired["capo_lex_models_v2.types.bot_status.BotStatus"]
    """<p>The status of the bot. When the status is available, the version of the bot is ready for use.</p>"""
    creation_date_time: NotRequired["capo_lex_models_v2.types.timestamp.Timestamp"]
    """<p>A timestamp of the date and time that the version was created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BotVersionSummary:
    out: BotVersionSummary = {}  # type: ignore[typeddict-item]
    if data.get("botName") is not None:
        out["bot_name"] = data["botName"]
    if data.get("botVersion") is not None:
        out["bot_version"] = data["botVersion"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("botStatus") is not None:
        import capo_lex_models_v2.types.bot_status

        out["bot_status"] = capo_lex_models_v2.types.bot_status._deserialize_json(
            data["botStatus"]
        )
    if data.get("creationDateTime") is not None:
        import capo_lex_models_v2.types.timestamp

        out["creation_date_time"] = (
            capo_lex_models_v2.types.timestamp._deserialize_json(
                data["creationDateTime"]
            )
        )
    return out
