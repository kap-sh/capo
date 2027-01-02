"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#UpdateUserPoolReplicaResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.user_pool_replica_type


class UpdateUserPoolReplicaResponse(TypedDict, closed=True):
    user_pool_replica: NotRequired[
        "capo_cognito_identity_provider.types.user_pool_replica_type.UserPoolReplicaType"
    ]
    """<p>Information about the updated user pool replica.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateUserPoolReplicaResponse:
    out: UpdateUserPoolReplicaResponse = {}  # type: ignore[typeddict-item]
    if data.get("UserPoolReplica") is not None:
        import capo_cognito_identity_provider.types.user_pool_replica_type

        out["user_pool_replica"] = (
            capo_cognito_identity_provider.types.user_pool_replica_type._deserialize_aws_json_1_1(
                data["UserPoolReplica"]
            )
        )
    return out
