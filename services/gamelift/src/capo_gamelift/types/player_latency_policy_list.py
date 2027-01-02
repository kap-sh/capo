"""Generated from Smithy shape ``com.amazonaws.gamelift#PlayerLatencyPolicyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_gamelift.types.player_latency_policy

PlayerLatencyPolicyList: TypeAlias = list[
    "capo_gamelift.types.player_latency_policy.PlayerLatencyPolicy"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PlayerLatencyPolicyList) -> list:
    import capo_gamelift.types.player_latency_policy

    out: list = []
    for item in value:
        out.append(
            capo_gamelift.types.player_latency_policy._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> PlayerLatencyPolicyList:
    import capo_gamelift.types.player_latency_policy

    out: PlayerLatencyPolicyList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_gamelift.types.player_latency_policy._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PlayerLatencyPolicyList) -> list:
    import capo_gamelift.types.player_latency_policy

    out: list = []
    for item in value:
        out.append(capo_gamelift.types.player_latency_policy._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> PlayerLatencyPolicyList:
    import capo_gamelift.types.player_latency_policy

    out: PlayerLatencyPolicyList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_gamelift.types.player_latency_policy._deserialize_cbor(item))
    return out
