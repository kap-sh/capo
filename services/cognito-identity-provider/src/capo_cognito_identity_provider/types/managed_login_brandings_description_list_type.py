"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#ManagedLoginBrandingsDescriptionListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.managed_login_brandings_description_type

ManagedLoginBrandingsDescriptionListType: TypeAlias = list[
    "capo_cognito_identity_provider.types.managed_login_brandings_description_type.ManagedLoginBrandingsDescriptionType"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ManagedLoginBrandingsDescriptionListType) -> list:
    import capo_cognito_identity_provider.types.managed_login_brandings_description_type

    out: list = []
    for item in value:
        out.append(
            capo_cognito_identity_provider.types.managed_login_brandings_description_type.serialize_aws_json_1_1(
                item
            )
        )
    return out


def deserialize_aws_json_1_1(data: list) -> ManagedLoginBrandingsDescriptionListType:
    import capo_cognito_identity_provider.types.managed_login_brandings_description_type

    out: ManagedLoginBrandingsDescriptionListType = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cognito_identity_provider.types.managed_login_brandings_description_type.deserialize_aws_json_1_1(
                item
            )
        )
    return out
