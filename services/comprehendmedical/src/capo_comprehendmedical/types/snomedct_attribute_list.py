"""Generated from Smithy shape ``com.amazonaws.comprehendmedical#SNOMEDCTAttributeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_comprehendmedical.types.snomedct_attribute

SNOMEDCTAttributeList: TypeAlias = list[
    "capo_comprehendmedical.types.snomedct_attribute.SNOMEDCTAttribute"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SNOMEDCTAttributeList:
    import capo_comprehendmedical.types.snomedct_attribute

    out: SNOMEDCTAttributeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehendmedical.types.snomedct_attribute._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> SNOMEDCTAttributeList:
    import capo_comprehendmedical.types.snomedct_attribute

    out: SNOMEDCTAttributeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehendmedical.types.snomedct_attribute._deserialize_cbor(item)
        )
    return out
