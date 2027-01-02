"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#ResourceServerScopeListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.resource_server_scope_type

ResourceServerScopeListType: TypeAlias = list[
    "capo_cognito_identity_provider.types.resource_server_scope_type.ResourceServerScopeType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ResourceServerScopeListType) -> list:
    import capo_cognito_identity_provider.types.resource_server_scope_type

    out: list = []
    for item in value:
        out.append(
            capo_cognito_identity_provider.types.resource_server_scope_type._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> ResourceServerScopeListType:
    import capo_cognito_identity_provider.types.resource_server_scope_type

    out: ResourceServerScopeListType = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cognito_identity_provider.types.resource_server_scope_type._deserialize_aws_json_1_1(
                item
            )
        )
    return out
