"""Generated from Smithy shape ``com.amazonaws.quicksight#IntegerDatasetParameterValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.integer_dataset_parameter_default_value

IntegerDatasetParameterValueList: TypeAlias = list[
    "capo_quicksight.types.integer_dataset_parameter_default_value.IntegerDatasetParameterDefaultValue"
]


# --- restJson1 ser/de ---
def _serialize_json(value: IntegerDatasetParameterValueList) -> list:
    return list(value)


def _deserialize_json(data: list) -> IntegerDatasetParameterValueList:
    return [item for item in data if item is not None]
