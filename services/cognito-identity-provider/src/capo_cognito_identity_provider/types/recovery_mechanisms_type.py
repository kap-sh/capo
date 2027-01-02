"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#RecoveryMechanismsType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.recovery_option_type

RecoveryMechanismsType: TypeAlias = list[
    "capo_cognito_identity_provider.types.recovery_option_type.RecoveryOptionType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RecoveryMechanismsType) -> list:
    import capo_cognito_identity_provider.types.recovery_option_type

    out: list = []
    for item in value:
        out.append(
            capo_cognito_identity_provider.types.recovery_option_type._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> RecoveryMechanismsType:
    import capo_cognito_identity_provider.types.recovery_option_type

    out: RecoveryMechanismsType = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cognito_identity_provider.types.recovery_option_type._deserialize_aws_json_1_1(
                item
            )
        )
    return out
