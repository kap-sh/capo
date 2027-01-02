"""Generated from Smithy shape ``com.amazonaws.gamelift#MatchmakingConfigurationList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_gamelift.types.matchmaking_configuration

MatchmakingConfigurationList: TypeAlias = list[
    "capo_gamelift.types.matchmaking_configuration.MatchmakingConfiguration"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> MatchmakingConfigurationList:
    import capo_gamelift.types.matchmaking_configuration

    out: MatchmakingConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_gamelift.types.matchmaking_configuration._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> MatchmakingConfigurationList:
    import capo_gamelift.types.matchmaking_configuration

    out: MatchmakingConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_gamelift.types.matchmaking_configuration._deserialize_cbor(item)
        )
    return out


def _redact_sensitive(value: MatchmakingConfigurationList) -> list[Any]:
    import capo_gamelift.types.matchmaking_configuration

    return [
        capo_gamelift.types.matchmaking_configuration._redact_sensitive(item)
        for item in value
    ]
