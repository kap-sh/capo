"""Generated from Smithy shape ``com.amazonaws.appstream#ImageBuilderList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appstream.types.image_builder

ImageBuilderList: TypeAlias = list["capo_appstream.types.image_builder.ImageBuilder"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ImageBuilderList:
    import capo_appstream.types.image_builder

    out: ImageBuilderList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appstream.types.image_builder._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ImageBuilderList:
    import capo_appstream.types.image_builder

    out: ImageBuilderList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appstream.types.image_builder._deserialize_cbor(item))
    return out
