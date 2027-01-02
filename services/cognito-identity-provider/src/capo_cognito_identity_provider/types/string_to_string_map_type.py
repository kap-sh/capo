"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#StringToStringMapType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.string_type

StringToStringMapType: TypeAlias = dict[
    "capo_cognito_identity_provider.types.string_type.StringType",
    "capo_cognito_identity_provider.types.string_type.StringType",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: StringToStringMapType) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_aws_json_1_1(data: dict) -> StringToStringMapType:
    out: StringToStringMapType = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
