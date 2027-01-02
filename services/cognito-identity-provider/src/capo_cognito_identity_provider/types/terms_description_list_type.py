"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#TermsDescriptionListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.terms_description_type

TermsDescriptionListType: TypeAlias = list[
    "capo_cognito_identity_provider.types.terms_description_type.TermsDescriptionType"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TermsDescriptionListType:
    import capo_cognito_identity_provider.types.terms_description_type

    out: TermsDescriptionListType = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cognito_identity_provider.types.terms_description_type._deserialize_aws_json_1_1(
                item
            )
        )
    return out
