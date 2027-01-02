"""Generated from Smithy shape ``com.amazonaws.appstream#AppBlocks``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appstream.types.app_block

AppBlocks: TypeAlias = list["capo_appstream.types.app_block.AppBlock"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AppBlocks:
    import capo_appstream.types.app_block

    out: AppBlocks = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appstream.types.app_block._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AppBlocks:
    import capo_appstream.types.app_block

    out: AppBlocks = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appstream.types.app_block._deserialize_cbor(item))
    return out
