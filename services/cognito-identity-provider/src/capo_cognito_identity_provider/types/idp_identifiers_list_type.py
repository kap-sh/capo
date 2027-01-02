"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#IdpIdentifiersListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.idp_identifier_type

IdpIdentifiersListType: TypeAlias = list[
    "capo_cognito_identity_provider.types.idp_identifier_type.IdpIdentifierType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: IdpIdentifiersListType) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> IdpIdentifiersListType:
    return [item for item in data if item is not None]
