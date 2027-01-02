"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#TermsAssociationListType``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.terms_association_type

TermsAssociationListType: TypeAlias = list[
    "capo_cognito_identity_provider.types.terms_association_type.TermsAssociationType"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TermsAssociationListType:
    import capo_cognito_identity_provider.types.terms_association_type

    out: TermsAssociationListType = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cognito_identity_provider.types.terms_association_type._deserialize_aws_json_1_1(
                item
            )
        )
    return out


def _redact_sensitive(value: TermsAssociationListType) -> list[Any]:
    import capo_cognito_identity_provider.types.terms_association_type

    return [
        capo_cognito_identity_provider.types.terms_association_type._redact_sensitive(
            item
        )
        for item in value
    ]
