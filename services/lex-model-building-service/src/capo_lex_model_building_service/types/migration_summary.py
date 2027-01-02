"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#MigrationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.bot_name
    import capo_lex_model_building_service.types.iam_role_arn
    import capo_lex_model_building_service.types.locale
    import capo_lex_model_building_service.types.migration_id
    import capo_lex_model_building_service.types.migration_status
    import capo_lex_model_building_service.types.migration_strategy
    import capo_lex_model_building_service.types.timestamp
    import capo_lex_model_building_service.types.v2_bot_id
    import capo_lex_model_building_service.types.version


class MigrationSummary(TypedDict, closed=True):
    migration_id: NotRequired[
        "capo_lex_model_building_service.types.migration_id.MigrationId"
    ]
    """<p>The unique identifier that Amazon Lex assigned to the migration.</p>"""
    v1_bot_name: NotRequired["capo_lex_model_building_service.types.bot_name.BotName"]
    """<p>The name of the Amazon Lex V1 bot that is the source of the migration.</p>"""
    v1_bot_version: NotRequired["capo_lex_model_building_service.types.version.Version"]
    """<p>The version of the Amazon Lex V1 bot that is the source of the migration.</p>"""
    v1_bot_locale: NotRequired["capo_lex_model_building_service.types.locale.Locale"]
    """<p>The locale of the Amazon Lex V1 bot that is the source of the migration.</p>"""
    v2_bot_id: NotRequired["capo_lex_model_building_service.types.v2_bot_id.V2BotId"]
    """<p>The unique identifier of the Amazon Lex V2 that is the destination of the migration.</p>"""
    v2_bot_role: NotRequired[
        "capo_lex_model_building_service.types.iam_role_arn.IamRoleArn"
    ]
    """<p>The IAM role that Amazon Lex uses to run the Amazon Lex V2 bot.</p>"""
    migration_status: NotRequired[
        "capo_lex_model_building_service.types.migration_status.MigrationStatus"
    ]
    """<p>The status of the operation. When the status is <code>COMPLETE</code> the bot is available in Amazon Lex V2. There may be alerts and warnings that need to be resolved to complete the migration.</p>"""
    migration_strategy: NotRequired[
        "capo_lex_model_building_service.types.migration_strategy.MigrationStrategy"
    ]
    """<p>The strategy used to conduct the migration.</p>"""
    migration_timestamp: NotRequired[
        "capo_lex_model_building_service.types.timestamp.Timestamp"
    ]
    """<p>The date and time that the migration started.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MigrationSummary:
    out: MigrationSummary = {}  # type: ignore[typeddict-item]
    if data.get("migrationId") is not None:
        out["migration_id"] = data["migrationId"]
    if data.get("v1BotName") is not None:
        out["v1_bot_name"] = data["v1BotName"]
    if data.get("v1BotVersion") is not None:
        out["v1_bot_version"] = data["v1BotVersion"]
    if data.get("v1BotLocale") is not None:
        import capo_lex_model_building_service.types.locale

        out["v1_bot_locale"] = (
            capo_lex_model_building_service.types.locale._deserialize_json(
                data["v1BotLocale"]
            )
        )
    if data.get("v2BotId") is not None:
        out["v2_bot_id"] = data["v2BotId"]
    if data.get("v2BotRole") is not None:
        out["v2_bot_role"] = data["v2BotRole"]
    if data.get("migrationStatus") is not None:
        import capo_lex_model_building_service.types.migration_status

        out["migration_status"] = (
            capo_lex_model_building_service.types.migration_status._deserialize_json(
                data["migrationStatus"]
            )
        )
    if data.get("migrationStrategy") is not None:
        import capo_lex_model_building_service.types.migration_strategy

        out["migration_strategy"] = (
            capo_lex_model_building_service.types.migration_strategy._deserialize_json(
                data["migrationStrategy"]
            )
        )
    if data.get("migrationTimestamp") is not None:
        import capo_lex_model_building_service.types.timestamp

        out["migration_timestamp"] = (
            capo_lex_model_building_service.types.timestamp._deserialize_json(
                data["migrationTimestamp"]
            )
        )
    return out
