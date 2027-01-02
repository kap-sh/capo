"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#ScopeListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.scope_type

ScopeListType: TypeAlias = list[
    "capo_cognito_identity_provider.types.scope_type.ScopeType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ScopeListType) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> ScopeListType:
    return [item for item in data if item is not None]
