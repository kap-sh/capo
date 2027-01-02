"""Generated from Smithy shape ``com.amazonaws.forecast#Datasets``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_forecast.types.dataset_summary

Datasets: TypeAlias = list["capo_forecast.types.dataset_summary.DatasetSummary"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Datasets:
    import capo_forecast.types.dataset_summary

    out: Datasets = []
    for item in data:
        if item is None:
            continue
        out.append(capo_forecast.types.dataset_summary._deserialize_aws_json_1_1(item))
    return out
