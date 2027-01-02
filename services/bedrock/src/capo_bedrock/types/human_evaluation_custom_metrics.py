"""Generated from Smithy shape ``com.amazonaws.bedrock#HumanEvaluationCustomMetrics``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.human_evaluation_custom_metric

HumanEvaluationCustomMetrics: TypeAlias = list[
    "capo_bedrock.types.human_evaluation_custom_metric.HumanEvaluationCustomMetric"
]


# --- restJson1 ser/de ---
def _serialize_json(value: HumanEvaluationCustomMetrics) -> list:
    import capo_bedrock.types.human_evaluation_custom_metric

    out: list = []
    for item in value:
        out.append(
            capo_bedrock.types.human_evaluation_custom_metric._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> HumanEvaluationCustomMetrics:
    import capo_bedrock.types.human_evaluation_custom_metric

    out: HumanEvaluationCustomMetrics = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock.types.human_evaluation_custom_metric._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: HumanEvaluationCustomMetrics) -> list[Any]:
    import capo_bedrock.types.human_evaluation_custom_metric

    return [
        capo_bedrock.types.human_evaluation_custom_metric._redact_sensitive(item)
        for item in value
    ]
