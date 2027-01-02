"""Generated from Smithy shape ``com.amazonaws.gamelift#BuildList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_gamelift.types.build

BuildList: TypeAlias = list["capo_gamelift.types.build.Build"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BuildList:
    import capo_gamelift.types.build

    out: BuildList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_gamelift.types.build._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> BuildList:
    import capo_gamelift.types.build

    out: BuildList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_gamelift.types.build._deserialize_cbor(item))
    return out
