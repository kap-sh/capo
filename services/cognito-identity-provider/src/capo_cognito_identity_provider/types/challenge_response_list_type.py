"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#ChallengeResponseListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.challenge_response_type

ChallengeResponseListType: TypeAlias = list[
    "capo_cognito_identity_provider.types.challenge_response_type.ChallengeResponseType"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ChallengeResponseListType:
    import capo_cognito_identity_provider.types.challenge_response_type

    out: ChallengeResponseListType = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cognito_identity_provider.types.challenge_response_type._deserialize_aws_json_1_1(
                item
            )
        )
    return out
