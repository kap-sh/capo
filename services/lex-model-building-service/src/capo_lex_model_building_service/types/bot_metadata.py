"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#BotMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.bot_name
    import capo_lex_model_building_service.types.description
    import capo_lex_model_building_service.types.status
    import capo_lex_model_building_service.types.timestamp
    import capo_lex_model_building_service.types.version


class BotMetadata(TypedDict, closed=True):
    name: NotRequired["capo_lex_model_building_service.types.bot_name.BotName"]
    """<p>The name of the bot. </p>"""
    description: NotRequired[
        "capo_lex_model_building_service.types.description.Description"
    ]
    """<p>A description of the bot.</p>"""
    status: NotRequired["capo_lex_model_building_service.types.status.Status"]
    """<p>The status of the bot.</p>"""
    last_updated_date: NotRequired[
        "capo_lex_model_building_service.types.timestamp.Timestamp"
    ]
    """<p>The date that the bot was updated. When you create a bot, the creation date and last updated date are the same. </p>"""
    created_date: NotRequired[
        "capo_lex_model_building_service.types.timestamp.Timestamp"
    ]
    """<p>The date that the bot was created.</p>"""
    version: NotRequired["capo_lex_model_building_service.types.version.Version"]
    """<p>The version of the bot. For a new bot, the version is always <code>$LATEST</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BotMetadata:
    out: BotMetadata = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("status") is not None:
        import capo_lex_model_building_service.types.status

        out["status"] = capo_lex_model_building_service.types.status._deserialize_json(
            data["status"]
        )
    if data.get("lastUpdatedDate") is not None:
        import capo_lex_model_building_service.types.timestamp

        out["last_updated_date"] = (
            capo_lex_model_building_service.types.timestamp._deserialize_json(
                data["lastUpdatedDate"]
            )
        )
    if data.get("createdDate") is not None:
        import capo_lex_model_building_service.types.timestamp

        out["created_date"] = (
            capo_lex_model_building_service.types.timestamp._deserialize_json(
                data["createdDate"]
            )
        )
    if data.get("version") is not None:
        out["version"] = data["version"]
    return out
