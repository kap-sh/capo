"""Generated from Smithy shape ``com.amazonaws.gamelift#MatchmakingRuleSetNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_gamelift.types.matchmaking_rule_set_name

MatchmakingRuleSetNameList: TypeAlias = list[
    "capo_gamelift.types.matchmaking_rule_set_name.MatchmakingRuleSetName"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MatchmakingRuleSetNameList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: MatchmakingRuleSetNameList) -> list:
    return list(value)
