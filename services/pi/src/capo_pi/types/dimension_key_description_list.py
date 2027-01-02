"""Generated from Smithy shape ``com.amazonaws.pi#DimensionKeyDescriptionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pi.types.dimension_key_description

DimensionKeyDescriptionList: TypeAlias = list[
    "capo_pi.types.dimension_key_description.DimensionKeyDescription"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DimensionKeyDescriptionList:
    import capo_pi.types.dimension_key_description

    out: DimensionKeyDescriptionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_pi.types.dimension_key_description._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> DimensionKeyDescriptionList:
    import capo_pi.types.dimension_key_description

    out: DimensionKeyDescriptionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pi.types.dimension_key_description._deserialize_cbor(item))
    return out
