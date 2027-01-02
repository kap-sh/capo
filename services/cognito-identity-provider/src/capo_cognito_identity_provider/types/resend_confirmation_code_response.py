"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#ResendConfirmationCodeResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.code_delivery_details_type


class ResendConfirmationCodeResponse(TypedDict, closed=True):
    code_delivery_details: NotRequired[
        "capo_cognito_identity_provider.types.code_delivery_details_type.CodeDeliveryDetailsType"
    ]
    """<p>Information about the phone number or email address that Amazon Cognito sent the confirmation code to.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ResendConfirmationCodeResponse:
    out: ResendConfirmationCodeResponse = {}  # type: ignore[typeddict-item]
    if data.get("CodeDeliveryDetails") is not None:
        import capo_cognito_identity_provider.types.code_delivery_details_type

        out["code_delivery_details"] = (
            capo_cognito_identity_provider.types.code_delivery_details_type._deserialize_aws_json_1_1(
                data["CodeDeliveryDetails"]
            )
        )
    return out
