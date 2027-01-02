"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#ClientPermissionListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.client_permission_type

ClientPermissionListType: TypeAlias = list[
    "capo_cognito_identity_provider.types.client_permission_type.ClientPermissionType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ClientPermissionListType) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> ClientPermissionListType:
    return [item for item in data if item is not None]
