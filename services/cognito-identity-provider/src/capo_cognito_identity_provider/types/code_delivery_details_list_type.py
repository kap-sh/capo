"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#CodeDeliveryDetailsListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.code_delivery_details_type

CodeDeliveryDetailsListType: TypeAlias = list[
    "capo_cognito_identity_provider.types.code_delivery_details_type.CodeDeliveryDetailsType"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CodeDeliveryDetailsListType:
    import capo_cognito_identity_provider.types.code_delivery_details_type

    out: CodeDeliveryDetailsListType = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cognito_identity_provider.types.code_delivery_details_type._deserialize_aws_json_1_1(
                item
            )
        )
    return out
