"""Generated from Smithy shape ``com.amazonaws.gamelift#DescribeGameServerInstancesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_gamelift.types.game_server_instances
    import capo_gamelift.types.non_zero_and_max_string


class DescribeGameServerInstancesOutput(TypedDict, closed=True):
    game_server_instances: NotRequired[
        "capo_gamelift.types.game_server_instances.GameServerInstances"
    ]
    """<p>The collection of requested game server instances.</p>"""
    next_token: NotRequired[
        "capo_gamelift.types.non_zero_and_max_string.NonZeroAndMaxString"
    ]
    """<p>A token that indicates where to resume retrieving results on the next call to this operation. If no token is returned, these results represent the end of the list.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeGameServerInstancesOutput:
    out: DescribeGameServerInstancesOutput = {}  # type: ignore[typeddict-item]
    if data.get("GameServerInstances") is not None:
        import capo_gamelift.types.game_server_instances

        out["game_server_instances"] = (
            capo_gamelift.types.game_server_instances._deserialize_aws_json_1_1(
                data["GameServerInstances"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeGameServerInstancesOutput:
    out: DescribeGameServerInstancesOutput = {}  # type: ignore[typeddict-item]
    if data.get("GameServerInstances") is not None:
        import capo_gamelift.types.game_server_instances

        out["game_server_instances"] = (
            capo_gamelift.types.game_server_instances._deserialize_cbor(
                data["GameServerInstances"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
