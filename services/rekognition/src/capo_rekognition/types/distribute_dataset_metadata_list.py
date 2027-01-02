"""Generated from Smithy shape ``com.amazonaws.rekognition#DistributeDatasetMetadataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.distribute_dataset

DistributeDatasetMetadataList: TypeAlias = list[
    "capo_rekognition.types.distribute_dataset.DistributeDataset"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DistributeDatasetMetadataList) -> list:
    import capo_rekognition.types.distribute_dataset

    out: list = []
    for item in value:
        out.append(
            capo_rekognition.types.distribute_dataset._serialize_aws_json_1_1(item)
        )
    return out
