"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#BotAliasReplicaSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.bot_alias_id
    import capo_lex_models_v2.types.bot_alias_replication_status
    import capo_lex_models_v2.types.bot_version
    import capo_lex_models_v2.types.failure_reasons
    import capo_lex_models_v2.types.timestamp


class BotAliasReplicaSummary(TypedDict, closed=True):
    bot_alias_id: NotRequired["capo_lex_models_v2.types.bot_alias_id.BotAliasId"]
    """<p>The bot alias ID for all the alias bot replications.</p>"""
    bot_alias_replication_status: NotRequired[
        "capo_lex_models_v2.types.bot_alias_replication_status.BotAliasReplicationStatus"
    ]
    """<p>The replication statuses for all the alias bot replications.</p>"""
    bot_version: NotRequired["capo_lex_models_v2.types.bot_version.BotVersion"]
    """<p>The bot version for all the alias bot replications.</p>"""
    creation_date_time: NotRequired["capo_lex_models_v2.types.timestamp.Timestamp"]
    """<p>The creation time and date for all the alias bot replications.</p>"""
    last_updated_date_time: NotRequired["capo_lex_models_v2.types.timestamp.Timestamp"]
    """<p>The last time and date updated for all the alias bot replications.</p>"""
    failure_reasons: NotRequired[
        "capo_lex_models_v2.types.failure_reasons.FailureReasons"
    ]
    """<p>The reasons for failure for the aliases bot replications.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BotAliasReplicaSummary:
    out: BotAliasReplicaSummary = {}  # type: ignore[typeddict-item]
    if data.get("botAliasId") is not None:
        out["bot_alias_id"] = data["botAliasId"]
    if data.get("botAliasReplicationStatus") is not None:
        import capo_lex_models_v2.types.bot_alias_replication_status

        out["bot_alias_replication_status"] = (
            capo_lex_models_v2.types.bot_alias_replication_status._deserialize_json(
                data["botAliasReplicationStatus"]
            )
        )
    if data.get("botVersion") is not None:
        out["bot_version"] = data["botVersion"]
    if data.get("creationDateTime") is not None:
        import capo_lex_models_v2.types.timestamp

        out["creation_date_time"] = (
            capo_lex_models_v2.types.timestamp._deserialize_json(
                data["creationDateTime"]
            )
        )
    if data.get("lastUpdatedDateTime") is not None:
        import capo_lex_models_v2.types.timestamp

        out["last_updated_date_time"] = (
            capo_lex_models_v2.types.timestamp._deserialize_json(
                data["lastUpdatedDateTime"]
            )
        )
    if data.get("failureReasons") is not None:
        import capo_lex_models_v2.types.failure_reasons

        out["failure_reasons"] = (
            capo_lex_models_v2.types.failure_reasons._deserialize_json(
                data["failureReasons"]
            )
        )
    return out
