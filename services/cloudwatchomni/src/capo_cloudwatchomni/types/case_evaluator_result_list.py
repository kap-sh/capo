"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#CaseEvaluatorResultList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.case_evaluator_result

CaseEvaluatorResultList: TypeAlias = list[
    "capo_cloudwatchomni.types.case_evaluator_result.CaseEvaluatorResult"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CaseEvaluatorResultList) -> list:
    import capo_cloudwatchomni.types.case_evaluator_result

    out: list = []
    for item in value:
        out.append(capo_cloudwatchomni.types.case_evaluator_result.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> CaseEvaluatorResultList:
    import capo_cloudwatchomni.types.case_evaluator_result

    out: CaseEvaluatorResultList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatchomni.types.case_evaluator_result.deserialize_cbor(item)
        )
    return out


def redact_sensitive(value: CaseEvaluatorResultList) -> list[Any]:
    import capo_cloudwatchomni.types.case_evaluator_result

    return [
        capo_cloudwatchomni.types.case_evaluator_result.redact_sensitive(item)
        for item in value
    ]
