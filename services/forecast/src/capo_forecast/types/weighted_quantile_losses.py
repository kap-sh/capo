"""Generated from Smithy shape ``com.amazonaws.forecast#WeightedQuantileLosses``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_forecast.types.weighted_quantile_loss

WeightedQuantileLosses: TypeAlias = list[
    "capo_forecast.types.weighted_quantile_loss.WeightedQuantileLoss"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> WeightedQuantileLosses:
    import capo_forecast.types.weighted_quantile_loss

    out: WeightedQuantileLosses = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_forecast.types.weighted_quantile_loss._deserialize_aws_json_1_1(item)
        )
    return out
