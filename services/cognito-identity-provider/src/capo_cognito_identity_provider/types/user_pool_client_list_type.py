"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#UserPoolClientListType``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.user_pool_client_description

UserPoolClientListType: TypeAlias = list[
    "capo_cognito_identity_provider.types.user_pool_client_description.UserPoolClientDescription"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> UserPoolClientListType:
    import capo_cognito_identity_provider.types.user_pool_client_description

    out: UserPoolClientListType = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cognito_identity_provider.types.user_pool_client_description._deserialize_aws_json_1_1(
                item
            )
        )
    return out


def _redact_sensitive(value: UserPoolClientListType) -> list[Any]:
    import capo_cognito_identity_provider.types.user_pool_client_description

    return [
        capo_cognito_identity_provider.types.user_pool_client_description._redact_sensitive(
            item
        )
        for item in value
    ]
