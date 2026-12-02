"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#EvaluatorMetricList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.evaluator_metric

EvaluatorMetricList: TypeAlias = list[
    "capo_cloudwatchomni.types.evaluator_metric.EvaluatorMetric"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: EvaluatorMetricList) -> list:
    import capo_cloudwatchomni.types.evaluator_metric

    out: list = []
    for item in value:
        out.append(capo_cloudwatchomni.types.evaluator_metric.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> EvaluatorMetricList:
    import capo_cloudwatchomni.types.evaluator_metric

    out: EvaluatorMetricList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatchomni.types.evaluator_metric.deserialize_cbor(item))
    return out
