"""Generated from Smithy shape ``com.amazonaws.appstream#AppBlockBuilderList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appstream.types.app_block_builder

AppBlockBuilderList: TypeAlias = list[
    "capo_appstream.types.app_block_builder.AppBlockBuilder"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AppBlockBuilderList:
    import capo_appstream.types.app_block_builder

    out: AppBlockBuilderList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_appstream.types.app_block_builder._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AppBlockBuilderList:
    import capo_appstream.types.app_block_builder

    out: AppBlockBuilderList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appstream.types.app_block_builder._deserialize_cbor(item))
    return out
