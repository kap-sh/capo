"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#CodeDeliveryDetailsType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.attribute_name_type
    import capo_cognito_identity_provider.types.delivery_medium_type
    import capo_cognito_identity_provider.types.string_type


class CodeDeliveryDetailsType(TypedDict, closed=True):
    destination: NotRequired[
        "capo_cognito_identity_provider.types.string_type.StringType"
    ]
    """<p>The email address or phone number destination where Amazon Cognito sent the code.</p>"""
    delivery_medium: NotRequired[
        "capo_cognito_identity_provider.types.delivery_medium_type.DeliveryMediumType"
    ]
    """<p>The method that Amazon Cognito used to send the code.</p>"""
    attribute_name: NotRequired[
        "capo_cognito_identity_provider.types.attribute_name_type.AttributeNameType"
    ]
    """<p>The name of the attribute that Amazon Cognito verifies with the code.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CodeDeliveryDetailsType:
    out: CodeDeliveryDetailsType = {}  # type: ignore[typeddict-item]
    if data.get("Destination") is not None:
        out["destination"] = data["Destination"]
    if data.get("DeliveryMedium") is not None:
        import capo_cognito_identity_provider.types.delivery_medium_type

        out["delivery_medium"] = (
            capo_cognito_identity_provider.types.delivery_medium_type._deserialize_aws_json_1_1(
                data["DeliveryMedium"]
            )
        )
    if data.get("AttributeName") is not None:
        out["attribute_name"] = data["AttributeName"]
    return out
