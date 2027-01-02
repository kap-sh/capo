"""Generated from Smithy shape ``com.amazonaws.sagemakergeospatial#OperationsListInput``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker_geospatial.types.operation

OperationsListInput: TypeAlias = list[
    "capo_sagemaker_geospatial.types.operation.Operation"
]


# --- restJson1 ser/de ---
def _serialize_json(value: OperationsListInput) -> list:
    import capo_sagemaker_geospatial.types.operation

    out: list = []
    for item in value:
        out.append(capo_sagemaker_geospatial.types.operation._serialize_json(item))
    return out


def _deserialize_json(data: list) -> OperationsListInput:
    import capo_sagemaker_geospatial.types.operation

    out: OperationsListInput = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sagemaker_geospatial.types.operation._deserialize_json(item))
    return out
