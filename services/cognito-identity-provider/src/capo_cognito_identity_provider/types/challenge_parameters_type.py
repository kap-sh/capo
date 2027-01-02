"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#ChallengeParametersType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.string_type

ChallengeParametersType: TypeAlias = dict[
    "capo_cognito_identity_provider.types.string_type.StringType",
    "capo_cognito_identity_provider.types.string_type.StringType",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ChallengeParametersType:
    out: ChallengeParametersType = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
