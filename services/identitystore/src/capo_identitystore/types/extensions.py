"""Generated from Smithy shape ``com.amazonaws.identitystore#Extensions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_identitystore.types.attribute_value
    import capo_identitystore.types.extension_name

Extensions: TypeAlias = dict[
    "capo_identitystore.types.extension_name.ExtensionName",
    "capo_identitystore.types.attribute_value.AttributeValue",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: Extensions) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_aws_json_1_1(data: dict) -> Extensions:
    out: Extensions = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
