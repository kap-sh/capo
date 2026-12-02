"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#ClientMetadataURLListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.client_metadata_url_type

ClientMetadataURLListType: TypeAlias = list[
    "capo_cognito_identity_provider.types.client_metadata_url_type.ClientMetadataURLType"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ClientMetadataURLListType) -> list:
    import capo_cognito_identity_provider.types.client_metadata_url_type

    out: list = []
    for item in value:
        out.append(
            capo_cognito_identity_provider.types.client_metadata_url_type.serialize_aws_json_1_1(
                item
            )
        )
    return out


def deserialize_aws_json_1_1(data: list) -> ClientMetadataURLListType:
    import capo_cognito_identity_provider.types.client_metadata_url_type

    out: ClientMetadataURLListType = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cognito_identity_provider.types.client_metadata_url_type.deserialize_aws_json_1_1(
                item
            )
        )
    return out
