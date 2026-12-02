"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#EvaluatorCountList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.evaluator_count

EvaluatorCountList: TypeAlias = list[
    "capo_cloudwatchomni.types.evaluator_count.EvaluatorCount"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: EvaluatorCountList) -> list:
    import capo_cloudwatchomni.types.evaluator_count

    out: list = []
    for item in value:
        out.append(capo_cloudwatchomni.types.evaluator_count.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> EvaluatorCountList:
    import capo_cloudwatchomni.types.evaluator_count

    out: EvaluatorCountList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatchomni.types.evaluator_count.deserialize_cbor(item))
    return out
