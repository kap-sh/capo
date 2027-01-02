"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#LogDeliveryConfigurationType``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.log_configuration_list_type
    import capo_cognito_identity_provider.types.user_pool_id_type


class LogDeliveryConfigurationType(TypedDict, closed=True):
    user_pool_id: (
        "capo_cognito_identity_provider.types.user_pool_id_type.UserPoolIdType"
    )
    """<p>The ID of the user pool where you configured logging.</p>"""
    log_configurations: "capo_cognito_identity_provider.types.log_configuration_list_type.LogConfigurationListType"
    """<p>A logging destination of a user pool. User pools can have multiple logging destinations for message-delivery and user-activity logs.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> LogDeliveryConfigurationType:
    out: LogDeliveryConfigurationType = {}  # type: ignore[typeddict-item]
    if data.get("UserPoolId") is not None:
        out["user_pool_id"] = data["UserPoolId"]
    else:
        out["user_pool_id"] = ""
    if data.get("LogConfigurations") is not None:
        import capo_cognito_identity_provider.types.log_configuration_list_type

        out["log_configurations"] = (
            capo_cognito_identity_provider.types.log_configuration_list_type._deserialize_aws_json_1_1(
                data["LogConfigurations"]
            )
        )
    else:
        out["log_configurations"] = []
    return out
