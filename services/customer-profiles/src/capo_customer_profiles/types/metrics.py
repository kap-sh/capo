"""Generated from Smithy shape ``com.amazonaws.customerprofiles#Metrics``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.double
    import capo_customer_profiles.types.training_metric_name

Metrics: TypeAlias = dict[
    "capo_customer_profiles.types.training_metric_name.TrainingMetricName",
    "capo_customer_profiles.types.double.Double",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Metrics:
    out: Metrics = {}
    for key, value in data.items():
        import capo_customer_profiles.types.training_metric_name

        if value is None:
            continue
        out[
            capo_customer_profiles.types.training_metric_name._deserialize_json(key)
        ] = float(value)
    return out
