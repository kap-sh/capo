"""Generated from Smithy shape ``com.amazonaws.gamelift#PlayerIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_gamelift.types.player_id

PlayerIdList: TypeAlias = list["capo_gamelift.types.player_id.PlayerId"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PlayerIdList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PlayerIdList) -> list:
    return list(value)
