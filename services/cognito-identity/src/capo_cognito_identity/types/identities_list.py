"""Generated from Smithy shape ``com.amazonaws.cognitoidentity#IdentitiesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cognito_identity.types.identity_description

IdentitiesList: TypeAlias = list[
    "capo_cognito_identity.types.identity_description.IdentityDescription"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> IdentitiesList:
    import capo_cognito_identity.types.identity_description

    out: IdentitiesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cognito_identity.types.identity_description._deserialize_aws_json_1_1(
                item
            )
        )
    return out
