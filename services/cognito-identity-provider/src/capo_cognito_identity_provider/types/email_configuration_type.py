"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#EmailConfigurationType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.arn_type
    import capo_cognito_identity_provider.types.email_address_type
    import capo_cognito_identity_provider.types.email_sending_account_type
    import capo_cognito_identity_provider.types.ses_configuration_set
    import capo_cognito_identity_provider.types.string_type

EmailConfigurationType = TypedDict(
    "EmailConfigurationType",
    {
        "source_arn": NotRequired[
            "capo_cognito_identity_provider.types.arn_type.ArnType"
        ],
        "reply_to_email_address": NotRequired[
            "capo_cognito_identity_provider.types.email_address_type.EmailAddressType"
        ],
        "email_sending_account": NotRequired[
            "capo_cognito_identity_provider.types.email_sending_account_type.EmailSendingAccountType"
        ],
        "from": NotRequired[
            "capo_cognito_identity_provider.types.string_type.StringType"
        ],
        "configuration_set": NotRequired[
            "capo_cognito_identity_provider.types.ses_configuration_set.SESConfigurationSet"
        ],
    },
    closed=True,
)


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EmailConfigurationType) -> dict:
    out: dict = {}
    if "source_arn" in value:
        out["SourceArn"] = value["source_arn"]
    if "reply_to_email_address" in value:
        out["ReplyToEmailAddress"] = value["reply_to_email_address"]
    if "email_sending_account" in value:
        import capo_cognito_identity_provider.types.email_sending_account_type

        out["EmailSendingAccount"] = (
            capo_cognito_identity_provider.types.email_sending_account_type._serialize_aws_json_1_1(
                value["email_sending_account"]
            )
        )
    if "from" in value:
        out["From"] = value["from"]
    if "configuration_set" in value:
        out["ConfigurationSet"] = value["configuration_set"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> EmailConfigurationType:
    out: EmailConfigurationType = {}  # type: ignore[typeddict-item]
    if data.get("SourceArn") is not None:
        out["source_arn"] = data["SourceArn"]
    if data.get("ReplyToEmailAddress") is not None:
        out["reply_to_email_address"] = data["ReplyToEmailAddress"]
    if data.get("EmailSendingAccount") is not None:
        import capo_cognito_identity_provider.types.email_sending_account_type

        out["email_sending_account"] = (
            capo_cognito_identity_provider.types.email_sending_account_type._deserialize_aws_json_1_1(
                data["EmailSendingAccount"]
            )
        )
    if data.get("From") is not None:
        out["from"] = data["From"]
    if data.get("ConfigurationSet") is not None:
        out["configuration_set"] = data["ConfigurationSet"]
    return out
