"""Generated from Smithy shape ``com.amazonaws.comprehendmedical#AttributeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_comprehendmedical.types.attribute

AttributeList: TypeAlias = list["capo_comprehendmedical.types.attribute.Attribute"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AttributeList:
    import capo_comprehendmedical.types.attribute

    out: AttributeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehendmedical.types.attribute._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AttributeList:
    import capo_comprehendmedical.types.attribute

    out: AttributeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_comprehendmedical.types.attribute._deserialize_cbor(item))
    return out
