"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#SetLogDeliveryConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.log_delivery_configuration_type


class SetLogDeliveryConfigurationResponse(TypedDict, closed=True):
    log_delivery_configuration: NotRequired[
        "capo_cognito_identity_provider.types.log_delivery_configuration_type.LogDeliveryConfigurationType"
    ]
    """<p>The logging configuration that you applied to the requested user pool.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SetLogDeliveryConfigurationResponse:
    out: SetLogDeliveryConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("LogDeliveryConfiguration") is not None:
        import capo_cognito_identity_provider.types.log_delivery_configuration_type

        out["log_delivery_configuration"] = (
            capo_cognito_identity_provider.types.log_delivery_configuration_type._deserialize_aws_json_1_1(
                data["LogDeliveryConfiguration"]
            )
        )
    return out
