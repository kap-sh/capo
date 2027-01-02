"""Generated from Smithy shape ``com.amazonaws.rekognition#DatasetLabels``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.dataset_label

DatasetLabels: TypeAlias = list["capo_rekognition.types.dataset_label.DatasetLabel"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DatasetLabels) -> list:
    return list(value)
