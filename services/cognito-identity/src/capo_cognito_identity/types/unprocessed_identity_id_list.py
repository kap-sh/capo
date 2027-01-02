"""Generated from Smithy shape ``com.amazonaws.cognitoidentity#UnprocessedIdentityIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cognito_identity.types.unprocessed_identity_id

UnprocessedIdentityIdList: TypeAlias = list[
    "capo_cognito_identity.types.unprocessed_identity_id.UnprocessedIdentityId"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> UnprocessedIdentityIdList:
    import capo_cognito_identity.types.unprocessed_identity_id

    out: UnprocessedIdentityIdList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cognito_identity.types.unprocessed_identity_id._deserialize_aws_json_1_1(
                item
            )
        )
    return out
