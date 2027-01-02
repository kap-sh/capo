"""Generated from Smithy shape ``com.amazonaws.cognitoidentity#IdentityPoolTagsType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cognito_identity.types.tag_keys_type
    import capo_cognito_identity.types.tag_value_type

IdentityPoolTagsType: TypeAlias = dict[
    "capo_cognito_identity.types.tag_keys_type.TagKeysType",
    "capo_cognito_identity.types.tag_value_type.TagValueType",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: IdentityPoolTagsType) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_aws_json_1_1(data: dict) -> IdentityPoolTagsType:
    out: IdentityPoolTagsType = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
