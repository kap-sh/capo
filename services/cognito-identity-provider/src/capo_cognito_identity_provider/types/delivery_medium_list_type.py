"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#DeliveryMediumListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.delivery_medium_type

DeliveryMediumListType: TypeAlias = list[
    "capo_cognito_identity_provider.types.delivery_medium_type.DeliveryMediumType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeliveryMediumListType) -> list:
    import capo_cognito_identity_provider.types.delivery_medium_type

    out: list = []
    for item in value:
        out.append(
            capo_cognito_identity_provider.types.delivery_medium_type._serialize_aws_json_1_1(
                item
            )
        )
    return out
