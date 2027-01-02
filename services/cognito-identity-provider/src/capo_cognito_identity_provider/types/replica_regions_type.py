"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#ReplicaRegionsType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.string_type

ReplicaRegionsType: TypeAlias = list[
    "capo_cognito_identity_provider.types.string_type.StringType"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ReplicaRegionsType:
    return [item for item in data if item is not None]
