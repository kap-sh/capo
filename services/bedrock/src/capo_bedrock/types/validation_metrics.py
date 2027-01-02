"""Generated from Smithy shape ``com.amazonaws.bedrock#ValidationMetrics``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.validator_metric

ValidationMetrics: TypeAlias = list[
    "capo_bedrock.types.validator_metric.ValidatorMetric"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ValidationMetrics:
    import capo_bedrock.types.validator_metric

    out: ValidationMetrics = []
    for item in data:
        if item is None:
            continue
        out.append(capo_bedrock.types.validator_metric._deserialize_json(item))
    return out
