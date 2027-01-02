"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#AccountTakeoverRiskConfigurationType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cognito_identity_provider.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.account_takeover_actions_type
    import capo_cognito_identity_provider.types.notify_configuration_type


class AccountTakeoverRiskConfigurationType(TypedDict, closed=True):
    notify_configuration: NotRequired[
        "capo_cognito_identity_provider.types.notify_configuration_type.NotifyConfigurationType"
    ]
    """<p>The settings for composing and sending an email message when threat protection assesses a risk level with adaptive authentication. When you choose to notify users in <code>AccountTakeoverRiskConfiguration</code>, Amazon Cognito sends an email message using the method and template that you set with this data type.</p>"""
    actions: "capo_cognito_identity_provider.types.account_takeover_actions_type.AccountTakeoverActionsType"
    """<p>A list of account-takeover actions for each level of risk that Amazon Cognito might assess with threat protection.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AccountTakeoverRiskConfigurationType) -> dict:
    out: dict = {}
    if "notify_configuration" in value:
        import capo_cognito_identity_provider.types.notify_configuration_type

        out["NotifyConfiguration"] = (
            capo_cognito_identity_provider.types.notify_configuration_type._serialize_aws_json_1_1(
                value["notify_configuration"]
            )
        )
    import capo_cognito_identity_provider.types.account_takeover_actions_type

    out["Actions"] = (
        capo_cognito_identity_provider.types.account_takeover_actions_type._serialize_aws_json_1_1(
            value["actions"]
        )
    )
    return out


def _deserialize_aws_json_1_1(data: dict) -> AccountTakeoverRiskConfigurationType:
    out: AccountTakeoverRiskConfigurationType = {}  # type: ignore[typeddict-item]
    if data.get("NotifyConfiguration") is not None:
        import capo_cognito_identity_provider.types.notify_configuration_type

        out["notify_configuration"] = (
            capo_cognito_identity_provider.types.notify_configuration_type._deserialize_aws_json_1_1(
                data["NotifyConfiguration"]
            )
        )
    if data.get("Actions") is not None:
        import capo_cognito_identity_provider.types.account_takeover_actions_type

        out["actions"] = (
            capo_cognito_identity_provider.types.account_takeover_actions_type._deserialize_aws_json_1_1(
                data["Actions"]
            )
        )
    else:
        raise DeserializationError(
            "AccountTakeoverRiskConfigurationType.actions required"
        )
    return out
