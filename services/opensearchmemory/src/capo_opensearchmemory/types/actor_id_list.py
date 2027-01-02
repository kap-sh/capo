"""Generated from Smithy shape ``com.amazonaws.opensearchmemory#ActorIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearchmemory.types.actor_id

ActorIdList: TypeAlias = list["capo_opensearchmemory.types.actor_id.ActorId"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ActorIdList) -> list:
    return list(value)
