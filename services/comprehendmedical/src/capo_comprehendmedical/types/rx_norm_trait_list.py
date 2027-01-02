"""Generated from Smithy shape ``com.amazonaws.comprehendmedical#RxNormTraitList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_comprehendmedical.types.rx_norm_trait

RxNormTraitList: TypeAlias = list[
    "capo_comprehendmedical.types.rx_norm_trait.RxNormTrait"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RxNormTraitList:
    import capo_comprehendmedical.types.rx_norm_trait

    out: RxNormTraitList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehendmedical.types.rx_norm_trait._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> RxNormTraitList:
    import capo_comprehendmedical.types.rx_norm_trait

    out: RxNormTraitList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_comprehendmedical.types.rx_norm_trait._deserialize_cbor(item))
    return out
