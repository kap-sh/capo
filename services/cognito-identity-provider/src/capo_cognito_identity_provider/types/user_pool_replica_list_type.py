"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#UserPoolReplicaListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.user_pool_replica_type

UserPoolReplicaListType: TypeAlias = list[
    "capo_cognito_identity_provider.types.user_pool_replica_type.UserPoolReplicaType"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> UserPoolReplicaListType:
    import capo_cognito_identity_provider.types.user_pool_replica_type

    out: UserPoolReplicaListType = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cognito_identity_provider.types.user_pool_replica_type._deserialize_aws_json_1_1(
                item
            )
        )
    return out
