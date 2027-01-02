"""Generated from Smithy shape ``com.amazonaws.frauddetector#labelMapper``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_frauddetector.types.list_of_strings
    import capo_frauddetector.types.string

labelMapper: TypeAlias = dict[
    "capo_frauddetector.types.string.string",
    "capo_frauddetector.types.list_of_strings.ListOfStrings",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: labelMapper) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_frauddetector.types.list_of_strings

        out[key] = capo_frauddetector.types.list_of_strings._serialize_aws_json_1_1(
            value
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> labelMapper:
    out: labelMapper = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_frauddetector.types.list_of_strings

        out[key] = capo_frauddetector.types.list_of_strings._deserialize_aws_json_1_1(
            value
        )
    return out
