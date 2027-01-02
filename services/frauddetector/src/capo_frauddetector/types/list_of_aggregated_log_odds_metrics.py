"""Generated from Smithy shape ``com.amazonaws.frauddetector#ListOfAggregatedLogOddsMetrics``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_frauddetector.types.aggregated_log_odds_metric

ListOfAggregatedLogOddsMetrics: TypeAlias = list[
    "capo_frauddetector.types.aggregated_log_odds_metric.AggregatedLogOddsMetric"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ListOfAggregatedLogOddsMetrics:
    import capo_frauddetector.types.aggregated_log_odds_metric

    out: ListOfAggregatedLogOddsMetrics = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_frauddetector.types.aggregated_log_odds_metric._deserialize_aws_json_1_1(
                item
            )
        )
    return out
