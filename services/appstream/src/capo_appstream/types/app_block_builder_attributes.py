"""Generated from Smithy shape ``com.amazonaws.appstream#AppBlockBuilderAttributes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appstream.types.app_block_builder_attribute

AppBlockBuilderAttributes: TypeAlias = list[
    "capo_appstream.types.app_block_builder_attribute.AppBlockBuilderAttribute"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AppBlockBuilderAttributes) -> list:
    import capo_appstream.types.app_block_builder_attribute

    out: list = []
    for item in value:
        out.append(
            capo_appstream.types.app_block_builder_attribute._serialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AppBlockBuilderAttributes) -> list:
    import capo_appstream.types.app_block_builder_attribute

    out: list = []
    for item in value:
        out.append(
            capo_appstream.types.app_block_builder_attribute._serialize_cbor(item)
        )
    return out
