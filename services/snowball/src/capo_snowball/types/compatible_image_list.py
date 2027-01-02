"""Generated from Smithy shape ``com.amazonaws.snowball#CompatibleImageList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_snowball.types.compatible_image

CompatibleImageList: TypeAlias = list[
    "capo_snowball.types.compatible_image.CompatibleImage"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CompatibleImageList:
    import capo_snowball.types.compatible_image

    out: CompatibleImageList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_snowball.types.compatible_image._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> CompatibleImageList:
    import capo_snowball.types.compatible_image

    out: CompatibleImageList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_snowball.types.compatible_image._deserialize_cbor(item))
    return out
