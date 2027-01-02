"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ExperimentEvaluatorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.experiment_evaluator

ExperimentEvaluatorList: TypeAlias = list[
    "capo_cloudwatchomni.types.experiment_evaluator.ExperimentEvaluator"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ExperimentEvaluatorList) -> list:
    import capo_cloudwatchomni.types.experiment_evaluator

    out: list = []
    for item in value:
        out.append(capo_cloudwatchomni.types.experiment_evaluator._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> ExperimentEvaluatorList:
    import capo_cloudwatchomni.types.experiment_evaluator

    out: ExperimentEvaluatorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatchomni.types.experiment_evaluator._deserialize_cbor(item)
        )
    return out
