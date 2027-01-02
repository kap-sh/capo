"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#MFAOptionType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.attribute_name_type
    import capo_cognito_identity_provider.types.delivery_medium_type


class MFAOptionType(TypedDict, closed=True):
    delivery_medium: NotRequired[
        "capo_cognito_identity_provider.types.delivery_medium_type.DeliveryMediumType"
    ]
    """<p>The delivery medium to send the MFA code. You can use this parameter to set only the <code>SMS</code> delivery medium value.</p>"""
    attribute_name: NotRequired[
        "capo_cognito_identity_provider.types.attribute_name_type.AttributeNameType"
    ]
    """<p>The attribute name of the MFA option type. The only valid value is <code>phone_number</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MFAOptionType) -> dict:
    out: dict = {}
    if "delivery_medium" in value:
        import capo_cognito_identity_provider.types.delivery_medium_type

        out["DeliveryMedium"] = (
            capo_cognito_identity_provider.types.delivery_medium_type._serialize_aws_json_1_1(
                value["delivery_medium"]
            )
        )
    if "attribute_name" in value:
        out["AttributeName"] = value["attribute_name"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> MFAOptionType:
    out: MFAOptionType = {}  # type: ignore[typeddict-item]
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
