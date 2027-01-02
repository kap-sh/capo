"""Generated from Smithy shape ``com.amazonaws.cognitoidentity#IdentityPoolsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cognito_identity.types.identity_pool_short_description

IdentityPoolsList: TypeAlias = list[
    "capo_cognito_identity.types.identity_pool_short_description.IdentityPoolShortDescription"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> IdentityPoolsList:
    import capo_cognito_identity.types.identity_pool_short_description

    out: IdentityPoolsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cognito_identity.types.identity_pool_short_description._deserialize_aws_json_1_1(
                item
            )
        )
    return out
