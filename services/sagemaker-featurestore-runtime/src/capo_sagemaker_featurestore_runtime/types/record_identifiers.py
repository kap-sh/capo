"""Generated from Smithy shape ``com.amazonaws.sagemakerfeaturestoreruntime#RecordIdentifiers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker_featurestore_runtime.types.value_as_string

RecordIdentifiers: TypeAlias = list[
    "capo_sagemaker_featurestore_runtime.types.value_as_string.ValueAsString"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RecordIdentifiers) -> list:
    return list(value)


def _deserialize_json(data: list) -> RecordIdentifiers:
    return [item for item in data if item is not None]
