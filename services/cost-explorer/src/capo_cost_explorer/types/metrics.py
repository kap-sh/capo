"""Generated from Smithy shape ``com.amazonaws.costexplorer#Metrics``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.metric_name
    import capo_cost_explorer.types.metric_value

Metrics: TypeAlias = dict[
    "capo_cost_explorer.types.metric_name.MetricName",
    "capo_cost_explorer.types.metric_value.MetricValue",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Metrics:
    out: Metrics = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_cost_explorer.types.metric_value

        out[key] = capo_cost_explorer.types.metric_value._deserialize_aws_json_1_1(
            value
        )
    return out
