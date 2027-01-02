"""Generated from Smithy shape ``com.amazonaws.gamelift#GamePropertyList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_gamelift.types.game_property

GamePropertyList: TypeAlias = list["capo_gamelift.types.game_property.GameProperty"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GamePropertyList) -> list:
    import capo_gamelift.types.game_property

    out: list = []
    for item in value:
        out.append(capo_gamelift.types.game_property._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> GamePropertyList:
    import capo_gamelift.types.game_property

    out: GamePropertyList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_gamelift.types.game_property._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GamePropertyList) -> list:
    import capo_gamelift.types.game_property

    out: list = []
    for item in value:
        out.append(capo_gamelift.types.game_property._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> GamePropertyList:
    import capo_gamelift.types.game_property

    out: GamePropertyList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_gamelift.types.game_property._deserialize_cbor(item))
    return out


def _redact_sensitive(value: GamePropertyList) -> list[Any]:
    import capo_gamelift.types.game_property

    return [capo_gamelift.types.game_property._redact_sensitive(item) for item in value]
