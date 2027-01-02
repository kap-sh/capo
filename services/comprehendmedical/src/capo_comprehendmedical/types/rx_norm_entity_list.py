"""Generated from Smithy shape ``com.amazonaws.comprehendmedical#RxNormEntityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_comprehendmedical.types.rx_norm_entity

RxNormEntityList: TypeAlias = list[
    "capo_comprehendmedical.types.rx_norm_entity.RxNormEntity"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RxNormEntityList:
    import capo_comprehendmedical.types.rx_norm_entity

    out: RxNormEntityList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehendmedical.types.rx_norm_entity._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> RxNormEntityList:
    import capo_comprehendmedical.types.rx_norm_entity

    out: RxNormEntityList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_comprehendmedical.types.rx_norm_entity._deserialize_cbor(item))
    return out
