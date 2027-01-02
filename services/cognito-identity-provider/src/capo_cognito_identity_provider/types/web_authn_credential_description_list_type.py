"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#WebAuthnCredentialDescriptionListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.web_authn_credential_description

WebAuthnCredentialDescriptionListType: TypeAlias = list[
    "capo_cognito_identity_provider.types.web_authn_credential_description.WebAuthnCredentialDescription"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> WebAuthnCredentialDescriptionListType:
    import capo_cognito_identity_provider.types.web_authn_credential_description

    out: WebAuthnCredentialDescriptionListType = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cognito_identity_provider.types.web_authn_credential_description._deserialize_aws_json_1_1(
                item
            )
        )
    return out
