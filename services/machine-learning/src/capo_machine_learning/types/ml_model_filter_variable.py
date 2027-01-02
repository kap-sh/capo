"""Generated from Smithy shape ``com.amazonaws.machinelearning#MLModelFilterVariable``."""

from typing import Literal, TypeAlias

MLModelFilterVariable: TypeAlias = Literal[
    "CreatedAt",
    "LastUpdatedAt",
    "Status",
    "Name",
    "IAMUser",
    "TrainingDataSourceId",
    "RealtimeEndpointStatus",
    "MLModelType",
    "Algorithm",
    "TrainingDataURI",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MLModelFilterVariable) -> str:
    return value
