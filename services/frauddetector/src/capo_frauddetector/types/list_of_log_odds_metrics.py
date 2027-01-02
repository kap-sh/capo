"""Generated from Smithy shape ``com.amazonaws.frauddetector#ListOfLogOddsMetrics``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_frauddetector.types.log_odds_metric

ListOfLogOddsMetrics: TypeAlias = list[
    "capo_frauddetector.types.log_odds_metric.LogOddsMetric"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ListOfLogOddsMetrics:
    import capo_frauddetector.types.log_odds_metric

    out: ListOfLogOddsMetrics = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_frauddetector.types.log_odds_metric._deserialize_aws_json_1_1(item)
        )
    return out
