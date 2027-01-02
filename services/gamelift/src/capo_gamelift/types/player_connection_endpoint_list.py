"""Generated from Smithy shape ``com.amazonaws.gamelift#PlayerConnectionEndpointList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_gamelift.types.player_connection_endpoint

PlayerConnectionEndpointList: TypeAlias = list[
    "capo_gamelift.types.player_connection_endpoint.PlayerConnectionEndpoint"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PlayerConnectionEndpointList:
    import capo_gamelift.types.player_connection_endpoint

    out: PlayerConnectionEndpointList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_gamelift.types.player_connection_endpoint._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> PlayerConnectionEndpointList:
    import capo_gamelift.types.player_connection_endpoint

    out: PlayerConnectionEndpointList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_gamelift.types.player_connection_endpoint._deserialize_cbor(item)
        )
    return out


def _redact_sensitive(value: PlayerConnectionEndpointList) -> list[Any]:
    import capo_gamelift.types.player_connection_endpoint

    return [
        capo_gamelift.types.player_connection_endpoint._redact_sensitive(item)
        for item in value
    ]
