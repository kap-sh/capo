"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#BotVersionReplicaSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.bot_version
    import capo_lex_models_v2.types.bot_version_replication_status
    import capo_lex_models_v2.types.failure_reasons
    import capo_lex_models_v2.types.timestamp


class BotVersionReplicaSummary(TypedDict, closed=True):
    bot_version: NotRequired["capo_lex_models_v2.types.bot_version.BotVersion"]
    """<p>The bot version for the summary information for all the version replication statuses.</p>"""
    bot_version_replication_status: NotRequired[
        "capo_lex_models_v2.types.bot_version_replication_status.BotVersionReplicationStatus"
    ]
    """<p>The version replication status for all the replicated bots.</p>"""
    creation_date_time: NotRequired["capo_lex_models_v2.types.timestamp.Timestamp"]
    """<p>The creation date and time of the replication status for all the replicated bots.</p>"""
    failure_reasons: NotRequired[
        "capo_lex_models_v2.types.failure_reasons.FailureReasons"
    ]
    """<p>The reasons for replication failure for all the replicated bots.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BotVersionReplicaSummary:
    out: BotVersionReplicaSummary = {}  # type: ignore[typeddict-item]
    if data.get("botVersion") is not None:
        out["bot_version"] = data["botVersion"]
    if data.get("botVersionReplicationStatus") is not None:
        import capo_lex_models_v2.types.bot_version_replication_status

        out["bot_version_replication_status"] = (
            capo_lex_models_v2.types.bot_version_replication_status._deserialize_json(
                data["botVersionReplicationStatus"]
            )
        )
    if data.get("creationDateTime") is not None:
        import capo_lex_models_v2.types.timestamp

        out["creation_date_time"] = (
            capo_lex_models_v2.types.timestamp._deserialize_json(
                data["creationDateTime"]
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
