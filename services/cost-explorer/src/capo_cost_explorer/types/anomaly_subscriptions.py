"""Generated from Smithy shape ``com.amazonaws.costexplorer#AnomalySubscriptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.anomaly_subscription

AnomalySubscriptions: TypeAlias = list[
    "capo_cost_explorer.types.anomaly_subscription.AnomalySubscription"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AnomalySubscriptions:
    import capo_cost_explorer.types.anomaly_subscription

    out: AnomalySubscriptions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cost_explorer.types.anomaly_subscription._deserialize_aws_json_1_1(
                item
            )
        )
    return out
