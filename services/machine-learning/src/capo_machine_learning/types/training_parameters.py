"""Generated from Smithy shape ``com.amazonaws.machinelearning#TrainingParameters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_machine_learning.types.string_type

TrainingParameters: TypeAlias = dict[
    "capo_machine_learning.types.string_type.StringType",
    "capo_machine_learning.types.string_type.StringType",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: TrainingParameters) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_aws_json_1_1(data: dict) -> TrainingParameters:
    out: TrainingParameters = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
