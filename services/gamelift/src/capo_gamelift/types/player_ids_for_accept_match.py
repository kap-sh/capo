"""Generated from Smithy shape ``com.amazonaws.gamelift#PlayerIdsForAcceptMatch``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_gamelift.types.player_id

PlayerIdsForAcceptMatch: TypeAlias = list["capo_gamelift.types.player_id.PlayerId"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PlayerIdsForAcceptMatch) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PlayerIdsForAcceptMatch) -> list:
    return list(value)
