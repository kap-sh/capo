"""Generated from Smithy shape ``com.amazonaws.comprehendmedical#UnmappedAttributeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_comprehendmedical.types.unmapped_attribute

UnmappedAttributeList: TypeAlias = list[
    "capo_comprehendmedical.types.unmapped_attribute.UnmappedAttribute"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> UnmappedAttributeList:
    import capo_comprehendmedical.types.unmapped_attribute

    out: UnmappedAttributeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehendmedical.types.unmapped_attribute._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> UnmappedAttributeList:
    import capo_comprehendmedical.types.unmapped_attribute

    out: UnmappedAttributeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehendmedical.types.unmapped_attribute._deserialize_cbor(item)
        )
    return out
