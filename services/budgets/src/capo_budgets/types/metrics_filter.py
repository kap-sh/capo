"""Generated from Smithy shape ``com.amazonaws.budgets#MetricsFilter``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_budgets.types.metric

MetricsFilter: TypeAlias = list["capo_budgets.types.metric.Metric"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MetricsFilter) -> list:
    import capo_budgets.types.metric

    out: list = []
    for item in value:
        out.append(capo_budgets.types.metric._serialize_aws_json_1_1(item))
    return out
