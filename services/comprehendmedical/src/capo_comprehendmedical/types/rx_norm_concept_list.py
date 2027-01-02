"""Generated from Smithy shape ``com.amazonaws.comprehendmedical#RxNormConceptList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_comprehendmedical.types.rx_norm_concept

RxNormConceptList: TypeAlias = list[
    "capo_comprehendmedical.types.rx_norm_concept.RxNormConcept"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RxNormConceptList:
    import capo_comprehendmedical.types.rx_norm_concept

    out: RxNormConceptList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehendmedical.types.rx_norm_concept._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> RxNormConceptList:
    import capo_comprehendmedical.types.rx_norm_concept

    out: RxNormConceptList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_comprehendmedical.types.rx_norm_concept._deserialize_cbor(item))
    return out
