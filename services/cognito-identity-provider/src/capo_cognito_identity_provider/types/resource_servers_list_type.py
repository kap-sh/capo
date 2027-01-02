"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#ResourceServersListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.resource_server_type

ResourceServersListType: TypeAlias = list[
    "capo_cognito_identity_provider.types.resource_server_type.ResourceServerType"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ResourceServersListType:
    import capo_cognito_identity_provider.types.resource_server_type

    out: ResourceServersListType = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cognito_identity_provider.types.resource_server_type._deserialize_aws_json_1_1(
                item
            )
        )
    return out
