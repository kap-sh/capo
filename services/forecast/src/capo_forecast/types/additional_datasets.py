"""Generated from Smithy shape ``com.amazonaws.forecast#AdditionalDatasets``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_forecast.types.additional_dataset

AdditionalDatasets: TypeAlias = list[
    "capo_forecast.types.additional_dataset.AdditionalDataset"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AdditionalDatasets) -> list:
    import capo_forecast.types.additional_dataset

    out: list = []
    for item in value:
        out.append(capo_forecast.types.additional_dataset._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> AdditionalDatasets:
    import capo_forecast.types.additional_dataset

    out: AdditionalDatasets = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_forecast.types.additional_dataset._deserialize_aws_json_1_1(item)
        )
    return out
