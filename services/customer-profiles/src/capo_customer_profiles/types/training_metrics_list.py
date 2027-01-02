"""Generated from Smithy shape ``com.amazonaws.customerprofiles#TrainingMetricsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.training_metrics

TrainingMetricsList: TypeAlias = list[
    "capo_customer_profiles.types.training_metrics.TrainingMetrics"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TrainingMetricsList:
    import capo_customer_profiles.types.training_metrics

    out: TrainingMetricsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_customer_profiles.types.training_metrics._deserialize_json(item)
        )
    return out
