"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#SetUserSettingsRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.mfa_option_list_type
    import capo_cognito_identity_provider.types.token_model_type


class SetUserSettingsRequest(TypedDict, closed=True):
    access_token: "capo_cognito_identity_provider.types.token_model_type.TokenModelType"
    """<p>A valid access token that Amazon Cognito issued to the currently signed-in user. Must include a scope claim for <code>aws.cognito.signin.user.admin</code>.</p>"""
    mfa_options: (
        "capo_cognito_identity_provider.types.mfa_option_list_type.MFAOptionListType"
    )
    """<p>You can use this parameter only to set an SMS configuration that uses SMS for delivery.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SetUserSettingsRequest) -> dict:
    out: dict = {}
    out["AccessToken"] = value["access_token"]
    import capo_cognito_identity_provider.types.mfa_option_list_type

    out["MFAOptions"] = (
        capo_cognito_identity_provider.types.mfa_option_list_type._serialize_aws_json_1_1(
            value["mfa_options"]
        )
    )
    return out


def _redact_sensitive(value: SetUserSettingsRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "access_token" in value:
        out["access_token"] = "*** Sensitive Data Redacted ***"
    return out
