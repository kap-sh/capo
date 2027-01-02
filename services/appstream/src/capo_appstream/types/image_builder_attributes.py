"""Generated from Smithy shape ``com.amazonaws.appstream#ImageBuilderAttributes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appstream.types.image_builder_attribute

ImageBuilderAttributes: TypeAlias = list[
    "capo_appstream.types.image_builder_attribute.ImageBuilderAttribute"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ImageBuilderAttributes) -> list:
    import capo_appstream.types.image_builder_attribute

    out: list = []
    for item in value:
        out.append(
            capo_appstream.types.image_builder_attribute._serialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ImageBuilderAttributes) -> list:
    import capo_appstream.types.image_builder_attribute

    out: list = []
    for item in value:
        out.append(capo_appstream.types.image_builder_attribute._serialize_cbor(item))
    return out
