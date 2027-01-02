"""Generated from Smithy shape ``com.amazonaws.comprehendmedical#RxNormAttributeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_comprehendmedical.types.rx_norm_attribute

RxNormAttributeList: TypeAlias = list[
    "capo_comprehendmedical.types.rx_norm_attribute.RxNormAttribute"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RxNormAttributeList:
    import capo_comprehendmedical.types.rx_norm_attribute

    out: RxNormAttributeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehendmedical.types.rx_norm_attribute._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> RxNormAttributeList:
    import capo_comprehendmedical.types.rx_norm_attribute

    out: RxNormAttributeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehendmedical.types.rx_norm_attribute._deserialize_cbor(item)
        )
    return out
