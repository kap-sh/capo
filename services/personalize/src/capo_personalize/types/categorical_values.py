"""Generated from Smithy shape ``com.amazonaws.personalize#CategoricalValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_personalize.types.categorical_value

CategoricalValues: TypeAlias = list[
    "capo_personalize.types.categorical_value.CategoricalValue"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CategoricalValues) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> CategoricalValues:
    return [item for item in data if item is not None]
