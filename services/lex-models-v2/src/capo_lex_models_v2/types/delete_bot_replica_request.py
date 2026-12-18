"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#DeleteBotReplicaRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.id
    import capo_lex_models_v2.types.replica_region


class DeleteBotReplicaRequest(TypedDict, closed=True):
    bot_id: "capo_lex_models_v2.types.id.Id"
    """<p>The unique ID of the replicated bot to be deleted from the secondary region</p>"""
    replica_region: "capo_lex_models_v2.types.replica_region.ReplicaRegion"
    """<p>The secondary region of the replicated bot that will be deleted.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteBotReplicaRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteBotReplicaRequest:
    out: DeleteBotReplicaRequest = {}  # type: ignore[typeddict-item]
    if data.get("botId") is not None:
        out["bot_id"] = data["botId"]
    else:
        out["bot_id"] = ""
    if data.get("replicaRegion") is not None:
        out["replica_region"] = data["replicaRegion"]
    else:
        out["replica_region"] = ""
    return out
