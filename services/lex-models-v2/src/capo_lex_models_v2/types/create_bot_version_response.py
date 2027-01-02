"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#CreateBotVersionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.bot_status
    import capo_lex_models_v2.types.bot_version_locale_specification
    import capo_lex_models_v2.types.description
    import capo_lex_models_v2.types.id
    import capo_lex_models_v2.types.numerical_bot_version
    import capo_lex_models_v2.types.timestamp


class CreateBotVersionResponse(TypedDict, closed=True):
    bot_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>The bot identifier specified in the request.</p>"""
    description: NotRequired["capo_lex_models_v2.types.description.Description"]
    """<p>The description of the version specified in the request.</p>"""
    bot_version: NotRequired[
        "capo_lex_models_v2.types.numerical_bot_version.NumericalBotVersion"
    ]
    """<p>The version number assigned to the version.</p>"""
    bot_version_locale_specification: NotRequired[
        "capo_lex_models_v2.types.bot_version_locale_specification.BotVersionLocaleSpecification"
    ]
    """<p>The source versions used for each locale in the new version.</p>"""
    bot_status: NotRequired["capo_lex_models_v2.types.bot_status.BotStatus"]
    """<p>When you send a request to create or update a bot, Amazon Lex sets the status response element to <code>Creating</code>. After Amazon Lex builds the bot, it sets status to <code>Available</code>. If Amazon Lex can't build the bot, it sets status to <code>Failed</code>.</p>"""
    creation_date_time: NotRequired["capo_lex_models_v2.types.timestamp.Timestamp"]
    """<p>A timestamp of the date and time that the version was created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateBotVersionResponse:
    out: CreateBotVersionResponse = {}  # type: ignore[typeddict-item]
    if data.get("botId") is not None:
        out["bot_id"] = data["botId"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("botVersion") is not None:
        out["bot_version"] = data["botVersion"]
    if data.get("botVersionLocaleSpecification") is not None:
        import capo_lex_models_v2.types.bot_version_locale_specification

        out["bot_version_locale_specification"] = (
            capo_lex_models_v2.types.bot_version_locale_specification._deserialize_json(
                data["botVersionLocaleSpecification"]
            )
        )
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
