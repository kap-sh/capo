"""Generated from Smithy shape ``com.amazonaws.appstream#ImageList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appstream.types.image

ImageList: TypeAlias = list["capo_appstream.types.image.Image"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ImageList:
    import capo_appstream.types.image

    out: ImageList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appstream.types.image._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ImageList:
    import capo_appstream.types.image

    out: ImageList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appstream.types.image._deserialize_cbor(item))
    return out
