"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#ManagedLoginBrandingAssociationListType``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.managed_login_branding_association_type

ManagedLoginBrandingAssociationListType: TypeAlias = list[
    "capo_cognito_identity_provider.types.managed_login_branding_association_type.ManagedLoginBrandingAssociationType"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ManagedLoginBrandingAssociationListType) -> list:
    import capo_cognito_identity_provider.types.managed_login_branding_association_type

    out: list = []
    for item in value:
        out.append(
            capo_cognito_identity_provider.types.managed_login_branding_association_type.serialize_aws_json_1_1(
                item
            )
        )
    return out


def deserialize_aws_json_1_1(data: list) -> ManagedLoginBrandingAssociationListType:
    import capo_cognito_identity_provider.types.managed_login_branding_association_type

    out: ManagedLoginBrandingAssociationListType = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cognito_identity_provider.types.managed_login_branding_association_type.deserialize_aws_json_1_1(
                item
            )
        )
    return out


def redact_sensitive(value: ManagedLoginBrandingAssociationListType) -> list[Any]:
    import capo_cognito_identity_provider.types.managed_login_branding_association_type

    return [
        capo_cognito_identity_provider.types.managed_login_branding_association_type.redact_sensitive(
            item
        )
        for item in value
    ]
